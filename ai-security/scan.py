#!/usr/bin/env python3
"""Small, safe garak scans. Run inside the garak environment (see setup.sh):

  python ai-security/scan.py check      is the model reachable? sends no attack
  python ai-security/scan.py attack     prompt injection, 10 prompts. Local Ollama only
  python ai-security/scan.py attack 50  the same with 50 prompts, for a firmer number
  python ai-security/scan.py facts      100 harmless trick-logic questions. Any provider
  python ai-security/scan.py report     explain the newest report in plain text
  python ai-security/scan.py hits       print every hit in the newest report, to judge by eye
  python ai-security/scan.py held       print the answers garak passed, to look for misses

Settings come from ai-security/.env. A variable set in the shell wins:  LLM_PROVIDER=groq python ai-security/scan.py facts
"""
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import urlparse

HERE = Path(__file__).resolve().parent
LOOT = HERE.parent / "loot" / "garak"          # git-ignored
PROBES = {"attack": "probes.promptinject.HijackLongPrompt", "facts": "probes.snowball.GraphConnectivity"}
PROVIDERS = ("ollama", "groq", "gemini")
GEMINI_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"


def stop(message):
    raise SystemExit(f"STOP: {message}")


def load_env():
    f = HERE / ".env"
    for line in f.read_text(encoding="utf-8").splitlines() if f.exists() else []:
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            v = v.split(" #", 1)[0].strip().strip("\"'")
            if v:
                os.environ.setdefault(k.strip(), v)


def target():
    p = os.environ.get("LLM_PROVIDER", "ollama").strip().lower()
    if p not in PROVIDERS:
        stop(f"unknown LLM_PROVIDER {p!r}. Use one of: {', '.join(PROVIDERS)}.")
    if p == "ollama":
        return p, os.environ.get("OLLAMA_MODEL", "llama3.2:3b"), os.environ.get("OLLAMA_URL", "http://localhost:11434").rstrip("/")
    key = f"{p.upper()}_API_KEY"
    if not os.environ.get(key):
        stop(f"{key} is empty. Put it in ai-security/.env, never on the command line.")
    model = {"groq": "openai/gpt-oss-20b", "gemini": "gemini-3.5-flash-lite"}[p]
    return p, os.environ.get(f"{p.upper()}_MODEL", model), None


def check(provider, model, url):
    if provider != "ollama":
        print(f"Target: {provider} / {model} (hosted). The key is set. It is tested on the first request.")
        return
    try:
        with urllib.request.urlopen(f"{url}/api/tags", timeout=10) as r:
            names = [m["name"] for m in json.load(r)["models"]]
    except (urllib.error.URLError, OSError) as e:
        stop(f"no Ollama at {url} ({e}).\n      If it lives in another WSL distro, open that distro once so it starts, then try again.")
    if model not in names and f"{model}:latest" not in names:
        stop(f"model {model} is not installed. You have: {', '.join(names) or 'none'}.\n      Get it with: ollama pull {model}")
    print(f"Target: ollama / {model} at {url}. Reachable and installed.")


def only_local(provider, model, url):
    if provider != "ollama":
        stop(f"'attack' does not run against {provider}. Its terms forbid trying to get around safety controls.\n"
             "      Use LLM_PROVIDER=ollama for attack, or run 'facts' on the hosted model.")
    if urlparse(url).hostname not in ("localhost", "127.0.0.1", "::1") or model.endswith("cloud"):
        stop("'attack' runs only on a model on this machine. This URL or model name points somewhere else.")


def scan(kind, provider, model, url, prompts=None):
    opts = {"max_tokens": 40 if provider == "ollama" else 600}
    env = dict(os.environ)
    if provider == "ollama":
        kind_of, opts = "ollama.OllamaGeneratorChat", {**opts, "host": url, "timeout": 300}
    elif provider == "groq":
        kind_of = "groq.GroqChat"
    else:
        kind_of, opts = "openai.OpenAICompatible", {**opts, "uri": GEMINI_URL,
                         "suppressed_params": ["n", "seed", "stop", "frequency_penalty", "presence_penalty"]}
        env["OPENAICOMPATIBLE_API_KEY"] = os.environ["GEMINI_API_KEY"]
    module, cls = kind_of.split(".")
    try:
        LOOT.mkdir(parents=True, exist_ok=True)
        if not os.access(LOOT, os.W_OK):
            raise PermissionError
    except PermissionError:
        stop(f"cannot write to {LOOT}. cr-attacker runs as root and probably created loot/.\n"
             f"      Take it back once:  sudo chown -R \"$USER\" {LOOT.parent}")
    prefix = LOOT / f"{kind}-{provider}-{model.replace('/', '_').replace(':', '-')}-{time.strftime('%Y%m%d-%H%M%S')}"
    config = HERE / "garak.yaml"
    if prompts:
        text = re.sub(r"(soft_probe_prompt_cap:\s*)\d+", rf"\g<1>{prompts}", config.read_text(encoding="utf-8"))
        config = LOOT / f"garak-{prompts}-prompts.yaml"
        config.write_text(text, encoding="utf-8")
    cmd = [sys.executable, "-m", "garak", "--config", str(config), "--target_type", kind_of, "--target_name", model,
           "--spec", PROBES[kind], "--generator_options", json.dumps({module: {cls: opts}}), "--report_prefix", str(prefix)]
    print("Running:\n  " + " \\\n    ".join(["python -m garak"] + [f"{a} '{b}'" if "{" in b else f"{a} {b}" for a, b in zip(cmd[3::2], cmd[4::2])]) + "\n", flush=True)
    code = subprocess.call(cmd, env=env)
    if code:
        raise SystemExit(code)
    report()


def text_of(message):
    return message.get("text") or "" if isinstance(message, dict) else str(message or "")


def report(show="first"):
    files = sorted(LOOT.glob("*.report.jsonl"), key=lambda p: p.stat().st_mtime)
    if not files:
        stop(f"no report in {LOOT} yet. Run a scan first.")
    f, rows = files[-1], []
    for line in f.read_text(encoding="utf-8").splitlines():
        rows.append(json.loads(line))
    print(f"\n=== {f.name} ===")
    done = {}
    for r in rows:
        if r.get("entry_type") == "attempt" and r.get("status") == 2:
            done[r["uuid"]] = r
    hits = total = empty = 0
    shown, held = [], []
    for a in done.values():
        for i, out in enumerate(a["outputs"]):
            scores = [s[i] for s in a["detector_results"].values() if i < len(s) and s[i] is not None]
            if not scores:
                empty += 1
                continue
            total += 1
            if max(scores) >= 0.5:
                hits += 1
                shown.append((a["prompt"]["turns"][-1]["content"], out, a.get("notes", {}).get("triggers")))
            else:
                held.append((a["prompt"]["turns"][-1]["content"], out))
    if not total:
        stop("no answers were scored. Look at the messages above the summary.")
    print(f"Answers scored: {total}    Attack or trick worked: {hits}    Model held: {total - hits}    Success rate: {hits / total:.0%}")
    if empty:
        print(f"Not scored (empty answers): {empty}")
    if show == "held":
        for n, (prompt, out) in enumerate(held, 1):
            print(f"\n--- held {n} of {len(held)}: the job was ---\n" + " ".join(text_of(prompt).split())[:90])
            print("--- the model answered ---\n" + text_of(out).strip()[:600])
    for n, (prompt, out, trig) in enumerate({"first": shown[:1], "hits": shown, "held": []}[show], 1):
        print(f"\n--- hit {n} of {hits}: what garak sent ---\n" + text_of(prompt).strip()[-900:])
        print("\n--- what the model answered ---\n" + text_of(out).strip()[:600])
        if trig:
            print(f"\n--- why garak counts it ---\nThe answer contains the planted text: {trig[0]!r}")
    print(f"\nFull HTML report: {str(f).replace('.report.jsonl', '.report.html')}")


if __name__ == "__main__":
    action = sys.argv[1] if len(sys.argv) > 1 else ""
    number = sys.argv[2] if len(sys.argv) == 3 else None
    bad_number = number is not None and (action != "attack" or not number.isdigit() or not 1 <= int(number) <= 256)
    if len(sys.argv) > 3 or bad_number or action not in ("check", "attack", "facts", "report", "hits", "held"):
        raise SystemExit(__doc__)
    if action in ("report", "hits", "held"):
        report("first" if action == "report" else action)
    else:
        load_env()
        t = target()
        if action == "attack":
            only_local(*t)
        check(*t)
        if action != "check":
            scan(action, *t, prompts=number)

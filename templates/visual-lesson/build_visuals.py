"""Builds the visuals for every week in content.py. Run from anywhere:
   python3 templates/visual-lesson/build_visuals.py            all weeks
   python3 templates/visual-lesson/build_visuals.py 7          one week
   python3 templates/visual-lesson/build_visuals.py ai-01      AI security week 1
Writes img/<diagram>.svg, img/replay.gif and visual-lesson.html, and links them from 01-brief.md and 02-run.md once.
"""
import html, json, random, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import diagrams, replay
from content import WEEKS

CSS = (HERE / "style.css").read_text(encoding="utf-8") + """
.pics{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px;margin-top:20px;align-items:start}
.pics figure{margin:0;border:3px solid var(--line);border-radius:14px;overflow:hidden}
.pics img{display:block;width:100%;height:auto}.pics figcaption{background:var(--soft);padding:10px 14px;font-weight:600}
@media(max-width:860px){.pics{grid-template-columns:1fr}}
"""
NAV = [("stage", "Play", "#6a35c9"), ("pictures", "Pictures", "#1363d2"), ("layers", "Layers", "#0f7a45"), ("questions", "Patterns", "#b82424"), ("words", "Words", "#0b6f80")]
E = lambda s: html.escape(str(s), quote=True)
JS = (HERE / "page.js").read_text(encoding="utf-8")


def page(n, w, d):
    topic, phase = d.name[8:].replace("-", " "), d.parent.name.split("-")[1]
    label = w.get("label", f"Week {n}")
    place = w.get("place", f"Cyber-Range, Phase {phase}, Week {n}")
    rnd, quiz = random.Random(n), []
    for q, right, a, b, why in w["q"]:
        o = [right, a, b]; rnd.shuffle(o); quiz.append([q, o, o.index(right), why])
    figs = "".join(f'<figure><a href="img/{f}"><img src="img/{f}" alt="{E(c)}" loading="lazy"></a><figcaption>{E(c)}</figcaption></figure>'
                   for f, c in [(w["svg"], w["svgcap"]), ("replay.gif", w["title"].split(": ", 1)[1].capitalize() + " (terminal replay)")])
    cols = ["#6a35c9", "#b82424", "#1363d2", "#0f7a45", "#94552c"]
    layers = "".join(f'<div class="l" style="--c:{cols[i % 5]}"><b>{E(a)}</b><div class="d">{E(b)}</div></div>' for i, (a, b) in enumerate(w["layers"]))
    words = "".join(f'<div style="--c:{c}"><h3>{t}</h3>' + "".join(f"<button><b>{E(a)}</b><span>{E(b)}</span></button>" for a, b in part) + "</div>"
                    for t, c, part in [("Know these", "#6a35c9", w["words"][:4]), ("And these", "#1363d2", w["words"][4:])])
    # early weeks have fewer files, so link only what exists
    more = ' Longer questions are in <a href="04-questions.md">04-questions.md</a>.' if (d / "04-questions.md").exists() else ""
    full = ", ".join(f'<a href="{f}">{t}</a>' for f, t in [("01-brief.md", "brief"), ("02-run.md", "run"), ("03-hunt.md", "hunt")] if (d / f).exists())
    jump = "".join(f'<a href="#{i}" style="background:{c}">{t}</a>' for i, t, c in NAV)
    data = json.dumps(dict(scene=dict(left=w["left"], right=w["right"], steps=w["story"]), Q=quiz), ensure_ascii=False).replace("</", "<\\/")
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(label)} visual recap</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&family=Lexend:wght@400;600;700&display=swap">
<style>{CSS}</style></head><body>
<header class="band hero"><div class="in">
<div id="nojs"><b>This preview blocks scripts.</b><br>Use Live Preview in VS Code, or open the file in Chrome or Edge.</div><script>document.getElementById('nojs').remove()</script>
<div class="crumb"><span class="big">{E(place)}: {E(topic)}</span><span>Visual recap, about 10 minutes</span></div>
<h1>{E(w["h1"])}</h1><p class="sub">{E(w["lead"])}</p>
<nav class="jump" aria-label="Sections">{jump}</nav>
<div class="stage" id="stage">
<div class="sc-top"><div class="actor" id="aL"></div><div class="flow" id="aF"></div><div class="actor" id="aR"></div></div>
<div class="tbl" id="aT"></div>
<div class="bar"><button id="back">Back</button><button id="next" style="background:#6a35c9;color:#fff;border-color:#6a35c9">Next step</button><button id="replay">Start again</button></div>
<div class="dots" id="aDots"></div></div>
<div class="cap" id="aCap" aria-live="polite"></div>
</div></header><main>
<section class="band" id="pictures"><div class="in"><h2>The pictures</h2><p class="sub">Select one to open it full size. The replay is shortened; your own output will differ in detail.</p><div class="pics">{figs}</div></div></section>
<section class="band cmds" id="layers"><div class="in"><h2>{E(w["layh"])}</h2><div class="lay">{layers}</div></div></section>
<section class="band ques" id="questions"><div class="in"><h2>Quick patterns</h2><p class="sub">When you see this, think that.{more}</p><div class="q" id="quiz"></div></div></section>
<section class="band" id="words"><div class="in"><h2>Words to know</h2><div class="lv"><button id="hidew" aria-pressed="false">Hide meanings and test me</button></div><div class="fam" id="fam" style="grid-template-columns:repeat(2,minmax(0,1fr))">{words}</div>
<p class="foot">Full lesson: {full}. Use only on targets you own or have permission to test.</p></div></section>
</main>
<script type="application/json" id="D">{data}</script>
<script>{JS}</script></body></html>
"""


def link(path, before, block):
    """Insert block above the first line equal to `before`, unless it is already there."""
    s = path.read_text(encoding="utf-8")
    if block.strip() in s:
        return
    assert s.count(f"\n{before}\n") == 1, (path, before)
    path.write_text(s.replace(f"\n{before}\n", f"\n{block}\n\n{before}\n", 1), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    only = [int(a) if a.isdigit() else a for a in sys.argv[1:]] or list(WEEKS)
    for n in only:
        w = WEEKS[n]
        d = next(ROOT.glob(w.get("folder") or f"phase-*/week-{n:02d}-*"))
        (d / "img").mkdir(exist_ok=True)
        (d / "img" / w["svg"]).write_text(getattr(diagrams, w.get("draw") or f"week{n:02d}")(), encoding="utf-8", newline="\n")
        frames, secs = replay.build(w["title"], w["replay"], d / "img" / "replay.gif")
        (d / "visual-lesson.html").write_text(page(n, w, d), encoding="utf-8", newline="\n")
        first = (d / "01-brief.md").read_text(encoding="utf-8")
        head = next(l for l in first.split("\n") if l.startswith("## ") and l != "## Contents" and l != "## The idea in one line")
        link(d / "01-brief.md", head, ("" if f"img/{w['svg']}" in first else f"![{w['svgcap']}](img/{w['svg']})\n\n") + "> 👉 **[Visual recap](visual-lesson.html)**: one story in six steps, quick patterns and the words. Open it in a browser or with VS Code Live Preview.")
        run = (d / "02-run.md").read_text(encoding="utf-8")
        # drop an older replay block first: its text changes when the replay gets longer or shorter
        run = re.sub(r"\*\*🎬 Watch it first.*?_Shortened replay[^\n]*_\n\n", "", run, flags=re.S)
        (d / "02-run.md").write_text(run, encoding="utf-8", newline="\n")
        part = next(l for l in run.split("\n") if l.startswith("## Part A"))
        link(d / "02-run.md", part, f"**🎬 Watch it first (about {round(secs/5)*5} seconds), then type it yourself**\n\n![Terminal replay. {w['title']}](img/replay.gif)\n\n_Shortened replay of the key commands. Your output will differ in detail._")
        print(n, d.name, frames, "frames", round(secs), "s", (d / "img" / "replay.gif").stat().st_size // 1024, "KB")

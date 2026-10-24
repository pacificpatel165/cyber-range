# Session 8 · Web content discovery — Deep dive (optional · the "how and why" layer)

_For when you want the machinery underneath. This is the "so I can teach it" depth._

## The terrain: what you're actually brute-forcing
Content discovery pokes the same stack you mapped in S7, but at a different layer — the **URL namespace** the web server exposes:

```
http://cr-dvwa/<PATH>
                 │
                 ├─ maps to a FILE on disk        (Apache: /var/www/html/<PATH>)   ← DVWA
                 └─ maps to a ROUTE in code        (Express: app.get('/rest', …))   ← Juice Shop
```

That split is the whole reason the two targets behave differently. Apache serves **files**, so guessing filenames works and a missing file is a clean `404`. Express serves **routes defined in code**, with a catch-all that returns `index.html` for anything unmatched — so there's no filesystem to brute and no honest `404`. The tool is the same; the *terrain* decides whether it works and which filter you need.

## How a discovery tool actually decides "found"
A discovery tool is a loop: for each word, send `GET /word`, then **classify the response**. It has no magic — it only sees four things, and you tune on them:

| Signal | What it is | How you use it |
| --- | --- | --- |
| **Status code** | `200/301/302/403/404…` | primary filter *when the app sends honest codes* |
| **Size** (bytes) | response body length | the fallback when status lies (soft-404) |
| **Words / lines** | counts in the body | finer filter when sizes are *almost* equal |
| **Time** | response latency | spot a path that hits a DB vs a static 404 |

The **soft-404** is simply: the app returns `200` + a fixed body for unknown paths, so the *status* signal is dead and you move to *size/words*. `ffuf -ac` automates this: before the run it requests a few random-garbage paths, measures the baseline response, and auto-sets the filter. That's exactly what you did by hand in B2→B3 — look, then filter.

## SecLists — why the wordlist is the tool
A discovery scan is only as good as its list. **SecLists** (`/opt/seclists`) is the curated standard; the ones that matter here:

| Wordlist | Size | Use |
| --- | --- | --- |
| `Discovery/Web-Content/common.txt` | ~4.7k | fast first pass — the usual files/dirs |
| `Discovery/Web-Content/raft-*-directories.txt` | varies | ranked by real-world frequency (good signal first) |
| `Discovery/Web-Content/directory-list-2.3-medium.txt` | ~220k | deep pass when the quick one is clean |
| `Discovery/Web-Content/api/*` | varies | API route names, not files |

Lists are **ordered by likelihood** for a reason: a good list finds the `/admin` early and lets you stop. Bigger isn't automatically better — it's more coverage at the cost of noise and time. Choosing the list *is* the expert move, not an afterthought.

## Status codes, precisely (the part people fumble)
- **`200`** — served. (But: soft-404 → verify size.)
- **`301`/`302`** — redirect; the path usually exists (e.g. a dir without trailing `/` → redirect to the `/` version). Follow it (`curl -L`) to see where.
- **`401`** — exists, needs authentication.
- **`403`** — exists, forbidden. A strong signal: the server **knows** this path and deliberately blocks it. Try methods, trailing slashes, case, or path tricks later.
- **`404`** — not found (honest apps). The soft-404 is a fake `200` wearing a `404`'s meaning.
- **`405`** — path exists but your **method** is wrong (e.g. it wants POST). Another "exists" in disguise.

Reading these is the skill; the tool just fetches.

## The architect angle (your lane)
- **Attack surface = everything reachable, not everything linked.** Content discovery is the proof that your real surface is the set of *reachable* endpoints, not the ones your UI advertises. The defensive mirror is an **egress/ingress inventory**: you enumerate what a device/service actually exposes, not what the docs claim — the same gap-finding you did between a YANG model's advertised capabilities and what the box really answered.
- **Obscurity is not a control.** "It's not linked" is the web version of "that management port isn't documented." A wordlist (or a port scan) finds it anyway. Real controls are removal, authn/authz, and detection — exactly what you'd design on a management plane.

## AI/ML angle
- **Attack/automation (S10):** ffuf's `-o json` output is structured hits (path, status, size, words). A pipeline can **diff** runs ("a new `/admin` appeared since last week"), rank leads, and auto-feed the interesting ones to the next tool. Wordlists themselves are an optimisation problem — "assetnote"-style lists are *built* by mining millions of real responses, i.e. learned from data.
- **Defence/detection:** a wordlist scan is a near-perfect anomaly signal on HTTP logs — **404-rate-per-source**, unique-path-count, inter-request time, missing asset/referrer requests. These are textbook features for a model flagging "automated scanning," and the `-o json` you save as an attacker is the same labelled data a blue team trains that model on.

## Go further (optional)
- Compare tools on the same target: `gobuster dir` vs `ffuf` vs `feroxbuster` (recursive by default) — note the speed/UX trade-offs.
- Recursion: `ffuf ... -recursion -recursion-depth 2` to auto-dive into discovered directories (powerful, and *much* louder).
- Read why ranked lists win: `head -50 /opt/seclists/Discovery/Web-Content/raft-small-directories.txt` — the most-common paths come first by design.

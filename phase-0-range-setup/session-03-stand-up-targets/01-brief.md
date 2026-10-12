# Session 3 · Stand up the practice targets — Brief

_5-minute read. Then go to `02-run.md`._

## The idea in one line
Deploy the two web targets you'll attack for the next several phases — **DVWA** and **OWASP Juice Shop** — on an isolated network, and *prove* they're both reachable and caged.

## Why this is the highest-value setup session
Every web phase (3, 4, 5) attacks these two apps. Standing them up once, correctly isolated, means you never again spend keyboard time on setup — you just `range-up.sh` and go. And proving the isolation now is what lets you attack freely later without ever worrying you've leaked onto a real network.

## The two targets
- **DVWA (Damn Vulnerable Web Application)** — a deliberately broken PHP app with a difficulty slider (low/medium/high). The classic teaching sandbox: one vulnerability per page, clearly labelled. Great for *seeing* a vuln in its simplest form.
- **OWASP Juice Shop** — a modern JavaScript single-page application riddled with realistic bugs and a built-in **scoreboard** that tracks which challenges you've solved. Closer to a real app; great for *hunting*.

## Networking analogy
`internal: true` on the Docker network is a **data-diode / air-gap for the control plane**: the targets live on a segment with no default route out. You reach them only through a port you explicitly publish on `127.0.0.1` — an allow-listed management interface, nothing more. Exactly the segmentation discipline you'd design into a management network.

## What you'll do this session
- Bring both targets up with one command.
- Prove (1) you can reach them from the host and (2) a container on their network **cannot** reach the internet.
- Initialise DVWA's database and log in; open Juice Shop's scoreboard.
- Take your first look around (that's `03-hunt.md`).

## Scope guard
Targets: `DVWA` and `Juice Shop`, running on your own host, bound to `127.0.0.1`. Both are yours. Nothing else is in scope.

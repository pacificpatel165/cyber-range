# Session 3 · Stand up the practice targets — Notes

> Your space. Claude never touches anything under **My capture**.

## My capture
<!-- Your own notes. Paste your 'docker ps' image-version line here. -->

---

## Running reference (commands & gotchas)
| Command / thing | What it did | Gotcha → fix |
| --- | --- | --- |
| `bash range-up.sh` / `range-down.sh` | start / stop DVWA + Juice Shop | run with `bash` (exec bit stripped on Windows sync) |
| `bash range-check.sh` | reachability + isolation proof | network name is `<project>_range_net`; compose project = folder name (`labs`) |
| DVWA first run | login admin/password → Create/Reset Database | if login loops, reset DB again; set Security = Low to start |
| Juice Shop scoreboard | `/#/score-board` | hidden by design — finding it is challenge #1 |

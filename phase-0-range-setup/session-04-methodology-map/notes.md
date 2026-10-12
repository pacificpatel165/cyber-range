# Session 4 · Methodology map — Notes

> Your space. Claude never touches anything under **My capture**.

## My capture
<!-- Your own notes. -->

---

## Running reference (commands & gotchas)
| Command / thing | What it did | Gotcha → fix |
| --- | --- | --- |
| `curl -sI :8080` | read target response headers (Recon) | `-I` = headers only; `-s` = silent |
| `curl :8080 \| grep -oE 'href="[^"]+"'` | listed linked pages (Discovery) | gentle, own box only |

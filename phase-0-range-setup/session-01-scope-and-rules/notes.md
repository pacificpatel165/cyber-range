# Session 1 · Scope & rules — Notes

> Your space. Claude never touches anything under **My capture**.

## My capture
<!-- Your own notes. -->

---

## Running reference (commands & gotchas)
| Command / thing | What it did | Gotcha → fix |
| --- | --- | --- |
| `bash sync-from-windows.sh` | pulled staging → WSL repo | run with `bash`, not `./` (exec bit stripped on Windows sync) |
| `ss -tlnp` | listed my own listening ports | needs sudo to see process names for others' sockets |

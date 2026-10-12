# Session 2 · Toolbelt check — Notes

> Your space. Claude never touches anything under **My capture**.

## My capture
<!-- Your own notes. -->

---

## Running reference (commands & gotchas)
| Command / thing | What it did | Gotcha → fix |
| --- | --- | --- |
| `bash check-toolbelt.sh` | listed install status + versions | read-only; installs nothing |
| `go install ...nuclei@latest` | installed nuclei | binary lands in `~/go/bin` → add to PATH if `nuclei` not found |

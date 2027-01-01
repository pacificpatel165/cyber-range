# Week 13 · Hidden data in files: Notes

> Your space is **My capture** below. Claude never touches it. This file is public: write no personal data here.

## My capture
<!-- Which kinds of hidden data you found in your own files, and where you would put the gate. -->

---

## Running reference (commands and gotchas)
| Command | What it does | Watch out |
| --- | --- | --- |
| `exiftool <file>` | Shows all fields | Long. Use `less`, or name the fields |
| `exiftool -gps:all <file>` | Only the location | No output means no location |
| `metadata_gate.py <file or folder>` | Names the risky fields | Checks a fixed list of fields |
| `metadata_gate.py --clean <folder> <photo>` | Cleaned copy | JPEG and PNG only |
| `python3 -m zipfile -l x.docx` | Looks inside a document | Comments and old text can be in there |
| `sudo chown -R "$USER" osint-defense/private` | Makes the folder yours again, in WSL | Kali runs as root, so files it makes belong to root |

## Takeaways
- **The file says more than the page.**
- **Remove everything, then allow a little.**
- **PDF: clean the source and export again.**
- **Tools check fields. You check the picture.**

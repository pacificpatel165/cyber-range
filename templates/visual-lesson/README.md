# Visual lesson generator (Phase 1, Week 5 onward)

Same look as cyber-forge's visual recaps. Each week gets three things:

| Output | Where it shows |
| --- | --- |
| `img/<diagram>.svg` | in `01-brief.md` |
| `img/replay.gif` | in `02-run.md` |
| `visual-lesson.html` | opened in a browser or VS Code Live Preview (GitHub shows only its source) |

```bash
python3 templates/visual-lesson/build_visuals.py       # all weeks
python3 templates/visual-lesson/build_visuals.py 7     # one week
python3 templates/visual-lesson/build_visuals.py ai-01 # AI security week 1
```

- `content.py`: the words, quiz, story and replay for each week. Edit here, not in the generated files.
- `diagrams.py`: one drawing function per week.
- `replay.py`: draws the terminal animation. Replays are drawn from text, not screen recordings.
- `style.css`, `page.js`: the shared page.

Replay output must come from a recorded run or from the output documented in `02-run.md`. Text in `<angle brackets>` marks a value that depends on your target.

Needs Python 3.9+, Pillow and the DejaVu fonts: `sudo apt install python3-pil fonts-dejavu-core`.

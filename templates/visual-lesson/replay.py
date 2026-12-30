"""Draws one terminal replay as an animated GIF. Needs Pillow and the DejaVu fonts (Ubuntu: fonts-dejavu-core).
steps: ("cmd", text) typed at the attacker prompt   ("host", text) typed at the WSL prompt   ("venv", text) typed in the garak environment
       ("out", text) output, new lines appear one by one   ("cap", text) the sentence in the strip below   ("clear",)
Start an output line with  +  to show it green,  !  to show it red,  ~  to dim it.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

D = "/usr/share/fonts/truetype/dejavu/"
MONO, BOLD = ImageFont.truetype(D + "DejaVuSansMono.ttf", 19), ImageFont.truetype(D + "DejaVuSans-Bold.ttf", 21)
W, LH, PAD, ROWS, CAPH = 960, 28, 24, 11, 60
H = 44 + PAD + ROWS * LH + CAPH + 8
COLS = int((W - 2 * PAD) / MONO.getlength("M"))
BG, BAR, FG, DIM = "#14131a", "#26232f", "#f6f1e3", "#a29c8d"
GREEN, RED, PROMPT, STRIP, INK = "#5fd68b", "#ff8a7a", "#c3a4ff", "#fff3c9", "#1b1a17"
INKS = {"+": GREEN, "!": RED, "~": DIM}
PROMPTS = {"cmd": "root@attacker:/work# ", "host": "you@wsl:~$ ", "venv": "(garak) $ "}


def frame(title, rows, cap, cursor):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 40), fill=BAR)
    for i, c in enumerate(("#ff8a7a", "#ffcb2e", "#5fd68b")):
        d.ellipse((18 + i * 24, 13, 32 + i * 24, 27), fill=c)
    d.text((100, 9), title, font=MONO, fill=DIM)
    y = 44 + PAD // 2
    for segs in rows[-ROWS:]:
        x = PAD
        for text, ink in segs:
            d.text((x, y), text, font=MONO, fill=ink)
            x += MONO.getlength(text)
        y += LH
    if cursor and rows:
        d.rectangle((x + 1, y - LH + 3, x + 11, y - 5), fill=FG)
    d.rectangle((0, H - CAPH, W, H), fill=STRIP)
    for i, line in enumerate(cap):
        d.text((PAD, H - CAPH + 17 + i * 30), line, font=BOLD, fill=INK)
    return im


def wrap_cap(text):
    lines, cur = [], ""
    for w in text.split():
        if BOLD.getlength(f"{cur} {w}") > W - 2 * PAD:
            lines.append(cur); cur = w
        else:
            cur = f"{cur} {w}".strip()
    lines.append(cur)
    assert len(lines) == 1, f"caption too long: {text}"
    return lines


def build(title, steps, path):
    rows, cap, frames, ms = [], [""], [], []

    def shot(t, cursor=False):
        frames.append(frame(title, rows, cap, cursor)); ms.append(t)
    for step in steps:
        kind = step[0]
        if kind == "clear":
            rows.clear()
        elif kind == "cap":
            cap = wrap_cap(step[1]); shot(900 + 55 * len(step[1]))
        elif kind in PROMPTS:
            p, text = PROMPTS[kind], step[1]
            parts = textwrap.wrap(text, COLS - len(p) - 3, break_long_words=False, break_on_hyphens=False)
            for n, part in enumerate(parts):
                tail = " \\" if n < len(parts) - 1 else ""
                lead = (p, PROMPT) if n == 0 else ("  ", FG)
                rows.append([lead, ("", FG)])
                for i in range(0, len(part) + 4, 4):
                    rows[-1] = [lead, (part[:i], FG)]; shot(70, True)
                rows[-1] = [lead, (part + tail, FG)]
            shot(500, True)
        else:
            for line in step[1].split("\n"):
                ink = INKS.get(line[:1], FG)
                text = line[1:] if line[:1] in INKS else line
                assert len(text) <= COLS, (len(text), COLS, text)
                rows.append([(text, ink)]); shot(260)
            shot(500)
    ms[-1] += 4500
    pal = frames[-1].quantize(32)
    sheet = Image.new("RGB", (W, H * 2)); sheet.paste(frames[0], (0, 0)); sheet.paste(frames[-1], (0, H))
    probe = Image.new("RGB", (8, 1)); [probe.putpixel((i, 0), tuple(int(c[j:j + 2], 16) for j in (1, 3, 5))) for i, c in enumerate((GREEN, RED, PROMPT, STRIP, DIM, FG, BG, BAR))]
    sheet.paste(probe.resize((W, 40), 0), (0, H - 20)); pal = sheet.quantize(48)
    out = [f.quantize(palette=pal, dither=0) for f in frames]
    out[0].save(path, save_all=True, append_images=out[1:], duration=ms, loop=0, optimize=False, disposal=1)
    return len(frames), sum(ms) / 1000

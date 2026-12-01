"""Renders docs/demo/demo.gif from real command output.

Run from the repo root after `python -m pip install pillow`:

    python docs/demo/render_demo.py

Each scene runs its command in the repo root and draws the typed command plus
the real output as terminal frames. The canvas is 720 px wide with 26 px text,
so the text stays readable when a phone scales the GIF to its screen width.
"""
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "docs" / "demo" / "demo.gif"
# (command shown, command actually run, seconds to hold the output)
SCENES = [
    ("sh examples/list-tools.sh", "sh examples/list-tools.sh", 5.0),
]
W, PAD, FPS, FONT_PX, LINE_H = 720, 22, 20, 26, 36
BG, FG, PROMPT, DIM = "#1e1e2e", "#cdd6f4", "#a6e3a1", "#9399b2"
FONT_NAMES = ["DejaVuSansMono.ttf", "Menlo.ttc", "consola.ttf", "LiberationMono-Regular.ttf"]


def load_font(size):
    for name in FONT_NAMES:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    raise SystemExit("no monospaced font found; edit FONT_NAMES")


def run(cmd):
    res = subprocess.run(cmd, shell=True, cwd=ROOT, capture_output=True, text=True, timeout=60)
    if res.returncode:
        raise SystemExit(f"{cmd!r} failed: {res.stderr.strip()}")
    return res.stdout.rstrip("\n").splitlines()


def main():
    font = load_font(FONT_PX)
    max_chars = int((W - 2 * PAD) / font.getlength("M"))
    rendered = [(shown, run(real), hold) for shown, real, hold in SCENES]
    for shown, lines, _ in rendered:
        for text in [shown] + lines:
            if len(text) + 2 > max_chars:
                raise SystemExit(f"line too wide for a phone ({len(text)} chars): {text}")
    rows = max(len(lines) for _, lines, _ in rendered) + 1
    H = PAD * 2 + rows * LINE_H
    frames = []

    def draw(cmd_text, out_lines, cursor=True):
        img = Image.new("RGB", (W, H), BG)
        d = ImageDraw.Draw(img)
        d.text((PAD, PAD), "$ ", font=font, fill=PROMPT)
        x0 = PAD + font.getlength("$ ")
        d.text((x0, PAD), cmd_text, font=font, fill=FG)
        y = PAD + LINE_H
        for line in out_lines:
            d.text((PAD, y), line, font=font, fill=FG)
            y += LINE_H
        if cursor and not out_lines:
            cx = x0 + font.getlength(cmd_text)
            d.rectangle([cx + 2, PAD + 3, cx + 14, PAD + 30], fill=FG)
        frames.append(img.convert("P", palette=Image.ADAPTIVE, colors=16))

    for shown, lines, hold in rendered:
        for _ in range(int(0.5 * FPS)):
            draw("", [])
        for i in range(0, len(shown) + 1, 2):
            draw(shown[:i], [])
        for _ in range(int(0.4 * FPS)):
            draw(shown, [])
        # the output appears line by line, then holds
        for n in range(1, len(lines) + 1):
            for _ in range(2):
                draw(shown, lines[:n], cursor=False)
        for _ in range(int(hold * FPS)):
            draw(shown, lines, cursor=False)

    frames[0].save(OUT, save_all=True, append_images=frames[1:], duration=int(1000 / FPS),
                   loop=0, optimize=True, disposal=1)
    print(OUT, OUT.stat().st_size, "bytes", round(len(frames) / FPS, 1), "s", f"{W}x{H}")


if __name__ == "__main__":
    main()

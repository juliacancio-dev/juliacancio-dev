"""Fundo neutro e degradê horizontal roxo-ciano no GIF."""
import sys
from PIL import Image, ImageSequence

HUE_LEFT = 190  # roxo, escala 0-255
HUE_RIGHT = 132  # ciano
SATURATION = 0.7
BACKGROUND = (13, 17, 23)  # fundo escuro do GitHub
DARK_LIMIT = 40  # brilho abaixo disso vira fundo

src, dst = sys.argv[1], sys.argv[2]
frames, durations = [], []
with Image.open(src) as gif:
    for frame in ImageSequence.Iterator(gif):
        durations.append(frame.info.get("duration", 40))
        h, s, v = frame.convert("RGB").convert("HSV").split()
        width, height = frame.size
        row = Image.new("L", (width, 1))
        row.putdata([HUE_LEFT + (HUE_RIGHT - HUE_LEFT) * x // max(width - 1, 1)
                     for x in range(width)])
        h = row.resize((width, height), Image.NEAREST)
        s = s.point(lambda x: int(x * SATURATION))
        color = Image.merge("HSV", (h, s, v)).convert("RGB")
        dark = v.point(lambda x: 255 if x < DARK_LIMIT else 0)
        color.paste(BACKGROUND, mask=dark)
        frames.append(color)

frames[0].save(dst, save_all=True, append_images=frames[1:],
               duration=durations, loop=0, optimize=True)

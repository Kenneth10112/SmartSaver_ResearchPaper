#!/usr/bin/env python3
"""Draw Figure 2.10, the modified pull-chain relay socket.

Style follows figures 2.6 to 2.9: dotted card background, rounded blocks,
red for live or +5 V, black for neutral or ground, blue for the control signal.

    python build_figure_2_10.py
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1500, 900
OUT = Path(__file__).resolve().parent / "figures" / "figure-2.10-pullchain-relay-socket.png"

BG = (247, 246, 243)
DOT = (222, 218, 210)
INK = (27, 27, 27)
RED = (224, 43, 32)
BLUE = (47, 143, 219)
MUTED = (122, 111, 98)
ACCENT = (138, 75, 50)
BROWN = (194, 162, 127)

F = r"C:\Windows\Fonts\arial.ttf"
FB = r"C:\Windows\Fonts\arialbd.ttf"


def font(size, bold=False):
    return ImageFont.truetype(FB if bold else F, size)


img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

for y in range(12, H, 24):
    for x in range(12, W, 24):
        d.ellipse([x, y, x + 2, y + 2], fill=DOT)


def block(x, y, w, h, fill, outline, lines, color=INK, size=17, bold=False, radius=9):
    d.rounded_rectangle([x, y, x + w, y + h], radius=radius, fill=fill, outline=outline, width=3)
    f = font(size, bold)
    lh = size + 7
    top = y + (h - lh * len(lines)) / 2
    for i, line in enumerate(lines):
        tw = d.textlength(line, font=f)
        d.text((x + (w - tw) / 2, top + i * lh), line, font=f, fill=color)


def arrow(points, color, width=3, dash=None, head=True, label=None, label_at=None):
    if dash:
        for (x1, y1), (x2, y2) in zip(points, points[1:]):
            seg = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
            if seg == 0:
                continue
            t = 0.0
            while t < 1.0:
                t2 = min(t + dash / seg, 1.0)
                d.line([(x1 + (x2 - x1) * t, y1 + (y2 - y1) * t),
                        (x1 + (x2 - x1) * t2, y1 + (y2 - y1) * t2)], fill=color, width=width)
                t += 2 * dash / seg
    else:
        d.line(points, fill=color, width=width, joint="curve")

    if head:
        (xa, ya), (xb, yb) = points[-2], points[-1]
        dx, dy = xb - xa, yb - ya
        n = max((dx * dx + dy * dy) ** 0.5, 1e-6)
        ux, uy = dx / n, dy / n
        s = 13
        d.polygon([(xb, yb),
                   (xb - ux * s - uy * s * 0.55, yb - uy * s + ux * s * 0.55),
                   (xb - ux * s + uy * s * 0.55, yb - uy * s - ux * s * 0.55)], fill=color)

    if label:
        lx, ly = label_at
        f = font(14)
        tw = d.textlength(label, font=f)
        d.rectangle([lx - 4, ly - 2, lx + tw + 4, ly + 18], fill=BG)
        d.text((lx, ly), label, font=f, fill=color)


# ------------------------------------------------------------------ title
d.text((60, 40), "Pull Chain Relay Socket", font=font(44, True), fill=INK)
d.text((62, 96), "Modified lamp holder, single-channel relay, salvaged charger", font=font(19), fill=MUTED)

# ------------------------------------------------------------------ fixture
d.rounded_rectangle([280, 210, 780, 770], radius=14, outline=BROWN, width=3)
d.text((300, 220), "Modified Pull Chain Socket", font=font(19, True), fill=ACCENT)

block(310, 250, 180, 90, (247, 230, 171), (217, 164, 65), ["Bridged contacts", "(soldered)"], size=16)
block(620, 400, 120, 130, (250, 240, 214), BROWN, ["Lamp", "holder"], size=16)
block(310, 600, 180, 95, (248, 203, 146), (217, 142, 43), ["2-pin AC outlet"], size=16)

# ------------------------------------------------------------------ modules
block(60, 250, 170, 130, (232, 72, 43), (176, 45, 20), ["240V AC", "Wall Mains"],
      color=(255, 250, 245), size=19, bold=True)
block(880, 230, 200, 120, (214, 232, 251), (74, 144, 217), ["1-Channel", "5V Relay"], size=18)
block(880, 430, 200, 130, (27, 27, 27), (0, 0, 0), ["ESP32 C3"], color=(255, 255, 255), size=20, bold=True)
block(880, 650, 200, 100, (160, 159, 157), (111, 110, 108), ["Salvaged Phone", "Charger 240V to 5V"],
      color=(255, 255, 255), size=15)

# ------------------------------------------------------------------ mains in
arrow([(230, 295), (268, 295), (268, 283), (310, 283)], RED, label="L", label_at=(238, 252))
arrow([(230, 350), (255, 350), (255, 646), (310, 646)], INK, label="N", label_at=(232, 354))

# ------------------------------------------------------------------ switched live
arrow([(490, 270), (880, 270)], RED, dash=9, label="switched L", label_at=(620, 240))
arrow([(880, 320), (800, 320), (800, 470), (740, 470)], RED, dash=9, label="switched L", label_at=(806, 430))

# ------------------------------------------------------------------ common neutral inside the fixture
arrow([(400, 600), (400, 545), (672, 545), (672, 532)], INK, width=2,
      label="N (common)", label_at=(470, 552))

# ------------------------------------------------------------------ outlet to charger
arrow([(490, 636), (820, 636), (820, 690), (880, 690)], RED, label="L", label_at=(620, 608))

# ------------------------------------------------------------------ charger to ESP32
arrow([(930, 650), (930, 560)], RED, label="5 V", label_at=(886, 592))
arrow([(990, 650), (990, 560)], INK, label="GND", label_at=(998, 592))

# ------------------------------------------------------------------ ESP32 to relay
arrow([(930, 430), (930, 350)], BLUE, width=3)
arrow([(985, 430), (985, 350)], RED, width=3)
arrow([(1040, 430), (1040, 350)], INK, width=3)
d.text((812, 386), "GPIO, 5 V, GND", font=font(14), fill=BLUE)

# ------------------------------------------------------------------ notes
d.text((60, 820), "The holder is permanently bridged: the relay replaces the chain switch, "
                  "and the ESP32-C3 and relay take their supply from the holder's own 2-pin outlet.",
       font=font(15), fill=MUTED)
d.text((60, 846), "Neutral is common to the holder and the outlet; the relay switches the live side only.",
       font=font(15), fill=MUTED)

OUT.parent.mkdir(parents=True, exist_ok=True)
img.save(OUT)
print("wrote", OUT, img.size)

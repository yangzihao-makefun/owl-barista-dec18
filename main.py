#!/usr/bin/env python3
"""Sleepy owl barista, first latte art.

One eye half-shut, feathers ruffled, apron too
big, pouring with enormous concentration -- and
the heart in the mug leans like it is falling
asleep too. The crooked heart is the punchline,
so it gets the centre of the frame and a wobble
trail. Morning cafe warmth, steam, croissant
waiting its turn. No text.
"""

import math
import os

# Revision pass: wording tightened, output unchanged.
from PIL import Image, ImageDraw

W = H = 1024


def ellipse(d, box, fill, outline="#3a2e28", width=7):
    d.ellipse(box, fill=fill, outline=outline, width=width)


def draw():
    img = Image.new("RGB", (W, H), "#f3e2c7")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 720], fill="#f7ead2")
    d.ellipse([700, 40, 1000, 340], fill="#ffd98e")      # morning window
    d.rectangle([692, 32, 1008, 348], outline="#a9714b", width=14)
    d.line([(850, 32), (850, 348)], fill="#a9714b", width=9)
    # shelf with cups
    d.rectangle([60, 300, 420, 326], fill="#a9714b")
    for x in (100, 200, 300):
        d.polygon([(x, 300), (x + 14, 248), (x + 66, 248), (x + 80, 300)],
                  fill="#ffffff", outline="#3a2e28")
        d.arc([x + 62, 258, x + 98, 292], -70, 90, fill="#3a2e28", width=7)
    # counter
    d.rectangle([0, 740, W, H], fill="#8a5a3b")
    d.rectangle([0, 740, W, 780], fill="#a9714b")
    # owl body in an apron
    ellipse(d, [300, 380, 700, 820], "#8d6e63")
    for x in range(350, 680, 55):                        # belly scallops
        for y in (640, 700):
            d.arc([x, y, x + 55, y + 55], 0, 180, fill="#6d4c41", width=7)
    d.polygon([(390, 560), (610, 560), (650, 820), (350, 820)],
              fill="#4f772d", outline="#3a2e28")         # apron
    d.rectangle([445, 690, 555, 780], fill="#90a955", outline="#3a2e28", width=6)
    d.line([(410, 560), (450, 470)], fill="#4f772d", width=22)
    d.line([(590, 560), (550, 470)], fill="#4f772d", width=22)
    ellipse(d, [468, 712, 532, 760], "#f9c74f")          # pocket lemon
    # head: ear tufts, ruffled
    d.polygon([(330, 430), (310, 300), (420, 380)], fill="#8d6e63", outline="#3a2e28")
    d.polygon([(670, 430), (700, 295), (585, 380)], fill="#8d6e63", outline="#3a2e28")
    ellipse(d, [320, 330, 680, 640], "#a1887f")
    ellipse(d, [360, 390, 500, 560], "#efebe9", outline=None)   # eye discs
    ellipse(d, [500, 390, 640, 560], "#efebe9", outline=None)
    ellipse(d, [398, 440, 462, 520], "#ffffff")          # open eye, huge
    ellipse(d, [418, 462, 446, 500], "#263238", outline=None)
    ellipse(d, [424, 466, 436, 478], "#ffffff", outline=None)
    d.arc([535, 455, 610, 515], 10, 170, fill="#263238", width=12)  # half-shut eye
    d.line([(530, 448), (615, 440)], fill="#6d4c41", width=16)      # heavy lid
    d.polygon([(478, 525), (522, 525), (500, 565)], fill="#f4a261", outline="#3a2e28")
    for x, y in [(400, 360), (470, 345), (560, 350), (620, 375)]:   # ruffled feathers
        d.arc([x, y, x + 46, y + 40], 180, 330, fill="#6d4c41", width=8)
    ellipse(d, [355, 520, 425, 565], "#f7b1a1", outline=None)       # blush
    # wing pouring from a steel jug, trembling
    d.polygon([(640, 600), (790, 540), (830, 700), (680, 760)],
              fill="#b0bec5", outline="#3a2e28")
    d.polygon([(790, 540), (880, 575), (830, 640)], fill="#90a4ae", outline="#3a2e28")
    ellipse(d, [600, 620, 700, 720], "#8d6e63")          # wing over jug
    for x in (845, 862, 879):                            # wobble drops
        ellipse(d, [x, 640, x + 14, 664], "#ffffff", outline=None)
    # the mug, centre stage, with the crooked heart
    d.polygon([(660, 790), (940, 790), (905, 990), (695, 990)],
              fill="#e63946", outline="#3a2e28")
    d.arc([905, 820, 1010, 950], -75, 85, fill="#3a2e28", width=20)
    ellipse(d, [660, 752, 940, 822], "#6f4e37")          # coffee surface
    heart = Image.new("RGBA", (220, 200), (0, 0, 0, 0))
    hd = ImageDraw.Draw(heart)
    hd.ellipse([25, 30, 115, 120], fill="#fff8e7")
    hd.ellipse([105, 30, 195, 120], fill="#fff8e7")
    hd.polygon([(32, 95), (188, 95), (110, 190)], fill="#fff8e7")
    heart = heart.rotate(-24, expand=True, resample=Image.BICUBIC)  # the lean
    img.paste(heart, (695, 690), heart)
    d = ImageDraw.Draw(img)
    d.line([(880, 640), (845, 745)], fill="#ffffff", width=10)      # milk stream
    for x in (740, 855):                                 # steam
        pts = [(x + 22 * math.sin(t / 26), 730 - t) for t in range(0, 120, 8)]
        d.line(pts, fill="#ffffff", width=9)
    # croissant on a plate, waiting
    ellipse(d, [90, 860, 430, 970], "#ffffff")
    for i, x in enumerate((150, 215, 280)):
        ellipse(d, [x, 845 - (18 if i == 1 else 0), x + 95, 945], "#e0a458")
    for x in (205, 275):
        d.arc([x, 855, x + 40, 935], 90, 270, fill="#b97a35", width=8)
    # one brave Z escaping
    d.line([(700, 330), (748, 330), (700, 382), (748, 382)], fill="#90a4ae", width=11)
    return img


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    draw().save(os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()

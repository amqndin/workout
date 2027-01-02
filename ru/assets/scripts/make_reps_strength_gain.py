#!/usr/bin/env python3
"""Strength gain by reps chart in the shared workout asset style."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from PIL import Image

from make_exercise_gifs import (
    BLUE,
    BORDER,
    F_SMALL,
    F_TAG,
    INK,
    LIGHT,
    MUTED,
    SS,
    W,
    H,
    base,
    dashed,
    dot,
    line,
    text,
)

OUT = "/home/amandin/src/github/amqndin/workout-vault/content-ru/reps-strength-gain.png"

img, d = base(
    "strength gain by reps to failure",
    "6 reps = 100% strength gain · 6–12 week studies, mostly untrained",
    ground=False,
)

L, R, T, B = 90, 640, 122, 366
data = [(6, 100), (12, 95), (20, 73), (30, 55), (50, 45)]
xmin, xmax = 4, 52


def xmap(r):
    return L + (r - xmin) / (xmax - xmin) * (R - L)


def ymap(v):
    return B - (v / 110) * (B - T)


for v in range(20, 101, 20):
    y = ymap(v)
    dashed(d, (L, y), (R, y), fill=LIGHT, w=1, dash=4, gap=5)
    text(d, (L - 12, y), f"{v}%", F_SMALL, MUTED, anchor="rm")
y0 = ymap(0)
line(d, (L, T), (L, B), fill=BORDER, w=2)
line(d, (L, B), (R, B), fill=BORDER, w=2)
text(d, (L, T - 16), "relative strength gain", F_SMALL, MUTED, anchor="lm")

for r in [6, 12, 20, 30, 50]:
    x = xmap(r)
    line(d, (x, B), (x, B + 7), fill=BORDER, w=2)
    text(d, (x, B + 22), str(r), F_SMALL, INK)

pts = [(xmap(r), ymap(v)) for r, v in data]
for a, b in zip(pts, pts[1:]):
    line(d, a, b, fill=BLUE, w=4, caps=False)
for (x, y), (r, v) in zip(pts, data):
    dot(d, (x, y), 7, BLUE)
    dot(d, (x, y), 3, (255, 255, 255))
    text(d, (x, y - 22), f"{v}%", F_TAG, BLUE)

text(d, ((L + R) / 2, B + 46), "reps per set to failure", F_SMALL, MUTED)
text(d, (W / 2, 436), "lower rep ranges preserve strength gain", F_SMALL, MUTED)

out = img.resize((W, H), Image.LANCZOS)
out.save(OUT)
print("saved", OUT)

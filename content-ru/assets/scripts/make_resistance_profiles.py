#!/usr/bin/env python3
"""Resistance profile graphs in the shared workout asset style."""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from PIL import Image

from make_exercise_gifs import (
    BLUE,
    BORDER,
    F_SMALL,
    F_SUB,
    INK,
    LIGHT,
    MUTED,
    ORANGE,
    SS,
    W,
    H,
    arrow,
    base,
    dashed,
    line,
    rrect,
    text,
)

OUT = "/home/amandin/src/github/amqndin/workout-vault/content-ru/assets/anatomy"

LEFT, RIGHT = 70, 640
TOP, BOTTOM = 110, 332


def plot_profile(name, title, subtitle, curves, note, left_label, right_label):
    img, d = base(title, subtitle, ground=False)
    # grid + axes
    for frac in (0.25, 0.5, 0.75):
        y = BOTTOM - (BOTTOM - TOP) * frac
        dashed(d, (LEFT, y), (RIGHT, y), fill=LIGHT, w=1, dash=4, gap=5)
    line(d, (LEFT, TOP), (LEFT, BOTTOM), fill=BORDER, w=2)
    line(d, (LEFT, BOTTOM), (RIGHT, BOTTOM), fill=BORDER, w=2)
    text(d, (LEFT + 8, TOP - 12), "relative torque demand", F_SMALL, MUTED, anchor="lm")
    text(d, (LEFT, TOP + 2), "max", F_SMALL, MUTED, anchor="rm")
    text(d, (LEFT, BOTTOM), "0", F_SMALL, MUTED, anchor="rm")

    n = len(curves[0][1])

    def to_xy(i, v):
        x = LEFT + (RIGHT - LEFT) * i / max(1, n - 1)
        v = max(0.0, min(1.0, v))
        y = BOTTOM - v * (BOTTOM - TOP)
        return (x, y)

    for color, values, _label in curves:
        pts = [to_xy(i, v) for i, v in enumerate(values)]
        if max(values) <= 0.002:
            y = BOTTOM - 3
            line(d, (LEFT, y), (RIGHT, y), fill=color, w=4)
        else:
            line(d, pts[0], pts[1], fill=color, w=4)
            for a, b in zip(pts[1:], pts[2:]):
                line(d, a, b, fill=color, w=4, caps=False)

    text(d, (LEFT, BOTTOM + 20), left_label, F_SMALL, MUTED, anchor="lm")
    text(d, (RIGHT, BOTTOM + 20), right_label, F_SMALL, MUTED, anchor="rm")
    text(
        d, ((LEFT + RIGHT) / 2, BOTTOM + 40), "lengthened → contracted", F_SMALL, MUTED
    )

    # legend on one row
    lx = LEFT
    for color, _values, label in curves:
        line(d, (lx, 402), (lx + 30, 402), fill=color, w=4)
        text(d, (lx + 38, 402), label, F_SMALL, INK, anchor="lm")
        lx += 310
    text(d, ((LEFT + RIGHT) / 2, 436), note, F_SMALL, MUTED)

    out = img.resize((W, H), Image.LANCZOS)
    out.save(os.path.join(OUT, name))
    print("wrote", name)


N = 90
theta = [math.radians(90 * i / (N - 1)) for i in range(N)]
chest_shoulder = [math.cos(a) for a in theta]
chest_elbow = [0.0 for _ in theta]
plot_profile(
    "chest-press-resistance.png",
    "chest press · resistance profile",
    "forearm vertical · gravity line passes through elbow",
    [
        (BLUE, chest_shoulder, "shoulder torque — chest + front delt"),
        (ORANGE, chest_elbow, "elbow torque — tricep = 0"),
    ],
    "peak at bottom · drops to 0 at lockout",
    "bottom · lengthened",
    "top · contracted",
)

phi = [math.radians(180 - 90 * i / (N - 1)) for i in range(N)]
skull_shoulder = [0.0 for _ in phi]
skull_elbow = [abs(math.cos(a)) for a in phi]
plot_profile(
    "skull-crusher-resistance.png",
    "skull crusher · resistance profile",
    "upper arm locked · only elbow moves",
    [
        (BLUE, skull_shoulder, "shoulder torque = 0 (locked)"),
        (ORANGE, skull_elbow, "elbow torque — tricep"),
    ],
    "0 when forearm vertical · peak near horizontal",
    "lowered · lengthened",
    "extended · contracted",
)

S = (255, 282)
L1, L2 = 62, 58
press_shoulder_raw = []
press_elbow_raw = []
for i in range(N):
    t = i / (N - 1)
    th = math.radians(80 * t)
    tau = math.radians(35 + (5 - 35) * t)
    ex = S[0] + L1 * math.cos(th)
    ey = S[1] - L1 * math.sin(th)
    hx = ex - L2 * math.sin(tau)
    press_shoulder_raw.append(abs(hx - S[0]))
    press_elbow_raw.append(abs(hx - ex))
peak = max(max(press_shoulder_raw), max(press_elbow_raw))
press_shoulder = [v / peak for v in press_shoulder_raw]
press_elbow = [v / peak for v in press_elbow_raw]
plot_profile(
    "dumbbell-press-resistance.png",
    "dumbbell press · resistance profile",
    "shoulder and elbow both bend · both joints loaded",
    [
        (BLUE, press_shoulder, "shoulder torque — chest + front delt"),
        (ORANGE, press_elbow, "elbow torque — tricep"),
    ],
    "both stay above 0 through the press",
    "bottom · lengthened",
    "top · contracted",
)

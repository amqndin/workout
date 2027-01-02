#!/usr/bin/env python3
"""Moment-arm diagrams in the shared stick-figure style."""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from PIL import Image

from make_exercise_gifs import (
    ARM,
    BLUE,
    BODY,
    BORDER,
    F_SMALL,
    F_TAG,
    GHOST,
    GRAY,
    GROUND_Y,
    H,
    HEAD_OFF,
    HEAD_R,
    INK,
    JOINT,
    LIGHT,
    LIMB,
    MUTED,
    ORANGE,
    RED,
    SHIN_LEN,
    SOFT_RED,
    SS,
    THIGH_LEN,
    UPPER_ARM_LEN,
    FOREARM_LEN,
    W,
    WHITE,
    add,
    arrow,
    base,
    circle_high,
    dashed,
    dot,
    draw_head,
    draw_neck,
    draw_torso,
    lerp,
    line,
    rrect,
    ring,
    sc,
    tag,
    text,
    tr,
    fit_text,
)

OUT = "/home/amandin/src/github/amqndin/workout-vault/content-ru/assets/anatomy"

BENCH_TOP = 350
TORSO_Y = BENCH_TOP - 9
S = (205, TORSO_Y)
HIP = (S[0] + 80, TORSO_Y)


def ltext(d, xy, s, font=F_SMALL, fill=INK, maxx=None):
    s = tr(s)
    if maxx is not None:
        font = fit_text(d, s, font, (maxx - xy[0]) * SS)
    d.text(sc(xy), s, font=font, fill=fill, anchor="lm")


def draw_bench_and_body(d, chest=False, front_delt=False, legs=True):
    # bench
    rrect(d, (72, BENCH_TOP, 412, BENCH_TOP + 10), 4, LIGHT, BORDER, 2)
    line(d, (100, BENCH_TOP + 10), (100, GROUND_Y), fill=GRAY, w=8)
    line(d, (384, BENCH_TOP + 10), (384, GROUND_Y), fill=GRAY, w=8)
    # legs: hip -> knee -> floor, shared 60 + 60 segments
    ankle = (HIP[0] + 82, GROUND_Y - 8)
    knee = circle_high(HIP, ankle, SHIN_LEN, THIGH_LEN)
    # ghost far leg
    gk = (knee[0] + 7, knee[1] - 5)
    ga = (ankle[0] + 7, GROUND_Y - 10)
    line(d, add(HIP, (6, -4)), gk, fill=GHOST, w=11)
    line(d, gk, ga, fill=GHOST, w=11)
    line(d, ga, (ga[0] + 16, ga[1] + 4), fill=GHOST, w=9)
    line(d, HIP, knee, fill=LIMB, w=13)
    line(d, knee, ankle, fill=LIMB, w=13)
    line(d, ankle, (ankle[0] + 18, ankle[1] + 2), fill=LIMB, w=10)
    dot(d, knee, 5, JOINT)
    # torso lying on the bench
    draw_torso(d, HIP, S, w=20)
    hc = (S[0] - HEAD_OFF, S[1])
    draw_neck(d, S, hc, w=10)
    draw_head(d, hc, r=HEAD_R)
    if chest:
        a = (S[0] + 8, S[1] - 8)
        b = (S[0] + 40, S[1] - 8)
        line(d, a, b, fill=SOFT_RED, w=22)
        line(d, a, b, fill=RED, w=12)
    if front_delt:
        dot(d, (S[0] - 2, S[1] - 10), 12, SOFT_RED)
        dot(d, (S[0] - 2, S[1] - 10), 6, RED)


def draw_arm(d, S, E, H, tricep=False):
    line(d, S, E, fill=ARM, w=14)
    line(d, E, H, fill=ARM, w=12)
    if tricep:
        u = ((E[0] - S[0]), (E[1] - S[1]))
        L = math.hypot(*u) or 1
        px, py = -u[1] / L, u[0] / L
        a = (S[0] + u[0] * 0.22 - px * 5, S[1] + u[1] * 0.22 - py * 5)
        b = (S[0] + u[0] * 0.82 - px * 5, S[1] + u[1] * 0.82 - py * 5)
        line(d, a, b, fill=SOFT_RED, w=20)
        line(d, a, b, fill=RED, w=10)
    # joints
    dot(d, E, 4.5, BLUE)
    dot(d, H, 6, JOINT)
    ring(d, S, 8.5, BLUE, 2)


def draw_dumbbell(d, H):
    dot(d, H, 11, (50, 60, 76))
    ring(d, H, 13, ORANGE, 3)


def gravity_line(d, H):
    x = H[0]
    dashed(d, (x, H[1] + 18), (x, GROUND_Y - 22), fill=ORANGE, w=2, dash=8, gap=6)
    arrow(d, (x, GROUND_Y - 28), (x, GROUND_Y - 6), color=ORANGE, w=3, head=10, half=5)


def moment_arrow(d, x1, x2, y, color=BLUE, label=None):
    xa, xb = sorted((x1, x2))
    if abs(xb - xa) < 1.5:
        dot(d, (xa, y), 5, color)
        if label:
            tag(d, (xa, y - 22), "moment arm = 0", fg=color)
        return
    if abs(xb - xa) < 10:
        dot(d, ((xa + xb) / 2, y), 5, color)
        return
    line(d, (xa, y), (xb, y), fill=color, w=4)
    arrow(d, (xb - 2, y), (xa, y), color=color, w=4, head=11, half=6)
    arrow(d, (xa, y), (xb, y), color=color, w=4, head=11, half=6)
    for x in (xa, xb):
        line(d, (x, y - 9), (x, y + 9), fill=color, w=3)
    if label:
        tag(d, ((xa + xb) / 2, y - 22), label, fg=color)


def panel(d, title, lines, bar=None, tail=None):
    x0, y0, x1, y1 = 440, 88, 670, 410
    rrect(d, (x0, y0, x1, y1), 12, WHITE, BORDER, 2)
    text(d, ((x0 + x1) / 2, y0 + 24), title, F_TAG, INK)
    y = y0 + 54
    for item in lines:
        ltext(d, (x0 + 16, y), item, maxx=x1 - 16)
        y += 22
    if bar is not None:
        label, value, maxv, color = bar
        y += 8
        ltext(d, (x0 + 16, y), label, fill=JOINT, maxx=x1 - 16)
        by = y + 12
        rrect(d, (x0 + 16, by, x1 - 16, by + 14), 7, LIGHT, None, 1)
        frac = max(0.0, min(1.0, value / maxv)) if maxv else 0
        if frac > 0.02:
            rrect(
                d,
                (x0 + 16, by, x0 + 16 + max(12, (x1 - x0 - 32) * frac), by + 14),
                7,
                color,
                None,
                1,
            )
        y = by + 34
    if tail:
        for item in tail:
            ltext(d, (x0 + 16, y), item, fill=MUTED, maxx=x1 - 16)
            y += 21


def save_gif(name, frames, duration=150):
    frames[0].save(
        os.path.join(OUT, name),
        save_all=True,
        append_images=frames[1:],
        duration=duration,
        loop=0,
        optimize=True,
        disposal=2,
    )
    print("wrote", name)


def chest_frame(theta_deg):
    img, d = base(
        "chest press moment arm",
        "forearm vertical · gravity line passes through the elbow",
    )
    draw_bench_and_body(d, chest=True)
    th = math.radians(theta_deg)
    E = add(S, (math.cos(th), -math.sin(th)), UPPER_ARM_LEN)
    H = (E[0], E[1] - FOREARM_LEN)
    # moment arm guides + arrow above the figure
    y_ma = 140
    dashed(d, (S[0], S[1] - 16), (S[0], y_ma), fill=BORDER, w=2, dash=6, gap=5)
    dashed(d, (H[0], H[1] - 16), (H[0], y_ma), fill=BORDER, w=2, dash=6, gap=5)
    moment_val = abs(H[0] - S[0])
    moment_arrow(d, S[0], H[0], y_ma, BLUE, "moment arm")
    gravity_line(d, H)
    draw_arm(d, S, E, H)
    draw_dumbbell(d, H)
    panel(
        d,
        "shoulder drives the press",
        [
            "forearm stays vertical",
            "gravity line through elbow",
            "elbow moment arm = 0",
            "gravity gives elbow 0 torque",
        ],
        bar=("shoulder moment arm", moment_val, UPPER_ARM_LEN, BLUE),
        tail=[
            "shoulder does the work",
            "= chest + front delt",
            "",
            "at lockout: moment = 0",
        ],
    )
    text(
        d, (W / 2, 443), "chest presses the weight · triceps stay quiet", F_SMALL, MUTED
    )
    return img


def skull_frame(phi_deg):
    img, d = base(
        "skull crusher moment arm",
        "upper arm locked · only the forearm rotates at the elbow",
    )
    draw_bench_and_body(d, legs=True)
    E = (S[0], S[1] - UPPER_ARM_LEN)
    ph = math.radians(phi_deg)
    H = (E[0] + FOREARM_LEN * math.cos(ph), E[1] - FOREARM_LEN * math.sin(ph))
    y_ma = 140
    dashed(d, (E[0], E[1] - 12), (E[0], y_ma), fill=BORDER, w=2, dash=6, gap=5)
    dashed(d, (H[0], H[1] - 16), (H[0], y_ma), fill=BORDER, w=2, dash=6, gap=5)
    moment_val = abs(H[0] - E[0])
    moment_arrow(d, E[0], H[0], y_ma, ORANGE, "moment arm")
    gravity_line(d, H)
    # locked upper arm + triceps highlight
    line(d, S, E, fill=ARM, w=14)
    line(d, E, H, fill=ARM, w=12)
    u = ((E[0] - S[0]), (E[1] - S[1]))
    L = math.hypot(*u) or 1
    px, py = -u[1] / L, u[0] / L
    a = (S[0] + u[0] * 0.22 - px * 5, S[1] + u[1] * 0.22 - py * 5)
    b = (S[0] + u[0] * 0.82 - px * 5, S[1] + u[1] * 0.82 - py * 5)
    line(d, a, b, fill=SOFT_RED, w=20)
    line(d, a, b, fill=RED, w=10)
    dot(d, E, 4.5, BLUE)
    dot(d, H, 6, JOINT)
    ring(d, S, 8.5, BLUE, 2)
    draw_dumbbell(d, H)
    tag(d, (138, 314), "shoulder locked", fg=BLUE)
    panel(
        d,
        "only the elbow moves",
        [
            "upper arm held still",
            "shoulder locked in place",
            "only the elbow hinge moves",
            "forearm sweeps at the elbow",
        ],
        bar=("elbow moment arm", moment_val, FOREARM_LEN, ORANGE),
        tail=[
            "triceps does the work",
            "chest not moving weight",
            "",
            "peak near horizontal forearm",
        ],
    )
    text(
        d,
        (W / 2, 443),
        "triceps moves the weight · shoulder moment arm = 0",
        F_SMALL,
        MUTED,
    )
    return img


def dumbbell_frame(t):
    img, d = base(
        "dumbbell press moment arm",
        "shoulder and elbow both bend · both joints loaded",
    )
    draw_bench_and_body(d, chest=True, front_delt=True)
    th = math.radians(80 * t)
    tau = math.radians(35 + (5 - 35) * t)
    E = add(S, (math.cos(th), -math.sin(th)), UPPER_ARM_LEN)
    H = (
        E[0] - FOREARM_LEN * math.sin(tau),
        E[1] - FOREARM_LEN * math.cos(tau),
    )
    y_sh, y_el = 128, 162
    dashed(d, (S[0], S[1] - 18), (S[0], y_sh), fill=BORDER, w=2, dash=6, gap=5)
    dashed(d, (H[0], H[1] - 16), (H[0], y_sh - 14), fill=BORDER, w=2, dash=6, gap=5)
    sh_ma = abs(H[0] - S[0])
    el_ma = abs(H[0] - E[0])
    moment_arrow(d, S[0], H[0], y_sh, BLUE)
    moment_arrow(d, E[0], H[0], y_el, ORANGE)
    gravity_line(d, H)
    draw_arm(d, S, E, H, tricep=True)
    draw_dumbbell(d, H)
    # dual bar panel
    x0, y0, x1, y1 = 440, 88, 670, 410
    rrect(d, (x0, y0, x1, y1), 12, WHITE, BORDER, 2)
    text(d, ((x0 + x1) / 2, y0 + 24), "both joints loaded", F_TAG, INK)
    y = y0 + 54
    for item in [
        "chest + front delt: shoulder",
        "tricep: elbow",
        "both moment arms > 0",
    ]:
        ltext(d, (x0 + 16, y), item, maxx=x1 - 16)
        y += 22
    y += 12
    for label, value, maxv, color in [
        ("shoulder moment arm", sh_ma, UPPER_ARM_LEN, BLUE),
        ("elbow moment arm", el_ma, FOREARM_LEN, ORANGE),
    ]:
        ltext(d, (x0 + 16, y), label, fill=JOINT, maxx=x1 - 16)
        by = y + 12
        rrect(d, (x0 + 16, by, x1 - 16, by + 14), 7, LIGHT, None, 1)
        frac = max(0.0, min(1.0, value / maxv)) if maxv else 0
        if frac > 0.02:
            rrect(
                d,
                (x0 + 16, by, x0 + 16 + max(12, (x1 - x0 - 32) * frac), by + 14),
                7,
                color,
                None,
                1,
            )
        y = by + 50
    for item in [
        "shoulder = chest + front delt",
        "elbow = tricep",
        "both loaded = all three work",
    ]:
        ltext(d, (x0 + 16, y), item, fill=MUTED, maxx=x1 - 16)
        y += 21
    text(d, (W / 2, 443), "two loaded joints · multiple primary movers", F_SMALL, MUTED)
    return img


def main():
    os.makedirs(OUT, exist_ok=True)
    chest_frames = []
    for ang in [0, 15, 30, 45, 60, 75, 90, 75, 60, 45, 30, 15]:
        chest_frames.append(
            chest_frame(ang)
            .resize((W, H), Image.LANCZOS)
            .quantize(
                colors=96, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE
            )
        )
    save_gif("chest-press-moment-arm.gif", chest_frames)

    all_frames = []
    for t in [0, 0.2, 0.4, 0.6, 0.8, 1, 0.8, 0.6, 0.4, 0.2]:
        all_frames.append(
            dumbbell_frame(t)
            .resize((W, H), Image.LANCZOS)
            .quantize(
                colors=96, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE
            )
        )
    save_gif("dumbbell-press-moment-arm.gif", all_frames)

    skull_frames = []
    for ang in [90, 105, 120, 135, 150, 165, 180, 165, 150, 135, 120, 105]:
        skull_frames.append(
            skull_frame(ang)
            .resize((W, H), Image.LANCZOS)
            .quantize(
                colors=96, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE
            )
        )
    save_gif("skull-crusher-moment-arm.gif", skull_frames)


if __name__ == "__main__":
    main()

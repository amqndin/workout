#!/usr/bin/env python3
"""Stick-figure anatomy GIFs in the same style as exercise selection."""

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
    F_SUB,
    F_TAG,
    GHOST,
    GRAY,
    HEAD_OFF,
    HEAD_R,
    INK,
    JOINT,
    LIGHT,
    LIMB,
    MUTED,
    RED,
    SOFT_RED,
    SS,
    THIGH_LEN,
    SHIN_LEN,
    TORSO_LEN,
    UPPER_ARM_LEN,
    FOREARM_LEN,
    W,
    H,
    GROUND_Y,
    add,
    arrow,
    base,
    dashed,
    dot,
    draw_head,
    draw_neck,
    draw_torso,
    lerp,
    line,
    perp,
    ping,
    pulse,
    rrect,
    sc,
    smooth,
    tag,
    text,
    unit,
)

OUT = "/home/amandin/src/github/amqndin/workout-vault/content-ru/assets/anatomy"

HIP_Y = GROUND_Y - THIGH_LEN - SHIN_LEN  # 298
SH_Y = HIP_Y - TORSO_LEN  # 218
HEAD_Y = SH_Y - HEAD_OFF  # 186


def muscle(d, a, b, side=1, off=5, w=8, start=0.14, end=0.88):
    """Red muscle stripe hugging one side of a limb."""
    u, _ = unit(a, b)
    p = perp(u)
    if side < 0:
        p = (-p[0], -p[1])
    lo = add(lerp(a, b, start), p, off)
    hi = add(lerp(a, b, end), p, off)
    line(d, lo, hi, fill=SOFT_RED, w=w + 10)
    line(d, lo, hi, fill=RED, w=w)


def progress_bar(d, u):
    """0 -> full motion bar: lengthened on the left, contracted on the right."""
    x0, x1, y0, y1 = 248, 432, 72, 84
    text(d, (x0 - 12, 78), "lengthened", F_SMALL, MUTED, anchor="rm")
    text(d, (x1 + 12, 78), "contracted", F_SMALL, MUTED, anchor="lm")
    rrect(d, (x0, y0, x1, y1), 6, LIGHT, BORDER, 2)
    if u > 0.01:
        w = max(8, (x1 - x0 - 4) * u)
        rrect(d, (x0 + 2, y0 + 2, x0 + 2 + w, y1 - 2), 4, BLUE)


def muscle_dot(d, c, r=12, core=6):
    dot(d, c, r, SOFT_RED)
    dot(d, c, core, RED)


def draw_front_body(d, cx, leg_spread=8, ghost=False, legs=(-1, 1)):
    hip = (cx, HIP_Y)
    sh = (cx, SH_Y)
    hc = (cx, HEAD_Y)
    c = GHOST if ghost else LIMB
    draw_torso(d, hip, sh, w=20, color=GHOST if ghost else BODY)
    draw_neck(d, sh, hc, w=10, color=GHOST if ghost else BODY)
    draw_head(d, hc, r=HEAD_R, color=GHOST if ghost else BODY)
    for s in legs:
        hp = (cx + s * leg_spread, HIP_Y)
        kn = (cx + s * leg_spread, HIP_Y + THIGH_LEN)
        an = (cx + s * leg_spread, GROUND_Y)
        line(d, hp, kn, fill=c, w=13)
        line(d, kn, an, fill=c, w=13)
        line(d, an, (an[0] + 10 * s, an[1]), fill=c, w=10)
        dot(d, kn, 5, GHOST if ghost else JOINT)
    return hip, sh


def draw_side_body(d, cx):
    hip = (cx, HIP_Y)
    sh = (cx, SH_Y)
    hc = (cx, HEAD_Y)
    draw_torso(d, hip, sh, w=20)
    draw_neck(d, sh, hc, w=10)
    draw_head(d, hc, r=HEAD_R)
    return hip, sh


def side_leg(d, hip, kn, an, toe=None, color=LIMB, knee_dot=True):
    line(d, hip, kn, fill=color, w=13)
    line(d, kn, an, fill=color, w=13)
    if toe is None:
        toe = (an[0] + 20, an[1] + 4)
    line(d, an, toe, fill=color, w=10)
    if knee_dot:
        dot(d, kn, 5, JOINT)


def side_arm(d, sh, elbow, hand, color=ARM):
    line(d, sh, elbow, fill=color, w=12)
    line(d, elbow, hand, fill=color, w=12)
    dot(d, elbow, 4.5, JOINT)
    dot(d, hand, 6, JOINT)


def comp_arm(sh, upper_angle, elbow_bend, upper=LIMB, lower=ARM):
    """Arm with angles measured from straight down, positive = forward/right."""
    a1 = math.radians(upper_angle)
    elbow = add(sh, (math.sin(a1), math.cos(a1)), UPPER_ARM_LEN)
    a2 = math.radians(upper_angle + elbow_bend)
    hand = add(elbow, (math.sin(a2), math.cos(a2)), FOREARM_LEN)
    return elbow, hand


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


N_FRAMES = 10


# 1 chest: horizontal adduction in the transverse plane, top view
def frame_chest(t):
    u = ping(t)
    img, d = base(
        "chest",
        "shoulder horizontal adduction · transverse plane · top view",
        ground=False,
    )
    progress_bar(d, u)
    cx = 340
    # torso seen from above, facing down-screen (chest side toward footer)
    rrect(d, (cx - 18, 220, cx + 18, 240), 10, LIMB)
    # pecs on the front of the chest
    for s in (-1, 1):
        a = (cx + s * 14, 222)
        b = (cx + s * 7, 240)
        line(d, a, b, fill=SOFT_RED, w=20)
        line(d, a, b, fill=RED, w=10)
    # both arms sweep forward in the horizontal plane
    for s in (-1, 1):
        sho = (cx + s * 18, 216)
        phi = math.radians(108 * u)
        dirv = (s * math.cos(phi), math.sin(phi))
        el = add(sho, dirv, UPPER_ARM_LEN)
        ha = add(el, dirv, FOREARM_LEN)
        line(d, sho, el, fill=ARM, w=12)
        line(d, el, ha, fill=ARM, w=12)
        dot(d, sho, 5, JOINT)
        dot(d, el, 4.5, JOINT)
        dot(d, ha, 6, JOINT)
    # top of head with nose pointing to the front
    dot(d, (cx, 204), HEAD_R, BODY)
    d.polygon(
        [sc((cx - 5, 214)), sc((cx + 5, 214)), sc((cx, 225))],
        fill=BODY,
    )
    # inward motion arrows
    for s in (-1, 1):
        arrow(
            d,
            (cx + s * 164, 196),
            (cx + s * 164, 262),
            color=BLUE,
            w=4,
            head=11,
            half=6,
        )
    tag(d, (120, 104), "transverse plane")
    tag(d, (560, 104), "bring arm across chest")
    text(
        d,
        (W / 2, 443),
        "top view · arms sweep forward and together across the chest",
        F_SMALL,
        MUTED,
    )
    return img


# 2 tricep: elbow extension, sagittal side view
def frame_tricep(t):
    u = ping(t)
    img, d = base("tricep", "elbow extension · sagittal plane")
    progress_bar(d, u)
    cx = 300
    hip, sh = draw_side_body(d, cx)
    kn = (cx, HIP_Y + THIGH_LEN)
    an = (cx, GROUND_Y)
    side_leg(d, hip, kn, an, toe=(an[0] + 22, GROUND_Y))
    elbow, hand = comp_arm(sh, 35, 115 - 115 * u)
    side_arm(d, sh, elbow, hand)
    # triceps on the back of the upper arm
    muscle(d, sh, elbow, side=1, off=5, w=8)
    # extension arrow following the forearm
    arrow(
        d,
        (hand[0] - 6, hand[1] - 32),
        (hand[0] + 28, hand[1] + 14),
        color=BLUE,
        w=4,
        head=11,
        half=6,
    )
    tag(d, (120, 104), "elbow extension")
    tag(d, (548, 104), "also extends shoulder")
    text(d, (W / 2, 443), "sagittal view · straighten the elbow", F_SMALL, MUTED)
    return img


# 3 front delt: shoulder flexion, sagittal side view
def frame_front_delt(t):
    u = ping(t)
    img, d = base("front delt", "shoulder flexion · sagittal plane")
    progress_bar(d, u)
    cx = 300
    hip, sh = draw_side_body(d, cx)
    kn = (cx, HIP_Y + THIGH_LEN)
    an = (cx, GROUND_Y)
    side_leg(d, hip, kn, an, toe=(an[0] + 22, GROUND_Y))
    elbow, hand = comp_arm(sh, 5 + 100 * u, 8)
    side_arm(d, sh, elbow, hand)
    muscle_dot(d, (sh[0] + 9, sh[1] + 4), r=13, core=7)
    arrow(
        d,
        (sh[0] + 48, sh[1] + 46),
        (sh[0] + 84, sh[1] - 34),
        color=BLUE,
        w=4,
        head=11,
        half=6,
    )
    tag(d, (120, 104), "shoulder flexion")
    tag(d, (560, 104), "raise the arm forward")
    text(d, (W / 2, 443), "sagittal view · arm moves forward and up", F_SMALL, MUTED)
    return img


# 4 side delt: shoulder abduction, frontal view
def frame_side_delt(t):
    u = ping(t)
    img, d = base("side delt", "shoulder abduction · frontal plane")
    progress_bar(d, u)
    cx = 340
    hip, sh = draw_front_body(d, cx)
    # left arm relaxed
    sho_l = (cx - 16, SH_Y + 2)
    el_l, ha_l = comp_arm(sho_l, -8, 0)
    side_arm(d, sho_l, el_l, ha_l, color=GHOST)
    # right arm raises out to the side
    sho_r = (cx + 16, SH_Y + 2)
    elbow, hand = comp_arm(sho_r, 8 + 87 * u, 0)
    side_arm(d, sho_r, elbow, hand)
    muscle_dot(d, (sho_r[0] + 4, sho_r[1] + 2), r=13, core=7)
    arrow(
        d,
        (sho_r[0] + 42, SH_Y + 36),
        (sho_r[0] + 68, SH_Y - 10),
        color=BLUE,
        w=4,
        head=11,
        half=6,
    )
    tag(d, (120, 104), "shoulder abduction")
    tag(d, (560, 104), "arm moves out to the side")
    text(d, (W / 2, 443), "frontal view · raise the arm out and up", F_SMALL, MUTED)
    return img


# 5 quads: knee extension, sagittal side view
def frame_quads(t):
    u = ping(t)
    img, d = base("quads", "knee extension · sagittal plane")
    progress_bar(d, u)
    cx = 290
    hip, sh = draw_side_body(d, cx)
    # standing support leg
    skn = (cx, HIP_Y + THIGH_LEN)
    san = (cx, GROUND_Y)
    side_leg(d, hip, skn, san, toe=(san[0] + 22, GROUND_Y), color=GHOST)
    # raised thigh, knee extends from 90 deg to straight
    kn = (cx + THIGH_LEN, HIP_Y)
    beta = math.radians(90 * u)
    an = (
        kn[0] + SHIN_LEN * math.sin(beta),
        kn[1] + SHIN_LEN * math.cos(beta),
    )
    # foot perpendicular to the shin, pointing forward
    toe = (an[0] + 18 * math.cos(beta), an[1] - 18 * math.sin(beta))
    side_leg(d, hip, kn, an, toe=toe)
    # quad on the front/top of the thigh
    muscle(d, hip, kn, side=-1, off=6, w=9)
    # arm out for balance
    elbow, hand = comp_arm(sh, 25, 10)
    side_arm(d, sh, elbow, hand, color=GHOST)
    arrow(
        d,
        (kn[0] + 16, kn[1] + 48),
        (kn[0] + 68, kn[1] + 8),
        color=BLUE,
        w=4,
        head=11,
        half=6,
    )
    tag(d, (120, 104), "knee extension")
    tag(d, (560, 104), "straighten the knee")
    text(d, (W / 2, 443), "sagittal view · shin swings up to straight", F_SMALL, MUTED)
    return img


# 6 adductors: hip adduction, frontal view
def frame_adductors(t):
    u = ping(t)
    img, d = base("adductors", "hip adduction · frontal plane")
    progress_bar(d, u)
    cx = 320
    hip, sh = draw_front_body(d, cx, legs=(-1,))
    # relax arms down at the sides
    for s in (-1, 1):
        sho = (cx + s * 16, SH_Y + 2)
        el, ha = comp_arm(sho, s * 8, 0)
        side_arm(d, sho, el, ha, color=GHOST)
    # support leg already drawn by body; working right leg sweeps inward
    hip_r = (cx + 8, HIP_Y)
    theta = math.radians(38 - 40 * u)
    kn = add(hip_r, (math.sin(theta), math.cos(theta)), THIGH_LEN)
    an = add(kn, (math.sin(theta), math.cos(theta)), SHIN_LEN)
    # redraw working leg over the static one
    line(d, hip_r, kn, fill=LIMB, w=13)
    line(d, kn, an, fill=LIMB, w=13)
    line(d, an, (an[0] + 12, an[1] + 2), fill=LIMB, w=10)
    dot(d, kn, 5, JOINT)
    # inner thigh highlight, facing the midline
    muscle(d, hip_r, kn, side=1, off=6, w=9)
    arrow(
        d,
        (cx + 112, 344),
        (cx + 62, 344),
        color=BLUE,
        w=4,
        head=11,
        half=6,
    )
    tag(d, (120, 104), "hip adduction")
    tag(d, (560, 104), "leg moves toward midline")
    text(
        d,
        (W / 2, 443),
        "frontal view · leg sweeps back toward the midline",
        F_SMALL,
        MUTED,
    )
    return img


# 7 lats: shoulder extension/adduction, side view
def frame_lats(t):
    u = ping(t)
    img, d = base("lats", "shoulder extension + adduction")
    progress_bar(d, u)
    cx = 330
    hip, sh = draw_side_body(d, cx)
    kn = (cx, HIP_Y + THIGH_LEN)
    an = (cx, GROUND_Y)
    side_leg(d, hip, kn, an, toe=(an[0] + 22, GROUND_Y))
    # lats down the back of the torso
    muscle(d, hip, sh, side=-1, off=7, w=11, start=0.12, end=0.86)
    elbow, hand = comp_arm(sh, 150 - 175 * u, 10)
    side_arm(d, sh, elbow, hand)
    arrow(
        d,
        (sh[0] + 72, sh[1] - 10),
        (sh[0] + 42, sh[1] + 72),
        color=BLUE,
        w=4,
        head=11,
        half=6,
    )
    tag(d, (120, 104), "shoulder extension")
    tag(d, (560, 104), "shoulder adduction")
    text(
        d,
        (W / 2, 443),
        "sagittal + frontal plane · pull arm down and back",
        F_SMALL,
        MUTED,
    )
    return img


# 8 rhomboids: scapular retraction, back view
def frame_rhomboids(t):
    u = ping(t)
    img, d = base("rhomboids", "scapular retraction · back view", ground=True)
    progress_bar(d, u)
    cx = 340
    # back view body, arms slightly out
    hip, sh = draw_front_body(d, cx)
    for s in (-1, 1):
        sho = (cx + s * 16, SH_Y + 2)
        el, ha = comp_arm(sho, s * 10, 0)
        side_arm(d, sho, el, ha, color=ARM)
    # spine
    dashed(d, (cx, SH_Y + 2), (cx, HIP_Y + 6), fill=BORDER, w=2, dash=7, gap=5)
    sep = 24 - 12 * u
    for s in (-1, 1):
        a = (cx + s * sep, SH_Y + 12)
        b = (cx + s * (sep - 3), SH_Y + 38)
        line(d, a, b, fill=SOFT_RED, w=22)
        line(d, a, b, fill=RED, w=11)
        arrow(
            d,
            (cx + s * 78, SH_Y + 24),
            (cx + s * (sep + 20), SH_Y + 24),
            color=RED,
            w=4,
            head=11,
            half=6,
        )
    tag(d, (120, 104), "scapular retraction")
    tag(d, (560, 104), "shoulder blades to spine")
    text(
        d,
        (W / 2, 443),
        "back view · squeeze the shoulder blades toward the spine",
        F_SMALL,
        MUTED,
    )
    return img


# 9 bicep: elbow flexion, sagittal side view
def frame_bicep(t):
    u = ping(t)
    img, d = base("bicep", "elbow flexion + supination")
    progress_bar(d, u)
    cx = 300
    hip, sh = draw_side_body(d, cx)
    kn = (cx, HIP_Y + THIGH_LEN)
    an = (cx, GROUND_Y)
    side_leg(d, hip, kn, an, toe=(an[0] + 22, GROUND_Y))
    elbow, hand = comp_arm(sh, 5, 120 * u)
    side_arm(d, sh, elbow, hand)
    # bicep on the front of the upper arm
    muscle(d, sh, elbow, side=-1, off=5, w=9)
    arrow(
        d,
        (sh[0] + 74, sh[1] + 44),
        (sh[0] + 60, sh[1] - 18),
        color=BLUE,
        w=4,
        head=11,
        half=6,
    )
    tag(d, (120, 104), "elbow flexion")
    tag(d, (560, 104), "palm turns up")
    text(d, (W / 2, 443), "sagittal view · bend the elbow", F_SMALL, MUTED)
    return img


# 10 rear delt: shoulder extension / horizontal abduction
def frame_rear_delt(t):
    u = ping(t)
    img, d = base("rear delt", "shoulder extension + horizontal abduction")
    progress_bar(d, u)
    cx = 330
    hip, sh = draw_side_body(d, cx)
    kn = (cx, HIP_Y + THIGH_LEN)
    an = (cx, GROUND_Y)
    side_leg(d, hip, kn, an, toe=(an[0] + 22, GROUND_Y))
    elbow, hand = comp_arm(sh, 5 - 40 * u, 6)
    side_arm(d, sh, elbow, hand)
    muscle_dot(d, (sh[0] - 8, sh[1] + 4), r=13, core=7)
    arrow(
        d,
        (sh[0] + 28, SH_Y + 60),
        (sh[0] - 34, SH_Y + 74),
        color=BLUE,
        w=4,
        head=11,
        half=6,
    )
    tag(d, (120, 104), "arm moves back")
    tag(d, (560, 104), "external rotation")
    text(d, (W / 2, 443), "side view · arm moves back and out", F_SMALL, MUTED)
    return img


# 11 forearm: wrist/finger flexion, sagittal side view
def frame_forearm(t):
    u = ping(t)
    img, d = base("forearm", "wrist + finger flexion · grip")
    progress_bar(d, u)
    cx = 270
    hip, sh = draw_side_body(d, cx)
    kn = (cx, HIP_Y + THIGH_LEN)
    an = (cx, GROUND_Y)
    side_leg(d, hip, kn, an, toe=(an[0] + 22, GROUND_Y))
    # arm held forward so the wrist reads clearly
    elbow, hand = comp_arm(sh, 90, 0)
    # forearm muscle highlight
    muscle(d, elbow, hand, side=-1, off=5, w=8, start=0.08, end=0.88)
    side_arm(d, sh, elbow, hand)
    # wrist bends down and fingers curl
    wa = math.radians(90 - 65 * u)
    wx = hand
    finger = (
        wx[0] + 26 * math.sin(wa),
        wx[1] + 26 * math.cos(wa),
    )
    # hand line + curled fingers
    line(d, hand, finger, fill=ARM, w=11)
    fa = wa - math.radians(55 * u)
    tip = (
        finger[0] + 14 * math.sin(fa),
        finger[1] + 14 * math.cos(fa),
    )
    line(d, finger, tip, fill=ARM, w=9)
    dot(d, hand, 5, JOINT)
    arrow(
        d,
        (hand[0] + 44, hand[1] - 18),
        (hand[0] + 44, hand[1] + 44),
        color=BLUE,
        w=4,
        head=11,
        half=6,
    )
    tag(d, (120, 104), "wrist flexion")
    tag(d, (560, 104), "grip the bar")
    text(d, (W / 2, 443), "sagittal view · hand closes and bends down", F_SMALL, MUTED)
    return img


# 12 hamstrings: knee flexion, sagittal side view
def frame_hamstrings(t):
    u = ping(t)
    img, d = base("hamstrings", "knee flexion + hip extension")
    progress_bar(d, u)
    cx = 310
    hip, sh = draw_side_body(d, cx)
    # working thigh vertical, heel curls back toward the butt
    kn = (cx, HIP_Y + THIGH_LEN)
    beta = math.radians(105 * u)
    an = (
        kn[0] - SHIN_LEN * math.sin(beta),
        kn[1] + SHIN_LEN * math.cos(beta),
    )
    toe = (an[0] - 14, an[1] + 10)
    side_leg(d, hip, kn, an, toe=toe)
    muscle(d, hip, kn, side=1, off=6, w=9)
    arrow(
        d,
        (kn[0] - 52, kn[1] + 44),
        (kn[0] - 68, kn[1] - 10),
        color=BLUE,
        w=4,
        head=11,
        half=6,
    )
    tag(d, (120, 104), "knee flexion")
    tag(d, (560, 104), "heel toward the butt")
    text(
        d,
        (W / 2, 443),
        "sagittal view · heel folds back toward the glutes",
        F_SMALL,
        MUTED,
    )
    return img


# 13 glutes/abductors: hip abduction, frontal view
def frame_glutes(t):
    u = ping(t)
    img, d = base("glutes / abductors", "hip abduction · frontal plane")
    progress_bar(d, u)
    cx = 320
    hip, sh = draw_front_body(d, cx, legs=(-1,))
    for s in (-1, 1):
        sho = (cx + s * 16, SH_Y + 2)
        el, ha = comp_arm(sho, s * 8, 0)
        side_arm(d, sho, el, ha, color=GHOST)
    # working right leg abducts out away from the midline
    hip_r = (cx + 8, HIP_Y)
    theta = math.radians(5 + 35 * u)
    kn = add(hip_r, (math.sin(theta), math.cos(theta)), THIGH_LEN)
    an = add(kn, (math.sin(theta), math.cos(theta)), SHIN_LEN)
    line(d, hip_r, kn, fill=LIMB, w=13)
    line(d, kn, an, fill=LIMB, w=13)
    line(d, an, (an[0] + 12, an[1] + 2), fill=LIMB, w=10)
    dot(d, kn, 5, JOINT)
    muscle_dot(d, (hip_r[0] + 6, hip_r[1] - 2), r=11, core=5)
    muscle(d, hip_r, kn, side=-1, off=5, w=7, start=0.05, end=0.45)
    arrow(
        d,
        (cx + 62, 344),
        (cx + 116, 344),
        color=BLUE,
        w=4,
        head=11,
        half=6,
    )
    tag(d, (120, 104), "hip abduction")
    tag(d, (560, 104), "leg moves away from midline")
    text(
        d,
        (W / 2, 443),
        "frontal view · leg sweeps out away from the midline",
        F_SMALL,
        MUTED,
    )
    return img


SCENES = [
    ("chest.gif", frame_chest),
    ("tricep.gif", frame_tricep),
    ("front-delt.gif", frame_front_delt),
    ("side-delt.gif", frame_side_delt),
    ("quads.gif", frame_quads),
    ("adductors.gif", frame_adductors),
    ("lats.gif", frame_lats),
    ("rhomboids.gif", frame_rhomboids),
    ("bicep.gif", frame_bicep),
    ("rear-delt.gif", frame_rear_delt),
    ("forearm.gif", frame_forearm),
    ("hamstrings.gif", frame_hamstrings),
    ("glutes-abductors.gif", frame_glutes),
]


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, fn in SCENES:
        frames = []
        for i in range(N_FRAMES):
            img = fn(i / N_FRAMES)
            frames.append(
                img.resize((W, H), Image.LANCZOS).quantize(
                    colors=96, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE
                )
            )
        save_gif(name, frames)
    from make_planes import generate_planes

    generate_planes()
    print("done")


if __name__ == "__main__":
    main()

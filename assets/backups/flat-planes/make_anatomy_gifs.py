import math, os
from PIL import Image, ImageDraw, ImageFont

OUT = "/home/amandin/src/github/amqndin/notes/workout/assets/anatomy"
FONT = "/usr/share/fonts/TTF/DejaVuSans.ttf"
F_TITLE = ImageFont.truetype(FONT, 24)
F_SUB = ImageFont.truetype(FONT, 17)
F_SMALL = ImageFont.truetype(FONT, 14)
W, H = 560, 470
GROUND = 420
BODY = (55, 65, 78)
JOINT = (35, 45, 58)
RED = (214, 48, 49)
BLUE = (40, 100, 190)
ORANGE = (230, 140, 30)


def vec(angle, length):
    # 0 deg = straight down, 90 = forward/right, 180 = up
    a = math.radians(angle)
    return math.sin(a) * length, math.cos(a) * length


def add(p, v):
    return (p[0] + v[0], p[1] + v[1])


def line(d, a, b, fill=BODY, width=14):
    d.line([a, b], fill=fill, width=width)
    r = width // 2
    d.ellipse([a[0] - r, a[1] - r, a[0] + r, a[1] + r], fill=fill)
    d.ellipse([b[0] - r, b[1] - r, b[0] + r, b[1] + r], fill=fill)


def base(title, sub, plane_note):
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    d.text((W // 2, 26), title, fill=(15, 20, 28), font=F_TITLE, anchor="mm")
    d.text((W // 2, 56), sub, fill=BLUE, font=F_SUB, anchor="mm")
    d.line([(30, GROUND), (W - 30, GROUND)], fill=(210, 215, 222), width=2)
    d.text((W // 2, H - 16), plane_note, fill=(95, 105, 118), font=F_SMALL, anchor="mm")
    return img, d


def arrow(d, p1, p2, color=ORANGE, width=5, head=14):
    d.line([p1, p2], fill=color, width=width)
    ang = math.atan2(p2[1] - p1[1], p2[0] - p1[0])
    for da in (math.radians(150), math.radians(-150)):
        q = (p2[0] + head * math.cos(ang + da), p2[1] + head * math.sin(ang + da))
        d.line([p2, q], fill=color, width=width)


def side_figure(
    d,
    shoulder_angle,
    elbow_angle=0,
    hip_angle=0,
    knee_angle=0,
    wrist_angle=0,
    highlight=None,
):
    cx = 245
    hip = (cx, 280)
    shoulder = (cx, 195)
    neck = (cx, 172)
    head = (cx, 148)
    # torso + head
    line(d, hip, shoulder, width=18)
    d.line([shoulder, neck], fill=BODY, width=12)
    d.ellipse([head[0] - 21, head[1] - 21, head[0] + 21, head[1] + 21], fill=BODY)
    # pelvis
    d.line([(cx - 14, 280), (cx + 14, 280)], fill=BODY, width=16)
    # arm
    elbow = add(shoulder, vec(shoulder_angle, 64))
    hand = add(elbow, vec(shoulder_angle + elbow_angle, 56))
    line(d, shoulder, elbow, width=13)
    line(d, elbow, hand, width=11)
    # leg
    knee = add(hip, vec(hip_angle, 68))
    shin_angle = hip_angle - knee_angle
    foot = add(knee, vec(shin_angle, 68))
    line(d, hip, knee, width=16)
    line(d, knee, foot, width=14)
    # foot
    fv = vec(shin_angle + 90, 22)
    d.line([foot, add(foot, fv)], fill=JOINT, width=10)
    # wrist/hand direction optional
    if wrist_angle:
        hand2 = add(hand, vec(shoulder_angle + elbow_angle + wrist_angle, 20))
        d.line([hand, hand2], fill=JOINT, width=9)
    # highlight
    if highlight:
        kind = highlight
        if kind == "chest":
            d.ellipse(
                [shoulder[0] + 2, shoulder[1] + 2, shoulder[0] + 34, shoulder[1] + 44],
                fill=RED,
            )
        elif kind == "front_delt":
            d.ellipse(
                [shoulder[0] - 4, shoulder[1] - 8, shoulder[0] + 22, shoulder[1] + 18],
                fill=RED,
            )
        elif kind == "rear_delt":
            d.ellipse(
                [shoulder[0] - 24, shoulder[1] - 10, shoulder[0] + 2, shoulder[1] + 16],
                fill=RED,
            )
        elif kind == "lats":
            d.ellipse(
                [shoulder[0] - 26, shoulder[1] + 18, shoulder[0] + 6, shoulder[1] + 72],
                fill=RED,
            )
        elif kind == "tricep":
            a = add(shoulder, vec(shoulder_angle, 20))
            b = add(elbow, vec(shoulder_angle, -8))
            d.line([(a[0] - 7, a[1]), (b[0] - 7, b[1])], fill=RED, width=11)
        elif kind == "bicep":
            a = add(shoulder, vec(shoulder_angle, 20))
            b = add(elbow, vec(shoulder_angle, -8))
            d.line([(a[0] + 7, a[1]), (b[0] + 7, b[1])], fill=RED, width=11)
        elif kind == "forearm":
            a = add(elbow, vec(shoulder_angle + elbow_angle, 14))
            b = add(hand, vec(shoulder_angle + elbow_angle, -6))
            d.line([a, b], fill=RED, width=11)
        elif kind == "quads":
            a = add(hip, vec(hip_angle, 12))
            b = add(knee, vec(hip_angle, -8))
            d.line([(a[0] + 8, a[1]), (b[0] + 8, b[1])], fill=RED, width=13)
        elif kind == "hamstrings":
            a = add(hip, vec(hip_angle, 12))
            b = add(knee, vec(hip_angle, -8))
            d.line([(a[0] - 8, a[1]), (b[0] - 8, b[1])], fill=RED, width=13)
    return {
        "shoulder": shoulder,
        "elbow": elbow,
        "hand": hand,
        "hip": hip,
        "knee": knee,
        "foot": foot,
    }


def front_figure(d, arm_angle=8, hip_angle=6, highlight=None):
    cx = 280
    shoulder_y = 185
    hip_y = 282
    head = (cx, 145)
    # torso
    d.polygon(
        [
            (cx - 34, shoulder_y - 8),
            (cx + 34, shoulder_y - 8),
            (cx + 26, hip_y + 4),
            (cx - 26, hip_y + 4),
        ],
        fill=BODY,
    )
    d.ellipse([head[0] - 21, head[1] - 21, head[0] + 21, head[1] + 21], fill=BODY)
    # neck
    d.line([(cx, shoulder_y - 10), (cx, head[1] + 12)], fill=BODY, width=12)
    # left arm static down
    ls = (cx - 36, shoulder_y)
    le = add(ls, vec(-8, 62))
    lh = add(le, vec(-8, 54))
    line(d, ls, le, width=13)
    line(d, le, lh, width=11)
    # right arm moving
    rs = (cx + 36, shoulder_y)
    re = add(rs, vec(arm_angle, 62))
    rh = add(re, vec(arm_angle, 54))
    line(d, rs, re, width=13)
    line(d, re, rh, width=11)
    # pelvis
    d.line([(cx - 26, hip_y), (cx + 26, hip_y)], fill=BODY, width=16)
    # left leg static
    lhip = (cx - 22, hip_y)
    lk = add(lhip, vec(-5, 65))
    lf = add(lk, vec(-5, 65))
    line(d, lhip, lk, width=15)
    line(d, lk, lf, width=13)
    # right leg moving
    rhip = (cx + 22, hip_y)
    rk = add(rhip, vec(hip_angle, 65))
    rf = add(rk, vec(hip_angle, 65))
    line(d, rhip, rk, width=15)
    line(d, rk, rf, width=13)
    # feet
    d.line([(lf[0] - 8, lf[1] + 4), (lf[0] + 8, lf[1] + 4)], fill=JOINT, width=10)
    d.line([(rf[0] - 8, rf[1] + 4), (rf[0] + 8, rf[1] + 4)], fill=JOINT, width=10)
    if highlight == "side_delt":
        d.ellipse([rs[0] - 10, rs[1] - 16, rs[0] + 24, rs[1] + 12], fill=RED)
    elif highlight == "abductors":
        d.ellipse([rhip[0] - 8, rhip[1] - 16, rhip[0] + 28, rhip[1] + 24], fill=RED)
    elif highlight == "adductors":
        a = add(rhip, vec(hip_angle, 10))
        b = add(rk, vec(hip_angle, -8))
        d.line([(a[0] - 7, a[1]), (b[0] - 7, b[1])], fill=RED, width=13)
    return {"rs": rs, "hand": rh, "rhip": rhip, "foot": rf}


def back_figure(d, retract_t):
    cx = 280
    shoulder_y = 185
    hip_y = 285
    head = (cx, 145)
    d.polygon(
        [
            (cx - 42, shoulder_y - 8),
            (cx + 42, shoulder_y - 8),
            (cx + 30, hip_y + 4),
            (cx - 30, hip_y + 4),
        ],
        fill=BODY,
    )
    d.ellipse([head[0] - 21, head[1] - 21, head[0] + 21, head[1] + 21], fill=BODY)
    # arms down
    for s in (-1, 1):
        sh = (cx + s * 42, shoulder_y + 4)
        el = add(sh, vec(s * 10, 62))
        ha = add(el, vec(s * 8, 54))
        line(d, sh, el, width=13)
        line(d, el, ha, width=11)
    # legs
    for s in (-1, 1):
        hp = (cx + s * 24, hip_y)
        kn = add(hp, vec(s * 4, 62))
        ft = add(kn, vec(s * 4, 62))
        line(d, hp, kn, width=15)
        line(d, kn, ft, width=13)
    # scapulae move inward
    spread = 34 - 18 * retract_t
    for s in (-1, 1):
        x = cx + s * spread
        pts = [(x - s * 4, 210), (x - s * 24, 218), (x - s * 18, 252), (x + s * 0, 246)]
        d.polygon(pts, fill=RED)
        d.line([(x, 205), (x - s * 2, 252)], fill=(150, 25, 25), width=2)
    # spine
    d.line([(cx, 195), (cx, 274)], fill=(150, 160, 172), width=3)


def make_gif(name, title, sub, plane_note, frames):
    frames[0].save(
        os.path.join(OUT, name),
        save_all=True,
        append_images=frames[1:],
        duration=220,
        loop=0,
        disposal=2,
    )


def interp(a, b, t):
    return a + (b - a) * t


# 1 chest: shoulder flexion (sagittal)
frames = []
for t in [0, 0.25, 0.5, 0.75, 1, 0.75, 0.5, 0.25]:
    img, d = base(
        "chest",
        "shoulder flexion (sagittal) + horizontal adduction (transverse)",
        "sagittal = forward / back · transverse = across body",
    )
    pose = side_figure(
        d, shoulder_angle=interp(5, 105, t), elbow_angle=15, highlight="chest"
    )
    arrow(d, (315, 300), (315 + 55, 300 - 40 * t), color=ORANGE)
    frames.append(img)
make_gif("chest.gif", "chest", "", "", frames)

# 2 tricep: elbow extension (sagittal)
frames = []
for t in [0, 0.25, 0.5, 0.75, 1, 0.75, 0.5, 0.25]:
    img, d = base(
        "tricep",
        "elbow extension (sagittal)",
        "sagittal = forward / back · straighten elbow",
    )
    side_figure(d, shoulder_angle=35, elbow_angle=interp(115, 0, t), highlight="tricep")
    arrow(d, (330, 265), (330, 265 + 45 * t), color=ORANGE)
    frames.append(img)
make_gif("tricep.gif", "", "", "", frames)

# 3 front delt: shoulder flexion (sagittal)
frames = []
for t in [0, 0.25, 0.5, 0.75, 1, 0.75, 0.5, 0.25]:
    img, d = base(
        "front delt",
        "shoulder flexion (sagittal)",
        "sagittal = forward / back · raise arm forward",
    )
    side_figure(
        d, shoulder_angle=interp(5, 105, t), elbow_angle=8, highlight="front_delt"
    )
    arrow(d, (315, 295), (315 + 50, 295 - 45 * t), color=ORANGE)
    frames.append(img)
make_gif("front-delt.gif", "", "", "", frames)

# 4 side delt: shoulder abduction (frontal)
frames = []
for t in [0, 0.25, 0.5, 0.75, 1, 0.75, 0.5, 0.25]:
    img, d = base(
        "side delt",
        "shoulder abduction (frontal)",
        "frontal = side to side · raise arm out to side",
    )
    front_figure(d, arm_angle=interp(8, 95, t), hip_angle=5, highlight="side_delt")
    arrow(d, (405, 240), (405 + 40 * t, 240), color=ORANGE)
    frames.append(img)
make_gif("side-delt.gif", "", "", "", frames)

# 5 quads: knee extension (sagittal)
frames = []
for t in [0, 0.25, 0.5, 0.75, 1, 0.75, 0.5, 0.25]:
    img, d = base(
        "quads",
        "knee extension (sagittal)",
        "sagittal = forward / back · straighten knee",
    )
    side_figure(
        d,
        shoulder_angle=5,
        elbow_angle=5,
        hip_angle=0,
        knee_angle=interp(95, 0, t),
        highlight="quads",
    )
    arrow(d, (320, 330), (320, 330 - 40 * t), color=ORANGE)
    frames.append(img)
make_gif("quads.gif", "", "", "", frames)

# 6 glutes/abductors: hip abduction (frontal)
frames = []
for t in [0, 0.25, 0.5, 0.75, 1, 0.75, 0.5, 0.25]:
    img, d = base(
        "glutes / abductors",
        "hip abduction (frontal)",
        "frontal = side to side · leg moves away from midline",
    )
    front_figure(d, arm_angle=8, hip_angle=interp(5, 42, t), highlight="abductors")
    arrow(d, (380, 330), (380 + 35 * t, 330), color=ORANGE)
    frames.append(img)
make_gif("glutes-abductors.gif", "", "", "", frames)

# 7 lats: shoulder extension (sagittal)
frames = []
for t in [0, 0.25, 0.5, 0.75, 1, 0.75, 0.5, 0.25]:
    img, d = base(
        "lats",
        "shoulder extension (sagittal) + adduction (frontal)",
        "sagittal = forward / back · frontal = side to side",
    )
    side_figure(d, shoulder_angle=interp(145, -25, t), elbow_angle=10, highlight="lats")
    arrow(d, (310, 250), (310 - 45 * t, 250 + 50 * t), color=ORANGE)
    frames.append(img)
make_gif("lats.gif", "", "", "", frames)

# 8 rhomboids: scapular retraction (back view)
frames = []
for t in [0, 0.25, 0.5, 0.75, 1, 0.75, 0.5, 0.25]:
    img, d = base(
        "rhomboids",
        "scapular retraction — squeeze shoulder blades together",
        "back view · scapula moves toward spine",
    )
    back_figure(d, t)
    # arrows inward
    arrow(d, (410, 245), (410 - 40 * t, 245), color=ORANGE)
    arrow(d, (150, 245), (150 + 40 * t, 245), color=ORANGE)
    frames.append(img)
make_gif("rhomboids.gif", "", "", "", frames)

# 9 bicep: elbow flexion (sagittal)
frames = []
for t in [0, 0.25, 0.5, 0.75, 1, 0.75, 0.5, 0.25]:
    img, d = base(
        "bicep",
        "elbow flexion (sagittal) + supination (transverse)",
        "sagittal = forward / back · transverse = rotation",
    )
    side_figure(d, shoulder_angle=5, elbow_angle=interp(0, 120, t), highlight="bicep")
    arrow(d, (315, 260), (315 + 45 * t, 260 - 40 * t), color=ORANGE)
    frames.append(img)
make_gif("bicep.gif", "", "", "", frames)

# 10 rear delt: shoulder extension / horizontal abduction
frames = []
for t in [0, 0.25, 0.5, 0.75, 1, 0.75, 0.5, 0.25]:
    img, d = base(
        "rear delt",
        "shoulder extension (sagittal) + horizontal abduction (transverse)",
        "sagittal = forward / back · transverse = across body",
    )
    side_figure(
        d, shoulder_angle=interp(5, -35, t), elbow_angle=5, highlight="rear_delt"
    )
    arrow(d, (315, 250), (315 - 40 * t, 250), color=ORANGE)
    frames.append(img)
make_gif("rear-delt.gif", "", "", "", frames)

# 11 forearm: wrist/finger flexion (sagittal)
frames = []
for t in [0, 0.25, 0.5, 0.75, 1, 0.75, 0.5, 0.25]:
    img, d = base(
        "forearm",
        "wrist + finger flexion / grip (sagittal)",
        "sagittal = forward / back · hand closes and bends",
    )
    side_figure(
        d,
        shoulder_angle=90,
        elbow_angle=0,
        wrist_angle=interp(0, 65, t),
        highlight="forearm",
    )
    arrow(d, (390, 270), (390, 270 + 35 * t), color=ORANGE)
    frames.append(img)
make_gif("forearm.gif", "", "", "", frames)

# 12 hamstrings: knee flexion (sagittal)
frames = []
for t in [0, 0.25, 0.5, 0.75, 1, 0.75, 0.5, 0.25]:
    img, d = base(
        "hamstrings",
        "knee flexion (sagittal) + hip extension (sagittal)",
        "sagittal = forward / back · heel moves toward butt",
    )
    side_figure(
        d,
        shoulder_angle=5,
        elbow_angle=5,
        hip_angle=0,
        knee_angle=interp(0, 105, t),
        highlight="hamstrings",
    )
    arrow(d, (325, 330), (325 - 35 * t, 330 - 15 * t), color=ORANGE)
    frames.append(img)
make_gif("hamstrings.gif", "", "", "", frames)

# 13 adductors: hip adduction (frontal)
frames = []
for t in [0, 0.25, 0.5, 0.75, 1, 0.75, 0.5, 0.25]:
    img, d = base(
        "adductors",
        "hip adduction (frontal)",
        "frontal = side to side · leg moves toward midline",
    )
    front_figure(d, arm_angle=8, hip_angle=interp(42, -18, t), highlight="adductors")
    arrow(d, (395, 330), (395 - 45 * t, 330), color=ORANGE)
    frames.append(img)
make_gif("adductors.gif", "", "", "", frames)


# Plane pictures
def plane_image(kind):
    img = Image.new("RGB", (700, 520), "white")
    d = ImageDraw.Draw(img)
    title = "SAGITTAL PLANE" if kind == "sagittal" else "FRONTAL (CORONAL) PLANE"
    subtitle = "divides LEFT / RIGHT" if kind == "sagittal" else "divides FRONT / BACK"
    movement = (
        "movements: forward & back\nflexion / extension"
        if kind == "sagittal"
        else "movements: side to side\nabduction / adduction"
    )
    d.text(
        (350, 32),
        title,
        fill=(15, 20, 28),
        font=ImageFont.truetype(FONT, 30),
        anchor="mm",
    )
    d.text(
        (350, 70),
        subtitle,
        fill=BLUE if kind == "sagittal" else RED,
        font=ImageFont.truetype(FONT, 20),
        anchor="mm",
    )
    # translucent plane as polygon
    if kind == "sagittal":
        # front view figure, vertical plane through midline
        poly = [(310, 110), (390, 110), (420, 450), (280, 450)]
        d.polygon(poly, fill=(205, 225, 250))
        # front figure
        cx = 350
        d.ellipse([cx - 24, 105, cx + 24, 153], fill=BODY)
        d.polygon(
            [(cx - 45, 160), (cx + 45, 160), (cx + 34, 285), (cx - 34, 285)],
            fill=(90, 100, 112),
        )
        # arms
        for s in (-1, 1):
            sh = (cx + s * 42, 165)
            el = add(sh, vec(s * 8, 70))
            ha = add(el, vec(s * 8, 62))
            line(d, sh, el, fill=(80, 90, 102), width=15)
            line(d, el, ha, fill=(80, 90, 102), width=13)
        for s in (-1, 1):
            hp = (cx + s * 23, 285)
            kn = add(hp, vec(s * 4, 75))
            ft = add(kn, vec(s * 4, 75))
            line(d, hp, kn, fill=(80, 90, 102), width=17)
            line(d, kn, ft, fill=(80, 90, 102), width=15)
        # plane line
        d.line([(cx, 110), (cx, 455)], fill=BLUE, width=5)
    else:
        # side view figure facing right, vertical plane through body separating front/back
        poly = [(280, 110), (360, 110), (390, 450), (250, 450)]
        d.polygon(poly, fill=(255, 220, 215))
        cx = 330
        # side figure facing right
        hip = (cx, 290)
        sh = (cx, 190)
        head = (cx, 155)
        d.ellipse([head[0] - 24, head[1] - 24, head[0] + 24, head[1] + 24], fill=BODY)
        line(d, hip, sh, fill=(90, 100, 112), width=22)
        d.line([(cx - 16, 290), (cx + 16, 290)], fill=(80, 90, 102), width=18)
        # arm neutral at side, offset slightly so it is visible in side view
        el = add(sh, vec(12, 65))
        ha = add(el, vec(8, 55))
        line(d, sh, el, fill=(80, 90, 102), width=15)
        line(d, el, ha, fill=(80, 90, 102), width=13)
        kn = add(hip, vec(10, 75))
        ft = add(kn, vec(0, 75))
        line(d, hip, kn, fill=(80, 90, 102), width=18)
        line(d, kn, ft, fill=(80, 90, 102), width=16)
        d.line([ft, (ft[0] + 24, ft[1])], fill=(80, 90, 102), width=11)
        d.line([(cx, 110), (cx, 455)], fill=RED, width=5)
    # movement text box
    box = [430, 300, 675, 420]
    box_c = (552, 360)
    movement_text = movement
    d.rounded_rectangle(
        box,
        radius=14,
        fill=(248, 249, 251),
        outline=(210, 215, 222),
        width=2,
    )
    d.multiline_text(
        box_c,
        movement_text,
        fill=(35, 45, 58),
        font=ImageFont.truetype(FONT, 17),
        anchor="mm",
        align="center",
        spacing=6,
    )
    # small directional arrows
    if kind == "sagittal":
        arrow(d, (130, 260), (205, 260), color=ORANGE)
        arrow(d, (205, 300), (130, 300), color=ORANGE)
        d.text((165, 225), "forward", fill=(95, 105, 118), font=F_SMALL, anchor="mm")
        d.text((165, 330), "back", fill=(95, 105, 118), font=F_SMALL, anchor="mm")
    else:
        arrow(d, (120, 260), (200, 230), color=ORANGE)
        arrow(d, (200, 300), (120, 330), color=ORANGE)
        d.text((150, 215), "side", fill=(95, 105, 118), font=F_SMALL, anchor="mm")
        d.text((150, 350), "side", fill=(95, 105, 118), font=F_SMALL, anchor="mm")
    img.save(os.path.join(OUT, f"{kind}-plane.png"))


plane_image("sagittal")
plane_image("frontal")
print("done", len(os.listdir(OUT)), "files")

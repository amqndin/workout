import math
import os
from PIL import Image, ImageDraw, ImageFont

from make_exercise_gifs import fit_text, tr

OUT = "/home/amandin/src/github/amqndin/workout-vault/content-ru/assets/anatomy"
FONT = "/usr/share/fonts/TTF/DejaVuSans.ttf"
F_TITLE = ImageFont.truetype(FONT, 30)
F_SUB = ImageFont.truetype(FONT, 20)
F_BODY = ImageFont.truetype(FONT, 17)
F_SMALL = ImageFont.truetype(FONT, 14)

W, H = 700, 560
OX, OY = 350, 495
S = 1.0
HALF = 150
HEIGHT = 370
TRANS_Z = 165

BODY = (55, 65, 78)
LIMB = (80, 90, 102)
TORSO = (90, 100, 112)
ORANGE = (230, 140, 30)
BLUE = (40, 100, 190)
RED = (200, 55, 55)
PURPLE = (110, 70, 190)

STYLE = {
    "sagittal": {
        "title": "SAGITTAL PLANE",
        "subtitle": "divides LEFT / RIGHT",
        "movement": "movements:\nforward & back\nflexion / extension",
        "color": BLUE,
        "fill": (205, 225, 250),
    },
    "frontal": {
        "title": "FRONTAL (CORONAL) PLANE",
        "subtitle": "divides FRONT / BACK",
        "movement": "movements:\nside to side\nabduction / adduction",
        "color": RED,
        "fill": (255, 220, 215),
    },
    "transverse": {
        "title": "TRANSVERSE PLANE",
        "subtitle": "divides TOP / BOTTOM",
        "movement": "movements:\nturn / rotate\ncross body",
        "color": PURPLE,
        "fill": (232, 224, 250),
    },
}


def P(x, y, z):
    """Isometric-ish projection for a 3/4 view scene."""
    sx = OX + 0.866 * (x + y) * S
    sy = OY - z * S - 0.25 * (x - y) * S
    return (sx, sy)


def line(d, a, b, fill=LIMB, width=14):
    d.line([a, b], fill=fill, width=width)
    r = width // 2
    d.ellipse([a[0] - r, a[1] - r, a[0] + r, a[1] + r], fill=fill)
    d.ellipse([b[0] - r, b[1] - r, b[0] + r, b[1] + r], fill=fill)


def arrow(d, p1, p2, color=ORANGE, width=5, head=14):
    d.line([p1, p2], fill=color, width=width)
    ang = math.atan2(p2[1] - p1[1], p2[0] - p1[0])
    for da in (math.radians(150), math.radians(-150)):
        q = (p2[0] + head * math.cos(ang + da), p2[1] + head * math.sin(ang + da))
        d.line([p2, q], fill=color, width=width)


def plane_polygon(kind):
    if kind == "sagittal":
        # plane spans forward/back (y) and up (z), at x = 0
        return [
            P(0, -HALF, 0),
            P(0, HALF, 0),
            P(0, HALF, HEIGHT),
            P(0, -HALF, HEIGHT),
        ]
    if kind == "frontal":
        # plane spans left/right (x) and up (z), at y = 0
        return [
            P(-HALF, 0, 0),
            P(HALF, 0, 0),
            P(HALF, 0, HEIGHT),
            P(-HALF, 0, HEIGHT),
        ]
    # transverse: horizontal square spanning left/right (x) and forward/back (y)
    return [
        P(-HALF, -HALF, TRANS_Z),
        P(HALF, -HALF, TRANS_Z),
        P(HALF, HALF, TRANS_Z),
        P(-HALF, HALF, TRANS_Z),
    ]


def front_half_polygon(kind):
    """Half of the plane nearer the viewer, drawn over the body for a true slicing look."""
    if kind == "sagittal":
        return [
            P(0, 0, 0),
            P(0, HALF, 0),
            P(0, HALF, HEIGHT),
            P(0, 0, HEIGHT),
        ]
    if kind == "frontal":
        return [
            P(0, 0, 0),
            P(HALF, 0, 0),
            P(HALF, 0, HEIGHT),
            P(0, 0, HEIGHT),
        ]
    # transverse: bottom triangle of the diamond is nearer the viewer
    return [
        P(-HALF, -HALF, TRANS_Z),
        P(-HALF, HALF, TRANS_Z),
        P(HALF, HALF, TRANS_Z),
    ]


def draw_character(d, dy=20):
    # 3/4 view body, no face; left side is nearer/bigger, right side is farther/smaller
    dx = 11
    X = lambda v: v + dx
    hx, hy = X(339), 148 + dy
    d.ellipse([hx - 25, hy - 25, hx + 25, hy + 25], fill=BODY)
    d.line([(hx, hy + 22), (X(336), 188 + dy)], fill=LIMB, width=13)
    # far limbs (screen right) drawn behind the torso, slightly thinner and shorter
    line(d, (X(374), 200 + dy), (X(384), 262 + dy), fill=LIMB, width=14)
    line(d, (X(384), 262 + dy), (X(390), 322 + dy), fill=LIMB, width=12)
    line(d, (X(354), 306 + dy), (X(364), 372 + dy), fill=LIMB, width=15)
    line(d, (X(364), 372 + dy), (X(368), 438 + dy), fill=LIMB, width=13)
    d.line([(X(368), 438 + dy), (X(390), 442 + dy)], fill=LIMB, width=10)
    # torso: wider on the near left side, narrower on the far right side
    d.polygon(
        [
            (X(298), 190 + dy),
            (X(376), 200 + dy),
            (X(360), 304 + dy),
            (X(302), 300 + dy),
        ],
        fill=TORSO,
    )
    # near limbs (screen left) drawn in front, thicker and longer
    line(d, (X(306), 302 + dy), (X(297), 382 + dy), fill=LIMB, width=19)
    line(d, (X(297), 382 + dy), (X(293), 462 + dy), fill=LIMB, width=17)
    d.line([(X(293), 462 + dy), (X(322), 467 + dy)], fill=LIMB, width=11)
    line(d, (X(305), 196 + dy), (X(293), 270 + dy), fill=LIMB, width=18)
    line(d, (X(293), 270 + dy), (X(288), 342 + dy), fill=LIMB, width=16)


def plane_image(kind):
    style = STYLE[kind]
    color = style["color"]
    fill = style["fill"]

    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    title = tr(style["title"])
    subtitle = tr(style["subtitle"])
    d.text(
        (W // 2, 32),
        title,
        fill=(15, 20, 28),
        font=fit_text(d, title, F_TITLE, W - 48),
        anchor="mm",
    )
    d.text(
        (W // 2, 70),
        subtitle,
        fill=color,
        font=fit_text(d, subtitle, F_SUB, W - 80),
        anchor="mm",
    )

    # full 3D plane behind the body
    d.polygon(plane_polygon(kind), fill=fill, outline=color, width=3)

    # character
    draw_character(d)

    # near half of the plane in front of the body: translucent tint + outline
    # (frontal plane drops this: front/back slicing is not readable from this view)
    if kind != "frontal":
        overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        od = ImageDraw.Draw(overlay)
        half_pts = front_half_polygon(kind)
        od.polygon(half_pts, fill=fill + (155,), outline=color + (255,))
        od.line(half_pts + [half_pts[0]], fill=color + (255,), width=3)
        img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
        d = ImageDraw.Draw(img)

    # movement text box
    if kind == "transverse":
        box = [486, 415, 688, 540]
    else:
        box = [486, 340, 688, 470]
    cx = (box[0] + box[2]) // 2
    cy = (box[1] + box[3]) // 2
    d.rounded_rectangle(
        box,
        radius=14,
        fill=(248, 249, 251),
        outline=(210, 215, 222),
        width=2,
    )
    movement = tr(style["movement"])
    mf = F_BODY
    while mf.size > 8:
        bb = d.multiline_textbbox((cx, cy), movement, font=mf, anchor="mm", align="center", spacing=6)
        if bb[2] - bb[0] <= box[2] - box[0] - 12 and bb[3] - bb[1] <= box[3] - box[1] - 12:
            break
        mf = mf.font_variant(size=mf.size - 1)
    d.multiline_text(
        (cx, cy),
        movement,
        fill=(35, 45, 58),
        font=mf,
        anchor="mm",
        align="center",
        spacing=6,
    )

    # movement arrows + labels on the left
    if kind == "sagittal":
        arrow(d, (25, 245), (95, 245), color=ORANGE)
        arrow(d, (95, 285), (25, 285), color=ORANGE)
        d.text((60, 215), tr("forward"), fill=(95, 105, 118), font=F_SMALL, anchor="mm")
        d.text((60, 315), tr("back"), fill=(95, 105, 118), font=F_SMALL, anchor="mm")
    elif kind == "frontal":
        arrow(d, (25, 245), (95, 245), color=ORANGE)
        arrow(d, (95, 285), (25, 285), color=ORANGE)
        d.text((60, 215), tr("side"), fill=(95, 105, 118), font=F_SMALL, anchor="mm")
        d.text((60, 315), tr("side"), fill=(95, 105, 118), font=F_SMALL, anchor="mm")
    else:
        # rotation around the body
        ecx, ecy, rx, ry = 350, 345, 135, 70
        d.arc(
            [ecx - rx, ecy - ry, ecx + rx, ecy + ry],
            start=200,
            end=340,
            fill=ORANGE,
            width=6,
        )
        th = math.radians(340)
        tip = (ecx + rx * math.cos(th), ecy + ry * math.sin(th))
        tx, ty = -rx * math.sin(th), ry * math.cos(th)
        n = math.hypot(tx, ty)
        tx, ty = tx / n, ty / n
        arrow(d, (tip[0] - tx * 18, tip[1] - ty * 18), tip, color=ORANGE)
        # top / bottom labels and up/down arrows
        arrow(d, (60, 335), (60, 295), color=ORANGE)
        arrow(d, (60, 335), (60, 375), color=ORANGE)
        d.text((60, 265), tr("top"), fill=(95, 105, 118), font=F_SMALL, anchor="mm")
        d.text((60, 405), tr("bottom"), fill=(95, 105, 118), font=F_SMALL, anchor="mm")

    img.save(os.path.join(OUT, f"{kind}-plane.png"))


def generate_planes():
    for kind in ("sagittal", "frontal", "transverse"):
        plane_image(kind)


if __name__ == "__main__":
    generate_planes()
    print("saved sagittal-plane.png, frontal-plane.png, transverse-plane.png")

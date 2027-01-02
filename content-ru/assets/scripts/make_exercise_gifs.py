#!/usr/bin/env python3
"""Stick-figure GIF illustrations for workout/exercise selection.md."""

import math
import os
from PIL import Image, ImageDraw, ImageFont

OUT = "/home/amandin/src/github/amqndin/workout-vault/content-ru/assets/exercises"
FONT_R = "/usr/share/fonts/TTF/DejaVuSans.ttf"
FONT_B = "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf"

W, H = 680, 460
SS = 2

F_TITLE = ImageFont.truetype(FONT_B, 24 * SS)
F_SUB = ImageFont.truetype(FONT_R, 15 * SS)
F_TAG = ImageFont.truetype(FONT_B, 13 * SS)
F_SMALL = ImageFont.truetype(FONT_R, 12 * SS)

RU = {'push-up': 'отжимание', 'body in one line · loads shoulder and elbow': 'тело одной линией · нагрузка на плечевой и локтевой суставы', '≈60% bodyweight': '≈60% веса тела', 'shoulder + elbow loaded': 'плечевой + локтевой суставы', 'natural path · body stays straight': 'естественная траектория · тело прямое', 'beginner push-ups': 'отжимания для новичка', 'incline (hands elevated)  ·  knee push-up': 'наклон (руки выше)  ·  отжимание с колен', 'incline · hands elevated': 'наклон · руки выше', 'bench / wall / anything solid': 'скамья / стена / любая опора', 'knee push-up': 'отжимание с колен', 'knees down · body straight': 'колени на полу · тело прямое', 'chest-focused push-up': 'отжимание с акцентом на грудь', 'lean forward · hands close · scapula retracted': 'наклон вперёд · руки вместе · лопатки сведены', 'hand placement': 'постановка рук', 'shoulders': 'плечи', 'close together': 'близко друг к другу', 'scapula': 'лопатка', 'shoulder blades back': 'лопатки назад', 'shoulders past hands': 'плечи за кистями', 'chest stretch at bottom': 'растяжение груди внизу', 'lean into it · go as low as possible': 'наклоняйтесь · опускайтесь как можно ниже', 'regular dips': 'брусья', 'parallel bars · lean forward · elbows stacked over hands': 'параллельные брусья · наклон вперёд · локти над кистями', 'lean forward · load the chest': 'наклон вперёд · нагрузка на грудь', 'shoulder moment arm = horizontal gap': 'плечо момента плеча = горизонтальный зазор', 'elbow over hand · 0 elbow moment arm': 'локоть над кистью · плечо момента локтя = 0', 'forearms stay vertical at the bottom': 'предплечья вертикальны в нижней точке', 'tricep extension push-up': 'отжимание на трицепс', 'chest-height support · rigid body · elbows only': 'опора на уровне груди · корпус жёсткий · только локти', 'rigid body · no hip wave': 'корпус жёсткий · без волны тазом', 'straight top · ~85° bottom': 'прямые локти сверху · ~85° снизу', 'mostly elbow extension · little shoulder motion': 'в основном разгибание локтя · мало движения плеча', 'one-arm tricep extension': 'отжимание на трицепс одной рукой', 'same chest-height bars · torso turned ~45°': 'та же опора на уровне груди · корпус ~45°', 'diagonal path': 'диагональная траектория', 'one arm · chest-height bars': 'одна рука · опора на уровне груди', 'same rigid body · little shoulder motion · mostly elbow': 'тот же жёсткий корпус · мало плеча · в основном локоть', 'bilateral side delt isometric': 'изометрия на среднюю дельту (две руки)', 'stand in narrow frame · arms down · press outward': 'встать в узкий проём · руки вниз · давить наружу', 'arms down · side delt lengthened': 'руки вниз · средняя дельта растянута', 'press arms outward into the frame': 'давите руками наружу в проём', 'unilateral side delt isometric': 'изометрия на среднюю дельту (одна рука)', 'lean shoulder on wall · arm down · press hand into wall': 'плечо у стены · рука вниз · давите кистью в стену', 'arm straight down': 'рука прямо вниз', 'hand pushes into wall': 'кисть давит в стену', 'side delt lengthened · overcoming isometric': 'средняя дельта растянута · преодолевающая изометрия', 'pull-up': 'подтягивание', 'shoulder extension + adduction · chin above bar at the top': 'разгибание + приведение плеча · подбородок над перекладиной сверху', 'open grip · thumb over': 'открытый хват · большой палец сверху', 'elbows in front · not flared': 'локти впереди · не разведены', 'pull with the shoulders, not the chin': 'тяните плечами, а не подбородком', 'pull-up negative': 'негативное подтягивание', 'lower from the top under control': 'опускайтесь сверху под контролем', 'negatives · slow descent': 'негативы · медленное опускание', 'lower under control': 'опускайтесь под контролем', 'inverted row': 'горизонтальная тяга', 'body straight · pull chest to the bar · elbows tucked': 'тело прямое · тяните грудь к перекладине · локти прижаты', 'lower bar = harder': 'ниже перекладина = сложнее', 'elbows tucked · lat focus': 'локти прижаты · фокус на широчайшие', 'pull chest to the bar · load the shoulder joint': 'тяните грудь к перекладине · нагрузка на плечевой сустав', 'front lever progression': 'прогрессия переднего горизонта', 'tuck → semi-tuck → straddle → full': 'группировка → полугруппировка → ноги врозь → полный', 'tuck': 'группировка', 'semi-tuck': 'полугруппировка', 'straddle': 'ноги врозь', 'full': 'полный', 'straight arms · body horizontal': 'прямые руки · тело горизонтально', 'front lever pull-up': 'подтягивание в переднем горизонте', 'semi-tuck · pull straight up to the waist': 'полугруппировка · тяните прямо вверх к талии', 'pull straight up': 'тяните прямо вверх', 'hands travel from the knees to the waist': 'кисти идут от колен к талии', 'front lever raise': 'подъём в передний горизонт', 'hang → raise the body to horizontal': 'вис → поднимите тело до горизонтали', 'front lever': 'передний горизонт', 'raise': 'подъём', 'straight arms · rigid body': 'прямые руки · жёсткое тело', 'scapular retraction': 'сведение лопаток', 'tucked front lever · squeeze shoulder blades · arms straight': 'сгруппированный передний горизонт · сведите лопатки · руки прямые', 'shoulder blades · back view': 'лопатки · вид сзади', 'squeeze in': 'сведите вместе', 'tucked front lever · straight arms': 'сгруппированный передний горизонт · прямые руки', 'squeeze scapulae · no elbow bend': 'сведите лопатки · не сгибайте локти', 'low bar bicep curl': 'сгибание на бицепс на низкой перекладине', 'narrow supinated grip · elbows forward + up · pull to nose': 'узкий супинированный хват · локти вперёд + вверх · тяните к носу', 'ascending resistance': 'восходящее сопротивление', 'supinated grip · hands inward': 'супинированный хват · ладони к себе', 'bilateral quad isometric': 'изометрия на квадрицепс (две ноги)', 'kneeling · knees flexed · press shins into floor': 'на коленях · колени согнуты · давите голенями в пол', 'kneel on both knees': 'встаньте на оба колена', 'hands on support': 'руки на опоре', 'knees stay bent · press shins down to extend them': 'колени согнуты · давите голенями вниз, чтобы разогнуть их', 'unilateral quad isometric': 'изометрия на квадрицепс (одна нога)', 'stand on one leg · raise other leg against wall · push to extend': 'стойте на одной ноге · поднимите другую к стене · давите, чтобы разогнуть', 'stand on one leg': 'стойте на одной ноге', 'push leg into wall to extend': 'давите ногой в стену, чтобы разогнуть', 'standing · working leg raised · knee flexed acute': 'стоя · рабочая нога поднята · колено остро согнуто', 'bilateral abductor isometric': 'изометрия на отводящие (две ноги)', 'sit tall in narrow doorway · knees bent · push knees outward': 'сядьте прямо в узком проёме · колени согнуты · давите коленями наружу', 'torso upright': 'корпус вертикально', 'no leaning back': 'не отклоняйтесь назад', 'bend knees · squeeze knees outward into the frame': 'согните колени · давите коленями наружу в проём', 'unilateral abductor isometric': 'изометрия на отводящие (одна нога)', 'stand on one leg · push raised leg into wall': 'стойте на одной ноге · давите поднятой ногой в стену', 'one leg': 'одна нога', 'push raised leg into wall': 'давите поднятой ногой в стену', 'hip flexed · thigh out · press into wall': 'бедро согнуто · отведено · давите в стену', 'nordic curl': 'нордический кёрл', 'ankles anchored under couch · lower under control': 'голени закреплены под диваном · опускайтесь под контролем', 'anchored under couch': 'закреплены под диваном', 'eccentric lower': 'эксцентрическое опускание', 'unilateral nordic isometric': 'односторонняя нордическая изометрия', 'one leg · body flat on ground in lengthened position · overcoming': 'одна нога · тело лежит на полу в растянутом положении · преодолевающая', 'one leg · anchored under couch': 'одна нога · закреплена под диваном', 'overcoming isometric': 'преодолевающая изометрия', 'lengthened position · whole body lies flat on the ground': 'растянутое положение · всё тело лежит на полу', 'adductor isometric · dip bars': 'изометрия на приводящие · брусья', 'sit in front of the bars · hug legs around bars · squeeze in': 'сядьте перед брусьями · обхватите ногами · сжимайте внутрь', 'hug the bars with the legs': 'обхватите брусья ногами', 'overcoming isometric adduction': 'преодолевающее изометрическое приведение', 'adductor isometric · pillow': 'изометрия на приводящие · подушка', 'simpler alternative · squeeze a pillow between the legs': 'простой вариант · сожмите подушку между ногами', 'squeeze inward': 'сжимайте внутрь', 'more in the contracted position': 'больше в сокращённом положении', 'squat': 'приседание', 'easy for almost anyone · 100+ reps': 'легко почти для всех · 100+ повторений', 'bodyweight': 'свой вес', 'deep knee bend': 'глубокое сгибание колен', 'pistol squat': 'приседание-пистолетик', 'quads + adductors + abductors · one leg': 'квадрицепс + приводящие + отводящие · одна нога', 'other hip flexes gradually': 'другое бедро постепенно сгибается', 'lengthened': 'растянуто', 'contracted': 'сокращено', 'chest': 'грудь', 'shoulder horizontal adduction · transverse plane · top view': 'горизонтальное приведение плеча · поперечная плоскость · вид сверху', 'transverse plane': 'поперечная плоскость', 'bring arm across chest': 'веди руку к груди', 'top view · arms sweep forward and together across the chest': 'вид сверху · руки идут вперёд и вместе к груди', 'tricep': 'трицепс', 'elbow extension · sagittal plane': 'разгибание локтя · сагиттальная плоскость', 'elbow extension': 'разгибание локтя', 'also extends shoulder': 'также разгибает плечо', 'sagittal view · straighten the elbow': 'вид сбоку · выпрямите локоть', 'front delt': 'передняя дельта', 'shoulder flexion · sagittal plane': 'сгибание плеча · сагиттальная плоскость', 'shoulder flexion': 'сгибание плеча', 'raise the arm forward': 'поднимайте руку вперёд', 'sagittal view · arm moves forward and up': 'вид сбоку · рука идёт вперёд и вверх', 'side delt': 'средняя дельта', 'shoulder abduction · frontal plane': 'отведение плеча · фронтальная плоскость', 'shoulder abduction': 'отведение плеча', 'arm moves out to the side': 'рука движется в сторону', 'frontal view · raise the arm out and up': 'вид спереди · поднимайте руку в сторону и вверх', 'quads': 'квадрицепс', 'knee extension · sagittal plane': 'разгибание колена · сагиттальная плоскость', 'knee extension': 'разгибание колена', 'straighten the knee': 'выпрямите колено', 'sagittal view · shin swings up to straight': 'вид сбоку · голень поднимается до прямой', 'adductors': 'приводящие', 'hip adduction · frontal plane': 'приведение бедра · фронтальная плоскость', 'hip adduction': 'приведение бедра', 'leg moves toward midline': 'нога движется к средней линии', 'frontal view · leg sweeps back toward the midline': 'вид спереди · нога возвращается к средней линии', 'lats': 'широчайшие', 'shoulder extension + adduction': 'разгибание + приведение плеча', 'shoulder extension': 'разгибание плеча', 'shoulder adduction': 'приведение плеча', 'sagittal + frontal plane · pull arm down and back': 'сагиттальная + фронтальная плоскость · тяни руку вниз и назад', 'rhomboids': 'ромбовидные', 'scapular retraction · back view': 'сведение лопаток · вид сзади', 'shoulder blades to spine': 'лопатки к позвоночнику', 'back view · squeeze the shoulder blades toward the spine': 'вид сзади · сведите лопатки к позвоночнику', 'bicep': 'бицепс', 'elbow flexion + supination': 'сгибание локтя + супинация', 'elbow flexion': 'сгибание локтя', 'palm turns up': 'ладонь поворачивается вверх', 'sagittal view · bend the elbow': 'вид сбоку · согните локоть', 'rear delt': 'задняя дельта', 'shoulder extension + horizontal abduction': 'разгибание плеча + горизонтальное отведение', 'arm moves back': 'рука движется назад', 'external rotation': 'внешняя ротация', 'side view · arm moves back and out': 'вид сбоку · рука идёт назад и в сторону', 'forearm': 'предплечье', 'wrist + finger flexion · grip': 'сгибание запястья + пальцев · хват', 'wrist flexion': 'сгибание запястья', 'grip the bar': 'обхватите перекладину', 'sagittal view · hand closes and bends down': 'вид сбоку · кисть сжимается и наклоняется вниз', 'hamstrings': 'бицепс бедра', 'knee flexion + hip extension': 'сгибание колена + разгибание бедра', 'knee flexion': 'сгибание колена', 'heel toward the butt': 'пятка к ягодицам', 'sagittal view · heel folds back toward the glutes': 'вид сбоку · пятка идёт назад к ягодицам', 'glutes / abductors': 'ягодицы / отводящие', 'hip abduction · frontal plane': 'отведение бедра · фронтальная плоскость', 'hip abduction': 'отведение бедра', 'leg moves away from midline': 'нога отводится от средней линии', 'frontal view · leg sweeps out away from the midline': 'вид спереди · нога отводится от средней линии', 'chest press moment arm': 'плечо момента в жиме от груди', 'forearm vertical · gravity line passes through the elbow': 'предплечье вертикально · линия тяжести проходит через локоть', 'forearm vertical · gravity line passes through elbow': 'предплечье вертикально · линия тяжести проходит через локоть', 'skull crusher moment arm': 'плечо момента во французском жиме', 'upper arm locked · only the forearm rotates at the elbow': 'плечо зафиксировано · в локте вращается только предплечье', 'dumbbell press moment arm': 'плечо момента в жиме гантелей', 'shoulder and elbow both bend · both joints loaded': 'сгибаются плечо и локоть · нагружены оба сустава', 'moment arm = 0': 'плечо момента = 0', 'moment arm': 'плечо момента', 'chest presses the weight · triceps stay quiet': 'грудь жмёт вес · трицепс не работает', 'shoulder locked': 'плечо зафиксировано', 'triceps moves the weight · shoulder moment arm = 0': 'трицепс двигает вес · плечо момента плеча = 0', 'two loaded joints · multiple primary movers': 'два нагруженных сустава · несколько основных рабочих мышц', 'shoulder drives the press': 'жим за счёт плеча', 'forearm stays vertical': 'предплечье вертикально', 'gravity line through elbow': 'линия тяжести через локоть', 'elbow moment arm = 0': 'плечо момента локтя = 0', 'gravity gives elbow 0 torque': 'тяжесть: момент локтя = 0', 'shoulder moment arm': 'плечо момента плеча', 'shoulder does the work': 'работает плечо', '= chest + front delt': '= грудь + передняя дельта', 'at lockout: moment = 0': 'вверху: момент = 0', 'only the elbow moves': 'двигается только локоть', 'upper arm held still': 'плечо неподвижно', 'shoulder locked in place': 'плечевой сустав зафиксирован', 'only the elbow hinge moves': 'двигается только локоть', 'forearm sweeps at the elbow': 'предплечье идёт в локте', 'elbow moment arm': 'плечо момента локтя', 'triceps does the work': 'работает трицепс', 'chest not moving weight': 'грудь не двигает вес', 'peak near horizontal forearm': 'пик · предплечье горизонтально', 'both joints loaded': 'нагружены оба сустава', 'chest + front delt: shoulder': 'плечо: грудь + передняя дельта', 'tricep: elbow': 'трицепс: локоть', 'both moment arms > 0': 'оба плеча момента > 0', 'shoulder = chest + front delt': 'плечо = грудь + передняя дельта', 'elbow = tricep': 'локоть = трицепс', 'both loaded = all three work': 'нагружены оба = работают все три', 'chest press · resistance profile': 'жим от груди · профиль сопротивления', 'shoulder torque · chest + front delt': 'момент плеча · грудь + передняя дельта', 'elbow torque · tricep = 0': 'момент локтя · трицепс = 0', 'peak at bottom · drops to 0 at lockout': 'пик внизу · падает до 0 вверху', 'bottom · lengthened': 'низ · растянуто', 'top · contracted': 'верх · сокращено', 'relative torque demand': 'относительный момент', 'max': 'макс', 'lengthened → contracted': 'растянуто → сокращено', 'skull crusher · resistance profile': 'французский жим · профиль сопротивления', 'upper arm locked · only elbow moves': 'плечо зафиксировано · двигается только локоть', 'shoulder torque = 0 (locked)': 'момент плеча = 0 (зафиксирован)', 'elbow torque · tricep': 'момент локтя · трицепс', '0 when forearm vertical · peak near horizontal': '0 при вертикальном предплечье · пик у горизонтали', 'lowered · lengthened': 'опущено · растянуто', 'extended · contracted': 'разогнуто · сокращено', 'dumbbell press · resistance profile': 'жим гантелей · профиль сопротивления', 'both stay above 0 through the press': 'оба выше 0 на всём жиме', 'strength gain by reps to failure': 'прирост силы в зависимости от повторений до отказа', '6 reps = 100% strength gain · 6–12 week studies, mostly untrained': '6 повторений = 100% прироста силы · исследования 6–12 недель, в основном новички', 'relative strength gain': 'относительный прирост силы', 'reps per set to failure': 'повторений в подходе до отказа', 'lower rep ranges preserve strength gain': 'низкие диапазоны повторений лучше сохраняют прирост силы', 'SAGITTAL PLANE': 'САГИТТАЛЬНАЯ ПЛОСКОСТЬ', 'divides LEFT / RIGHT': 'делит на ЛЕВО / ПРАВО', 'movements:\nforward & back\nflexion / extension': 'движения:\nвперёд и назад\nсгибание / разгибание', 'FRONTAL (CORONAL) PLANE': 'ФРОНТАЛЬНАЯ ПЛОСКОСТЬ', 'divides FRONT / BACK': 'делит на ПЕРЕД / ЗАД', 'movements:\nside to side\nabduction / adduction': 'движения:\nиз стороны в сторону\nотведение / приведение', 'TRANSVERSE PLANE': 'ПОПЕРЕЧНАЯ ПЛОСКОСТЬ', 'divides TOP / BOTTOM': 'делит на ВЕРХ / НИЗ', 'movements:\nturn / rotate\ncross body': 'движения:\nповорот / вращение\nчерез тело', 'forward': 'вперёд', 'back': 'назад', 'side': 'в сторону', 'top': 'верх', 'bottom': 'низ'}


def tr(s):
    return RU.get(s, s)


def fit_text(d, s, font, maxw):
    w = d.textlength(s, font=font)
    if w > maxw:
        font = font.font_variant(size=max(1, int(font.size * maxw / w)))
    return font

BODY = (55, 65, 78)
JOINT = (35, 45, 58)
LIMB = (84, 94, 108)
ARM = (128, 140, 156)
GHOST = (188, 195, 204)
RED = (214, 48, 49)
SOFT_RED = (240, 178, 178)
BLUE = (40, 100, 190)
ORANGE = (230, 140, 30)
GRAY = (150, 160, 175)
LIGHT = (232, 236, 241)
BORDER = (205, 212, 221)
INK = (24, 32, 44)
MUTED = (105, 115, 130)
WHITE = (255, 255, 255)
GROUND_Y = 418

# constant body proportions shared by every scene
TORSO_LEN = 80  # hip to shoulder
THIGH_LEN = 60  # hip to knee
SHIN_LEN = 60  # knee to ankle
UPPER_ARM_LEN = 55  # shoulder to elbow
FOREARM_LEN = 55  # elbow to hand
HEAD_R = 16  # head radius
HEAD_OFF = 32  # shoulder to head centre


def sc(p):
    return (p[0] * SS, p[1] * SS)


def dot(d, c, r, fill):
    d.ellipse(
        [(c[0] - r) * SS, (c[1] - r) * SS, (c[0] + r) * SS, (c[1] + r) * SS],
        fill=fill,
    )


def line(d, a, b, fill=LIMB, w=12, caps=True):
    d.line([sc(a), sc(b)], fill=fill, width=max(1, int(round(w * SS))))
    if caps:
        dot(d, a, w / 2, fill)
        dot(d, b, w / 2, fill)


def poly(d, pts, fill, outline=None, w=1):
    d.polygon([sc(p) for p in pts], fill=fill)
    if outline:
        d.line([sc(p) for p in pts] + [sc(pts[0])], fill=outline, width=int(w * SS))


def rrect(d, box, r, fill, outline=None, w=1):
    d.rounded_rectangle(
        [box[0] * SS, box[1] * SS, box[2] * SS, box[3] * SS],
        radius=r * SS,
        fill=fill,
        outline=outline,
        width=int(w * SS),
    )


def text(d, xy, s, font=F_SUB, fill=INK, anchor="mm"):
    d.text(sc(xy), tr(s), font=font, fill=fill, anchor=anchor)


def tag(d, xy, s, font=F_TAG, fg=INK, bg=WHITE, border=BORDER, pad=7):
    s = tr(s)
    font = fit_text(d, s, font, (W - 24) * SS)
    bbox = d.textbbox(sc(xy), s, font=font, anchor="mm")
    bx0, by0, bx1, by1 = bbox[0] - pad * SS, bbox[1] - 4 * SS, bbox[2] + pad * SS, bbox[3] + 4 * SS
    shift = 0
    if bx0 < 8 * SS:
        shift = 8 * SS - bx0
    elif bx1 > (W - 8) * SS:
        shift = (W - 8) * SS - bx1
    if shift:
        xy = (xy[0] + shift / SS, xy[1])
        bbox = d.textbbox(sc(xy), s, font=font, anchor="mm")
        bx0, by0, bx1, by1 = bbox[0] - pad * SS, bbox[1] - 4 * SS, bbox[2] + pad * SS, bbox[3] + 4 * SS
    d.rounded_rectangle(
        [bx0, by0, bx1, by1],
        radius=8 * SS,
        fill=bg,
        outline=border,
        width=max(1, int(SS)),
    )
    d.text(sc(xy), s, font=font, fill=fg, anchor="mm")


def dashed(d, p1, p2, fill=GRAY, w=2, dash=9, gap=7):
    dx, dy = p2[0] - p1[0], p2[1] - p1[1]
    length = math.hypot(dx, dy)
    if length < 1:
        return
    ux, uy = dx / length, dy / length
    pos = 0.0
    while pos < length:
        end = min(pos + dash, length)
        d.line(
            [
                sc((p1[0] + ux * pos, p1[1] + uy * pos)),
                sc((p1[0] + ux * end, p1[1] + uy * end)),
            ],
            fill=fill,
            width=int(round(w * SS)),
        )
        pos += dash + gap


def arrow(d, p1, p2, color=ORANGE, w=4, head=11, half=6):
    line(d, p1, p2, fill=color, w=w)
    dx, dy = p2[0] - p1[0], p2[1] - p1[1]
    L = math.hypot(dx, dy) or 1
    ux, uy = dx / L, dy / L
    bx, by = p2[0] - ux * head, p2[1] - uy * head
    nx, ny = -uy * half, ux * half
    poly(d, [p2, (bx + nx, by + ny), (bx - nx, by - ny)], color)


def arrow_round(d, p1, p2, color=BLUE, w=3, head=9, half=5, r=10):
    """Straight segment with rounded caps and arrow head."""
    arrow(d, p1, p2, color=color, w=w, head=head, half=half)


def lerp(a, b, u):
    return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)


def lerp_pt(a, b, u):
    return lerp(a, b, u)


def unit(a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    L = math.hypot(dx, dy) or 1
    return (dx / L, dy / L), L


def add(a, v, k=1):
    return (a[0] + v[0] * k, a[1] + v[1] * k)


def perp(v):
    return (-v[1], v[0])


def ik(a, c, l1, l2, bend=1):
    """Two-bone IK: joint between a and c. bend +1 rotates clockwise on screen."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = max(1e-3, math.hypot(dx, dy))
    d = min(d, l1 + l2 - 0.01)
    base = math.atan2(dy, dx)
    cosA = (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d)
    A = math.acos(max(-1.0, min(1.0, cosA)))
    ang = base + bend * A
    return (a[0] + l1 * math.cos(ang), a[1] + l1 * math.sin(ang))


def circle_high(a, b, r, L):
    """Point at distance L from a and r from b, choosing the upper solution."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    d = math.hypot(dx, dy) or 1
    ux, uy = dx / d, dy / d
    x = (L * L - r * r + d * d) / (2 * d)
    h = math.sqrt(max(0.0, L * L - x * x))
    base = (a[0] + x * ux, a[1] + x * uy)
    c1 = (base[0] + h * uy, base[1] - h * ux)
    c2 = (base[0] - h * uy, base[1] + h * ux)
    return c1 if c1[1] < c2[1] else c2


def circle_low(a, b, r, L):
    """Point at distance L from a and r from b, choosing the lower solution."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    d = math.hypot(dx, dy) or 1
    ux, uy = dx / d, dy / d
    x = (L * L - r * r + d * d) / (2 * d)
    h = math.sqrt(max(0.0, L * L - x * x))
    base = (a[0] + x * ux, a[1] + x * uy)
    c1 = (base[0] + h * uy, base[1] - h * ux)
    c2 = (base[0] - h * uy, base[1] + h * ux)
    return c1 if c1[1] > c2[1] else c2


def ping(t):
    return 0.5 - 0.5 * math.cos(2 * math.pi * t)


def pulse(t):
    return 0.5 + 0.5 * math.sin(2 * math.pi * t)


def smooth(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def base(title, sub, ground=True, ground_y=GROUND_Y):
    img = Image.new("RGB", (W * SS, H * SS), WHITE)
    d = ImageDraw.Draw(img)
    title = tr(title)
    sub = tr(sub)
    ft = fit_text(d, title, F_TITLE, (W - 32) * SS)
    fs = fit_text(d, sub, F_SUB, (W - 32) * SS)
    d.text(sc((W / 2, 25)), title, font=ft, fill=INK, anchor="mm")
    d.text(sc((W / 2, 52)), sub, font=fs, fill=MUTED, anchor="mm")
    if ground:
        d.line(
            [sc((36, ground_y)), sc((W - 36, ground_y))],
            fill=BORDER,
            width=int(2 * SS),
        )
    return img, d


def draw_torso(d, hip, sh, w=20, color=BODY):
    line(d, hip, sh, fill=color, w=w)


def draw_head(d, c, r=HEAD_R, color=BODY):
    dot(d, c, r, color)


def draw_neck(d, sh, hc, w=11, color=BODY):
    line(d, sh, lerp(sh, hc, 0.9), fill=color, w=w)


def draw_foot(d, ankle, toe, color=LIMB, w=10):
    line(d, ankle, toe, fill=color, w=w)


def glow_seg(d, a, b, w=26, color=RED):
    line(d, a, b, fill=color, w=w)


def draw_pecs(d, sh, hip, side=1, w=14, color=RED, glow=False, start=0.10, end=0.42):
    u, _ = unit(hip, sh)
    p = perp(u)
    if side < 0:
        p = (-p[0], -p[1])
    a = add(lerp(sh, hip, start), p, 4)
    b = add(lerp(sh, hip, end), p, 4)
    if glow:
        line(d, a, b, fill=SOFT_RED, w=w + 8)
    line(d, a, b, fill=color, w=w)


def ring(d, c, r, color, w=2):
    d.ellipse(
        [sc((c[0] - r, c[1] - r)), sc((c[0] + r, c[1] + r))],
        outline=color,
        width=max(1, int(w * SS)),
    )


def draw_plank(
    d,
    ankle,
    sh,
    toe,
    hand,
    limb_w=11,
    torso_w=17,
    head_r=HEAD_R,
    head_off=HEAD_OFF,
    chest_w=11,
    chest_color=RED,
    chest_glow=False,
    chest_end=0.42,
    arm_bend=1,
    tricep_hi=False,
    joints=False,
    draw_legs=True,
    hip_at=None,
):
    u_body, _ = unit(ankle, sh)
    hip = hip_at if hip_at is not None else add(ankle, u_body, THIGH_LEN + SHIN_LEN)
    knee = add(ankle, u_body, THIGH_LEN)
    if draw_legs:
        line(d, ankle, knee, fill=LIMB, w=limb_w)
        line(d, knee, hip, fill=LIMB, w=limb_w)
        draw_foot(d, ankle, toe, w=limb_w - 1)
    draw_torso(d, hip, sh, w=torso_w)
    if chest_w:
        draw_pecs(
            d,
            sh,
            hip,
            side=1,
            w=chest_w,
            color=chest_color,
            glow=chest_glow,
            end=chest_end,
        )
    hc = add(sh, u_body, head_off)
    draw_neck(d, sh, hc, w=max(7, torso_w - 7))
    draw_head(d, hc, r=head_r)
    elbow = ik(sh, hand, UPPER_ARM_LEN, FOREARM_LEN, bend=arm_bend)
    if tricep_hi:
        line(d, sh, elbow, fill=SOFT_RED, w=limb_w + 8)
        line(d, sh, elbow, fill=RED, w=limb_w)
    else:
        line(d, sh, elbow, fill=ARM, w=limb_w)
    line(d, elbow, hand, fill=ARM, w=limb_w)
    dot(d, elbow, 4.5, BLUE if joints else JOINT)
    dot(d, hand, 6, JOINT)
    if joints:
        ring(d, sh, 8.5, BLUE, 2)
    return elbow, hc


def highlight_chest(d, sh, hip, side=1):
    u, _ = unit(hip, sh)
    p = perp(u)
    c = lerp(sh, hip, 0.24)
    c = add(c, p, 9 * side)
    dot(d, c, 12, RED)


def draw_side_figure(
    d,
    hip,
    sh,
    head_off=HEAD_OFF,
    torso_w=20,
    limb_w=12,
    color=BODY,
    limb_color=LIMB,
    ghost=False,
):
    c = GHOST if ghost else color
    lc = GHOST if ghost else limb_color
    draw_torso(d, hip, sh, w=torso_w, color=c)
    u, _ = unit(hip, sh)
    hc = add(sh, u, head_off)
    draw_neck(d, sh, hc, w=10, color=c)
    draw_head(d, hc, r=HEAD_R, color=c)
    return hc


def draw_wall_support(d):
    """Swedish-wall / chest-height bar support shared by tricep extensions."""
    rrect(d, (622, 70, 648, GROUND_Y), 3, LIGHT, BORDER, 2)
    for y in (146, 310):
        line(d, (594, y), (626, y), fill=GRAY, w=8)
    line(d, (548, 230), (626, 230), fill=(95, 105, 120), w=9)


def draw_arm(
    d,
    sh,
    hand,
    l1=UPPER_ARM_LEN,
    l2=FOREARM_LEN,
    bend=1,
    w=11,
    color=LIMB,
    joint_color=None,
):
    elbow = ik(sh, hand, l1, l2, bend=bend)
    line(d, sh, elbow, fill=color, w=w)
    line(d, elbow, hand, fill=color, w=w)
    if joint_color:
        dot(d, elbow, 4.5, joint_color)
    return elbow


def draw_leg(
    d, hip, ankle, l1=THIGH_LEN, l2=SHIN_LEN, bend=1, w=13, color=LIMB, joint_color=None
):
    knee = ik(hip, ankle, l1, l2, bend=bend)
    line(d, hip, knee, fill=color, w=w)
    line(d, knee, ankle, fill=color, w=w)
    if joint_color:
        dot(d, knee, 4.5, joint_color)
    return knee


# ---------------------------------------------------------------------------
# scenes


def ex_pushup(t):
    u = ping(t)
    img, d = base("push-up", "body in one line · loads shoulder and elbow")
    ankle = (205, 410)
    toe = (228, 418)
    hand = (380, 418)
    theta = math.radians(30 - 15 * u)
    sh = add(
        ankle, (math.cos(theta), -math.sin(theta)), THIGH_LEN + SHIN_LEN + TORSO_LEN
    )
    elbow, hc = draw_plank(
        d,
        ankle,
        sh,
        toe,
        hand,
        limb_w=12,
        torso_w=18,
        chest_w=10,
        chest_color=RED,
        joints=True,
    )
    tag(d, (122, 108), "≈60% bodyweight")
    tag(d, (548, 108), "shoulder + elbow loaded")
    text(d, (338, 443), "natural path · body stays straight", F_SMALL, MUTED)
    return img


def ground_y_floor(p):
    return GROUND_Y


def ex_pushup_beginner(t):
    u = ping(t)
    img, d = base("beginner push-ups", "incline (hands elevated)  ·  knee push-up")
    dashed(d, (346, 92), (346, GROUND_Y), fill=BORDER, w=2)

    # left: incline push-up on a low bench · shoulders travel past the hands
    rrect(d, (135, 356, 255, GROUND_Y), 4, LIGHT, BORDER, 2)
    line(d, (129, 356), (261, 356), fill=GRAY, w=6)
    ankle_l = (35, 408)
    toe_l = (58, 418)
    hand_l = (165, 356)
    theta_l = math.radians(53 - 19 * u)
    sh_l = add(
        ankle_l,
        (math.cos(theta_l), -math.sin(theta_l)),
        THIGH_LEN + SHIN_LEN + TORSO_LEN,
    )
    draw_plank(
        d,
        ankle_l,
        sh_l,
        toe_l,
        hand_l,
        limb_w=9,
        torso_w=14,
        chest_w=10,
        chest_glow=True,
        chest_end=0.42 + 0.06 * u,
        joints=True,
    )
    tag(d, (170, 102), "incline · hands elevated")
    text(d, (170, 443), "bench / wall / anything solid", F_SMALL, MUTED)

    # right: knee push-up · knees on floor, shin and foot behind
    knee_base = (400, 416)
    theta_r = math.radians(49.5 - 20.5 * u)
    sh_r = add(
        knee_base,
        (math.cos(theta_r), -math.sin(theta_r)),
        THIGH_LEN + TORSO_LEN,
    )
    hand_r = (510, 418)
    # shin and foot behind the knee
    ankle_r = add(knee_base, (-SHIN_LEN, 0))
    toe_r = add(ankle_r, (-20, -4))
    line(d, knee_base, ankle_r, fill=LIMB, w=10)
    draw_foot(d, ankle_r, toe_r, w=9)
    dot(d, knee_base, 5, JOINT)
    # thigh from knee to hip
    u_r, _ = unit(knee_base, sh_r)
    hip_r = add(knee_base, u_r, THIGH_LEN)
    line(d, knee_base, hip_r, fill=LIMB, w=10)
    draw_plank(
        d,
        knee_base,
        sh_r,
        toe_r,
        hand_r,
        limb_w=10,
        torso_w=14,
        chest_w=10,
        chest_glow=True,
        chest_end=0.42 + 0.06 * u,
        joints=True,
        draw_legs=False,
        hip_at=hip_r,
    )
    tag(d, (516, 102), "knee push-up")
    text(d, (516, 443), "knees down · body straight", F_SMALL, MUTED)
    return img


def ex_pushup_chest(t):
    u = ping(t)
    p = pulse(t)
    img, d = base(
        "chest-focused push-up", "lean forward · hands close · scapula retracted"
    )
    # inset: narrow hand placement
    rrect(d, (40, 82, 228, 214), 10, (248, 250, 253), BORDER, 2)
    text(d, (134, 101), "hand placement", F_TAG, MUTED)
    line(d, (78, 122), (190, 122), fill=GHOST, w=7)
    dot(d, (78, 122), 5, GRAY)
    dot(d, (190, 122), 5, GRAY)
    text(d, (134, 122), "shoulders", F_SMALL, MUTED)
    hx1, hx2 = 122, 146
    dot(d, (hx1, 162), 8, JOINT)
    dot(d, (hx2, 162), 8, JOINT)
    line(d, (hx1 - 7, 169), (hx1 + 5, 156), fill=JOINT, w=3)
    line(d, (hx2 - 5, 156), (hx2 + 7, 169), fill=JOINT, w=3)
    arrow(d, (96 + 3 * p, 162), (hx1 - 11, 162), color=BLUE, w=3, head=8, half=4)
    arrow(d, (172 - 3 * p, 162), (hx2 + 11, 162), color=BLUE, w=3, head=8, half=4)
    text(d, (134, 192), "close together", F_SMALL, MUTED)

    # inset: scapular retraction (back view)
    rrect(d, (452, 82, 640, 214), 10, (248, 250, 253), BORDER, 2)
    text(d, (546, 101), "scapula", F_TAG, MUTED)
    rrect(d, (507, 112, 585, 180), 16, LIGHT, BORDER, 2)
    dashed(d, (546, 116), (546, 176), fill=BORDER, w=2, dash=5, gap=4)
    for s in (-1, 1):
        cx = 546 + s * (18 - 6 * smooth(min(1.0, u * 4)))
        dot(d, (cx, 144), 9, SOFT_RED)
        ring(d, (cx, 144), 9, RED, 2)
        # arrows pull shoulder blades toward the spine
        a = (546 + s * (52 + 4 * p), 160)
        b = (546 + s * 22, 160)
        arrow(d, a, b, color=RED, w=3, head=8, half=4)
    text(d, (546, 192), "shoulder blades back", F_SMALL, MUTED)

    ankle = (255, 410)
    toe = (278, 418)
    hand = (385, 418)
    theta = math.radians(26.5 - 17.5 * u)
    sh = add(
        ankle, (math.cos(theta), -math.sin(theta)), THIGH_LEN + SHIN_LEN + TORSO_LEN
    )
    draw_plank(
        d,
        ankle,
        sh,
        toe,
        hand,
        limb_w=12,
        torso_w=18,
        chest_w=15,
        chest_color=RED,
        chest_glow=True,
        chest_end=0.42 + 0.05 * u,
    )
    # show shoulders travelling past the hands
    dashed(d, (hand[0], sh[1] - 34), (hand[0], 418), fill=BORDER, w=2)
    arrow(
        d,
        (hand[0] + 3, sh[1] - 26),
        (sh[0] - 6, sh[1] - 26),
        color=BLUE,
        w=3,
        head=9,
        half=5,
    )
    tag(d, (365, 262), "shoulders past hands")
    tag(d, (548, 262), "chest stretch at bottom")
    text(d, (338, 443), "lean into it · go as low as possible", F_SMALL, MUTED)
    return img


def ex_dips(t):
    u = ping(t)
    img, d = base(
        "regular dips",
        "parallel bars · lean forward · elbows stacked over hands",
    )
    hand_x, bar_y = 470, 250
    hand = (hand_x, bar_y)

    # parallel bars: far rail ghost + near rail
    line(d, (330, 256), (620, 256), fill=GHOST, w=8)
    for x in (352, 602):
        line(d, (x, 256), (x, GROUND_Y), fill=GHOST, w=7)
    line(d, (320, 250), (612, 250), fill=(105, 115, 130), w=10)
    for x in (340, 590):
        line(d, (x, 250), (x, GROUND_Y), fill=GRAY, w=9)
        line(d, (x - 18, GROUND_Y), (x + 18, GROUND_Y), fill=GRAY, w=7)

    # pose: shoulders lean forward and drop; bottom has forearm vertical
    sh = lerp((487, 143), (530, 195), u)
    torso_angle = math.radians(24 + (42 - 24) * u)
    torso_dir = (math.sin(torso_angle), -math.cos(torso_angle))
    hip = add(sh, torso_dir, -TORSO_LEN)
    # legs vertical, perpendicular to the ground (forward under the torso)
    ankle = (hip[0], hip[1] + THIGH_LEN + SHIN_LEN)
    toe = (ankle[0] + 14, ankle[1] + 4)

    # gravity / load line through the hands (behind figure)
    dashed(d, (hand_x, 86), (hand_x, bar_y), fill=BORDER, w=2, dash=7, gap=5)

    # legs: straight, vertical
    line(
        d,
        (hip[0] + 7, hip[1]),
        (ankle[0] + 7, ankle[1]),
        fill=GHOST,
        w=11,
    )
    draw_foot(
        d,
        (ankle[0] + 7, ankle[1]),
        (toe[0] + 7, toe[1]),
        color=GHOST,
        w=9,
    )
    line(d, hip, ankle, fill=LIMB, w=13)
    draw_foot(d, ankle, toe, w=10)

    # torso + chest highlight
    draw_torso(d, hip, sh, w=20)
    draw_pecs(d, sh, hip, side=1, w=15, color=RED, glow=True, start=0.10, end=0.46)

    # head / neck along the leaning torso
    hc = add(sh, torso_dir, HEAD_OFF)
    draw_neck(d, sh, hc, w=12)
    draw_head(d, hc, r=HEAD_R)

    # working arm: elbow bends back to sit directly over the hand at the bottom
    elbow = ik(sh, hand, UPPER_ARM_LEN, FOREARM_LEN, bend=1)
    line(d, sh, elbow, fill=ARM, w=13)
    line(d, elbow, hand, fill=ARM, w=13)
    dot(d, elbow, 4.5, BLUE)
    dot(d, hand, 6.5, JOINT)
    ring(d, sh, 8.5, BLUE, 2)
    ring(d, elbow, 9, BLUE, 2)

    # shoulder moment arm: horizontal gap from load line to shoulder
    arrow_y = sh[1] - 14
    arrow(
        d,
        (hand_x + 2, arrow_y),
        (sh[0] - 4, arrow_y),
        color=BLUE,
        w=3,
        head=9,
        half=5,
    )

    tag(d, (170, 102), "lean forward · load the chest")
    tag(d, (176, 140), "shoulder moment arm = horizontal gap")
    tag(d, (174, 330), "elbow over hand · 0 elbow moment arm")
    text(d, (338, 443), "forearms stay vertical at the bottom", F_SMALL, MUTED)
    return img


def ex_tricep_extension(t):
    u = ping(t)
    img, d = base(
        "tricep extension push-up", "chest-height support · rigid body · elbows only"
    )
    draw_wall_support(d)
    hand = (580, 230)
    # straight at the top, flexed to ~86 deg at the bottom
    ankle = (379, 408)
    toe = (400, 414)
    body_len = THIGH_LEN + SHIN_LEN + TORSO_LEN
    dist = (UPPER_ARM_LEN + FOREARM_LEN) - 35 * u
    sh = circle_high(ankle, hand, dist, body_len)
    elbow, _ = draw_plank(
        d,
        ankle,
        sh,
        toe,
        hand,
        limb_w=12,
        torso_w=18,
        chest_w=0,
        arm_bend=1,
        tricep_hi=True,
    )
    ring(d, sh, 8.5, BLUE, 2)
    ring(d, elbow, 9, BLUE, 2)
    tag(d, (168, 104), "rigid body · no hip wave")
    tag(d, (530, 104), "straight top · ~85° bottom")
    text(
        d,
        (338, 443),
        "mostly elbow extension · little shoulder motion",
        F_SMALL,
        MUTED,
    )
    return img


def ex_tricep_extension_unilateral(t):
    u = ping(t)
    img, d = base(
        "one-arm tricep extension", "same chest-height bars · torso turned ~45°"
    )
    draw_wall_support(d)
    hand = (580, 230)
    ankle = (379, 408)
    toe = (400, 414)
    body_len = THIGH_LEN + SHIN_LEN + TORSO_LEN
    dist = (UPPER_ARM_LEN + FOREARM_LEN) - 35 * u
    sh = circle_high(ankle, hand, dist, body_len)
    # far arm rests behind the back (torso turned away from working arm)
    u_body, _ = unit(ankle, sh)
    hip = add(ankle, u_body, THIGH_LEN + SHIN_LEN)
    back = (u_body[1], -u_body[0])
    ghost_sh = add(sh, back, 11)
    ghost_hand = add(ghost_sh, unit(ghost_sh, hip)[0], UPPER_ARM_LEN + FOREARM_LEN)
    line(d, ghost_sh, ghost_hand, fill=GHOST, w=10)
    elbow, _ = draw_plank(
        d,
        ankle,
        sh,
        toe,
        hand,
        limb_w=12,
        torso_w=18,
        chest_w=0,
        arm_bend=1,
        tricep_hi=True,
    )
    ring(d, sh, 8.5, BLUE, 2)
    ring(d, elbow, 9, BLUE, 2)
    # slight diagonal path cue
    arrow(d, (300, 300), (340, 250), color=BLUE, w=3, head=9, half=5)
    arrow(d, (340, 250), (300, 300), color=BLUE, w=3, head=9, half=5)
    tag(d, (140, 108), "diagonal path")
    tag(d, (475, 108), "one arm · chest-height bars")
    text(
        d,
        (338, 443),
        "same rigid body · little shoulder motion · mostly elbow",
        F_SMALL,
        MUTED,
    )
    return img


def ex_side_delt_bilateral(t):
    p = pulse(t)
    img, d = base(
        "bilateral side delt isometric",
        "stand in narrow frame · arms down · press outward",
    )
    cx = 340
    # narrow doorway / chair legs / dip-bar uprights
    rrect(d, (cx - 66, 118, cx - 48, GROUND_Y), 5, LIGHT, BORDER, 2)
    rrect(d, (cx + 48, 118, cx + 66, GROUND_Y), 5, LIGHT, BORDER, 2)
    # standard body proportions: torso 80, legs 60+60, arms 55+55, head r16
    hip = (cx, 298)
    sh = (cx, 218)
    for s in (-1, 1):
        h = (cx + 9 * s, 298)
        k = (cx + 13 * s, 358)
        a = (cx + 17 * s, GROUND_Y)
        line(d, h, k, fill=LIMB, w=13)
        line(d, k, a, fill=LIMB, w=13)
        draw_foot(d, a, (a[0] + 10 * s, GROUND_Y), w=10)
    draw_torso(d, hip, sh, w=20)
    hc = (cx, 186)
    draw_neck(d, sh, hc, w=10)
    draw_head(d, hc, r=HEAD_R)
    # side delts stretched at the bottom of the abduction range
    for s in (-1, 1):
        dot(d, (cx + 20 * s, 228), 11, SOFT_RED)
    # arms hang down, hands press outward into the frame posts
    for s in (-1, 1):
        sho = (cx + 15 * s, 224)
        hand = (cx + 42 * s, 331)
        bend = 1 if s < 0 else -1
        elbow = draw_arm(d, sho, hand, bend=bend, w=12, color=ARM, joint_color=JOINT)
        dot(d, hand, 6, JOINT)
        # clear outward press arrow at hand height into the frame
        arrow(
            d,
            (hand[0] - 18 * s, hand[1] + 16),
            (cx + (50 + 3 * p) * s, hand[1] + 16),
            color=RED,
            w=4,
            head=10,
            half=5,
        )
    tag(d, (cx, 100), "arms down · side delt lengthened")
    text(d, (cx, 443), "press arms outward into the frame", F_SMALL, MUTED)
    return img


def ex_side_delt_unilateral(t):
    p = pulse(t)
    img, d = base(
        "unilateral side delt isometric",
        "lean shoulder on wall · arm down · press hand into wall",
    )
    # wall
    wall_x = 220
    rrect(d, (196, 112, wall_x, GROUND_Y), 2, LIGHT, BORDER, 2)
    for y in range(120, GROUND_Y, 16):
        d.line([sc((200, y + 8)), sc((214, y))], fill=BORDER, width=int(SS))
    # standard body proportions: torso 80, legs 60+60, arms 55+55, head r16
    hip = (307, 315)
    sh = add(hip, unit(hip, (254, 230))[0], TORSO_LEN)
    draw_torso(d, hip, sh, w=20)
    u_torso, _ = unit(hip, sh)
    hc = add(sh, u_torso, HEAD_OFF)
    draw_neck(d, sh, hc, w=10)
    draw_head(d, hc, r=HEAD_R)
    # near leg bent toward the wall; far leg only a short step back, both 60+60
    nk = ik(hip, (280, 416), THIGH_LEN, SHIN_LEN, bend=1)
    line(d, hip, nk, fill=LIMB, w=13)
    line(d, nk, (280, 416), fill=LIMB, w=13)
    draw_foot(d, (280, 416), (264, 416), w=10)
    dot(d, nk, 5, JOINT)
    fk = ik(hip, (368, 416), THIGH_LEN, SHIN_LEN, bend=-1)
    line(d, hip, fk, fill=LIMB, w=13)
    line(d, fk, (368, 416), fill=LIMB, w=13)
    draw_foot(d, (368, 416), (352, 416), w=10)
    dot(d, fk, 5, JOINT)
    # side delt stretched with a straight arm down at the side, hand pressing the wall
    sho = sh
    dot(d, (sho[0] - 4, sho[1] + 8), 12, SOFT_RED)
    hand = add(sho, unit(sho, (220, 347))[0], UPPER_ARM_LEN + FOREARM_LEN)
    line(d, sho, hand, fill=ARM, w=12)
    dot(d, lerp(sho, hand, 0.5), 4.5, JOINT)
    dot(d, hand, 6, JOINT)
    # far arm relaxed for balance
    draw_arm(d, (sho[0] + 12, sho[1] + 10), (338, 284), bend=-1, w=10, color=GHOST)
    arrow(
        d,
        (285, 345),
        (wall_x + 4 - 2 * p, 345),
        color=RED,
        w=4,
        head=10,
        half=5,
    )
    tag(d, (112, 110), "arm straight down")
    tag(d, (500, 110), "hand pushes into wall")
    text(
        d,
        (400, 443),
        "side delt lengthened · overcoming isometric",
        F_SMALL,
        MUTED,
    )
    return img


def _draw_pullup_figure(d, u):
    bar_y = 103
    hand_x = 370
    hand = (hand_x, bar_y)
    # fixed elbow: the elbow joint barely moves; the shoulder travels a circular
    # arc around it, prioritizing shoulder extension/adduction (moment arm at shoulder)
    elbow = (370, bar_y + FOREARM_LEN)
    # screen coords: theta=90 -> arm straight down (dead hang, interior 180),
    # theta=240 -> shoulder folded up-left toward bar (interior ~30, chin above bar)
    theta = math.radians(90 + 150 * u)
    sh = (
        elbow[0] + UPPER_ARM_LEN * math.cos(theta),
        elbow[1] + UPPER_ARM_LEN * math.sin(theta),
    )
    hip_y = sh[1] + TORSO_LEN
    # far arm mirrors the near arm, offset to the side; elbow fixed too
    fsh = (sh[0] + 8, sh[1])
    felb = (elbow[0] + 8, elbow[1])
    fhand = (hand_x + 8, bar_y)
    line(d, fsh, felb, fill=GHOST, w=9)
    line(d, felb, fhand, fill=GHOST, w=9)
    # far leg
    line(d, (fsh[0], hip_y), (fsh[0], hip_y + THIGH_LEN), fill=GHOST, w=10)
    line(
        d,
        (fsh[0], hip_y + THIGH_LEN),
        (fsh[0], hip_y + THIGH_LEN + SHIN_LEN),
        fill=GHOST,
        w=10,
    )
    draw_foot(
        d,
        (fsh[0], hip_y + THIGH_LEN + SHIN_LEN),
        (fsh[0] + 14, hip_y + THIGH_LEN + SHIN_LEN + 4),
        color=GHOST,
        w=8,
    )
    # lats
    glow_seg(d, sh, (sh[0], hip_y), w=30, color=SOFT_RED)
    draw_torso(d, (sh[0], hip_y), sh, w=20)
    # near leg
    line(d, (sh[0], hip_y), (sh[0], hip_y + THIGH_LEN), fill=LIMB, w=13)
    line(
        d,
        (sh[0], hip_y + THIGH_LEN),
        (sh[0], hip_y + THIGH_LEN + SHIN_LEN),
        fill=LIMB,
        w=13,
    )
    draw_foot(
        d,
        (sh[0], hip_y + THIGH_LEN + SHIN_LEN),
        (sh[0] + 14, hip_y + THIGH_LEN + SHIN_LEN + 4),
        w=10,
    )
    # head follows the torso
    hc = (sh[0], sh[1] - HEAD_OFF)
    draw_neck(d, sh, hc, w=10)
    draw_head(d, hc, r=HEAD_R)
    # near arm: fixed elbow, forearm straight up to the bar
    line(d, sh, elbow, fill=ARM, w=12)
    line(d, elbow, hand, fill=ARM, w=12)
    dot(d, elbow, 4.5, JOINT)
    dot(d, hand, 6, JOINT)
    dot(d, fhand, 5, GHOST)
    dot(d, (hand_x, bar_y - 9), 4.5, BODY)
    return (sh[0], sh[1]), (sh[0], hip_y)


def ex_pullup(t):
    u = ping(t)
    img, d = base(
        "pull-up",
        "shoulder extension + adduction · chin above bar at the top",
        ground=False,
    )
    line(d, (280, 103), (460, 103), fill=(110, 120, 136), w=9)
    for x in (286, 454):
        dot(d, (x, 103), 8, (110, 120, 136))
    _draw_pullup_figure(d, u)
    tag(d, (130, 160), "open grip · thumb over")
    tag(d, (545, 160), "elbows in front · not flared")
    arrow(d, (530, 330), (530, 330 - 34 - 18 * u), color=BLUE, w=4, head=11, half=6)
    tag(d, (170, 438), "pull with the shoulders, not the chin")
    return img


def ex_pullup_negative(t):
    u = 1 - min(1.0, t * 1.12)
    img, d = base("pull-up negative", "lower from the top under control", ground=False)
    line(d, (280, 103), (460, 103), fill=(110, 120, 136), w=9)
    for x in (286, 454):
        dot(d, (x, 103), 8, (110, 120, 136))
    _draw_pullup_figure(d, u)
    tag(d, (170, 160), "negatives · slow descent")
    arrow(d, (530, 180), (530, 310), color=BLUE, w=4, head=11, half=6)
    tag(d, (545, 350), "lower under control")
    return img


def ex_inverted_row(t):
    u = ping(t)
    img, d = base(
        "inverted row", "body straight · pull chest to the bar · elbows tucked"
    )
    bar_y = 286
    line(d, (185, bar_y), (505, bar_y), fill=(110, 120, 136), w=9)
    line(d, (200, bar_y), (200, GROUND_Y), fill=GRAY, w=9)
    line(d, (480, bar_y), (480, GROUND_Y), fill=GHOST, w=7)
    hand = (320, bar_y)
    feet = (440, GROUND_Y)
    body_len = THIGH_LEN + SHIN_LEN + TORSO_LEN
    # legs sit left; elbow folds back toward the torso/ribs, not toward the head
    alpha = math.radians(14.7 + (28.5 - 14.7) * u)
    sh = (
        feet[0] - body_len * math.cos(alpha),
        feet[1] - body_len * math.sin(alpha),
    )
    uv, _ = unit(feet, sh)
    hip = add(feet, uv, THIGH_LEN + SHIN_LEN)
    knee = add(feet, uv, THIGH_LEN)
    # lats + torso
    glow_seg(d, sh, hip, w=28, color=SOFT_RED)
    draw_torso(d, hip, sh, w=20)
    line(d, hip, knee, fill=LIMB, w=13)
    line(d, knee, feet, fill=LIMB, w=13)
    draw_foot(d, feet, (feet[0] + 14, GROUND_Y), w=10)
    dot(d, knee, 5, JOINT)
    # elbow tucks toward the torso/ribs, forearm finishes vertical under the hand
    elbow = ik(sh, hand, UPPER_ARM_LEN, FOREARM_LEN, bend=1)
    line(d, sh, elbow, fill=ARM, w=12)
    line(d, elbow, hand, fill=ARM, w=12)
    dot(d, elbow, 4.5, BLUE)
    dot(d, hand, 6, JOINT)
    ring(d, sh, 8.5, BLUE, 2)
    hc = add(sh, uv, HEAD_OFF)
    draw_neck(d, sh, hc)
    draw_head(d, hc, r=HEAD_R)
    dashed(d, feet, add(sh, uv, 48), fill=BORDER, w=2)
    tag(d, (110, 108), "lower bar = harder")
    tag(d, (530, 108), "elbows tucked · lat focus")
    text(
        d,
        (340, 443),
        "pull chest to the bar · load the shoulder joint",
        F_SMALL,
        MUTED,
    )
    return img


def _lever_pose(name, hip, sh, arm_hand, head, label=None):
    """Return dict with basic points."""
    return dict(name=name, hip=hip, sh=sh)


def ex_front_lever_progression(t):
    img, d = base(
        "front lever progression", "tuck → semi-tuck → straddle → full", ground=False
    )
    bar_y = 100
    line(d, (290, bar_y), (455, bar_y), fill=(110, 120, 136), w=9)
    for x in (296, 450):
        dot(d, (x, bar_y), 8, (110, 120, 136))
    hand = (370, bar_y)
    sh = (370, bar_y + UPPER_ARM_LEN + FOREARM_LEN)
    hip = add(sh, (-1, 0), TORSO_LEN)
    head = add(sh, (1, 0), HEAD_OFF)
    names = ["tuck", "semi-tuck", "straddle", "full"]
    poses = [
        {"near": ((326, 162), (278, 198)), "far": ((327, 163), (279, 199))},
        {"near": ((290, 150), (260, 202)), "far": ((292, 150), (262, 202))},
        {"near": ((230, 210), (170, 210)), "far": ((231, 200), (172, 189))},
        {"near": ((230, 210), (170, 210)), "far": ((230, 212), (170, 214))},
    ]
    p = (t * 4) % 4
    idx = int(p)
    frac = p - idx
    if frac > 0.68:
        w = smooth((frac - 0.68) / 0.32)
        a, b = poses[idx], poses[(idx + 1) % 4]
        legs = {
            key: (lerp(a[key][0], b[key][0], w), lerp(a[key][1], b[key][1], w))
            for key in ("near", "far")
        }
        label = names[(idx + 1) % 4]
    else:
        legs = poses[idx]
        label = names[idx]
    # far arm + far leg behind
    line(d, (376, bar_y), (376, sh[1]), fill=GHOST, w=9)
    fn, fa = legs["far"]
    line(d, hip, fn, fill=GHOST, w=10)
    line(d, fn, fa, fill=GHOST, w=10)
    fu, _ = unit(fn, fa)
    draw_foot(d, fa, add(fa, fu, 9), color=GHOST, w=8)
    # lats + torso
    glow_seg(d, sh, hip, w=28, color=SOFT_RED)
    draw_torso(d, hip, sh, w=20)
    # near arm
    line(d, hand, sh, fill=ARM, w=12)
    dot(d, hand, 6, JOINT)
    dot(d, (376, bar_y), 5, GHOST)
    # near leg
    kn, an = legs["near"]
    line(d, hip, kn, fill=LIMB, w=13)
    line(d, kn, an, fill=LIMB, w=13)
    nu, _ = unit(kn, an)
    draw_foot(d, an, add(an, nu, 10), w=9)
    # head is on the torso line
    draw_neck(d, sh, head, w=10)
    draw_head(d, head, r=HEAD_R)
    dashed(d, (115, sh[1]), (430, sh[1]), fill=BORDER, w=2)
    tag(d, (360, 404), label, font=F_SUB, fg=BLUE)
    text(d, (360, 432), "straight arms · body horizontal", F_SMALL, MUTED)
    return img


def ex_front_lever_pullup(t):
    u = ping(t)
    img, d = base(
        "front lever pull-up", "semi-tuck · pull straight up to the waist", ground=False
    )
    bar_y = 120
    line(d, (228, bar_y), (440, bar_y), fill=(110, 120, 136), w=9)
    for x in (234, 434):
        dot(d, (x, bar_y), 8, (110, 120, 136))
    # straight arm at the bottom, strongly extended at the shoulder (angled toward the hips)
    hand_x = 310
    hand = (hand_x, bar_y)
    dy = 60 * u
    sh = (hand_x + 66, bar_y + 88 - dy)
    hip = add(sh, (-1, 0), TORSO_LEN)
    head = add(sh, (1, 0), HEAD_OFF)
    # far arm (ghost, same path)
    fhand = (hand_x + 8, bar_y)
    fsh = (sh[0] + 8, sh[1])
    felb = ik(fsh, fhand, UPPER_ARM_LEN, FOREARM_LEN, bend=-1)
    line(d, fsh, felb, fill=GHOST, w=9)
    line(d, felb, fhand, fill=GHOST, w=9)
    # far leg (same semi-tuck shape)
    fk = add(hip, (4, -59.87))
    fan = add(fk, (-30, 51.96))
    line(d, hip, fk, fill=GHOST, w=10)
    line(d, fk, fan, fill=GHOST, w=10)
    fu, _ = unit(fk, fan)
    draw_foot(d, fan, add(fan, fu, 9), color=GHOST, w=8)
    # lats + torso
    glow_seg(d, sh, hip, w=28, color=SOFT_RED)
    draw_torso(d, hip, sh, w=20)
    # legs: thigh up, knee right beside the hand, shin folded down-left
    kn = add(hip, (-4, -59.87))
    an = add(kn, (-30, 51.96))
    line(d, hip, kn, fill=LIMB, w=13)
    line(d, kn, an, fill=LIMB, w=13)
    nu, _ = unit(kn, an)
    draw_foot(d, an, add(an, nu, 10), w=9)
    dot(d, kn, 5, JOINT)
    # near arm: straight at the bottom, elbow folds as the body rises
    elbow = ik(sh, hand, UPPER_ARM_LEN, FOREARM_LEN, bend=-1)
    line(d, sh, elbow, fill=ARM, w=12)
    line(d, elbow, hand, fill=ARM, w=12)
    dot(d, elbow, 4.5, JOINT)
    dot(d, hand, 6, JOINT)
    dot(d, fhand, 5, GHOST)
    # open grip
    dot(d, (hand_x, bar_y - 8), 4.5, BODY)
    # head moves with the body
    draw_neck(d, sh, head, w=10)
    draw_head(d, head, r=HEAD_R)
    arrow(d, (475, 255 - dy), (475, 215 - dy), color=BLUE, w=3, head=9, half=5)
    tag(d, (540, 265 - dy), "pull straight up", font=F_SUB, fg=BLUE)
    text(d, (360, 432), "hands travel from the knees to the waist", F_SMALL, MUTED)
    return img


def ex_front_lever_raise(t):
    u = ping(t)
    img, d = base(
        "front lever raise", "hang → raise the body to horizontal", ground=False
    )
    bar_y = 100
    line(d, (290, bar_y), (455, bar_y), fill=(110, 120, 136), w=9)
    for x in (296, 450):
        dot(d, (x, bar_y), 8, (110, 120, 136))
    hand = (370, bar_y)
    sh = (370, bar_y + UPPER_ARM_LEN + FOREARM_LEN)
    # arms stay straight and vertical
    line(d, (376, bar_y), (376, sh[1]), fill=GHOST, w=9)
    line(d, hand, sh, fill=ARM, w=12)
    dot(d, hand, 6, JOINT)
    dot(d, (376, bar_y), 5, GHOST)
    # whole body rotates as one rigid line around the shoulders
    phi = math.radians(90 + 90 * u)
    dirv = (math.cos(phi), math.sin(phi))
    hip = add(sh, dirv, TORSO_LEN)
    knee = add(hip, dirv, THIGH_LEN)
    ankle = add(knee, dirv, SHIN_LEN)
    head = add(sh, dirv, -HEAD_OFF)
    glow_seg(d, sh, hip, w=28, color=SOFT_RED)
    draw_torso(d, hip, sh, w=20)
    line(d, hip, knee, fill=LIMB, w=13)
    line(d, knee, ankle, fill=LIMB, w=13)
    draw_foot(d, ankle, add(ankle, dirv, 12), w=9)
    # head rotates with the torso line
    draw_neck(d, sh, head, w=10)
    draw_head(d, head, r=HEAD_R)
    dashed(d, (120, sh[1]), (430, sh[1]), fill=BORDER, w=2)
    tag(d, (145, 405), "front lever" if u > 0.75 else "raise", font=F_SUB, fg=BLUE)
    text(d, (175, 438), "straight arms · rigid body", F_SMALL, MUTED)
    return img


def ex_scapular_retraction(t):
    p = pulse(t)
    q = ping(t)
    img, d = base(
        "scapular retraction",
        "tucked front lever · squeeze shoulder blades · arms straight",
        ground=False,
    )
    bar_y = 100
    line(d, (290, bar_y), (455, bar_y), fill=(110, 120, 136), w=9)
    for x in (296, 450):
        dot(d, (x, bar_y), 8, (110, 120, 136))
    hand = (310, bar_y)
    fhand = (378, bar_y)
    # semi-tucked front lever position: horizontal torso, shoulder extended back,
    # knees pulled up to the chest; only a tiny up-down bob, arms stay in place
    dy = 5 * math.sin(2 * math.pi * t)
    arm_len = UPPER_ARM_LEN + FOREARM_LEN
    base_y = bar_y + math.sqrt(max(0.0, arm_len**2 - (370 - hand[0]) ** 2))
    sh = (370, base_y + dy)
    hip = add(sh, (-1, 0), TORSO_LEN)
    head = add(sh, (1, 0), HEAD_OFF)
    # far leg tucked, moves with the body
    fk = add(hip, (45, -39.7))
    fa = add(fk, (-52, 30))
    line(d, hip, fk, fill=GHOST, w=10)
    line(d, fk, fa, fill=GHOST, w=10)
    fu, _ = unit(fk, fa)
    draw_foot(d, fa, add(fa, fu, 9), color=GHOST, w=8)
    # lats / torso
    glow_seg(d, sh, hip, w=30, color=SOFT_RED)
    draw_torso(d, hip, sh, w=20)
    # near arm straight, hand fixed on the bar
    line(d, hand, sh, fill=ARM, w=12)
    dot(d, hand, 6, JOINT)
    dot(d, fhand, 5, GHOST)
    dot(d, (hand[0], bar_y - 8), 4.5, BODY)
    # tucked legs: knees up to the chest
    kn = add(hip, (50, -33))
    an = add(kn, (-54, 26))
    line(d, hip, kn, fill=LIMB, w=13)
    line(d, kn, an, fill=LIMB, w=13)
    nu, _ = unit(kn, an)
    draw_foot(d, an, add(an, nu, 10), w=9)
    draw_neck(d, sh, head, w=10)
    draw_head(d, head, r=HEAD_R)
    # scapula highlight pulsing as it retracts
    sc_c = (sh[0] - 30, sh[1] - 7)
    d.ellipse(
        [
            sc((sc_c[0] - 12 - 2 * p, sc_c[1] - 6)),
            sc((sc_c[0] + 12 + 2 * p, sc_c[1] + 6)),
        ],
        fill=SOFT_RED,
        outline=RED,
        width=int(2 * SS),
    )
    # inset: back view showing the shoulder blades moving toward the spine
    rrect(d, (492, 118, 654, 292), 10, WHITE, BORDER, 2)
    text(d, (573, 136), "shoulder blades · back view", F_SMALL, MUTED)
    rrect(d, (535, 152, 610, 258), 16, LIGHT, BORDER, 2)
    line(d, (572, 156), (572, 254), fill=BORDER, w=2)
    sep = 38 - 16 * q
    for s in (-1, 1):
        cx = 572 + s * sep / 2
        dot(d, (cx, 204), 10, SOFT_RED)
        d.ellipse(
            [sc((cx - 7, 190)), sc((cx + 7, 218))],
            fill=RED,
            outline=WHITE,
            width=int(2 * SS),
        )
    arrow(d, (524, 232), (572 - sep / 2 - 12, 232), color=RED, w=4, head=9, half=4)
    arrow(d, (620, 232), (572 + sep / 2 + 12, 232), color=RED, w=4, head=9, half=4)
    text(d, (573, 274), "squeeze in", F_SMALL, MUTED)
    tag(d, (315, 408), "tucked front lever · straight arms", font=F_TAG)
    text(d, (330, 438), "squeeze scapulae · no elbow bend", F_SMALL, MUTED)
    return img


def ex_bicep_curl_low_bar(t):
    u = ping(t)
    img, d = base(
        "low bar bicep curl",
        "narrow supinated grip · elbows forward + up · pull to nose",
    )
    bar_y = 250
    hand = (300, bar_y)
    line(d, (180, bar_y), (400, bar_y), fill=(110, 120, 136), w=9)
    line(d, (205, bar_y), (205, GROUND_Y), fill=GRAY, w=9)
    line(d, (375, bar_y), (375, GROUND_Y), fill=GHOST, w=7)
    feet = (500, GROUND_Y)
    body_len = THIGH_LEN + SHIN_LEN + TORSO_LEN
    arm_d = (UPPER_ARM_LEN + FOREARM_LEN) - 43 * u  # 110 -> 67 (~75 deg elbow)
    sh = circle_low(feet, hand, arm_d, body_len)
    uv, _ = unit(feet, sh)
    hip = add(feet, uv, THIGH_LEN + SHIN_LEN)
    knee = add(feet, uv, THIGH_LEN)
    draw_torso(d, hip, sh, w=20)
    line(d, hip, knee, fill=LIMB, w=13)
    line(d, knee, feet, fill=LIMB, w=13)
    draw_foot(d, feet, (feet[0] + 14, GROUND_Y), w=10)
    dot(d, knee, 5, JOINT)
    elbow = ik(sh, hand, UPPER_ARM_LEN, FOREARM_LEN, bend=1)
    glow_seg(d, sh, elbow, w=22, color=SOFT_RED)
    line(d, sh, elbow, fill=LIMB, w=12)
    line(d, elbow, hand, fill=LIMB, w=12)
    dot(d, elbow, 4.5, BLUE)
    dot(d, hand, 6, JOINT)
    hc = add(sh, uv, HEAD_OFF)
    draw_neck(d, sh, hc)
    draw_head(d, hc, r=HEAD_R)
    dashed(d, feet, add(sh, uv, 46), fill=BORDER, w=2)
    # arrow at elbow forward/up
    arrow(
        d,
        (elbow[0] - 8, elbow[1] + 8),
        (elbow[0] + 22, elbow[1] - 26),
        color=BLUE,
        w=3,
        head=9,
        half=5,
    )
    tag(d, (575, 110), "ascending resistance")
    tag(d, (120, 110), "supinated grip · hands inward")
    return img


def ex_quad_isometric_bilateral(t):
    p = pulse(t)
    img, d = base(
        "bilateral quad isometric",
        "kneeling · knees flexed · press shins into floor",
    )
    # high support close to the body: forearm vertical, elbow ~115 deg
    rrect(d, (390, 165, 410, GROUND_Y), 4, LIGHT, BORDER, 2)
    line(d, (345, 185), (420, 185), fill=(115, 125, 140), w=10)
    # kneeling figure: knees + shins on floor, thighs vertical, torso upright
    hip = (330, 351)
    sh = (330, 351 - TORSO_LEN)
    hc = (sh[0], sh[1] - HEAD_OFF)
    # far leg ghost
    gknee = add(add(hip, (9, 1)), (-8, 59.46))
    gankle = add(gknee, (-60, 0))
    line(d, add(hip, (9, 1)), gknee, fill=GHOST, w=12)
    line(d, gknee, gankle, fill=GHOST, w=12)
    draw_foot(d, gankle, add(gankle, (-18, 0)), color=GHOST, w=9)
    draw_torso(d, hip, sh, w=20)
    draw_neck(d, sh, hc, w=10)
    draw_head(d, hc, r=HEAD_R)
    # near leg, flexed 90 at the knee, shin on floor
    knee = (322, 410.5)
    ankle = (262, 410.5)
    glow_seg(d, hip, knee, w=26, color=SOFT_RED)
    line(d, hip, knee, fill=LIMB, w=13)
    line(d, knee, ankle, fill=LIMB, w=13)
    draw_foot(d, ankle, (244, 411), w=10)
    dot(d, knee, 5, JOINT)
    # support arm: hands on support, elbow ~115 deg
    hand = (365, 185)
    elbow = ik(sh, hand, UPPER_ARM_LEN, FOREARM_LEN, bend=1)
    line(d, sh, elbow, fill=LIMB, w=13)
    line(d, elbow, hand, fill=LIMB, w=13)
    dot(d, elbow, 5, JOINT)
    dot(d, hand, 6, JOINT)
    # attempt to extend knees = press shins/feet down into floor
    arrow(
        d,
        (282, 360),
        (282, 360 + 26 + 10 * p),
        color=RED,
        w=4,
        head=10,
        half=5,
    )
    tag(d, (140, 108), "kneel on both knees")
    tag(d, (520, 108), "hands on support")
    text(
        d,
        (330, 443),
        "knees stay bent · press shins down to extend them",
        F_SMALL,
        MUTED,
    )
    return img


def ex_quad_isometric_unilateral(t):
    p = pulse(t)
    img, d = base(
        "unilateral quad isometric",
        "stand on one leg · raise other leg against wall · push to extend",
    )
    wall_x = 460
    rrect(d, (wall_x, 88, wall_x + 26, GROUND_Y), 2, LIGHT, BORDER, 2)
    for y in range(98, GROUND_Y, 16):
        d.line(
            [sc((wall_x + 4, y + 8)), sc((wall_x + 20, y))],
            fill=BORDER,
            width=int(SS),
        )
    # standard proportions: torso 80, legs 60+60, arms 55+55
    hip = (405, 298)
    sh = (405, 298 - TORSO_LEN)
    hc = (sh[0], sh[1] - HEAD_OFF)
    draw_torso(d, hip, sh, w=20)
    draw_neck(d, sh, hc, w=10)
    draw_head(d, hc, r=HEAD_R)
    # standing leg straight down to the floor
    knee = (405, 358)
    ankle = (405, 418)
    line(d, hip, knee, fill=LIMB, w=13)
    line(d, knee, ankle, fill=LIMB, w=13)
    draw_foot(d, ankle, (429, 418), w=10)
    dot(d, knee, 5, JOINT)
    # working leg raised against the wall, knee flexed to an acute angle
    wknee = (447, 255)
    wankle = (460, 313.6)
    dot(d, (410, 300), 11, SOFT_RED)
    glow_seg(d, hip, wknee, w=26, color=SOFT_RED)
    line(d, hip, wknee, fill=LIMB, w=13)
    line(d, wknee, wankle, fill=LIMB, w=13)
    draw_foot(d, wankle, (wall_x, 303), w=10)
    dot(d, wknee, 5, JOINT)
    # balance arms
    draw_arm(d, sh, (330, 230), bend=-1, w=11, joint_color=BLUE)
    draw_arm(d, sh, (438, 245), bend=1, w=11, joint_color=BLUE)
    arrow(
        d,
        (404, 300),
        (456 + 3 * p, 200),
        color=RED,
        w=4,
        head=10,
        half=5,
    )
    tag(d, (150, 108), "stand on one leg")
    tag(d, (535, 108), "push leg into wall to extend")
    text(
        d,
        (330, 443),
        "standing · working leg raised · knee flexed acute",
        F_SMALL,
        MUTED,
    )
    return img


def ex_abductor_bilateral(t):
    p = pulse(t)
    img, d = base(
        "bilateral abductor isometric",
        "sit tall in narrow doorway · knees bent · push knees outward",
    )
    cx = 340
    # narrow doorway / uprights, knees press right against them
    rrect(d, (cx - 74, 140, cx - 56, GROUND_Y), 4, LIGHT, BORDER, 2)
    rrect(d, (cx + 56, 140, cx + 74, GROUND_Y), 4, LIGHT, BORDER, 2)
    # standard body proportions: torso 80, head r16, legs 60+60, arms 55+55
    hip = (cx, 405)
    sh = (cx, 405 - TORSO_LEN)
    hc = (sh[0], sh[1] - HEAD_OFF)
    draw_torso(d, hip, sh, w=20)
    draw_neck(d, sh, hc, w=10)
    draw_head(d, hc, r=HEAD_R)
    # hands on floor beside hips for support (no lean back)
    for s in (-1, 1):
        draw_arm(
            d,
            (cx + 14 * s, sh[1] + 6),
            (cx + 38 * s, 418),
            bend=1 if s < 0 else -1,
            w=11,
            color=GHOST,
            joint_color=GHOST,
        )
    # bent legs: knees pushed out against the frame
    for s in (-1, 1):
        h = (cx + 8 * s, 404)
        k = (cx + 47 * s, 404 - math.sqrt(THIGH_LEN**2 - 39**2))
        a = (cx + 40 * s, k[1] + math.sqrt(SHIN_LEN**2 - 7**2))
        # glute / abductor tension at the outer hip
        dot(d, (cx + 16 * s, 388), 11, SOFT_RED)
        glow_seg(d, h, k, w=22, color=SOFT_RED)
        line(d, h, k, fill=LIMB, w=13)
        line(d, k, a, fill=LIMB, w=13)
        draw_foot(d, a, (cx + 48 * s, 419), w=10)
        dot(d, k, 5, JOINT)
        arrow(
            d,
            (k[0] - 4 * s, k[1] - 20),
            (k[0] + 10 * s + 6 * s * p, k[1] - 20),
            color=RED,
            w=4,
            head=10,
            half=5,
        )
    dashed(d, (cx, 312), (cx, 412), fill=BORDER, w=2)
    tag(d, (140, 108), "torso upright")
    tag(d, (530, 108), "no leaning back")
    text(
        d,
        (cx, 443),
        "bend knees · squeeze knees outward into the frame",
        F_SMALL,
        MUTED,
    )
    return img


def ex_abductor_unilateral(t):
    p = pulse(t)
    img, d = base(
        "unilateral abductor isometric", "stand on one leg · push raised leg into wall"
    )
    wall_x = 430
    rrect(d, (wall_x, 88, wall_x + 26, GROUND_Y), 2, LIGHT, BORDER, 2)
    for y in range(98, GROUND_Y, 16):
        d.line(
            [sc((wall_x + 4, y + 8)), sc((wall_x + 20, y))], fill=BORDER, width=int(SS)
        )
    # standard body: torso 80, head r16, legs 60+60, arms 55+55; next to wall
    hip = (398, 298)
    sh = (hip[0], hip[1] - TORSO_LEN)
    hc = (sh[0], sh[1] - HEAD_OFF)
    draw_torso(d, hip, sh, w=20)
    draw_neck(d, sh, hc, w=10)
    draw_head(d, hc, r=HEAD_R)
    # standing leg straight down
    knee = (hip[0], hip[1] + THIGH_LEN)
    ankle = (knee[0], knee[1] + SHIN_LEN)
    line(d, hip, knee, fill=LIMB, w=13)
    line(d, knee, ankle, fill=LIMB, w=13)
    draw_foot(d, ankle, (ankle[0] + 24, ankle[1]), w=10)
    dot(d, knee, 5, JOINT)
    # arms out for balance
    draw_arm(d, sh, (298, 230), bend=-1, w=11, joint_color=BLUE)
    draw_arm(d, sh, (402, 328), bend=1, w=11, joint_color=BLUE)
    # raised working leg: foreshortened thigh (25% length) shows it going out
    # toward the viewer; shin stays vertical and the foot presses the wall
    wknee = (hip[0] + 0.25 * THIGH_LEN, hip[1])
    wankle = (wknee[0], wknee[1] + SHIN_LEN)
    dot(d, (hip[0] + 6, hip[1]), 12, SOFT_RED)
    glow_seg(d, hip, wknee, w=24, color=SOFT_RED)
    line(d, hip, wknee, fill=LIMB, w=13)
    line(d, wknee, wankle, fill=LIMB, w=13)
    draw_foot(d, wankle, (wall_x, wankle[1] + 2), w=10)
    dot(d, wknee, 5, JOINT)
    arrow(
        d,
        (345, 244),
        (428 + 2 * p, 244),
        color=RED,
        w=4,
        head=10,
        half=5,
    )
    tag(d, (140, 108), "one leg")
    tag(d, (540, 108), "push raised leg into wall")
    text(
        d,
        (340, 443),
        "hip flexed · thigh out · press into wall",
        F_SMALL,
        MUTED,
    )
    return img


def ex_nordic_curl(t):
    u = ping(t)
    img, d = base("nordic curl", "ankles anchored under couch · lower under control")
    # couch
    rrect(d, (48, 300, 186, GROUND_Y), 8, LIGHT, BORDER, 2)
    rrect(d, (48, 300, 186, 330), 8, (220, 225, 232), BORDER, 2)
    line(d, (176, 398), (208, 398), fill=GRAY, w=8)
    # anchors
    knee = (268, GROUND_Y)
    theta = math.radians(-84 + 72 * u)

    def at(L):
        return (knee[0] + L * math.cos(theta), knee[1] + L * math.sin(theta))

    hip, sh, hc = (
        at(THIGH_LEN),
        at(THIGH_LEN + TORSO_LEN),
        at(THIGH_LEN + TORSO_LEN + HEAD_OFF),
    )
    # shins to anchor
    anchor = (
        knee[0] - SHIN_LEN * math.cos(math.radians(15)),
        knee[1] - SHIN_LEN * math.sin(math.radians(15)),
    )
    line(d, knee, anchor, fill=LIMB, w=13)
    draw_foot(d, anchor, add(anchor, (-20, -3)), w=10)
    # ghost second leg
    line(d, add(knee, (8, 0)), add(anchor, (8, 0)), fill=GHOST, w=11)
    # hamstring glow
    glow_seg(d, hip, knee, w=24, color=SOFT_RED)
    draw_torso(d, hip, sh, w=20)
    line(d, hip, knee, fill=LIMB, w=14)
    # arms: along body → reach floor
    uv, _ = unit(hip, sh)
    hand_rest = add(sh, uv, -(UPPER_ARM_LEN + FOREARM_LEN))
    hand_floor = (505, GROUND_Y)
    wreach = smooth((u - 0.45) / 0.4)
    hand = lerp(hand_rest, hand_floor, wreach)
    conclude = ik(sh, hand, UPPER_ARM_LEN, FOREARM_LEN, bend=1)
    line(d, sh, conclude, fill=LIMB, w=10)
    line(d, conclude, hand, fill=LIMB, w=10)
    draw_neck(d, sh, hc)
    draw_head(d, hc, r=HEAD_R)
    tag(d, (130, 120), "anchored under couch")
    tag(d, (500, 120), "eccentric lower")
    arrow(d, (540, 240), (455, 330), color=BLUE, w=3, head=10, half=5)
    return img


def ex_nordic_isometric_unilateral(t):
    p = pulse(t)
    img, d = base(
        "unilateral nordic isometric",
        "one leg · body flat on ground in lengthened position · overcoming",
    )
    # couch with legs anchored underneath
    rrect(d, (48, 300, 186, GROUND_Y), 8, LIGHT, BORDER, 2)
    rrect(d, (48, 300, 186, 330), 8, (220, 225, 232), BORDER, 2)
    line(d, (176, 408), (208, 408), fill=GRAY, w=8)
    # prone figure lying flat along the floor, fully lengthened
    hip = (330, 407)
    sh = (hip[0] + TORSO_LEN, 407)
    hc = (sh[0] + HEAD_OFF - 2, 405)
    knee = (270, 411)
    ankle = (210, 409)
    # ghost non-working leg
    line(d, (326, 401), (266, 405), fill=GHOST, w=11)
    line(d, (266, 405), (206, 403), fill=GHOST, w=11)
    draw_foot(d, (206, 403), (188, 401), color=GHOST, w=9)
    # working leg on the floor, hamstring lengthened
    glow_seg(d, hip, knee, w=28, color=SOFT_RED)
    line(d, hip, knee, fill=LIMB, w=14)
    line(d, knee, ankle, fill=LIMB, w=13)
    draw_foot(d, ankle, (192, 407), w=10)
    dot(d, knee, 5, JOINT)
    # torso flat on ground
    draw_torso(d, hip, sh, w=20)
    # arms resting along the sides
    for off in (0, 8):
        line(
            d,
            (sh[0] - 4, sh[1] - 2 + off),
            (sh[0] - 59, sh[1] + 1 + off),
            fill=LIMB,
            w=9,
        )
        line(
            d,
            (sh[0] - 59, sh[1] + 1 + off),
            (sh[0] - 114, sh[1] + 4 + off),
            fill=LIMB,
            w=9,
        )
    draw_neck(d, sh, hc)
    draw_head(d, hc, r=HEAD_R)
    # attempt to flex the knee (pull heel toward hip) against the anchor
    arrow(d, (206, 382), (246 + 8 * p, 382), color=RED, w=4, head=10, half=5)
    # keep everything flat: dashed ground-level reference
    dashed(d, (200, 425), (500, 425), fill=BORDER, w=2)
    tag(d, (165, 120), "one leg · anchored under couch")
    tag(d, (540, 120), "overcoming isometric")
    text(
        d,
        (340, 443),
        "lengthened position · whole body lies flat on the ground",
        F_SMALL,
        MUTED,
    )
    return img


def ex_adductor_isometric(t):
    p = pulse(t)
    img, d = base(
        "adductor isometric · dip bars",
        "sit in front of the bars · hug legs around bars · squeeze in",
    )
    cx = 340
    # bars close together: knees wrap right around the posts
    for s in (-1, 1):
        bx = cx + s * 42
        rrect(d, (bx - 7, 140, bx + 7, GROUND_Y), 8, LIGHT, BORDER, 2)
    # standard body proportions: torso 80, head r16, legs 60+60, arms 55+55
    hip = (cx, 396)
    sh = (cx, 396 - TORSO_LEN)
    hc = (sh[0], sh[1] - HEAD_OFF)
    # ghost arms rest on the thighs
    for s in (-1, 1):
        draw_arm(
            d,
            (cx + 17 * s, sh[1] + 6),
            (cx + 50 * s, 362),
            bend=-1 if s < 0 else 1,
            w=11,
            color=GHOST,
            joint_color=GHOST,
        )
    draw_torso(d, hip, sh, w=20)
    draw_neck(d, sh, hc, w=10)
    draw_head(d, hc, r=HEAD_R)
    # same leg / knee / shin geometry as the pillow variation
    for s in (-1, 1):
        hip_j = (cx + 12 * s, 392)
        knee = (cx + 60 * s, 356)
        ankle = (cx + 66 * s, 416)
        # inner thigh / adductor tension
        dot(d, (cx + 36 * s, 376), 11, SOFT_RED)
        glow_seg(d, hip_j, knee, w=22, color=SOFT_RED)
        line(d, hip_j, knee, fill=LIMB, w=14)
        line(d, knee, ankle, fill=LIMB, w=14)
        draw_foot(d, ankle, (cx + 52 * s, GROUND_Y), w=10)
        dot(d, knee, 5, JOINT)
        # squeeze arrow inward toward the midline
        arrow(
            d,
            (cx + (92 - 4 * p) * s, 336),
            (cx + 60 * s, 336),
            color=RED,
            w=4,
            head=10,
            half=5,
        )
    tag(d, (cx, 100), "hug the bars with the legs")
    text(d, (cx, 443), "overcoming isometric adduction", F_SMALL, MUTED)
    return img


def ex_adductor_pillow(t):
    p = pulse(t)
    img, d = base(
        "adductor isometric · pillow",
        "simpler alternative · squeeze a pillow between the legs",
    )
    cx = 340
    # standard body proportions: torso 80, head r16, legs 60+60, arms 55+55
    hip = (cx, 396)
    sh = (cx, 396 - TORSO_LEN)
    hc = (sh[0], sh[1] - HEAD_OFF)
    draw_torso(d, hip, sh, w=20)
    draw_neck(d, sh, hc, w=10)
    draw_head(d, hc, r=HEAD_R)
    # ghost arms rest down by the pillow
    for s in (-1, 1):
        draw_arm(
            d,
            (cx + 17 * s, sh[1] + 6),
            (cx + 46 * s, 382),
            bend=-1 if s < 0 else 1,
            w=11,
            color=GHOST,
            joint_color=GHOST,
        )
    # pillow squeezed between the knees
    rrect(d, (282, 322, 398, 384), 16, (242, 244, 248), BORDER, 2)
    # legs / knees pressing the pillow
    for s in (-1, 1):
        hip_j = (cx + 12 * s, 392)
        knee = (cx + 60 * s, 356)
        ankle = (cx + 66 * s, 416)
        dot(d, (cx + 36 * s, 376), 11, SOFT_RED)
        glow_seg(d, hip_j, knee, w=22, color=SOFT_RED)
        line(d, hip_j, knee, fill=LIMB, w=14)
        line(d, knee, ankle, fill=LIMB, w=14)
        draw_foot(d, ankle, (cx + 52 * s, GROUND_Y), w=10)
        dot(d, knee, 5, JOINT)
        arrow(
            d,
            (cx + (92 - 4 * p) * s, 336),
            (cx + 60 * s, 336),
            color=RED,
            w=4,
            head=10,
            half=5,
        )
    tag(d, (cx, 100), "squeeze inward")
    text(d, (cx, 443), "more in the contracted position", F_SMALL, MUTED)
    return img


def _squat_points(u, pistol=False):
    """Consistent 60+60 legs, 80 torso, 55+55 arms; deep fold, torso stays upright."""
    if pistol:
        ankle = (380, 414)
        toe = (408, 418)
        hip_top, hip_bot = (380, 294), (349, 382)
        phi_top, phi_bot = 4.0, 16.0
    else:
        ankle = (370, 414)
        toe = (398, 418)
        hip_top, hip_bot = (370, 294), (339, 380)
        phi_top, phi_bot = 4.0, 16.0
    hip = lerp(hip_top, hip_bot, u)
    knee = ik(hip, ankle, THIGH_LEN, SHIN_LEN, bend=-1)
    phi = math.radians(phi_top + (phi_bot - phi_top) * u)
    up = (math.sin(phi), -math.cos(phi))
    sh = add(hip, up, TORSO_LEN)
    hc = add(sh, up, HEAD_OFF)
    hand = (sh[0] + 78, sh[1] + 10 + 4 * u)
    elbow = ik(sh, hand, UPPER_ARM_LEN, FOREARM_LEN, bend=1)
    out = {
        "ankle": ankle,
        "toe": toe,
        "hip": hip,
        "knee": knee,
        "sh": sh,
        "head": hc,
        "elbow": elbow,
        "hand": hand,
        "free_knee": None,
        "free_ankle": None,
        "free_toe": None,
    }
    if pistol:
        # non-working leg: hip gradually flexes from hanging down to horizontal
        theta = math.radians(68.0 * (1 - u))
        fdir = (math.cos(theta), math.sin(theta))
        fk = add(hip, fdir, THIGH_LEN)
        fa = add(fk, fdir, SHIN_LEN)
        out["free_knee"] = fk
        out["free_ankle"] = fa
        out["free_toe"] = (fa[0] + 18, fa[1] - 6)
    return out


def ex_squat(t):
    u = ping(t)
    img, d = base("squat", "easy for almost anyone · 100+ reps")
    p = _squat_points(u, pistol=False)
    glow_seg(d, p["hip"], p["knee"], w=24, color=SOFT_RED)
    line(d, p["hip"], p["knee"], fill=LIMB, w=14)
    line(d, p["knee"], p["ankle"], fill=LIMB, w=14)
    draw_foot(d, p["ankle"], p["toe"], w=10)
    draw_torso(d, p["hip"], p["sh"], w=20)
    draw_neck(d, p["sh"], p["head"], w=10)
    draw_head(d, p["head"], r=HEAD_R)
    line(d, p["sh"], p["elbow"], fill=LIMB, w=11)
    line(d, p["elbow"], p["hand"], fill=LIMB, w=11)
    dot(d, p["knee"], 5, JOINT)
    dot(d, p["hip"], 5, JOINT)
    tag(d, (130, 108), "bodyweight")
    tag(d, (540, 108), "deep knee bend")
    return img


def ex_pistol_squat(t):
    u = ping(t)
    img, d = base("pistol squat", "quads + adductors + abductors · one leg")
    p = _squat_points(u, pistol=True)
    # free leg swings forward gradually as the hip flexes
    line(d, p["hip"], p["free_knee"], fill=LIMB, w=14)
    line(d, p["free_knee"], p["free_ankle"], fill=LIMB, w=14)
    draw_foot(d, p["free_ankle"], p["free_toe"], w=10)
    dot(d, p["free_knee"], 5, JOINT)
    glow_seg(d, p["hip"], p["knee"], w=24, color=SOFT_RED)
    line(d, p["hip"], p["knee"], fill=LIMB, w=14)
    line(d, p["knee"], p["ankle"], fill=LIMB, w=14)
    draw_foot(d, p["ankle"], p["toe"], w=10)
    draw_torso(d, p["hip"], p["sh"], w=20)
    draw_neck(d, p["sh"], p["head"], w=10)
    draw_head(d, p["head"], r=HEAD_R)
    line(d, p["sh"], p["elbow"], fill=LIMB, w=11)
    line(d, p["elbow"], p["hand"], fill=LIMB, w=11)
    dot(d, p["knee"], 5, JOINT)
    dot(d, p["hip"], 5, JOINT)
    tag(d, (120, 108), "one leg")
    tag(d, (530, 108), "other hip flexes gradually")
    return img


SCENES = [
    ("push-up", ex_pushup, 22, 70),
    ("push-up-beginner", ex_pushup_beginner, 22, 70),
    ("chest-push-up", ex_pushup_chest, 22, 70),
    ("regular-dips", ex_dips, 24, 80),
    ("tricep-extension", ex_tricep_extension, 22, 70),
    ("tricep-extension-unilateral", ex_tricep_extension_unilateral, 22, 70),
    ("side-delt-bilateral", ex_side_delt_bilateral, 14, 110),
    ("side-delt-unilateral", ex_side_delt_unilateral, 14, 110),
    ("pull-up", ex_pullup, 22, 80),
    ("pull-up-negative", ex_pullup_negative, 18, 90),
    ("inverted-row", ex_inverted_row, 22, 70),
    ("front-lever-progression", ex_front_lever_progression, 32, 115),
    ("front-lever-pull-up", ex_front_lever_pullup, 20, 80),
    ("front-lever-raise", ex_front_lever_raise, 22, 75),
    ("scapular-retraction", ex_scapular_retraction, 14, 110),
    ("bicep-curl-low-bar", ex_bicep_curl_low_bar, 22, 70),
    ("quad-isometric-bilateral", ex_quad_isometric_bilateral, 14, 110),
    ("quad-isometric-unilateral", ex_quad_isometric_unilateral, 14, 110),
    ("abductor-isometric-bilateral", ex_abductor_bilateral, 14, 110),
    ("abductor-isometric-unilateral", ex_abductor_unilateral, 14, 110),
    ("nordic-curl", ex_nordic_curl, 24, 85),
    ("nordic-isometric-unilateral", ex_nordic_isometric_unilateral, 14, 110),
    ("adductor-isometric-dip-bars", ex_adductor_isometric, 14, 110),
    ("adductor-isometric-pillow", ex_adductor_pillow, 14, 110),
    ("squat", ex_squat, 24, 70),
    ("pistol-squat", ex_pistol_squat, 24, 75),
]


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, fn, nframes, dur in SCENES:
        frames = []
        for i in range(nframes):
            t = i / nframes
            img = fn(t)
            if isinstance(img, tuple):
                img = img[0]
            frames.append(
                img.resize((W, H), Image.LANCZOS).quantize(
                    colors=96, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE
                )
            )
        path = os.path.join(OUT, f"{name}.gif")
        frames[0].save(
            path,
            save_all=True,
            append_images=frames[1:],
            duration=dur,
            loop=0,
            optimize=True,
            disposal=2,
        )
        print(f"wrote {path} ({os.path.getsize(path) // 1024} KB)")


if __name__ == "__main__":
    main()

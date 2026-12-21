from lib import *

VIC = GOLD            # Viccei (gold rim)
LAT = "#c9b48a"       # Latif, the inside man (pale tan)
POL = "#8fb3e0"       # police (pale blue)
GRD = "#7d8494"       # guards / staff (grey)
BLOOD = "#b3241c"
FERRARI = "#b8231b"

def beat(ctx, i):
    t, a, d = ctx.ph(i)
    if a > 0: ctx.layer(a)
    return t, a, d
def panel(c, cx, cy, w, h, a=1.0):
    c.drawRoundRect(skia.Rect.MakeXYWH(cx - w / 2, cy - h / 2, w, h), 20, 20, fill("#0d1016", .92 * a))
    c.drawRoundRect(skia.Rect.MakeXYWH(cx - w / 2, cy - h / 2, w, h), 20, 20, stroke("#2e3446", 4, a))
def step_head(c, cx, n, s, t, y=110):
    label(c, f"STEP {n}", cx, y, 30, seg(t, .05, .8))
    text(c, s, cx, y + 100, 80, "disp", WHITE, ap(t, .15))
def date_card(c, x, y, top, big, a=1.0, w=520):
    panel(c, x, y, w, 210, a)
    label(c, top, x, y - 45, 26, 1, GOLD, a)
    text(c, big, x, y + 55, 70, "disp", WHITE, a)

# ------------------------------------------------------------------ copied from 013 / 012 (reusable)
def scribble(c, x, y, w, a=1.0, color="#1f2a5a", seed=1, size=1.0):
    rnd = random.Random(seed); P = skia.Path(); P.moveTo(x, y); n = 14
    for k in range(1, n + 1):
        xx = x + w * k / n; yy = y + rnd.uniform(-18, 14) * size
        P.quadTo(xx - w / n * .5, y + rnd.uniform(-28, 22) * size, xx, yy)
    c.drawPath(P, stroke(color, 2.6 * size, a))

def doc(c, x, y, w, rot=0, a=1.0, head="NOTE", lines=(), p=1.0, sig=1.0, tag="RECONSTRUCTION", seal=False, hsize=.075, lsize=.042):
    h = w * 1.2; card(c, x, y, w, h, rot=rot, a=a, color="#efe6cc", r=3)
    text(c, head, w / 2, h * .12, w * hsize, "serifb", "#2a2216", a, spacing=w * .006)
    c.drawLine(w * .1, h * .16, w * .9, h * .16, stroke("#5a4320", 2, a))
    for i, l in enumerate(lines): typed(c, l, w * .1, h * (.27 + i * .08), w * lsize, clamp(p * len(lines) - i), "type", "#1d1a14", a)
    if sig > 0:
        c.save(); c.clipRect(skia.Rect.MakeXYWH(w * .45, h * .7, w * .5 * eo(sig), h * .2)); scribble(c, w * .5, h * .8, w * .38, a=a, seed=11, size=w / 700); c.restore()
    if seal: c.drawCircle(w * .2, h * .82, w * .07, fill("#8e1f18", .85 * a))
    if tag: text(c, tag, w * .06, h - w * .03, max(10, w * .022), "sansb", "#8c7d60", a, align="l", spacing=2)
    c.restore()

def nametag(c, s, x, y, size, a=1.0, rot=0, color=PAPER, ink=INK, strike=0.0):
    if a <= 0: return
    w = tw(s, "typeb", size) + size * 1.2; h = size * 1.7
    c.save(); c.translate(x, y); c.rotate(rot)
    c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2 + 5, -h / 2 + 8, w, h), 6, 6, fill("#000000", .45 * a, 8))
    c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), 6, 6, fill(color, a))
    text(c, s, 0, size * .35, size, "typeb", ink, a)
    if strike > 0: c.drawLine(-w / 2 + 10, 0, -w / 2 + 10 + (w - 20) * eo(strike), 0, stroke(RED, size * .14, a))
    c.restore()

def bench(c, cx, base, w=1400, a=1.0, lab="COURT"):
    h = w * .26
    c.drawRect(skia.Rect.MakeXYWH(cx - w / 2, base - h, w, h), fill("#3a2618", a))
    c.drawRect(skia.Rect.MakeXYWH(cx - w / 2 - 20, base - h - 18, w + 40, 24), fill("#5a3c22", a))
    for k in range(5): c.drawRect(skia.Rect.MakeXYWH(cx - w / 2 + 40 + k * (w - 80) / 5, base - h + 40, (w - 80) / 5 - 30, h - 70), stroke("#24170e", 6, a, cap=False))
    text(c, lab, cx, base - h * .45, w * .03, "serifb", GOLD, a, spacing=w * .006)

def gavel(c, x, y, s, a=1.0, rot=-20):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.drawRect(skia.Rect.MakeXYWH(-8, -10, 16, 170), fill("#6b4a2b", a))
    c.drawRoundRect(skia.Rect.MakeXYWH(-60, -50, 120, 50), 10, 10, fill("#8a5e34", a)); c.drawRect(skia.Rect.MakeXYWH(-46, -50, 10, 50), fill(GOLD, a))
    c.drawRect(skia.Rect.MakeXYWH(36, -50, 10, 50), fill(GOLD, a)); c.restore()

def magnifier(c, x, y, r, a=1.0):
    c.drawCircle(x, y, r, fill("#ffffff", .06 * a)); c.drawCircle(x, y, r, stroke("#c9cfdb", r * .1, a))
    c.drawLine(x + r * .72, y + r * .72, x + r * 1.5, y + r * 1.5, stroke("#6b4a2b", r * .18, a))

def bars(c, x0, y0, w, h, a=1.0, n=7, color="#2a2e3a"):
    for i in range(n): c.drawRect(skia.Rect.MakeXYWH(x0 + (i + .5) * w / n - 12, y0, 24, h), fill(color, a))
    c.drawRect(skia.Rect.MakeXYWH(x0, y0 + h * .2, w, 18), fill(color, a)); c.drawRect(skia.Rect.MakeXYWH(x0, y0 + h * .8, w, 18), fill(color, a))

def cop(c, x, y, s, a=1.0, rim=POL, color="#07080b", badge=True, patch=False):
    """Bust in a peaked cap (police officer, or a security guard with patch=True)."""
    if a <= 0: return
    figure(c, x, y, s, color=color, a=a, hat=False, rim=rim)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawOval(skia.Rect.MakeLTRB(-70, -318, 70, -274), fill(color, a))
    c.drawRect(skia.Rect.MakeLTRB(-54, -298, 54, -262), fill(color, a))
    V = skia.Path(); V.moveTo(-56, -266); V.cubicTo(-30, -246, 40, -244, 64, -258); V.lineTo(54, -270); V.lineTo(-54, -272); V.close()
    c.drawPath(V, fill("#1a1d26", a))
    if rim: c.drawOval(skia.Rect.MakeLTRB(-70, -318, 70, -274), stroke(rim, 2.5, a * .8)); c.drawRect(skia.Rect.MakeLTRB(-54, -282, 54, -270), fill(rim, a * .3))
    if badge and not patch:
        c.drawCircle(-70, -110, 16, fill("#c9cfdb", a * .8))
    if patch:
        c.drawRoundRect(skia.Rect.MakeXYWH(-128, -118, 44, 54), 8, 8, fill("#c9cfdb", a * .7))
        c.drawRect(skia.Rect.MakeXYWH(-120, -100, 28, 6), fill("#2a2e3a", a))
    c.restore()

# ------------------------------------------------------------------ new for 014: the vault
def man(c, x, y, s, a=1.0, rim=VIC, tie=True, glasses=False):
    """Bareheaded bust in a suit (silhouette). Viccei = gold rim, Latif = tan rim with glasses."""
    if a <= 0: return
    figure(c, x, y, s, a=a, hat=False, rim=rim)
    c.save(); c.translate(x, y); c.scale(s, s)
    if tie:
        P = skia.Path(); P.moveTo(-30, -160); P.lineTo(0, -110); P.lineTo(30, -160); c.drawPath(P, stroke(rim or "#3a4152", 3, a * .7))
        T = skia.Path(); T.moveTo(-8, -150); T.lineTo(8, -150); T.lineTo(12, -70); T.lineTo(0, -55); T.lineTo(-12, -70); T.close(); c.drawPath(T, fill("#1a1d26", a))
    if glasses:
        for k in (-22, 22): c.drawCircle(k, -236, 14, stroke(rim, 3, a * .9))
        c.drawLine(-8, -236, 8, -236, stroke(rim, 3, a * .9))
    c.restore()

def vault_room(c, W, H, a=1.0, opened=0, t=0.0, seed=1, gems=False, floor=True):
    """Underground vault: a full wall of safe-deposit boxes over a dark floor."""
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#0c0e13", a))
    cols = int(W / 96) + 1; rows = 6 if W > H else 9
    deposit_wall(c, (W - cols * 96) / 2, 60, cols, rows, 96, 92, a=a, opened=opened, seed=seed, gems=gems, t=t)
    if floor:
        fy = 60 + rows * 92 + 10
        sh = skia.GradientShader.MakeLinear(points=[(0, fy), (0, H)], colors=[col("#2a2620", a), col("#0e0d0b", a)])
        c.drawRect(skia.Rect.MakeLTRB(0, fy, W, H), skia.Paint(Shader=sh))
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#ffcf7a", .05 * a, 200))

def jewel_case(c, x, y, s, a=1.0, rot=0, open_=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.drawRoundRect(skia.Rect.MakeXYWH(-40, -18, 80, 36), 6, 6, fill("#3a1830", a))
    c.drawRoundRect(skia.Rect.MakeXYWH(-34, -12, 68, 22), 4, 4, fill("#1a0a14", a))
    if open_ > 0:
        c.save(); c.translate(0, -18); c.rotate(-110 * open_)
        c.drawRoundRect(skia.Rect.MakeXYWH(-40, -30, 80, 30), 6, 6, fill("#4a2240", a)); c.restore()
    c.restore()

def floor_mess(c, cx, y, w, t, a=1.0, seed=4, n=18):
    """Vault floor after the raid: papers, torn envelopes, empty jewellery cases, pulled-out box trays."""
    rnd = random.Random(seed)
    for i in range(n):
        x = cx + rnd.uniform(-w / 2, w / 2); yy = y + rnd.uniform(20, 300); r = rnd.uniform(-35, 35)
        c.save(); c.translate(x, yy); c.rotate(r)
        if i % 3 == 0: envelope(c, 0, 0, 130, a=a * .85, seal=False)
        else: c.drawRect(skia.Rect.MakeXYWH(-60, -40, 120, 80), fill(PAPER, a * .7))
        c.restore()
    for i in range(7):
        x = cx + rnd.uniform(-w / 2.3, w / 2.3); yy = y + rnd.uniform(60, 260)
        c.drawRect(skia.Rect.MakeXYWH(x - 80, yy - 26, 160, 52), fill("#4a505e", a)); c.drawRect(skia.Rect.MakeXYWH(x - 70, yy - 18, 140, 24), fill("#0a0b0e", a))
    for i in range(6):
        jewel_case(c, cx + rnd.uniform(-w / 2.2, w / 2.2), y + rnd.uniform(40, 280), 1.1, a, rot=rnd.uniform(-40, 40))

def blood_print(c, x, y, r, p=1.0, a=1.0, glow=0.0):
    """A small smear of blood with a fingerprint whorl in it."""
    if a <= 0: return
    if glow > 0: c.drawCircle(x, y, r * 2.2, fill(BLOOD, .25 * a * glow, r))
    P = skia.Path(); P.moveTo(x - r * 1.2, y + r * .3)
    P.cubicTo(x - r * 1.1, y - r * 1.1, x + r * .9, y - r * 1.3, x + r * 1.3, y - r * .1)
    P.cubicTo(x + r * 1.6, y + r * .9, x - r * .2, y + r * 1.4, x - r * 1.2, y + r * .3)
    c.drawPath(P, fill("#6e1510", a * .55 * clamp(p * 2)))
    thumbprint(c, x, y, r, a=a, p=p, color=BLOOD)

def closed_sign(c, x, y, w, rot=0, a=1.0, swing=0.0):
    h = w * .62
    c.save(); c.translate(x, y); c.rotate(rot + math.sin(swing * 6) * 4 * (1 - clamp(swing)))
    c.drawLine(-w * .3, -h / 2, 0, -h / 2 - 50, stroke("#c9cfdb", 4, a)); c.drawLine(w * .3, -h / 2, 0, -h / 2 - 50, stroke("#c9cfdb", 4, a))
    c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2 + 6, -h / 2 + 10, w, h), 10, 10, fill("#000000", .5 * a, 12))
    c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), 10, 10, fill("#efe6cc", a))
    c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2 + 12, -h / 2 + 12, w - 24, h - 24), 6, 6, stroke("#8e1f18", 4, a))
    text(c, "CLOSED", 0, -h * .05, w * .2, "sansb", "#8e1f18", a, spacing=w * .02)
    text(c, "OPEN AGAIN TOMORROW", 0, h * .2, w * .065, "sansb", "#2a2216", a, spacing=3)
    text(c, "ILLUSTRATION", 0, h * .4, max(10, w * .03), "sansb", "#8c7d60", a, spacing=2)
    c.restore()

def pistol(c, x, y, s, rot=0, a=1.0, color="#1a1d26", rim="#5a6078"):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    P = skia.Path(); P.moveTo(-60, -20); P.lineTo(90, -20); P.lineTo(90, 4); P.lineTo(-10, 4); P.lineTo(-24, 70); P.lineTo(-58, 66); P.lineTo(-44, 4); P.lineTo(-60, 4); P.close()
    c.drawPath(P, fill(color, a)); c.drawPath(P, stroke(rim, 2.5, a))
    c.restore()

def handcuffs(c, x, y, s, a=1.0, rot=0, color="#c9cfdb"):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    for k in (-1, 1):
        c.drawCircle(k * 70, 0, 42, stroke(color, 12, a)); c.drawRect(skia.Rect.MakeXYWH(k * 70 - 14, -58, 28, 22), fill(color, a))
    for j in range(3): c.drawOval(skia.Rect.MakeXYWH(-28 + j * 18, -50, 20, 12), stroke(color, 5, a))
    c.restore()

def drill(c, x, y, s, rot=0, a=1.0, spark=0.0, t=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.drawRoundRect(skia.Rect.MakeXYWH(-120, -40, 170, 80), 18, 18, fill("#c79a2e", a))
    c.drawRoundRect(skia.Rect.MakeXYWH(-90, 30, 50, 110), 12, 12, fill("#2a2e3a", a))
    c.drawRect(skia.Rect.MakeXYWH(50, -14, 40, 28), fill("#3a4152", a)); c.drawRect(skia.Rect.MakeXYWH(90, -5, 90, 10), fill("#c9cfdb", a))
    if spark > 0:
        rnd = random.Random(int(t * 20))
        for k in range(14):
            an = rnd.uniform(-1.2, 1.2); L = rnd.uniform(20, 90)
            c.drawLine(185, 0, 185 + math.cos(an) * L, math.sin(an) * L, stroke("#ffd36b", 3, a * spark * rnd.uniform(.4, 1)))
    c.restore()

def holdall(c, x, y, w, a=1.0, rot=0, color="#14161c", fullness=1.0):
    h = w * (.42 + .1 * fullness)
    c.save(); c.translate(x, y); c.rotate(rot)
    c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2, -h, w, h), h * .4, h * .4, fill(color, a)); c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2, -h, w, h), h * .4, h * .4, stroke("#3a4152", 3, a))
    P = skia.Path(); P.moveTo(-w * .25, -h); P.cubicTo(-w * .25, -h - w * .25, w * .25, -h - w * .25, w * .25, -h); c.drawPath(P, stroke("#3a4152", w * .03, a))
    c.drawLine(-w * .4, -h * .9, w * .4, -h * .9, stroke("#5a6078", 3, a))
    c.restore()

def gold_bar(c, x, y, w, a=1.0, rot=0, shine=0.0):
    h = w * .38
    c.save(); c.translate(x, y); c.rotate(rot)
    P = skia.Path(); P.moveTo(-w / 2, h / 2); P.lineTo(w / 2, h / 2); P.lineTo(w * .4, -h / 2); P.lineTo(-w * .4, -h / 2); P.close()
    sh = skia.GradientShader.MakeLinear(points=[(0, -h / 2), (0, h / 2)], colors=[col("#ffe39a", a), col("#b8862e", a)])
    c.drawPath(P, skia.Paint(Shader=sh, AntiAlias=True)); c.drawPath(P, stroke("#7a5a1e", 2, a))
    if shine > 0: sparkle(c, w * .25, -h * .3, w * .15, a * shine)
    c.restore()

def bundle(c, x, y, w, a=1.0, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot)
    for k in range(4): banknote(c, 0, -k * 6, w, a=a, txt="50", color="#b9a98a")
    c.drawRect(skia.Rect.MakeXYWH(-w * .06, -w * .26, w * .12, w * .5), fill("#e9e2c8", a))
    c.restore()

def sports_car(c, x, y, s, a=1.0, color=FERRARI, lights=0.0, smash=0.0):
    """Low wedge-shaped 1980s sports car, side view, with side strakes. (x, y) = road under the centre."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawOval(skia.Rect.MakeXYWH(-250, -12, 500, 24), fill("#000000", .5 * a, 10))
    P = skia.Path(); P.moveTo(-250, -30); P.lineTo(-245, -78); P.lineTo(-150, -92); P.lineTo(-60, -140); P.lineTo(60, -142); P.lineTo(140, -98)
    P.lineTo(250, -80); P.lineTo(258, -40); P.lineTo(250, -18); P.lineTo(-245, -18); P.close()
    sh = skia.GradientShader.MakeLinear(points=[(0, -142), (0, -18)], colors=[col(color, a), col("#5a0e0a", a)])
    c.drawPath(P, skia.Paint(Shader=sh, AntiAlias=True)); c.drawPath(P, stroke("#ff6a5a", 2, a * .5))
    G = skia.Path(); G.moveTo(-40, -132); G.lineTo(54, -134); G.lineTo(120, -98); G.lineTo(-110, -96); G.close()
    c.drawPath(G, fill("#1a2232", a))
    if smash > 0:
        for k in range(7):
            an = k / 7 * math.pi * 2; c.drawLine(10, -116, 10 + math.cos(an) * 60 * smash, -116 + math.sin(an) * 22 * smash, stroke("#e9eef7", 2, a))
    for k in range(5): c.drawLine(-110 + k * 14, -70 - k * 0, 30, -70 + k * 9, stroke("#3a0806", 5, a))
    for k in (-160, 165):
        c.drawCircle(k, -22, 40, fill("#050608", a)); c.drawCircle(k, -22, 20, fill("#5a6078", a)); c.drawCircle(k, -22, 8, fill("#050608", a))
    if lights > 0:
        c.drawCircle(252, -58, 36, fill("#ffe2a0", .4 * a * lights, 16)); c.drawCircle(-246, -58, 9, fill("#ff3b30", a * lights))
    c.restore()

def police_car(c, x, y, s, a=1.0, t=0.0, flip=False):
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    car(c, 0, 0, 1, a=a, color="#d9dde6", lights=.6)
    c.drawRect(skia.Rect.MakeXYWH(-200, -50, 405, 16), fill("#2f5fb0", a))
    on = (math.sin(t * 9) > 0)
    c.drawRect(skia.Rect.MakeXYWH(-30, -130, 60, 16), fill("#2f6fff" if on else "#1a2a55", a))
    if on: c.drawCircle(0, -124, 60, fill("#2f6fff", .35 * a, 24))
    c.restore()

def dept_store(c, cx, base, w, a=1.0, lit=.7):
    """Grand Edwardian department-store facade (generic, no name): domes and rows of lit windows."""
    h = w * .42
    c.drawRect(skia.Rect.MakeXYWH(cx - w / 2, base - h, w, h), fill("#3a2a22", a))
    for r in range(4):
        for k in range(14):
            x = cx - w / 2 + 30 + k * (w - 60) / 14; y = base - h + 40 + r * h * .22
            c.drawRect(skia.Rect.MakeXYWH(x, y, (w - 60) / 14 - 18, h * .14), fill("#ffcf7a", a * lit * (.5 + .5 * ((k * 7 + r * 3) % 5 > 1))))
    for k in (-.5, 0, .5):
        dx = cx + k * w * .8
        c.drawArc(skia.Rect.MakeXYWH(dx - w * .06, base - h - w * .07, w * .12, w * .14), 180, 180, True, fill("#4a3a2e", a))
        c.drawRect(skia.Rect.MakeXYWH(dx - 3, base - h - w * .1, 6, w * .04), fill("#4a3a2e", a))
    c.drawRect(skia.Rect.MakeXYWH(cx - w / 2 - 10, base - 12, w + 20, 12), fill("#5a4a3e", a))

def deposit_front(c, cx, base, w=820, a=1.0, door_open=0.0, sign_p=0.0, lit=.5):
    storefront(c, cx, base, w=w, h=w * .7, sign="SAFE DEPOSIT CENTRE", a=a, lit=lit, door_open=door_open, sub="KNIGHTSBRIDGE · ILLUSTRATION")
    if sign_p > 0: closed_sign(c, cx, base - w * .7 * .32, w * .18, a=a * clamp(sign_p * 3), swing=sign_p)

def italy(c, x, y, s, a=1.0, color="#2a3044", rim=GOLD):
    """Very simplified boot of Italy outline."""
    P = skia.Path(); pts = [(-60, -260), (40, -250), (70, -170), (40, -120), (90, -40), (170, 40), (200, 120), (170, 140), (150, 100),
                            (110, 90), (120, 170), (90, 220), (60, 160), (40, 60), (-20, -30), (-80, -110), (-110, -200)]
    P.moveTo(x + pts[0][0] * s, y + pts[0][1] * s)
    for px, py in pts[1:]: P.lineTo(x + px * s, y + py * s)
    P.close(); c.drawPath(P, fill(color, a)); c.drawPath(P, stroke(rim, 3, a * .7))

def island(c, x, y, w, a=1.0):
    P = skia.Path(); P.moveTo(x - w / 2, y)
    P.cubicTo(x - w * .45, y - w * .25, x - w * .1, y - w * .3, x + w * .1, y - w * .22)
    P.cubicTo(x + w * .4, y - w * .3, x + w * .52, y - w * .1, x + w / 2, y)
    P.cubicTo(x + w * .3, y + w * .2, x - w * .3, y + w * .2, x - w / 2, y); P.close()
    c.drawPath(P, fill("#232a3a", a)); c.drawPath(P, stroke(GOLD, 3, a * .6))

def walls(c, cx, base, w, a=1.0):
    """Prison wall with a gate and two towers."""
    c.drawRect(skia.Rect.MakeXYWH(cx - w / 2, base - w * .18, w, w * .18), fill("#2e2a26", a))
    for k in (-1, 1):
        tx = cx + k * w * .42; c.drawRect(skia.Rect.MakeXYWH(tx - w * .04, base - w * .3, w * .08, w * .3), fill("#3a342e", a))
        c.drawRect(skia.Rect.MakeXYWH(tx - w * .055, base - w * .32, w * .11, w * .03), fill("#4a423a", a))
    c.drawRect(skia.Rect.MakeXYWH(cx - w * .07, base - w * .13, w * .14, w * .13), fill("#12100e", a))

def counter(c, v, x, y, size, a=1.0, color=GOLD, prefix="$", suffix=""):
    text(c, f"{prefix}{int(round(v)):,}{suffix}", x, y, size, "disp", color, a)

def london_map(c, cx, cy, s, a=1.0, t=0.0):
    """Schematic London: a winding Thames and a grid of streets."""
    for k in range(-6, 7):
        c.drawLine(cx + k * 120 * s, cy - 400 * s, cx + k * 120 * s + 60 * s, cy + 400 * s, stroke("#ffffff", 1.5, .06 * a))
    for j in range(-4, 5):
        c.drawLine(cx - 900 * s, cy + j * 100 * s, cx + 900 * s, cy + j * 100 * s - 40 * s, stroke("#ffffff", 1.5, .06 * a))
    P = skia.Path(); P.moveTo(cx - 900 * s, cy + 200 * s)
    P.cubicTo(cx - 500 * s, cy + 320 * s, cx - 300 * s, cy + 60 * s, cx, cy + 180 * s)
    P.cubicTo(cx + 300 * s, cy + 300 * s, cx + 500 * s, cy + 80 * s, cx + 900 * s, cy + 160 * s)
    c.drawPath(P, stroke("#2c3a5a", 40 * s, a)); c.drawPath(P, stroke("#3a4a6a", 4, a))

# ================================================================== scenes
def sc_cold(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#1a2030", .6))
        dept_store(c, cx + 520, H * .72, 900, lit=.4)
        deposit_front(c, cx - 380, H * .82, 700, lit=.25)
        c.drawRect(skia.Rect.MakeLTRB(0, H * .82, W, H), fill("#14161c"))
        label(c, "SUNDAY 12 JULY 1987 · LONDON", 110, 120, 30, seg(t, .2, 1.6), align="l")
        text(c, "Cheval Place, Knightsbridge", 110, 210, 54, "serifb", WHITE, ap(t, d * .45), align="l")
        text(c, "round the corner from Harrods", cx + 520, H * .72 - 470, 32, "serif", WHITE, ap(t, d * .7) * .8)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        q = eio(seg(t, 0, d * .7))
        c.save(); c.translate(0, -q * H * .55)
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H * .5), fill("#1a2030"))
        deposit_front(c, cx, H * .5, 700, lit=.3)
        c.drawRect(skia.Rect.MakeLTRB(0, H * .5, W, H * 1.6), fill("#0c0e13"))
        c.drawLine(0, H * .5, W, H * .5, stroke("#3a4152", 6))
        c.save(); c.translate(0, H * .62); vault_room(c, W, H * .9, opened=60, seed=3); c.restore()
        c.restore()
        text(c, "BELOW THE STREET", cx, 130, 70, "disp", WHITE, ap(t, d * .5))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        vault_room(c, W, H, opened=70, t=t, seed=3)
        floor_mess(c, cx, H * .62, 1800, t)
        handcuffs(c, cx + 600, H * .87, .9, a=ap(t, d * .7), rot=-12)
        label(c, "STEEL BOXES HANGING OPEN", cx, 50, 28, seg(t, .1, 1.3))
        text(c, "papers · empty jewellery cases · torn envelopes", cx, H - 50, 40, "serif", WHITE, ap(t, d * .35))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        vault_room(c, W, H, opened=70, seed=3, a=.5)
        floor_mess(c, cx, H * .62, 1800, 0, a=.6)
        person(c, cx - 600 + t * 30, H - 30, 380, rim=POL, step=t * .7)
        z = eo(seg(t, d * .35, d * .75))
        c.drawCircle(cx + 260, cy + 40, 330 * z, fill("#000000", .55 * z, 30))
        blood_print(c, cx + 260, cy + 40, 150 * z + 1, p=seg(t, d * .4, d * .95), a=z, glow=z)
        magnifier(c, cx + 260, cy + 40, 230, a=z * .9)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        blood_print(c, cx, cy - 60, 200, p=1, glow=.6 + .4 * math.sin(t * 2))
        text(c, "WHOSE BLOOD?", cx, 160, 96, "disp", WHITE, ap(t, d * .15))
        text(c, "And how did they get in, in broad daylight?", cx, H - 120, 50, "serifb", GOLD, ap(t, d * .55))
        c.restore()

def sc_title(ctx):
    c, cx, cy, t = ctx.c, ctx.cx, ctx.cy, ctx.t
    c.drawCircle(cx, cy - 20, 420, fill(BLOOD, .06, 120))
    blood_print(c, cx, cy - 290, 80, p=seg(t, 0, 1.0), a=ap(t, 0, .5))
    label(c, "CASE CLOSED FILES  ·  NO. 014", cx, cy - 170, 26, seg(t, .1, .7))
    text(c, "THE VAULT", cx, cy - 20 + (1 - ap(t, .2, .6)) * 30, 128, "disp", WHITE, ap(t, .2, .6), spacing=4)
    text(c, "ON CHEVAL PLACE", cx, cy + 130 + (1 - ap(t, .5, .6)) * 30, 120, "disp", GOLD, ap(t, .5, .6), spacing=4)
    text(c, "A true story · London, 1987", cx, cy + 240, 34, "serif", WHITE, ap(t, 1.0) * .8)

def sc_vault(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        vault_door(c, cx, cy + 40, 340, open=seg(t, d * .3, d * .95), rot=t * 10, inside=lambda cc: deposit_wall(cc, cx - 420, cy - 330, 10, 8, 84, 84))
        label(c, "THE VAULT", cx, 110, 34, seg(t, .1, 1.2))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        n = int(lerp(0, 4000, eo(seg(t, d * .5, d * .9))))
        c.save(); c.translate(0, -20)
        deposit_wall(c, cx - 900, 120, 20, 5, 90, 80, a=.85)
        c.restore()
        panel(c, cx, cy + 260, 900, 300)
        label(c, "KNIGHTSBRIDGE SAFE DEPOSIT CENTRE", cx, cy + 160, 28, seg(t, .1, 1.4))
        text(c, f"~{n:,} BOXES", cx, cy + 290, 110, "disp", WHITE, ap(t, d * .5))
        text(c, "one account's estimate", cx, cy + 360, 32, "serif", WHITE, ap(t, d * .6) * .75)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#1a2030", .6))
        dept_store(c, cx + 380, H * .8, 1000, lit=.7)
        deposit_front(c, cx - 560, H * .8, 560, lit=.35)
        c.drawRect(skia.Rect.MakeLTRB(0, H * .8, W, H), fill("#14161c"))
        dashed(c, [(cx - 560, H * .86), (cx - 100, H * .9), (cx + 380, H * .86)], seg(t, .3, d * .4), w=5)
        text(c, "ACROSS THE ROAD", cx - 100, H * .96, 34, "sansb", GOLD, ap(t, d * .3), spacing=3)
        text(c, "Not a bank.", cx, 120, 70, "serifb", WHITE, ap(t, d * .5))
        text(c, "A secret.", cx, 200, 76, "disp", GOLD, ap(t, d * .75))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        for i in range(5):
            x = cx - 640 + i * 320; q = ap(t, .2 + i * .25)
            man(c, x, H + 10, 1.25, a=q * (.7 if i != 2 else 1), rim="#5a6078" if i != 2 else GOLD)
        text(c, "PRIVACY", cx, 230, 150, "disp", GOLD, ap(t, d * .55), spacing=10)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        items = [("CASH", lambda x, y, q: bundle(c, x, y, 220, a=q)), ("JEWELS", lambda x, y, q: gem(c, x, y, 70, a=q, shine=.6)),
                 ("GOLD", lambda x, y, q: gold_bar(c, x, y, 220, a=q, shine=.6)), ("PAPERS", lambda x, y, q: envelope(c, x, y, 220, a=q))]
        for i, (nm, fn) in enumerate(items):
            x = cx - 660 + i * 440; q = ap(t, .3 + i * d * .14)
            panel(c, x, cy, 380, 420, q); fn(x, cy - 30, q); label(c, nm, x, cy + 140, 30, seg(t, .3 + i * d * .14, 1.2 + i * d * .14), GOLD, q, rule=False)
        text(c, "NOBODY'S BUSINESS", cx, 150, 80, "disp", WHITE, ap(t, d * .05))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        deposit_wall(c, cx - 800, 180, 16, 5, 100, 100, a=.7)
        for i in range(6):
            rnd = random.Random(i); x = cx - 640 + i * 256; y = 300 + rnd.uniform(0, 260)
            text(c, "?", x, y, 120, "disp", GOLD, ap(t, d * .3 + i * .2) * .85)
        text(c, "WHAT WAS LOST?", cx, H - 150, 90, "disp", WHITE, ap(t, d * .5))
        text(c, "Many owners would never say.", cx, H - 70, 44, "serifb", GOLD, ap(t, d * .7))
        c.restore()

def sc_wolf(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        c.drawCircle(cx, cy + 100, 500, fill(GOLD, .06, 120))
        man(c, cx, H + 40, 1.6 + .03 * t, a=ap(t, .1, .8))
        text(c, "THE MAN WHO WANTED IN", cx, 150, 70, "disp", WHITE, ap(t, d * .3))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        italy(c, cx - 500, cy + 40, 1.4, a=ap(t, .1))
        man(c, cx + 420, H + 40, 1.4)
        nametag(c, "VALERIO VICCEI", cx + 420, 210, 64, a=ap(t, .3), rot=-3)
        text(c, "born 1955 · son of a lawyer", cx + 420, 330, 44, "serif", WHITE, ap(t, d * .5))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        italy(c, cx - 560, cy + 60, 1.3, a=.8)
        doc(c, cx + 360, cy + 20, 640, rot=2, head="WANTED", lines=["ARMED ROBBERY", "ARMED ROBBERY", "ARMED ROBBERY", "ARMED ROBBERY", "..."], p=seg(t, .3, d * .6), sig=0, tag="ILLUSTRATION")
        text(c, "DOZENS", cx - 560, 150, 100, "disp", GOLD, ap(t, d * .45))
        label(c, "ITALY", cx - 560, H - 90, 28, 1, GOLD)
        text(c, "some accounts: about 50", cx + 360, cy + 440, 38, "serifb", WHITE, ap(t, d * .7))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        for i in range(30):
            rnd = random.Random(i); x = rnd.uniform(0, W); y = rnd.uniform(0, H * .6)
            c.drawCircle(x, y, rnd.uniform(4, 10), fill(rnd.choice([GOLD, "#ff8a7a", "#8fb3e0"]), .5 * (.5 + .5 * math.sin(t * 3 + i)), 4))
        man(c, cx - 420, H + 40, 1.4)
        sports_car(c, cx + 450, H - 90, 1.3, a=ap(t, d * .5), lights=1)
        text(c, "THE GENTLEMAN THIEF", cx + 380, 200, 76, "disp", GOLD, ap(t, d * .7))
        text(c, "his own nickname", cx + 380, 270, 34, "serif", WHITE, ap(t, d * .78) * .8)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        man(c, cx, H + 40, 1.4)
        notes_pile(ctx, seg(t, 0, d * .6), cx - 520, cy + 260, n=12)
        text(c, "BACK TO WORK", cx, 170, 100, "disp", WHITE, ap(t, d * .2))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        vault_door(c, cx - 420, cy + 40, 300, rot=t * 5)
        person(c, cx - 420 + 420, H - 30, 300, rim=VIC, step=0)
        q = ap(t, d * .5)
        c.drawRoundRect(skia.Rect.MakeXYWH(cx + 160, cy - 200, 560, 400), 20, 20, stroke(LAT, 5, q))
        text(c, "?", cx + 440, cy + 70, 220, "disp", LAT, q)
        label(c, "AN INSIDE MAN", cx + 440, cy - 240, 32, seg(t, d * .5, d * .5 + 1.2), LAT)
        c.restore()

def sc_insider(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        c.drawRect(skia.Rect.MakeXYWH(cx - 520, H - 260, 1040, 40), fill("#3a2618"))
        man(c, cx, H - 230, 1.3, rim=LAT, glasses=True)
        nametag(c, "PARVEZ LATIF", cx, 200, 64, a=ap(t, .3), rot=2)
        text(c, "managing director", cx, 320, 44, "serif", WHITE, ap(t, d * .5))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        man(c, cx - 450, H + 40, 1.3, rim=LAT, glasses=True)
        for i in range(8):
            q = seg(t, d * .35 + i * .12, d * .35 + i * .12 + .4)
            doc(c, cx + 300 + (i % 3) * 60, lerp(-400, cy - 40 + i * 30, eo(q)), 420, rot=(i - 4) * 3, head="FINAL DEMAND", lines=["AMOUNT OWING"], p=1, sig=0, a=q, tag="ILLUSTRATION")
        text(c, "DEEP IN DEBT", cx + 380, 130, 80, "disp", RED, ap(t, d * .5))
        text(c, "by most accounts", cx + 380, 195, 34, "serif", WHITE, ap(t, d * .6) * .8)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        man(c, cx - 420, H + 40, 1.3, rim=VIC); man(c, cx + 420, H + 40, 1.3, rim=LAT, glasses=True)
        q = seg(t, d * .3, d * .6)
        c.drawLine(cx - 200, cy, cx - 200 + 400 * eo(q), cy, stroke(GOLD, 6))
        text(c, "A WAY OUT", cx, cy - 40, 60, "disp", GOLD, ap(t, d * .35))
        text(c, "for the door", cx, cy + 70, 50, "serifb", WHITE, ap(t, d * .6))
        label(c, "ACCOUNTS SAY", cx, 120, 30, seg(t, .1, 1.2))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        rows = [("THE VAULT", GOLD), ("THE STAFF", GOLD), ("THE ROUTINES", GOLD), ("THE CAMERAS", RED)]
        man(c, cx - 560, H + 40, 1.3, rim=LAT, glasses=True)
        for i, (s, colr) in enumerate(rows):
            item(c, s, cx - 120, 300 + i * 130, 60, t, .3 + i * d * .15, ok=True, color=WHITE)
        q = seg(t, d * .7, d * .9)
        if q > 0:
            c.drawRoundRect(skia.Rect.MakeXYWH(cx + 420, 680, 300, 200), 14, 14, fill("#1a1d26"))
            c.drawCircle(cx + 570, 780, 50, fill("#0a0b0e")); c.drawLine(cx + 420, 880, cx + 720, 680, stroke(RED, 10, q))
            text(c, "REC", cx + 470, 720, 26, "sansb", "#5a6078", 1)
            text(c, "one account", cx + 570, 920, 30, "serif", WHITE, q * .8)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        date_card(c, cx, 230, "THE DAY", "SUNDAY · JULY", a=ap(t, .1), w=700)
        for i in range(9):
            q = ap(t, d * .4 + i * .15)
            person(c, cx - 720 + i * 180, H - 40, 300, rim=VIC if i == 4 else ("#5a6078" if i != 5 else LAT), a=q)
        text(c, "9", cx + 760, cy, 140, "disp", GOLD, ap(t, d * .8))
        label(c, "ONE ACCOUNT", cx + 760, cy + 60, 24, seg(t, d * .8, d * .8 + 1), GOLD)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        deposit_front(c, cx, H * .9, 820, lit=.5)
        text(c, "A WAY IN", cx, 130, 90, "disp", WHITE, ap(t, .1))
        text(c, "that doesn't look like a way in", cx, 215, 46, "serifb", GOLD, ap(t, d * .45))
        c.restore()

def sc_trick(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        text(c, "HOW THEY DID IT", cx, cy - 40, 120, "disp", WHITE, ap(t, .1))
        for i in range(5):
            x = cx - 520 + i * 260; q = ap(t, .3 + i * .15)
            c.drawCircle(x, cy + 140, 50, stroke(GOLD, 4, q)); text(c, str(i + 1), x, cy + 160, 50, "disp", GOLD, q)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        step_head(c, cx, 1, "THE CUSTOMERS", t)
        deposit_front(c, cx + 520, H * .95, 640, lit=.5, door_open=seg(t, d * .3, d * .5))
        for k in (0, 1):
            x = lerp(cx - 800 + k * 140, cx + 380 + k * 140, eio(seg(t, .3, d * .55)))
            person(c, x, H - 40, 340, rim=VIC if k == 0 else "#5a6078", step=t * .8)
        q = ap(t, d * .5); panel(c, cx - 420, cy - 20, 640, 170, q)
        text(c, "“We'd like to rent a box.”", cx - 420, cy + 5, 44, "serifb", WHITE, q)
        text(c, "posing as businessmen", cx - 420, cy + 60, 28, "serif", GOLD, q)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        step_head(c, cx, 2, "THE VAULT", t)
        deposit_wall(c, cx - 860, 340, 18, 3, 96, 90, a=.8)
        cop(c, cx + 520, H + 60, 1.1, rim=GRD, patch=True, a=1)
        man(c, cx - 450, H + 60, 1.1, rim=VIC)
        q = seg(t, d * .35, d * .5)
        if q > 0: pistol(c, cx - 250, H - 230, 1.2 * eo(q), rot=-5, a=q)
        handcuffs(c, cx + 150, H - 160, 1.0, a=ap(t, d * .7), rot=8)
        text(c, "OVERPOWERED · HANDCUFFED", cx, 290, 36, "sansb", RED, ap(t, d * .72), spacing=3)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        step_head(c, cx, 3, "THE SIGN", t)
        deposit_front(c, cx - 420, H * .98, 700, lit=.3, sign_p=seg(t, d * .3, d * .9))
        closed_sign(c, cx + 480, cy + 120, 560, rot=3, a=ap(t, d * .4), swing=seg(t, d * .4, d))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        step_head(c, cx, 4, "THE DOORMAN", t)
        deposit_front(c, cx - 520, H * .98, 600, lit=.3, sign_p=1)
        cop(c, cx - 70, H + 60, 1.05, rim=VIC, patch=True)
        label(c, "FAKE GUARD", cx - 70, H - 400, 26, seg(t, d * .3, d * .3 + 1), GOLD)
        x = cx + 620 - 240 * eio(seg(t, d * .4, d * .6)) + 360 * eio(seg(t, d * .75, d * .98))
        person(c, x, H - 40, 330, rim="#8a8f9e", step=t * .6)
        text(c, "“Sorry, we're closed.”", cx + 560, cy - 40, 46, "serifb", WHITE, ap(t, d * .55))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        step_head(c, cx, 5, "THE CREW", t)
        deposit_wall(c, cx - 860, 330, 18, 3, 96, 90, opened=int(30 * seg(t, d * .5, d)), seed=5)
        for i in range(5):
            x = lerp(-200, cx - 700 + i * 300, eo(seg(t, .2 + i * .2, d * .5 + i * .2)))
            person(c, x, H - 30, 300, rim="#5a6078" if i else VIC, step=t)
        drill(c, cx + 640, H - 360, 1.0, rot=-20, a=ap(t, d * .5), spark=seg(t, d * .6, d * .7), t=t)
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        for i, s in enumerate(("NO ALARM", "NO SHOTS*", "NO IDEA")):
            q = ap(t, .2 + i * d * .2)
            text(c, s, cx, 330 + i * 190, 120, "disp", WHITE if i != 1 else GOLD, q)
        text(c, "*by most accounts", cx, H - 70, 34, "serif", WHITE, ap(t, d * .5) * .8)
        c.restore()

def sc_inside(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        vault_room(c, W, H, opened=int(lerp(10, 50, seg(t, 0, d))), t=t, seed=5)
        drill(c, cx - 80, cy - 80, 1.5, rot=-10, spark=1, t=t)
        person(c, cx - 500, H - 30, 380, rim="#5a6078", crouch=.3)
        label(c, "BOX BY BOX", cx, H - 70, 36, seg(t, .1, 1.2))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        for i, (nm, rich) in enumerate((("ALMOST EMPTY", 0), ("?", 0), ("A FORTUNE", 1))):
            x = cx - 560 + i * 560; q = ap(t, .2 + i * d * .25)
            panel(c, x, cy, 460, 400, q)
            c.drawRect(skia.Rect.MakeXYWH(x - 170, cy - 100, 340, 180), fill("#050506", q))
            if rich: scatter_gems(c, x - 160, cy - 80, 320, 140, 10, q, t=t)
            text(c, nm, x, cy + 160, 46, "disp", GOLD if rich else WHITE, q)
        text(c, "A GAMBLE", cx, 150, 90, "disp", WHITE, ap(t, .1))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        q1, q2, q3 = ap(t, .2), ap(t, d * .3), ap(t, d * .6)
        for k in range(5): bundle(c, cx - 560 + (k % 3) * 70, cy + 40 - k * 30, 260, a=q1, rot=(k - 2) * 6)
        scatter_gems(c, cx - 170, cy - 120, 340, 260, 16, q2, t=t)
        for k in range(4): gold_bar(c, cx + 560 + (k % 2) * 40, cy + 100 - k * 70, 260, a=q3, shine=.5 + .5 * math.sin(t * 3 + k))
        for i, (s, q) in enumerate((("CASH", q1), ("JEWELS", q2), ("GOLD", q3))):
            label(c, s, cx - 560 + i * 560, cy + 300, 34, q, GOLD, rule=False)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        panel(c, cx - 450, cy - 80, 700, 300)
        label(c, "TIME INSIDE", cx - 450, cy - 170, 28, 1)
        text(c, "~2 HOURS", cx - 450, cy - 20, 110, "disp", WHITE, ap(t, .2))
        q = ap(t, d * .35)
        panel(c, cx + 450, cy - 80, 700, 300, q)
        label(c, "BOXES OPENED", cx + 450, cy - 170, 28, seg(t, d * .35, d * .35 + 1), GOLD, q)
        text(c, "146", cx + 300, cy - 20, 100, "disp", GOLD, ap(t, d * .55)); text(c, "police, 1987", cx + 300, cy + 40, 28, "serif", WHITE, ap(t, d * .55))
        text(c, "114", cx + 600, cy - 20, 100, "disp", WHITE, ap(t, d * .8)); text(c, "other accounts", cx + 600, cy + 40, 28, "serif", WHITE, ap(t, d * .8))
        label(c, "ACCOUNTS DIFFER", cx, H - 200, 32, seg(t, d * .4, d * .4 + 1.2), RED)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        vault_room(c, W, H, opened=60, seed=5, a=.45)
        z = eo(seg(t, .2, d * .6))
        c.drawCircle(cx, cy, 380, fill("#000000", .6, 40))
        drill(c, cx - 160, cy + 40, 1.2, rot=-10, a=.9)
        c.drawLine(cx + 120, cy - 60, cx + 220, cy - 20, stroke("#c9cfdb", 6))
        for k in range(int(6 * z)):
            c.drawCircle(cx + 150 + k * 22, cy + 10 + k * 30, 9 - k * .6, fill(BLOOD, .9))
        text(c, "REMEMBER THAT", cx, H - 120, 80, "disp", RED, ap(t, d * .55))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#1a2030", .6))
        deposit_front(c, cx - 400, H * .85, 700, lit=.25, sign_p=1)
        c.drawRect(skia.Rect.MakeLTRB(0, H * .85, W, H), fill("#14161c"))
        for i in range(4):
            x = lerp(cx - 400, W + 200, eio(seg(t, .3 + i * .2, d * .9 + i * .1)))
            person(c, x, H * .85 + 10, 300, rim="#5a6078", step=t * .7); holdall(c, x + 50, H * .85 - 80, 170)
        text(c, "other people's secrets", cx + 400, 180, 60, "serifb", GOLD, ap(t, d * .4))
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        vault_room(c, W, H, opened=110, seed=5, a=.6); floor_mess(c, cx, H * .62, 1800, 0, a=.7)
        person(c, cx - 300, H - 30, 380, rim=GRD, arms=1.0)
        c.drawCircle(cx + 500, 200, 90, fill(RED, .3 + .3 * math.sin(t * 8), 30))
        text(c, "AN HOUR LATER", cx + 400, cy, 80, "disp", WHITE, ap(t, .1))
        text(c, "the next shift arrives", cx + 400, cy + 80, 44, "serifb", GOLD, ap(t, d * .4))
        c.restore()

def sc_found(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        v = lerp(32, 48, eo(seg(t, d * .35, d * .55))) + lerp(0, 16, eo(seg(t, d * .75, d * .92)))
        label(c, "POLICE ESTIMATES · 1987", cx, 140, 32, seg(t, .1, 1.2))
        counter(c, v, cx, cy + 40, 200, suffix=" MILLION")
        text(c, "at first  ·  a month later  ·  perhaps", cx, cy + 180, 40, "sans", WHITE, ap(t, d * .5) * .8)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        text(c, "£60 MILLION", cx - 360, cy - 40, 130, "disp", GOLD, ap(t, .1))
        text(c, "the figure most often given", cx - 360, cy + 40, 36, "serif", WHITE, ap(t, .3) * .8)
        newspaper(ctx, cx + 520, cy + 40, 640, 760, 3, ["BIGGEST", "ROBBERY", "IN BRITAIN"], "London vault emptied", "THE DAILY ILLUSTRATION", a=ap(t, d * .3), hp=seg(t, d * .3, d * .6))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        deposit_wall(c, cx - 860, 150, 18, 6, 96, 90, opened=146 // 2, seed=9, a=.7)
        q = ap(t, d * .3)
        panel(c, cx, cy + 300, 1300, 160, q)
        text(c, "Box holders: please come forward.", cx, cy + 320, 52, "serifb", WHITE, q)
        text(c, "NOT ALL OF THEM DID", cx, 110, 64, "disp", RED, ap(t, d * .7))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        vault_room(c, W, H, opened=110, seed=5, a=.55); floor_mess(c, cx, H * .55, 1800, 0, n=26)
        panel(c, cx, 200, 900, 220)
        doc(c, cx + 640, cy - 60, 360, rot=4, head="CONTENTS", lines=["", "", ""], p=1, sig=0, tag="")
        stamp(c, "NO LIST", cx + 640, cy - 40, 54, seg(t, d * .5, d * .5 + .3), rot=-12)
        text(c, "HUNDREDS OF OWNERS", cx, 230, 72, "disp", WHITE, ap(t, d * .2))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        man(c, cx - 450, H + 40, 1.4, rim="#5a6078")
        text(c, "Lose a fortune...", cx + 360, cy - 80, 70, "serifb", WHITE, ap(t, .2))
        text(c, "...or explain it?", cx + 360, cy + 30, 70, "serifb", GOLD, ap(t, d * .45))
        label(c, "IT IS OFTEN SAID", cx + 360, 160, 30, seg(t, .1, 1.2))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        for i, s in enumerate(("NO WITNESSES OUTSIDE", "NO SHOTS", "GONE IN AN AFTERNOON")):
            item(c, s, cx - 520, 260 + i * 140, 64, t, .2 + i * d * .12, ok=True, color=WHITE)
        stamp(c, "THE PERFECT CRIME?", cx, H - 220, 80, seg(t, d * .55, d * .55 + .3), rot=-5)
        blood_print(c, cx + 700, H - 160, 60, p=seg(t, d * .8, d), a=ap(t, d * .8))
        c.restore()

def sc_blood(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        vault_room(c, W, H, opened=110, seed=5, a=.6)
        for k in range(3): person(c, cx - 600 + k * 520, H - 30, 360, rim=POL, crouch=.4 if k == 1 else 0, step=t * .3 + k)
        x = cx - 700 + 1400 * eio(seg(t, .2, d * .7))
        c.drawCircle(x, cy - 100, 160, fill("#ffffff", .08, 40))
        q = ap(t, d * .75)
        blood_print(c, cx + 360, cy - 120, 90, p=q, a=q, glow=q)
        label(c, "INCH BY INCH", cx, 60, 30, seg(t, .1, 1.2))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#2a2e38"))
        blood_print(c, cx, cy, 300 * (1 + .03 * t), p=seg(t, .2, d * .8), glow=.5)
        label(c, "A SMEAR OF BLOOD · A FINGERPRINT", cx, 80, 30, seg(t, .1, 1.4), WHITE)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        blood_print(c, cx - 450, cy, 200, glow=.3)
        for i in range(4):
            x = cx + 160 + (i % 2) * 330; y = cy - 170 + (i // 2) * 340
            thumbprint(c, x, y, 120, a=.6, color="#5a6078")
            text(c, "?", x, y + 30, 80, "disp", WHITE, ap(t, .2 + i * .2) * .7)
        text(c, "WHO DOES IT MATCH?", cx, 120, 70, "disp", WHITE, ap(t, .1))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        blood_print(c, cx - 450, cy, 200, glow=.6)
        q = seg(t, .2, d * .5)
        dashed(c, [(cx - 220, cy), (cx + 200, cy)], q, color=RED, w=5)
        man(c, cx + 480, H + 40, 1.4, a=ap(t, d * .3))
        nametag(c, "VALERIO VICCEI", cx + 480, 200, 60, a=ap(t, d * .55), rot=-3)
        stamp(c, "MATCH", cx, cy + 200, 80, seg(t, d * .6, d * .6 + .3), rot=-8)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        man(c, cx - 380, H + 40, 1.5)
        doc(c, cx + 450, cy, 560, rot=3, head="THE JOB", lines=["PLANNED BY:", "", "SIGNED:"], p=1, sig=0, tag="ILLUSTRATION")
        blood_print(c, cx + 520, cy + 150, 70, p=seg(t, d * .4, d * .8), glow=seg(t, d * .4, d * .8))
        text(c, "SIGNED IN HIS OWN BLOOD", cx, 110, 64, "disp", RED, ap(t, d * .6))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        london_map(c, cx, cy, 1.0)
        for i in range(5):
            rnd = random.Random(i); px = cx + rnd.uniform(-700, 700); py = cy + rnd.uniform(-300, 300)
            pin(c, px, py, 1.2, "", seg(t, .3 + i * d * .12, .9 + i * d * .12), color=POL)
        cop(c, cx - 700, H + 40, 1.0, rim=POL, a=.9)
        for i, s in enumerate(("WATCH", "FOLLOW", "WAIT")):
            text(c, s, cx - 330 + i * 330, 140, 64, "disp", WHITE if i < 2 else GOLD, ap(t, d * (.15 + i * .25)))
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        person(c, cx - 200 + 900 * eio(seg(t, .2, d * .9)), H - 40, 360, rim=VIC, step=t)
        c.drawRect(skia.Rect.MakeXYWH(cx - 750, H - 600, 300, 560), fill("#ffcf7a", .12))
        c.drawRect(skia.Rect.MakeXYWH(cx - 750, H - 600, 300, 560), stroke("#3a4152", 8))
        text(c, "ALREADY GONE", cx, 170, 100, "disp", GOLD, ap(t, .1))
        c.restore()

def sc_hunt(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        route(ctx, seg(t, .2, d * .85), "LONDON", "SOUTH AMERICA", sp=520)
        label(c, "A FORTUNE AND A HEAD START", cx, 110, 30, seg(t, .1, 1.3))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        for i, (s, ok) in enumerate((("A NAME", True), ("A FACE", True), ("A FINGERPRINT", True), ("THE MAN", False))):
            q = ap(t, .2 + i * d * .17)
            text(c, s, cx - 120, 280 + i * 160, 80, "disp", WHITE if ok else GOLD, q, align="l")
            mark(c, cx - 230, 255 + i * 160, 60, seg(t, .3 + i * d * .17, .7 + i * d * .17), ok)
        man(c, cx - 600, H + 40, 1.3, a=.35)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        london_map(c, cx, cy, 1.0)
        for i in range(9):
            rnd = random.Random(10 + i); px = cx + rnd.uniform(-750, 750); py = cy + rnd.uniform(-330, 330)
            r = lerp(260, 30, eo(seg(t, .2 + i * .1, d * .7 + i * .05)))
            c.drawCircle(px, py, r, stroke(POL, 4, .8)); c.drawCircle(px, py, 10, fill(LAT if i == 4 else "#c9cfdb", .9))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        date_card(c, cx, 230, "WEDNESDAY", "12 AUGUST 1987", w=760)
        for k in range(3): police_car(c, cx - 600 + k * 600, H - 90, 1.2, t=t + k, flip=k == 2)
        text(c, "COORDINATED RAIDS", cx, cy + 50, 74, "disp", WHITE, ap(t, d * .4))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        dots(c, cx - 560, cy - 120, 9, 9, 0, 0, a=1, r=26, gap=140)
        text(c, "9 ARRESTED", cx - 120, 160, 100, "disp", WHITE, ap(t, .1))
        text(c, "4 of them Italian", cx - 120, 240, 44, "serifb", GOLD, ap(t, d * .3))
        q = ap(t, d * .55)
        scatter_gems(c, cx - 600, cy + 160, 700, 200, 14, q, t=t)
        for k in range(3): bundle(c, cx + 450 + k * 90, cy + 260 - k * 25, 240, a=q, rot=(k - 1) * 8)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        man(c, cx, H + 40, 1.4, rim=LAT, glasses=True)
        c.drawRect(skia.Rect.MakeXYWH(cx - 600, H - 200, 1200, 200), fill("#3a2618"))
        text(c, "THE DOCK", cx, H - 90, 50, "serifb", GOLD, ap(t, d * .3), spacing=6)
        nametag(c, "PARVEZ LATIF", cx, 200, 60, a=ap(t, .2), rot=2)
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#3a2a1e", .35))
        c.drawCircle(cx + 600, 230, 110, fill("#ffcf7a", .5, 30))
        for k in range(5): palm(c, cx - 800 + k * 120, H - 40, .9, t=t)
        man(c, cx - 150, H + 40, 1.4)
        text(c, "FAR AWAY. SAFE.", cx + 420, cy - 60, 70, "disp", WHITE, ap(t, .2))
        text(c, "But one thing...", cx + 420, cy + 40, 56, "serifb", GOLD, ap(t, d * .65))
        c.restore()

def sc_ferrari(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        c.drawCircle(cx, cy + 60, 560, fill(FERRARI, .08, 140))
        sports_car(c, cx, cy + 260, 2.2 + .02 * t, lights=seg(t, .3, .9))
        label(c, "FERRARI TESTAROSSA", cx, 140, 34, seg(t, .2, 1.4))
        holdall(c, cx - 760, H - 60, 200, a=ap(t, d * .6))
        text(c, "won't fit in a bag", cx - 760, H - 230, 32, "serif", WHITE, ap(t, d * .65))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        route(ctx, seg(t, d * .35, d * .9), "SOUTH AMERICA", "ENGLAND", sp=520)
        text(c, "TOO MUCH TO GIVE UP", cx, 130, 70, "disp", GOLD, ap(t, .1))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, H * .72, W, H), fill("#1a1d24"))
        for k in range(8): c.drawRect(skia.Rect.MakeXYWH(k * 260 - (t * 400 % 260) * (1 - seg(t, d * .25, d * .3)), H * .84, 140, 10), fill("#c9cfdb", .5))
        x = lerp(-300, cx - 260, eo(seg(t, 0, d * .3)))
        sports_car(c, x, H * .86, 1.5, lights=1, smash=seg(t, d * .55, d * .62))
        police_car(c, cx + 450, H * .86, 1.3, t=t, flip=True)
        police_car(c, cx + 650, H * .74, 1.0, t=t + 1, flip=True)
        cop(c, cx + 150, H + 80, .9, a=ap(t, d * .45))
        label(c, "ROADBLOCK", cx, 120, 34, seg(t, d * .2, d * .2 + 1), POL)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        sports_car(c, cx + 80, H - 120, 1.6, a=.8, smash=1)
        man(c, cx - 620, H + 40, 1.2)
        handcuffs(c, cx - 620, H - 60, .8)
        cop(c, cx + 700, H + 40, 1.0, rim=POL)
        text(c, "CAUGHT OVER A CAR", cx, 170, 100, "disp", GOLD, ap(t, d * .5))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        date_card(c, cx - 460, cy - 100, "ARREST", "MID-AUGUST 1987", w=760)
        date_card(c, cx - 460, cy + 160, "THE ROBBERY", "12 JULY 1987", a=.55, w=760)
        c.drawRect(skia.Rect.MakeXYWH(cx + 160, cy - 330, 620, 660), fill("#16181e"))
        man(c, cx + 470, cy + 330, 1.0)
        bars(c, cx + 160, cy - 330, 620, 660, n=6, a=ap(t, d * .5))
        c.restore()

def sc_trial(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        bench(c, cx, H - 60, 1500, lab="THE OLD BAILEY")
        date_card(c, cx, 200, "THE VERDICTS", "JANUARY 1989", w=700)
        gavel(c, cx + 600, H - 480, 1.3, rot=-20 + 30 * seg(t, d * .6, d * .7))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        rows = [("VALERIO VICCEI", VIC), ("PARVEZ LATIF", LAT), ("OTHERS FROM THE GANG", "#5a6078")]
        for i, (s, colr) in enumerate(rows):
            q = ap(t, .2 + i * d * .25); y = 280 + i * 220
            nametag(c, s, cx - 250, y, 52, a=q)
            stamp(c, "GUILTY", cx + 450, y, 60, seg(t, .5 + i * d * .25, .8 + i * d * .25), rot=-6)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        man(c, cx - 420, H + 40, 1.3, rim=LAT, glasses=True)
        c.drawRect(skia.Rect.MakeXYWH(cx + 140, cy - 330, 620, 660), fill("#16181e"))
        bars(c, cx + 140, cy - 330, 620, 660, n=6, a=ap(t, d * .5))
        text(c, "THE INSIDE MAN", cx - 420, 160, 64, "disp", WHITE, ap(t, .2))
        text(c, "a way out... into a cell", cx - 420, 240, 40, "serifb", GOLD, ap(t, d * .55))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        man(c, cx - 500, H + 40, 1.3)
        text(c, "22", cx + 350, cy + 60, 300, "disp", GOLD, ap(t, .2))
        text(c, "YEARS", cx + 350, cy + 180, 80, "disp", WHITE, ap(t, .4))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        label(c, "RECOVERED · BY MOST ACCOUNTS", cx, 130, 30, seg(t, .1, 1.2))
        bar(c, cx - 700, cy - 40, 1400, 90, 1, "#2a2e38")
        bar(c, cx - 700, cy - 40, 1400, 90, eo(seg(t, d * .3, d * .7)) * (10 / 60), GREEN)
        text(c, "~£10 MILLION", cx - 700, cy + 140, 80, "disp", GREEN, ap(t, d * .55), align="l")
        text(c, "of ~£60 million", cx + 700, cy + 140, 50, "serifb", WHITE, ap(t, d * .7), align="r")
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        bar(c, cx - 700, cy - 40, 1400, 90, 1, "#2a2e38"); bar(c, cx - 700, cy - 40, 1400, 90, 10 / 60, GREEN)
        q = ap(t, .3)
        c.drawRoundRect(skia.Rect.MakeXYWH(cx - 700 + 1400 / 6, cy - 40, 1400 * 5 / 6, 90), 45, 45, stroke(RED, 5, q))
        text(c, "NEVER FOUND", cx + 120, cy - 120, 100, "disp", RED, ap(t, d * .4))
        text(c, "perhaps £50 million in cash, jewels and gold", cx, cy + 170, 44, "serifb", WHITE, ap(t, d * .55))
        c.restore()

def sc_end(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, H * .62, W, H), fill("#0b0e17"))
        island(c, cx, H * .66, 1200)
        walls(c, cx + 80, H * .62, 560)
        label(c, "PARKHURST · ISLE OF WIGHT", cx, 130, 32, seg(t, .1, 1.3))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        italy(c, cx - 450, cy + 20, 1.5)
        pin(c, cx - 450 + 90 * 1.5, cy + 20 - 40 * 1.5, 1.6, "PESCARA", seg(t, .3, 1.3))
        q = ap(t, d * .55)
        card(c, cx + 450, cy + 20, 420, 560, rot=3, a=q, color="#2a3044", r=8)
        text(c, "MEMOIR", 210, 200, 60, "disp", GOLD, q); text(c, "V. VICCEI", 210, 300, 34, "sansb", WHITE, q, spacing=4)
        text(c, "ILLUSTRATION", 210, 530, 16, "sansb", DIM, q, spacing=3)
        c.restore()
        label(c, "OPEN PRISON", cx - 450, 120, 30, seg(t, .2, 1.3))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        man(c, cx - 520, H + 40, 1.2)
        for i in range(3):
            q = ap(t, .3 + i * d * .2)
            envelope(c, lerp(cx - 300, cx + 250 + i * 160, eo(q)), cy - 60 + i * 40, 300, rot=(i - 1) * 8, a=q, seal=False)
        cop(c, cx + 680, H + 40, 1.0, rim=POL, badge=False)
        text(c, "“Dear detective...”", cx + 200, 170, 60, "serifb", WHITE, ap(t, d * .3))
        label(c, "BY ONE ACCOUNT", cx + 200, 240, 26, seg(t, d * .3, d * .3 + 1))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        date_card(c, cx, cy - 60, "DAY RELEASE", "APRIL 2000", w=700)
        c.drawCircle(cx, cy + 260, 120, fill("#2f6fff", .2 + .15 * math.sin(t * 4), 40))
        text(c, "stopped by Italian police on day release", cx, cy + 150, 40, "serif", WHITE, ap(t, d * .3) * .85)
        text(c, "KILLED IN A GUNFIGHT", cx, cy + 260, 56, "sansb", RED, ap(t, d * .7), spacing=4)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        rows = ("AN INSIDE MAN", "A FAKE GUARD", "A SIGN ON THE DOOR", "MONTHS OF PLANNING")
        for i, s in enumerate(rows): item(c, s, cx - 520, 400 + i * 150, 62, t, d * .3 + i * d * .12, ok=True, color=WHITE)
        text(c, "ONE OF BRITAIN'S BIGGEST ROBBERIES", cx, 220, 60, "disp", GOLD, ap(t, .1))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        rows = ("AN INSIDE MAN", "A FAKE GUARD", "A SIGN ON THE DOOR", "MONTHS OF PLANNING")
        for i, s in enumerate(rows): item(c, s, cx - 520, 400 + i * 150, 62, 99, 0, ok=True, color=WHITE)
        q = eo(seg(t, .2, d * .6))
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#000000", .6 * q))
        blood_print(c, cx, cy, 80 + 180 * q, glow=q)
        text(c, "ONE SMALL CUT", cx, H - 100, 90, "disp", RED, ap(t, d * .6))
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        deposit_wall(c, cx - 860, 140, 18, 6, 96, 90, opened=80, seed=9, gems=False, a=.7)
        for i in range(8):
            rnd = random.Random(30 + i); x = cx - 760 + i * 220; y = 240 + rnd.uniform(0, 380)
            text(c, "?", x, y, 110, "disp", GOLD, ap(t, d * .2 + i * .25) * .85)
        text(c, "NEVER FOUND", cx, H - 160, 100, "disp", WHITE, ap(t, d * .3))
        text(c, "and some owners never said a word", cx, H - 80, 44, "serifb", GOLD, ap(t, d * .6))
        c.restore()

def sc_outro(ctx):
    c, cx, cy, t = ctx.c, ctx.cx, ctx.cy, ctx.t
    stamp(c, "CASE CLOSED", cx, cy - 110, 150, seg(t, .15, .45), rot=-5)
    label(c, "CASE CLOSED FILES", cx, cy + 110, 30, seg(t, .6, 1.4), GOLD)
    text(c, "New case every week. Subscribe so you don't miss it.", cx, cy + 210, 40, "serif", WHITE, ap(t, 1.1))

SCENES = {k[3:]: v for k, v in list(globals().items()) if k.startswith("sc_") and callable(v)}
HITS = [("cold", 3, 0, .4), ("trick", 2, 0, .35), ("trick", 3, 0, .3), ("found", 5, 0, .55), ("blood", 3, 0, .6),
        ("ferrari", 2, 0, .56), ("trial", 1, 0, .08), ("trial", 1, 0, .33), ("trial", 1, 0, .58), 
        ("outro", -1, .15, 0)]
SHORT_HITS = []
WARM = {}

THUMB_WORDS = [(["ONE", "CUT."], 170), (["HIS", "BLOOD."], 160), (["£60M", "GONE."], 160)]
def thumbnail(c, W, H, word):
    word, size = word
    sh = skia.GradientShader.MakeRadial(center=(W * .36, H * .5), radius=900, colors=[col("#3a2a30"), col("#16141c"), col("#07080b")], positions=[0, .5, 1])
    c.drawPaint(skia.Paint(Shader=sh))
    deposit_wall(c, -20, -20, 8, 7, 110, 106, opened=14, seed=4, a=.5)
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#07080b", .35))
    c.drawCircle(W * .36, H * .52, 280, fill(BLOOD, .3, 90))
    blood_print(c, W * .36, H * .52, 220, glow=.8)
    man(c, W * .92, H + 60, 1.3)
    for i, ln in enumerate(word):
        sz = size
        while tw(ln, "sansb", sz) > 460: sz -= 6
        big_word(c, ln, W * .64, H * .3 + i * size * 1.02, sz, "#ffd36b" if i == len(word) - 1 else "#ffffff")

# ---------------- the Short (60-100 s, 9:16) ----------------
from shorts import hook_card, cta_card
def _art(c, cx, cy, t, d):
    q = .9 * eo(seg(t, 0, .8)); c.saveLayerAlpha(None, int(255 * q)); blood_print(c, cx, cy + 190, 140, glow=.7); c.restore()
SCENES["hook_a"] = hook_card(["ONE LONDON VAULT.", "£60 MILLION GONE.", "ONE DROP OF BLOOD."], stamp_text="LONDON 1987", prop=_art, rim=GOLD)
SCENES["cta_a"] = cta_card("CASE 014 · THE VAULT", "FULL CASE")
SHORT_HITS += [("hook_a", -1, .15, .62)]
SHORT_VIEW = {}

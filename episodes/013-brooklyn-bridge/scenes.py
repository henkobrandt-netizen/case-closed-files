from lib import *

PARK = GOLD           # the con man (gold rim)
POL = "#8fb3e0"       # police (pale blue)
MARK = "#c9b48a"      # buyers / newcomers (pale tan)
CROWD = "#2b3044"
STONE = "#4a4f63"; STONE_D = "#2c3142"; SKY = "#121624"

def beat(ctx, i):
    t, a, d = ctx.ph(i)
    if a > 0: ctx.layer(a)
    return t, a, d
def panel(c, cx, cy, w, h, a=1.0):
    c.drawRoundRect(skia.Rect.MakeXYWH(cx - w / 2, cy - h / 2, w, h), 20, 20, fill("#0d1016", .92 * a))
    c.drawRoundRect(skia.Rect.MakeXYWH(cx - w / 2, cy - h / 2, w, h), 20, 20, stroke("#2e3446", 4, a))
def counter(c, v, x, y, size, a=1.0, color=GOLD, prefix="$", suffix=""):
    text(c, f"{prefix}{int(round(v)):,}{suffix}", x, y, size, "disp", color, a)

# ------------------------------------------------------------------ copied from 012 / 011 / 010 (reusable)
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

def cheque(c, x, y, w, rot=0, a=1.0, amount="$ ---"):
    h = w * .42; card(c, x, y, w, h, rot=rot, a=a, color="#dfe6d4", r=4)
    text(c, "PAY TO THE ORDER OF", w * .06, h * .3, w * .03, "sansb", "#4a5a44", a, align="l", spacing=2)
    c.drawLine(w * .06, h * .45, w * .7, h * .45, stroke("#6a7a64", 2, a)); text(c, amount, w * .85, h * .35, w * .05, "typeb", "#1d1a14", a)
    scribble(c, w * .5, h * .78, w * .36, a=a, seed=7, size=w / 900)
    text(c, "ILLUSTRATION", w * .05, h - w * .025, max(10, w * .02), "sansb", "#6a7a64", a, align="l", spacing=2)
    c.restore()

def bars(c, x0, y0, w, h, a=1.0, n=7, color="#2a2e3a"):
    for i in range(n): c.drawRect(skia.Rect.MakeXYWH(x0 + (i + .5) * w / n - 12, y0, 24, h), fill(color, a))
    c.drawRect(skia.Rect.MakeXYWH(x0, y0 + h * .2, w, 18), fill(color, a)); c.drawRect(skia.Rect.MakeXYWH(x0, y0 + h * .8, w, 18), fill(color, a))

def prison(ctx, a=1.0):
    """Sing Sing-style stone wall with two guard towers (illustration)."""
    c, W, H, cx = ctx.c, ctx.W, ctx.H, ctx.cx
    c.drawRect(skia.Rect.MakeLTRB(0, H * .45, W, H * .85), fill("#2e2a26", a))
    for j in range(6):
        for i in range(24): c.drawRect(skia.Rect.MakeXYWH(i * 82 + (j % 2) * 40, H * .45 + j * 66, 78, 62), stroke("#25211e", 3, a))
    for tx in (cx - 700, cx + 700):
        c.drawRect(skia.Rect.MakeXYWH(tx - 70, H * .2, 140, H * .65), fill("#35302b", a))
        c.drawRect(skia.Rect.MakeXYWH(tx - 100, H * .17, 200, 70), fill("#2a2622", a)); c.drawRect(skia.Rect.MakeXYWH(tx - 60, H * .19, 120, 36), fill("#ffcf7a", a * .7))
    c.drawRect(skia.Rect.MakeLTRB(0, H * .85, W, H), fill("#14110e", a))

def cop(c, x, y, s, a=1.0, rim=POL, color="#07080b", badge=True):
    """Bust of a policeman in a peaked cap with a badge (silhouette)."""
    if a <= 0: return
    figure(c, x, y, s, color=color, a=a, hat=False, rim=rim)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawOval(skia.Rect.MakeLTRB(-70, -318, 70, -274), fill(color, a))
    c.drawRect(skia.Rect.MakeLTRB(-54, -298, 54, -262), fill(color, a))
    V = skia.Path(); V.moveTo(-56, -266); V.cubicTo(-30, -246, 40, -244, 64, -258); V.lineTo(54, -270); V.lineTo(-54, -272); V.close()
    c.drawPath(V, fill("#1a1d26", a))
    if rim: c.drawOval(skia.Rect.MakeLTRB(-70, -318, 70, -274), stroke(rim, 2.5, a * .8)); c.drawRect(skia.Rect.MakeLTRB(-54, -282, 54, -270), fill(rim, a * .3))
    if badge:
        S = skia.Path()
        for k in range(10):
            r = 22 if k % 2 == 0 else 10; ang = -math.pi / 2 + k * math.pi / 5
            px, py = -70 + r * math.cos(ang), -110 + r * math.sin(ang)
            S.moveTo(px, py) if k == 0 else S.lineTo(px, py)
        S.close(); c.drawPath(S, fill("#c9cfdb", a * .9))
    c.restore()

def quote_card(c, cx, cy, lines, who, a=1.0, size=58, w=1500):
    h = len(lines) * size * 1.35 + 150
    panel(c, cx, cy, w, h, a)
    text(c, "“", cx - w / 2 + 70, cy - h / 2 + 120, 160, "disp", GOLD, a * .6)
    for i, l in enumerate(lines): text(c, l, cx, cy - h / 2 + 90 + i * size * 1.35, size, "serifb", WHITE, a)
    text(c, who, cx, cy + h / 2 - 40, 32, "sansb", GOLD, a, spacing=2)

# ------------------------------------------------------------------ new for 013: the bridge
def sky(c, W, H, a=1.0, dawn=0.0):
    sh = skia.GradientShader.MakeLinear(points=[(0, 0), (0, H)], colors=[col("#0e1220", a), col(lerp_hex("#1a2036", "#5a4a4a", dawn), a), col(lerp_hex("#20273c", "#c9905a", dawn), a)])
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), skia.Paint(Shader=sh))

def lerp_hex(h1, h2, f):
    f = clamp(f); return "#%02x%02x%02x" % tuple(int(int(h1[i:i + 2], 16) * (1 - f) + int(h2[i:i + 2], 16) * f) for i in (1, 3, 5))

def water(c, W, H, y, t, a=1.0, color="#0b0e17", wave="#2c3550"):
    c.drawRect(skia.Rect.MakeLTRB(0, y, W, H), fill(color, a))
    for j in range(5):
        P = skia.Path(); yy = y + 14 + j * 34
        for i in range(0, int(W) + 40, 40):
            v = yy + math.sin(i * .012 + t * (1.0 + j * .2) + j) * (5 + j * 2)
            P.moveTo(i, v) if i == 0 else P.lineTo(i, v)
        c.drawPath(P, stroke(wave, 3, a * (.8 - j * .12)))

def _cable_y(x, x1, x2, ytop, ysag):
    u = (x - x1) / (x2 - x1); return (1 - u) ** 2 * ytop + 2 * u * (1 - u) * ysag + u * u * ytop

def bbridge(c, cx, deck, w, a=1.0, lit=0.0, gold=0.0, half=0.0, tower_col=STONE, line_col="#7d86a3", outline=0.0, reveal=1.0):
    """The Brooklyn Bridge, side view: two stone towers with twin pointed arches, cables, stays, deck.
    (cx, deck) = middle of the deck. w = distance between the two anchorages."""
    if a <= 0: return
    x1, x2 = cx - w * .27, cx + w * .27; th = w * .3; tw_ = w * .07; top = deck - th
    yc = top + th * .05; ysag = deck - th * .1; ysag_c = 2 * ysag - yc   # control so the mid-span dips to ysag
    lc = GOLD if gold else line_col; al = a * (1 if not gold else 1)
    c.save()
    if reveal < 1: c.clipRect(skia.Rect.MakeLTRB(cx - w * .7, -2000, cx - w * .7 + w * 1.4 * eo(reveal), 4000))
    # cables
    for dy in (0, 10):
        P = skia.Path(); P.moveTo(cx - w * .62, deck - 6 + dy); P.quadTo(cx - w * .45, deck - th * .35 + dy, x1, yc + dy)
        P.quadTo(cx, ysag_c + dy, x2, yc + dy); P.quadTo(cx + w * .45, deck - th * .35 + dy, cx + w * .62, deck - 6 + dy)
        c.drawPath(P, stroke(lc, max(2, w * .004), al * .9))
    # suspenders
    n = 26
    for k in range(1, n):
        x = x1 + (x2 - x1) * k / n; y = _cable_y(x, x1, x2, yc, ysag_c)
        hi = half > 0 and x < cx
        c.drawLine(x, y, x, deck, stroke(GOLD if hi else lc, max(1, w * .0016), al * (.55 + .45 * (half if hi else 0))))
    for side in (-1, 1):
        xa = cx + side * w * .62; xt = x1 if side < 0 else x2
        for k in range(1, 9):
            x = lerp(xt, xa, k / 9); u = k / 9
            y = lerp(yc, deck - 6, u) + math.sin(u * math.pi) * th * .12 - th * .12 * u * (1 - u) * 2
            c.drawLine(x, y, x, deck, stroke(lc, max(1, w * .0016), al * .5))
    # diagonal stays from the tower tops
    for xt in (x1, x2):
        for k in range(1, 6):
            for sgn in (-1, 1):
                c.drawLine(xt, top + th * .12, xt + sgn * w * .045 * k, deck, stroke(lc, max(1, w * .0012), al * .35))
    # deck
    c.drawRect(skia.Rect.MakeLTRB(cx - w * .66, deck - 4, cx + w * .66, deck + w * .014), fill("#1b1f2c" if not gold else "#3a2f18", al))
    c.drawLine(cx - w * .66, deck - 4, cx + w * .66, deck - 4, stroke(lc, max(2, w * .003), al))
    if half > 0:
        c.drawRect(skia.Rect.MakeLTRB(cx - w * .27, deck - 6, cx, deck + w * .016), fill(GOLD, al * .6 * half))
    # towers
    for xt in (x1, x2):
        R = skia.Rect.MakeLTRB(xt - tw_ / 2, top, xt + tw_ / 2, deck + w * .12)
        if not gold: c.drawRect(R, fill(tower_col, al)); c.drawRect(skia.Rect.MakeLTRB(xt - tw_ / 2 - 4, top - 6, xt + tw_ / 2 + 4, top + 8), fill(STONE_D, al))
        c.drawRect(R, stroke(GOLD if gold else "#6b7290", max(1.5, w * .0025), al * (1 if gold else .7), cap=False))
        for sx in (-1, 1):   # twin pointed arches
            ax = xt + sx * tw_ * .22; aw = tw_ * .3; ay0 = deck + 2; ay1 = top + th * .32
            A = skia.Path(); A.moveTo(ax - aw / 2, ay0); A.lineTo(ax - aw / 2, ay1 + aw * .5); A.quadTo(ax - aw / 2, ay1, ax, ay1 - aw * .35)
            A.quadTo(ax + aw / 2, ay1, ax + aw / 2, ay1 + aw * .5); A.lineTo(ax + aw / 2, ay0); A.close()
            c.drawPath(A, fill(SKY if not gold else "#0d1016", al)); c.drawPath(A, stroke(GOLD if gold else "#6b7290", max(1, w * .002), al * .8))
    if lit > 0:
        for k in range(18):
            x = cx - w * .6 + k * w * 1.2 / 17; c.drawCircle(x, deck - w * .02, w * .004, fill("#ffd98a", a * lit)); c.drawCircle(x, deck - w * .02, w * .014, fill("#ffd98a", a * lit * .2, 8))
    c.restore()

def traffic(c, cx, deck, w, t, a=1.0, n=10, seed=3, s=1.0):
    """Little walkers and carts crossing the deck."""
    rnd = random.Random(seed)
    for k in range(n):
        sp = rnd.uniform(.02, .05) * (1 if k % 2 else -1); off = rnd.random()
        u = (off + t * sp) % 1; x = cx - w * .6 + u * w * 1.2
        if k % 4 == 0: cart(c, x, deck - 4, .35 * s * w / 1400, a=a)
        else: person(c, x, deck - 4, 46 * s * w / 1400, a=a, rim=CROWD, step=t * 1.2 + k * .3)

def cart(c, x, y, s, a=1.0, color="#07080b"):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawRect(skia.Rect.MakeXYWH(-60, -70, 120, 50), fill(color, a)); c.drawCircle(-36, -16, 18, fill(color, a)); c.drawCircle(36, -16, 18, fill(color, a))
    H = skia.Path(); H.moveTo(70, -40); H.lineTo(150, -40); H.lineTo(170, -100); H.lineTo(190, -90); H.lineTo(160, -30); H.lineTo(150, 0); H.lineTo(140, -30); H.lineTo(90, -30); H.lineTo(84, 0); H.close()
    c.drawPath(H, fill(color, a)); c.restore()

def barrier(c, x, y, s, a=1.0, p=1.0, sign=1.0):
    """Wooden toll barrier with a hand-painted TOLL sign. p builds it plank by plank."""
    c.save(); c.translate(x, y); c.scale(s, s)
    for k, (x0, x1) in enumerate(((-150, -120), (120, 150))):
        q = seg(p, k * .15, k * .15 + .3)
        if q > 0: c.drawRect(skia.Rect.MakeLTRB(x0, -160 * q, x1, 0), fill("#6b4a2b", a))
    for k, yy in enumerate((-140, -90)):
        q = seg(p, .3 + k * .2, .55 + k * .2)
        if q > 0:
            c.drawRect(skia.Rect.MakeXYWH(-180, yy, 360 * eo(q), 24), fill("#8a5e34", a))
            for j in range(6): c.drawRect(skia.Rect.MakeXYWH(-180 + j * 60, yy, 30, 24), fill("#e8e2d2", a * .55 * q))
    if sign > 0:
        q = eo(sign); c.drawRect(skia.Rect.MakeXYWH(196, -260, 14, 260), fill("#5a3c22", a * q))
        c.save(); c.translate(203, -250); c.rotate(-4 * (1 - q)); c.drawRect(skia.Rect.MakeXYWH(-90, -10, 180, 90), fill("#e8dcbc", a * q))
        c.drawRect(skia.Rect.MakeXYWH(-90, -10, 180, 90), stroke("#3a2618", 4, a * q))
        text(c, "TOLL", 0, 58, 54, "serifb", "#8e1f18", a * q); c.restore()
    c.restore()

def toll_board(c, cx, cy, rows, p, a=1.0, w=980, strike=()):
    h = 150 + len(rows) * 92; panel(c, cx, cy, w, h, a)
    label(c, "BROOKLYN BRIDGE TOLLS · 1883", cx, cy - h / 2 + 70, 30, seg(p, 0, .3), a=a)
    for i, (what, price) in enumerate(rows):
        q = seg(p, .15 + i * .18, .35 + i * .18); y = cy - h / 2 + 160 + i * 92
        text(c, what, cx - w / 2 + 60, y, 46, "sansb", WHITE, a * q, align="l")
        text(c, price, cx + w / 2 - 60, y, 52, "disp", GOLD, a * q, align="r")
        if i in strike: c.drawLine(cx - w / 2 + 40, y - 16, cx - w / 2 + 40 + (w - 80) * eo(strike[i]), y - 16, stroke(RED, 8, a))

def coin(c, x, y, r, a=1.0, lab="1¢"):
    c.drawCircle(x, y, r, fill("#b8893a", a)); c.drawCircle(x, y, r * .82, stroke("#7a5520", r * .08, a)); text(c, lab, x, y + r * .3, r * .8, "sansb", "#3a2610", a)

def elephant(c, x, y, s, a=1.0, t=0.0, color="#07080b", rim=None):
    c.save(); c.translate(x, y); c.scale(s, s)
    for k in range(4):
        sw = math.sin(t * 5 + k * 1.6) * 10; lx = -70 + k * 46
        c.drawRoundRect(skia.Rect.MakeXYWH(lx + sw, -80, 34, 80), 10, 10, fill(color, a))
    c.drawOval(skia.Rect.MakeLTRB(-110, -200, 110, -60), fill(color, a))
    c.drawCircle(120, -150, 54, fill(color, a)); c.drawOval(skia.Rect.MakeLTRB(80, -200, 140, -110), fill("#111520", a))
    T = skia.Path(); T.moveTo(160, -150); T.cubicTo(200, -110, 190, -40, 175 + math.sin(t * 3) * 10, -10); c.drawPath(T, stroke(color, 22, a))
    if rim: c.drawOval(skia.Rect.MakeLTRB(-110, -200, 110, -60), stroke(rim, 3, a * .7))
    c.restore()

def hatman(c, x, y, s, a=1.0, rim=PARK, color="#07080b", moustache=False):
    """The con man: bust in a bowler hat (silhouette only). The hat is drawn over the head outline."""
    if a <= 0: return
    figure(c, x, y, s, color=color, a=a, hat=False, rim=rim)
    c.save(); c.translate(x, y); c.scale(s, s)
    B = skia.Path(); B.addOval(skia.Rect.MakeLTRB(-90, -262, 90, -238))
    C = skia.Path(); C.moveTo(-58, -250); C.cubicTo(-62, -336, 62, -336, 58, -250); C.close()
    if rim:
        for Q in (B, C): c.drawPath(Q, fill(rim, a * .45, 14))
    for Q in (B, C): c.drawPath(Q, fill(color, a))
    if rim:
        for Q in (B, C): c.drawPath(Q, stroke(rim, 2.5, a * .85))
        c.drawRect(skia.Rect.MakeLTRB(-57, -266, 57, -256), fill(rim, a * .55))
    c.restore()

def office(c, cx, cy, a=1.0, door_txt="PROPERTY OFFICE", empty=0.0, t=0.0):
    """An office: frosted door with lettering, a desk with a nameplate and papers."""
    c.drawRect(skia.Rect.MakeXYWH(cx - 900, cy - 440, 1800, 760), fill("#1a1c22", a))
    c.drawRect(skia.Rect.MakeXYWH(cx - 900, cy + 320, 1800, 200), fill("#2a2016", a))
    c.drawRect(skia.Rect.MakeXYWH(cx - 760, cy - 360, 340, 640), fill("#3a2a1a", a))
    c.drawRect(skia.Rect.MakeXYWH(cx - 730, cy - 330, 280, 300), fill("#c9cfbf", a * .35))
    text(c, door_txt.split()[0], cx - 590, cy - 210, 34, "serifb", GOLD, a); text(c, " ".join(door_txt.split()[1:]), cx - 590, cy - 160, 34, "serifb", GOLD, a)
    c.drawCircle(cx - 460, cy + 20, 12, fill(GOLD, a))
    # window with a small bridge
    c.drawRect(skia.Rect.MakeXYWH(cx + 260, cy - 380, 520, 360), fill("#20273c", a))
    c.save(); c.clipRect(skia.Rect.MakeXYWH(cx + 260, cy - 380, 520, 360)); bbridge(c, cx + 520, cy - 110, 700, a=a, lit=.6); c.restore()
    c.drawRect(skia.Rect.MakeXYWH(cx + 260, cy - 380, 520, 360), stroke("#3a2a1a", 16, a, cap=False)); c.drawLine(cx + 520, cy - 380, cx + 520, cy - 20, stroke("#3a2a1a", 10, a))
    if empty < 1: hatman(c, cx + 60, cy + 210, 1.0, a=a * (1 - empty))
    c.drawRect(skia.Rect.MakeXYWH(cx - 320, cy + 120, 800, 40), fill("#5a3c22", a)); c.drawRect(skia.Rect.MakeXYWH(cx - 300, cy + 160, 760, 220), fill("#3a2618", a))
    c.drawRect(skia.Rect.MakeXYWH(cx - 120, cy + 60, 240, 60), fill("#2a1f14", a)); text(c, "PRIVATE", cx, cy + 102, 30, "serifb", GOLD, a)
    for k in range(4): c.drawRect(skia.Rect.MakeXYWH(cx + 200 + k * 6, cy + 90 - k * 8, 200, 30), fill("#e8e2d2", a * .85))

def step_head(c, cx, n, s, t, y=110):
    label(c, f"STEP {n}", cx, y, 30, seg(t, .05, .8))
    text(c, s, cx, y + 100, 80, "disp", WHITE, ap(t, .15))

def tomb(c, cx, base, w, a=1.0, color=STONE):
    """A domed granite mausoleum on columns (Grant's Tomb style, simplified)."""
    h = w * .9
    c.drawRect(skia.Rect.MakeXYWH(cx - w / 2, base - h * .45, w, h * .45), fill(color, a))
    for k in range(7): c.drawRect(skia.Rect.MakeXYWH(cx - w * .44 + k * w * .14, base - h * .42, w * .05, h * .38), fill(STONE_D, a))
    c.drawRect(skia.Rect.MakeXYWH(cx - w * .52, base - h * .5, w * 1.04, h * .07), fill("#5a6078", a))
    c.drawRect(skia.Rect.MakeXYWH(cx - w * .3, base - h * .72, w * .6, h * .22), fill(color, a))
    for k in range(9): c.drawRect(skia.Rect.MakeXYWH(cx - w * .27 + k * w * .066, base - h * .7, w * .025, h * .18), fill(STONE_D, a))
    c.drawArc(skia.Rect.MakeLTRB(cx - w * .26, base - h * .95, cx + w * .26, base - h * .5), 180, 180, True, fill(color, a))
    c.drawRect(skia.Rect.MakeXYWH(cx - w * .6, base, w * 1.2, 16), fill("#5a6078", a))

def liberty(c, cx, base, h, a=1.0, color="#3d5a55", rim="#7fb3a6"):
    """The Statue of Liberty, simple silhouette on a pedestal."""
    s = h / 1000; c.save(); c.translate(cx, base); c.scale(s, s)
    c.drawRect(skia.Rect.MakeXYWH(-130, -300, 260, 300), fill(STONE, a)); c.drawRect(skia.Rect.MakeXYWH(-160, -320, 320, 30), fill("#5a6078", a))
    P = skia.Path(); P.moveTo(-90, -320); P.lineTo(-60, -700); P.lineTo(-40, -760); P.lineTo(40, -760); P.lineTo(70, -640); P.lineTo(90, -320); P.close()
    c.drawPath(P, fill(color, a)); c.drawCircle(0, -800, 44, fill(color, a))
    for k in range(7):
        ang = math.radians(-160 + k * 23); c.drawLine(0, -820, 80 * math.cos(ang), -820 + 80 * math.sin(ang), stroke(color, 10, a))
    c.drawLine(40, -740, 90, -950, stroke(color, 30, a)); c.drawRect(skia.Rect.MakeXYWH(70, -990, 40, 40), fill(color, a))
    c.drawCircle(90, -1010, 22, fill("#ffcf7a", a)); c.drawCircle(90, -1010, 60, fill("#ffcf7a", a * .25, 20))
    c.drawRect(skia.Rect.MakeXYWH(-90, -680, 50, 90), fill("#2f4844", a))
    c.drawPath(P, stroke(rim, 3, a * .6)); c.restore()

def museum(c, cx, base, w, a=1.0, color=STONE):
    h = w * .5
    c.drawRect(skia.Rect.MakeXYWH(cx - w / 2, base - h, w, h), fill(color, a))
    for k in range(3):
        x = cx - w * .3 + k * w * .3
        A = skia.Path(); A.addRect(skia.Rect.MakeXYWH(x - w * .08, base - h * .7, w * .16, h * .7)); c.drawPath(A, fill(SKY, a))
        c.drawArc(skia.Rect.MakeXYWH(x - w * .08, base - h * .8, w * .16, h * .2), 180, 180, True, fill(SKY, a))
    for k in range(4): c.drawRect(skia.Rect.MakeXYWH(cx - w * .46 + k * w * .3, base - h * .95, w * .04, h * .95), fill("#5a6078", a))
    c.drawRect(skia.Rect.MakeXYWH(cx - w * .52, base - h * 1.05, w * 1.04, h * .12), fill("#5a6078", a))

def garden_tower(c, cx, base, h, a=1.0, color=STONE):
    w = h * .9
    c.drawRect(skia.Rect.MakeXYWH(cx - w / 2, base - h * .35, w, h * .35), fill(color, a))
    for k in range(6): c.drawArc(skia.Rect.MakeXYWH(cx - w * .45 + k * w * .15, base - h * .3, w * .12, h * .12), 180, 180, True, fill(SKY, a))
    c.drawRect(skia.Rect.MakeXYWH(cx - w * .1, base - h * .9, w * .2, h * .55), fill(color, a))
    for k in range(4): c.drawRect(skia.Rect.MakeXYWH(cx - w * .05, base - h * .85 + k * h * .12, w * .1, h * .06), fill(SKY, a))
    P = skia.Path(); P.moveTo(cx - w * .12, base - h * .9); P.lineTo(cx, base - h); P.lineTo(cx + w * .12, base - h * .9); P.close(); c.drawPath(P, fill(color, a))

def lots(c, cx, cy, cols, rows, cw, ch, a=1.0, p=1.0, color=GOLD, n=None):
    n = n or cols * rows
    for i in range(n):
        q = seg(p, i / n * .7, i / n * .7 + .3); x = cx - cols * cw / 2 + (i % cols) * cw; y = cy - rows * ch / 2 + (i // cols) * ch
        c.drawRect(skia.Rect.MakeXYWH(x + 6, y + 6, cw - 12, ch - 12), fill(color, a * .14 * q)); c.drawRect(skia.Rect.MakeXYWH(x + 6, y + 6, cw - 12, ch - 12), stroke(color, 3, a * q))
        text(c, str(i + 1), x + cw / 2, y + ch / 2 + 12, 34, "sansb", color, a * q)

def hat_icon(c, x, y, s, a=1.0, color="#0b0c10", rim=POL):
    """A lawman's peaked hat."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawOval(skia.Rect.MakeLTRB(-80, -70, 80, -10), fill(color, a)); c.drawRect(skia.Rect.MakeLTRB(-60, -50, 60, -6), fill(color, a))
    V = skia.Path(); V.moveTo(-64, -10); V.cubicTo(-30, 14, 50, 16, 80, -2); V.lineTo(60, -14); V.close(); c.drawPath(V, fill("#1a1d26", a))
    c.drawOval(skia.Rect.MakeLTRB(-80, -70, 80, -10), stroke(rim, 3, a * .8)); c.drawCircle(0, -34, 9, fill(GOLD, a))
    c.restore()

def coat(c, x, y, s, a=1.0, color="#0d0f16", rim=POL):
    c.save(); c.translate(x, y); c.scale(s, s)
    P = skia.Path(); P.moveTo(-50, 0); P.lineTo(-110, 60); P.lineTo(-120, 420); P.lineTo(120, 420); P.lineTo(110, 60); P.lineTo(50, 0); P.lineTo(0, 120); P.close()
    c.drawPath(P, fill(color, a)); c.drawPath(P, stroke(rim, 3, a * .6))
    for k in range(4): c.drawCircle(18, 160 + k * 60, 8, fill(GOLD, a * .8))
    c.restore()

def coat_person(c, x, y, h, a=1.0, step=0.0, rim=PARK):
    """Full-body silhouette in a long coat and peaked hat (the escape)."""
    person(c, x, y, h, a=a, rim=rim, step=step)
    s = h / 300; c.save(); c.translate(x, y); c.scale(s, s)
    P = skia.Path(); P.moveTo(-36, -250); P.lineTo(36, -250); P.lineTo(52, -40); P.lineTo(-52, -40); P.close(); c.drawPath(P, fill("#07080b", a)); c.drawPath(P, stroke(rim, 3, a * .7))
    c.restore()
    hat_icon(c, x, y - h * .95, h / 600, a=a, rim=rim)

def newspaper2(ctx, x, y, w, h, rot, kicker, head, sub, a=1.0, hp=1.0, circle=0.0):
    newspaper(ctx, x, y, w, h, rot, head, sub, kicker, a=a, hp=hp, circle=circle)

def leaflet(c, x, y, w, a=1.0, p=1.0, rot=-2):
    doc(c, x, y, w, rot=rot, a=a, head="NOTICE", lines=["TO NEW ARRIVALS:", "PUBLIC BUILDINGS", "AND STREETS", "CANNOT BE BOUGHT."], p=p, sig=0, tag="ILLUSTRATION", hsize=.1, lsize=.06)

def calendar_weeks(c, cx, cy, p, a=1.0):
    panel(c, cx, cy, 760, 470, a)
    days = "MTWTFSS"
    for j, d in enumerate(days): text(c, d, cx - 300 + j * 100, cy - 170, 30, "sansb", DIM, a)
    for i in range(4):
        for j in range(7):
            x = cx - 300 + j * 100; y = cy - 100 + i * 80
            c.drawRoundRect(skia.Rect.MakeXYWH(x - 40, y - 30, 80, 60), 8, 8, stroke("#2e3446", 3, a))
            if j in (1, 4):
                q = seg(p, (i * 2 + (j == 4)) / 8 * .8, (i * 2 + (j == 4)) / 8 * .8 + .15)
                if q > 0: text(c, "SOLD", x, y + 10, 22, "sansb", RED, a * q)

# ================================================================== scenes
def sc_cold(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        sky(c, W, H, dawn=.5 + .2 * seg(t, 0, d)); c.drawCircle(W * .78, H * .72, 120, fill("#ffcf7a", .25, 50))
        skyline(c, W, H * .7, 13, "#1a1e2c", lit=.12)
        water(c, W, H, H * .74, t)
        bbridge(c, cx, H * .64, 1700)
        traffic(c, cx, H * .64, 1700, t, n=16)
        label(c, "NEW YORK · AROUND 1900", cx, 90, 34, seg(t, .1, 1.3))
        text(c, "THE BROOKLYN BRIDGE", cx, 190, 80, "disp", WHITE, ap(t, .5))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        sky(c, W, H, dawn=.7)
        c.drawLine(-100, H * .05, W * .6, H * .62, stroke("#7d86a3", 10)); c.drawLine(-100, H * .12, W * .6, H * .66, stroke("#7d86a3", 6, .7))
        for k in range(12): c.drawLine(k * 120, H * .05 + k * 120 * .6, k * 120, H * .78, stroke("#7d86a3", 2, .5))
        c.drawRect(skia.Rect.MakeLTRB(0, H * .78, W, H), fill("#2a2016"))
        for k in range(30): c.drawLine(k * 70, H * .78, k * 70 - 160, H, stroke("#1c150e", 4))
        barrier(c, cx + 220, H * .86, 1.5, p=seg(t, .2, d * .75), sign=seg(t, d * .6, d * .8))
        person(c, cx - 300, H * .9, 420, rim=MARK, arms=.5 + .5 * abs(math.sin(t * 5)))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        sky(c, W, H, dawn=.7)
        c.drawRect(skia.Rect.MakeLTRB(0, H * .8, W, H), fill("#2a2016"))
        barrier(c, cx, H * .82, .9, a=.6)
        figure(c, cx - 480, H + 30, 1.6, rim=MARK)
        cop(c, cx + 480 + (1 - ap(t, .1, 1)) * 400, H + 30, 1.7)
        text(c, "“WHAT ARE YOU DOING?”", cx + 300, 170, 50, "serifb", POL, ap(t, .3))
        text(c, "“COLLECTING TOLLS.", cx - 330, 300, 52, "serifb", MARK, ap(t, d * .4))
        text(c, "IT'S MY BRIDGE.”", cx - 330, 370, 52, "serifb", MARK, ap(t, d * .6))
        label(c, "AS THE STORY IS TOLD", cx, 1040, 24, seg(t, .2, 1.2), DIM)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        doc(c, cx - 340, cy + 20, 520, rot=-5, head="DEED OF SALE", lines=["THE BROOKLYN BRIDGE,", "WITH ALL ITS TOLLS,", "SOLD TO THE BEARER."], p=seg(t, .1, d * .4), sig=seg(t, d * .5, d * .8), seal=True)
        doc(c, cx + 300, cy + 40, 440, rot=4, head="RECEIPT", lines=["RECEIVED IN FULL", "FOR ONE BRIDGE."], p=seg(t, d * .3, d * .6), sig=1, hsize=.09)
        magnifier(c, cx - 200, cy + 230, 120, a=ap(t, d * .7))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        sky(c, W, H, dawn=.3); water(c, W, H, H * .8, t)
        bbridge(c, cx, H * .72, 1500, a=.8)
        hatman(c, cx, H + 40, 1.5, a=ap(t, d * .3), color="#05060a")
        text(c, "WHO SOLD HIM THE BRIDGE?", cx, 150, 72, "disp", WHITE, ap(t, .2))
        text(c, "AND WAS HE WHO HE SAID HE WAS?", cx, 240, 48, "disp", GOLD, ap(t, d * .5))
        c.restore()

def sc_title(ctx):
    c, cx, cy, t = ctx.c, ctx.cx, ctx.cy, ctx.t
    bbridge(c, cx, cy - 20, 1100 * (1 + .02 * t), gold=1, reveal=seg(t, 0, 1.2))
    label(c, "CASE CLOSED FILES  ·  NO. 013", cx, cy - 400, 26, seg(t, .1, .7))
    text(c, "THE BRIDGE", cx, cy + 230 + (1 - ap(t, .2, .6)) * 30, 110, "disp", WHITE, ap(t, .2, .6), spacing=4)
    text(c, "FOR SALE", cx, cy + 360 + (1 - ap(t, .5, .6)) * 30, 140, "disp", GOLD, ap(t, .5, .6), spacing=8)
    text(c, "A true story · New York, 1883-1928", cx, cy + 440, 34, "serif", WHITE, ap(t, 1.0) * .8)

def sc_bridge(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        sky(c, W, H, dawn=.2); water(c, W, H, H * .78, t)
        bbridge(c, cx, H * .68, 1600, reveal=seg(t, 0, d * .8))
        label(c, "THE BRIDGE, AS PEOPLE SAW IT THEN", cx, 120, 32, seg(t, .2, 1.4))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        sky(c, W, H, dawn=.2); water(c, W, H, H * .82, t)
        bbridge(c, cx + 120, H * .72, 1500, lit=seg(t, d * .3, d * .5))
        tx = cx + 120 - 1500 * .27; top = H * .72 - 1500 * .3
        q = seg(t, d * .55, d * .8); c.drawLine(tx - 130, H * .72, tx - 130, H * .72 - (H * .72 - top) * eo(q), stroke(GOLD, 5))
        text(c, "276 FT", tx - 290, H * .72 - (H * .72 - top) * .5, 50, "disp", GOLD, ap(t, d * .75), align="r")
        panel(c, 330, 190, 520, 230, ap(t, .1)); label(c, "OPENED", 330, 135, 26, seg(t, .2, 1)); text(c, "24 MAY 1883", 330, 230, 70, "disp", WHITE, ap(t, .3))
        text(c, "LONGEST SUSPENSION BRIDGE IN THE WORLD", cx + 260, 110, 40, "sansb", WHITE, ap(t, d * .3), spacing=2)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        sky(c, W, H, dawn=.4); water(c, W, H, H * .82, t)
        bbridge(c, cx, H * .72, 1500); traffic(c, cx, H * .72, 1500, t, n=22, seed=8)
        label(c, "COST", cx, 120, 30, seg(t, .1, .8)); counter(c, 16e6 * eo(seg(t, .2, d * .6)), cx, 240, 110, ap(t, .2))
        text(c, "AROUND", cx - 430, 230, 34, "sansb", DIM, ap(t, .3))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        sky(c, W, H, dawn=.15); water(c, W, H, H * .82, t)
        bbridge(c, cx, H * .72, 1700)
        for k in range(7):
            x = (k * 230 + t * 70) % (W + 400) - 200
            elephant(c, x, H * .72 - 6, .5, t=t + k, rim="#5a6078")
        label(c, "MAY 1884 · P. T. BARNUM", cx, 110, 32, seg(t, .1, 1.2))
        counter(c, min(21, 21 * seg(t, .3, d * .7) + .5), cx, 230, 110, ap(t, .2), prefix="", suffix=" ELEPHANTS")
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        toll_board(c, cx - 230, cy + 30, [("ON FOOT", "1 CENT"), ("HORSE AND RIDER", "5 CENTS"), ("A COW", "5 CENTS"), ("A SHEEP OR A HOG", "2 CENTS")], seg(t, d * .12, d * .95), w=1000)
        for k in range(5):
            q = seg(t, .3 + k * .25, .7 + k * .25)
            if q > 0: coin(c, cx + 520 + (k % 2) * 90, cy + 260 - k * 70 * eo(q), 52, a=q, lab="1¢" if k % 2 == 0 else "5¢")
        text(c, "THE BRIDGE CHARGED TOLLS", cx, 90, 52, "disp", WHITE, ap(t, .1))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        sky(c, W, H, dawn=.5); water(c, W, H, H * .82, t)
        bbridge(c, cx, H * .72, 1500, lit=.8); traffic(c, cx, H * .72, 1500, t, n=20, seed=5)
        rnd = random.Random(4)
        for k in range(14):
            age = (t * .5 + k / 14) % 1; x = cx - 600 + rnd.uniform(0, 1200)
            coin(c, x, H * .66 - age * 260, 26, a=(1 - age) * .9, lab="1¢")
        text(c, "MONEY, EVERY DAY", cx, 140, 80, "disp", GOLD, ap(t, .2))
        text(c, "REMEMBER THE TOLLS", cx, 230, 40, "sansb", WHITE, ap(t, d * .4), spacing=4)
        c.restore()

def sc_arrivals(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        liner(ctx, t, d, lab="NEW YORK HARBOUR")
        text(c, "MILLIONS OF NEWCOMERS", cx, 230, 70, "disp", WHITE, ap(t, d * .3))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, H * .86, W, H), fill("#101218"))
        queue(c, 200, W - 200, H * .9, 9, h=360, papers=1, t=t, move=t * 20, rim=MARK)
        for i, s in enumerate(("POOR", "HOPEFUL", "NEW TO THE CITY")):
            text(c, s, cx - 520 + i * 520, 180, 60, "disp", GOLD if i == 1 else WHITE, ap(t, .2 + i * .6))
        label(c, "SOME HAD SAVED FOR YEARS", cx, 290, 30, seg(t, d * .5, d * .8))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        sky(c, W, H, dawn=.6); c.drawRect(skia.Rect.MakeLTRB(0, H * .72, W, H), fill("#1a2418"))
        water(c, W, H, H * .8, t, color="#0e1a1c")
        A = skia.Path(); A.moveTo(cx - 600, H * .72); A.lineTo(cx + 600, H * .72); A.lineTo(cx + 600, H * .9); A.lineTo(cx + 260, H * .9)
        A.quadTo(cx, H * .62, cx - 260, H * .9); A.lineTo(cx - 600, H * .9); A.close(); c.drawPath(A, fill("#4a4436"))
        c.drawRect(skia.Rect.MakeXYWH(cx - 440, H * .72 - 170, 170, 170), fill("#3a3226")); P = skia.Path(); P.moveTo(cx - 460, H * .72 - 170); P.lineTo(cx - 355, H * .72 - 250); P.lineTo(cx - 250, H * .72 - 170); P.close(); c.drawPath(P, fill("#2a2218"))
        c.drawRect(skia.Rect.MakeXYWH(cx - 250, H * .72 - 90, 280, 18), fill("#8a5e34"))
        person(c, cx - 140, H * .72, 220, rim=GOLD); coin(c, cx - 60, H * .72 - 190, 22)
        label(c, "A BRIDGE COULD BELONG TO ONE MAN", cx, 110, 34, seg(t, .1, 1.3))
        text(c, "WITH A TOLL TO CROSS IT", cx, 200, 54, "disp", GOLD, ap(t, d * .4))
        label(c, "ILLUSTRATION", cx + 700, 1050, 18, 1, DIM, rule=False)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        figure(c, cx - 360, H + 40, 1.7, rim=MARK, hat=False)
        for k, (bx, by, r) in enumerate(((cx - 170, cy - 60, 18), (cx - 120, cy - 130, 28))): c.drawCircle(bx, by, r, fill(PAPER, .8 * ap(t, .2 + k * .2)))
        panel(c, cx + 300, cy - 180, 760, 420, ap(t, .5))
        c.save(); c.clipRect(skia.Rect.MakeXYWH(cx - 70, cy - 380, 740, 400)); barrier(c, cx + 300, cy - 30, .8, a=ap(t, .6)); c.restore()
        text(c, "A JOB FOR LIFE", cx + 300, cy + 140, 80, "disp", GOLD, ap(t, d * .5))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        cop_like = figure; cop_like(c, cx - 420, H + 30, 1.5, rim="#9aa3b5", hat=False)
        hatman(c, cx + 420, H + 30, 1.5, rim="#6b7290", color="#05060a", moustache=False)
        doc(c, cx, cy - 20, 360, rot=-4, head="PASSENGERS", lines=["NAME ......", "FROM ......", "SAVINGS ...."], p=seg(t, .2, d * .6), sig=0, tag="ILLUSTRATION", hsize=.09)
        for k in range(3):
            q = seg(t, d * (.55 + k * .1), d * (.75 + k * .1))
            if q > 0: coin(c, cx + 300 - 600 * eo(q), cy + 260 - math.sin(q * math.pi) * 120, 30, a=q, lab="$")
        label(c, "BY ONE ACCOUNT: SHIP STEWARDS WERE PAID", cx, 110, 32, seg(t, .1, 1.3))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        c.drawCircle(cx, cy + 100, 380, fill("#ffcf7a", .12 * ap(t, .2), 80))
        hatman(c, cx, H + 40, 1.6, a=ap(t, d * .5) * .9, color="#05060a")
        text(c, "ALL THEY NEEDED:", cx, 180, 60, "disp", WHITE, ap(t, .1))
        text(c, "A SALESMAN", cx, 290, 100, "disp", GOLD, ap(t, d * .35))
        c.restore()

def sc_man(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        c.drawCircle(cx, cy + 120, 420, fill("#ffcf7a", .14, 80))
        hatman(c, cx, H + 40, 1.9, a=ap(t, .1))
        label(c, "THE MAN HISTORY KNOWS AS", cx, 100, 30, seg(t, .1, 1.2))
        text(c, "GEORGE C. PARKER", cx, 210, 96, "disp", GOLD, ap(t, .4))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        hatman(c, cx - 520, H + 40, 1.7)
        label(c, "THE USUAL ACCOUNT", cx + 260, 200, 32, seg(t, .1, 1.0))
        for i, s in enumerate(("BORN 1860, NEW YORK", "IRISH PARENTS", "HIGH SCHOOL", "THEN: CONNING PEOPLE")):
            text(c, s, cx - 120, 330 + i * 110, 56, "sansb", GOLD if i == 3 else WHITE, ap(t, .3 + i * d * .2), align="l")
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        hatman(c, cx, H + 40, 1.6)
        for i, (s, x, y, r) in enumerate((("MR. ROBERTS", cx - 520, 300, -6), ("MR. TAYLOR", cx + 520, 260, 5), ("JAMES J. O'BRIEN", cx - 460, 560, 4), ("WARDEN KENNEDY", cx + 480, 560, -5))):
            nametag(c, s, x, y, 52, a=ap(t, .2 + i * d * .2), rot=r)
        label(c, "HIS NAMES", cx, 110, 32, seg(t, .1, 1))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        office(c, cx, cy + 30)
        doc(c, cx - 290, cy + 60, 300, rot=-8, head="DEED", lines=["THE BROOKLYN", "BRIDGE"], p=1, sig=1, seal=True, hsize=.12, lsize=.07)
        stamp(c, "FORGED", cx - 290, cy + 90, 64, seg(t, d * .6, d * .6 + .3), rot=-12)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        quote_card(c, cx, cy - 190, ["A smooth, high-pressure salesman."], "DETECTIVE CHARLES KANE, AS QUOTED", a=ap(t, .1), size=54, w=1400)
        quote_card(c, cx, cy + 190, ["An aristocrat of crookdom."], "THE NEW YORK POLICE", a=ap(t, d * .5), size=54, w=1400)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        sky(c, W, H, dawn=.3); water(c, W, H, H * .82, t)
        bbridge(c, cx, H * .72, 1500, lit=.5)
        hat_icon(c, cx - 600, 330, 1.6, a=ap(t, d * .2), rim=GOLD)
        text(c, "?", cx - 600, 200, 90, "disp", GOLD, ap(t, d * .3))
        text(c, "BUT FIRST,", cx + 200, 180, 60, "disp", WHITE, ap(t, d * .55))
        text(c, "THE BRIDGE", cx + 200, 280, 100, "disp", GOLD, ap(t, d * .65))
        c.restore()

def sc_trick(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        text(c, "HOW IT WORKED", cx, 220, 110, "disp", WHITE, ap(t, .1))
        for i, n in enumerate(("THE MARK", "THE OFFICE", "THE WALK", "THE PRICE", "VANISH")):
            x = cx - 520 + (i % 3) * 520 if i < 3 else cx - 260 + (i - 3) * 520; y = cy + (0 if i < 3 else 230)
            q = ap(t, .3 + i * .15)
            panel(c, x, y + 40, 440, 180, q); text(c, str(i + 1), x - 150, y + 66, 70, "disp", GOLD, q); text(c, n, x + 40, y + 56, 40, "sansb", WHITE, q, spacing=2)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        step_head(c, cx, 1, "THE MARK", t)
        person(c, cx - 120, H * .95, 520, rim=MARK, step=t * .3)
        c.drawRoundRect(skia.Rect.MakeXYWH(cx + 10, H * .95 - 150, 150, 110), 10, 10, fill("#5a3c22")); c.drawRect(skia.Rect.MakeXYWH(cx + 60, H * .95 - 170, 50, 22), stroke("#5a3c22", 8))
        panel(c, cx + 330, cy + 40, 300, 120, ap(t, .5)); text(c, "SAVINGS", cx + 330, cy + 58, 44, "sansb", GOLD, ap(t, .5))
        panel(c, cx + 330, cy + 190, 300, 120, ap(t, .9)); text(c, "BIG HOPES", cx + 330, cy + 208, 44, "sansb", WHITE, ap(t, .9))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        c.save(); c.translate(cx, cy + 120); c.scale(.62, .62); c.translate(-cx, -cy)
        office(c, cx, cy, door_txt="PROPERTY OFFICE")
        c.restore()
        doc(c, cx + 250, cy + 170, 280, rot=6, head="DEED", lines=["THE BROOKLYN", "BRIDGE"], p=1, sig=1, seal=True, hsize=.12, lsize=.07)
        step_head(c, cx, 2, "THE OFFICE", t)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        sky(c, W, H, dawn=.5); water(c, W, H, H * .86, t)
        bbridge(c, cx, H * .78, 1500)
        rnd = random.Random(9)
        for k in range(12):
            sp = rnd.uniform(.03, .05); u = (rnd.random() + t * sp) % 1; x = cx - 600 + u * 1200
            person(c, x, H * .78 - 4, 70, rim=CROWD, step=t + k * .2)
            ph = (t * .8 + k * .37) % 1
            if ph < .5: coin(c, x, H * .78 - 110 - ph * 80, 16, a=(1 - ph * 2), lab="1¢")
        hatman(c, cx - 200, H + 60, 1.0); figure(c, cx + 200, H + 60, 1.0, rim=MARK, hat=False)
        step_head(c, cx, 3, "THE WALK", t)
        text(c, "EVERY ONE, A TOLL", cx, 340, 46, "sansb", GOLD, ap(t, d * .5), spacing=3)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        step_head(c, cx, 4, "THE PRICE", t)
        label(c, "A VISITOR FROM INDIANA", cx, 340, 30, seg(t, d * .15, d * .4))
        panel(c, cx - 240, cy + 140, 440, 260, ap(t, d * .3)); counter(c, 1000 * eo(seg(t, d * .3, d * .55)), cx - 240, cy + 150, 96, ap(t, d * .3)); text(c, "CASH", cx - 240, cy + 230, 40, "sansb", WHITE, ap(t, d * .35), spacing=4)
        panel(c, cx + 240, cy + 140, 440, 260, ap(t, d * .55)); counter(c, 4000 * eo(seg(t, d * .55, d * .8)), cx + 240, cy + 150, 96, ap(t, d * .55), color=WHITE); text(c, "IN INSTALMENTS", cx + 240, cy + 230, 32, "sansb", DIM, ap(t, d * .6), spacing=3)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        step_head(c, cx, 5, "VANISH", t)
        c.save(); c.translate(cx, cy + 160); c.scale(.55, .55); c.translate(-cx, -cy)
        office(c, cx, cy, empty=seg(t, d * .3, d * .7))
        c.restore()
        for k in range(4): banknote(c, cx - 380 + k * 40, cy + 330 - k * 12, 200, rot=-8 + k * 5, a=1 - seg(t, d * .3, d * .6), txt="100")
        stamp(c, "GONE", cx + 360, cy + 40, 90, seg(t, d * .65, d * .65 + .3), rot=-10)
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        sky(c, W, H, dawn=.7)
        c.drawRect(skia.Rect.MakeLTRB(0, H * .8, W, H), fill("#2a2016"))
        barrier(c, cx - 150, H * .84, 1.1)
        person(c, cx - 420, H * .86, 380, rim=MARK)
        person(c, cx + 520 - 260 * eo(seg(t, .2, d * .5)), H * .86, 400, rim=POL, step=t * .6 * (1 - seg(t, d * .5, d * .52)))
        text(c, "THE NEW OWNER?", cx, 120, 70, "disp", WHITE, ap(t, .1))
        stamp(c, "MOVED ALONG", cx, 290, 80, seg(t, d * .6, d * .6 + .3), rot=-6)
        label(c, "AS THE STORY GOES", cx, 1040, 24, seg(t, .2, 1.2), DIM)
        c.restore()

def sc_others(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        for k in range(5):
            x = cx - 640 + k * 320
            if k == 2: hatman(c, x, H + 40, 1.2)
            elif k % 2 == 0: hatman(c, x, H + 40, 1.0, rim="#5a6078", a=ap(t, .4 + k * .15))
            else: figure(c, x, H + 40, 1.0, rim="#5a6078", hat=False, a=ap(t, .4 + k * .15))
            if k != 2: text(c, "?", x, H - 420, 80, "disp", DIM, ap(t, .6 + k * .15))
        text(c, "NOT THE ONLY ONE", cx, 200, 100, "disp", WHITE, ap(t, d * .3))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        panel(c, cx - 440, cy + 40, 760, 440, ap(t, .1))
        hatman(c, cx - 440, cy + 260, .7, rim="#9aa3b5", a=ap(t, .1))
        text(c, "REED WADDELL", cx - 440, cy - 100, 56, "disp", WHITE, ap(t, .2)); label(c, "1880s-1890s · SAID TO", cx - 440, cy - 40, 26, seg(t, .3, 1.2))
        panel(c, cx + 440, cy + 40, 760, 440, ap(t, d * .45))
        hatman(c, cx + 340, cy + 260, .7, rim="#9aa3b5", a=ap(t, d * .45)); hatman(c, cx + 540, cy + 260, .7, rim="#9aa3b5", a=ap(t, d * .5))
        text(c, "THE GONDORFS", cx + 440, cy - 100, 56, "disp", WHITE, ap(t, d * .45)); label(c, "CHARLES AND FRED", cx + 440, cy - 40, 26, seg(t, d * .5, d * .5 + 1))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        sky(c, W, H, dawn=.4)
        c.drawRect(skia.Rect.MakeLTRB(0, H * .78, W, H), fill("#2a2016"))
        for k in range(12): c.drawLine(k * 160, H * .2, k * 160, H * .78, stroke("#7d86a3", 2, .5))
        px = cx - 300 + 1500 * seg(t, 0, d * .5)
        person(c, px, H * .86, 380, rim=POL, step=t * .7)
        q = seg(t, d * .55, d * .7)
        if q > 0:
            c.drawRect(skia.Rect.MakeXYWH(cx - 10, H * .78 - 300 * q, 20, 300 * q), fill("#5a3c22"))
            c.save(); c.translate(cx, H * .78 - 300 * q); c.drawRect(skia.Rect.MakeXYWH(-230, -150, 460, 160), fill("#e8dcbc", q)); c.drawRect(skia.Rect.MakeXYWH(-230, -150, 460, 160), stroke("#3a2618", 5, q))
            text(c, "BRIDGE", 0, -80, 56, "serifb", "#8e1f18", q); text(c, "FOR SALE", 0, -20, 56, "serifb", "#8e1f18", q); c.restore()
        hatman(c, cx - 500, H + 40, 1.0, rim="#9aa3b5"); hatman(c, cx - 760, H + 40, 1.0, rim="#9aa3b5")
        label(c, "WAIT FOR THE POLICEMAN'S BEAT TO PASS", cx, 100, 30, seg(t, .1, 1.3))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        for i, v in enumerate(("$200", "$300", "$1,000")):
            text(c, v, cx - 420 + i * 420, 200, 90, "disp", WHITE if i < 2 else GOLD, ap(t, .1 + i * .35))
        sky_a = ap(t, d * .45)
        bbridge(c, cx, H * .62, 1500, a=sky_a, half=seg(t, d * .5, d * .7))
        text(c, "HALF THE BRIDGE: $250", cx, H * .62 + 290, 64, "disp", GOLD, ap(t, d * .65))
        label(c, "THE STORY GOES", cx, H * .62 + 360, 24, seg(t, d * .7, d * .7 + 1), DIM)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        panel(c, cx - 520, cy - 40, 620, 340, ap(t, .1))
        text(c, "1900", cx - 520, cy - 60, 110, "disp", GOLD, ap(t, .2)); text(c, "SOLD TO ITALIAN", cx - 520, cy + 30, 34, "sansb", WHITE, ap(t, .4)); text(c, "NEWCOMERS (REPORTEDLY)", cx - 520, cy + 80, 30, "sansb", DIM, ap(t, .5))
        newspaper(ctx, cx + 360, cy + 10, 760, 760, 3, ["AN OLD", "SWINDLE"], "The Brooklyn Bridge sale, 1920", "NEW YORK · 1920", a=ap(t, d * .45), hp=seg(t, d * .45, d * .65))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        liner(ctx, t + 10, d + 20, a=.5, lab="ELLIS ISLAND · 1920s")
        leaflet(c, cx, cy + 40, 560, p=seg(t, .2, d * .8))
        c.restore()

def sc_landmarks(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        skyline(c, W, H * .8, 21, "#1a1e2c", lit=.25, hmin=80, hmax=260)
        hatman(c, cx, H + 40, 1.8)
        text(c, "THINKING BIGGER", cx, 200, 110, "disp", GOLD, ap(t, .2))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        tomb(c, cx + 300, H * .86, 720)
        c.drawRect(skia.Rect.MakeLTRB(0, H * .86 + 16, W, H), fill("#101218"))
        hatman(c, cx - 560, H + 40, 1.5)
        label(c, "GRANT'S TOMB", cx + 300, 120, 40, seg(t, .1, 1))
        text(c, "POSING AS GRANT'S GRANDSON", cx - 100, 240, 48, "sansb", GOLD, ap(t, d * .3), spacing=2)
        stamp(c, "SOLD?", cx + 300, H * .55, 90, seg(t, d * .7, d * .7 + .3), rot=-8)
        label(c, "HE IS SAID TO HAVE", cx, 1040, 24, seg(t, .2, 1.2), DIM)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        base = H * .78; c.drawRect(skia.Rect.MakeLTRB(0, base, W, H), fill("#101218"))
        items = [(lambda x: liberty(c, x, base, 520), "STATUE OF LIBERTY"), (lambda x: museum(c, x, base, 380), "THE MET"),
                 (lambda x: garden_tower(c, x, base, 440), "MADISON SQ. GARDEN"), (lambda x: lots(c, x, base - 140, 3, 2, 110, 110), "CITY HALL PARK LOTS")]
        for i, (fn, nm) in enumerate(items):
            x = cx - 690 + i * 460; q = ap(t, .1 + i * d * .18)
            if q <= 0: continue
            c.saveLayerAlpha(None, int(255 * q)); fn(x); c.restore()
            text(c, nm, x, base + 60, 30, "sansb", WHITE, q, spacing=2)
            stamp(c, "SOLD", x, base - 380 if i else base - 560, 60, seg(t, .5 + i * d * .18, .8 + i * d * .18), rot=-10)
        text(c, "$25,000", cx + 690, base + 120, 50, "disp", GOLD, ap(t, d * .8))
        label(c, "BY VARIOUS ACCOUNTS", cx, 90, 32, seg(t, .1, 1.2))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        calendar_weeks(c, cx - 330, cy + 70, seg(t, .2, d * .7))
        text(c, "TWICE A", cx + 500, cy - 80, 80, "disp", WHITE, ap(t, .2)); text(c, "WEEK?", cx + 500, cy + 20, 100, "disp", GOLD, ap(t, .4))
        stamp(c, "UNPROVEN", cx + 500, cy + 200, 70, seg(t, d * .6, d * .6 + .3), rot=-8)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        panel(c, cx - 440, cy, 760, 420, ap(t, .1)); label(c, "BRIDGE SALES ALONE", cx - 440, cy - 120, 28, seg(t, .2, 1))
        counter(c, 50000 * eo(seg(t, .3, d * .4)), cx - 440, cy + 40, 110, ap(t, .2)); text(c, "A BROOKLYN PAPER", cx - 440, cy + 140, 30, "sansb", DIM, ap(t, .5), spacing=3)
        panel(c, cx + 440, cy, 760, 420, ap(t, d * .5)); label(c, "HIS TOTAL TAKE", cx + 440, cy - 120, 28, seg(t, d * .5, d * .5 + 1))
        counter(c, 1e6 * eo(seg(t, d * .5, d * .72)), cx + 440, cy + 40, 100, ap(t, d * .5), color=WHITE); text(c, "UP TO · POLICE GUESS", cx + 440, cy + 140, 30, "sansb", DIM, ap(t, d * .6), spacing=3)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        hatman(c, cx - 600, H + 40, 1.6)
        text(c, "THE CLEVER ONES", cx + 180, cy - 60, 100, "disp", WHITE, ap(t, d * .3))
        text(c, "ARE THE EASIEST TO FOOL", cx + 180, cy + 60, 70, "disp", GOLD, ap(t, d * .5))
        label(c, "HIS BELIEF, AS A DETECTIVE RECALLED IT", cx + 180, cy + 180, 26, seg(t, d * .6, d * .6 + 1.2), DIM)
        c.restore()

def sc_hat(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        for k in range(4):
            stamp(c, "SOLD", cx - 600 + k * 400, cy - 120, 80, seg(t, .1 + k * .3, .4 + k * .3), rot=-10 + k * 4)
            stamp(c, "CAUGHT", cx - 600 + k * 400, cy + 120, 70, seg(t, d * .5 + k * .2, d * .5 + .3 + k * .2), rot=6 - k * 3, color="#8fb3e0")
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        doc(c, cx - 360, cy + 20, 560, rot=-3, head="1901 · CONVICTED", lines=["SOLD THE BROOKLYN", "BRIDGE TO A TOURIST.", "2 1/2 YEARS,", "SING SING PRISON."], p=seg(t, .1, d * .6), sig=0, hsize=.07, lsize=.05)
        nametag(c, "WILLIAM McCLOUNDY", cx + 420, cy - 60, 54, a=ap(t, d * .3), rot=3)
        text(c, "REMEMBER THIS NAME", cx + 420, cy + 120, 52, "disp", GOLD, ap(t, d * .75))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        prison(ctx, a=.6)
        panel(c, cx, cy - 40, 900, 560, ap(t, .1))
        label(c, "PARKER'S RECORD", cx, cy - 250, 30, seg(t, .1, 1))
        for i, s in enumerate(("FORGERY", "THEFT", "BAD CHEQUES", "SING SING. AGAIN.")):
            text(c, s, cx, cy - 140 + i * 100, 62, "disp", GOLD if i == 3 else WHITE, ap(t, .3 + i * d * .18))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        c.drawCircle(cx, cy, 330, fill("#ffcf7a", .14, 80))
        c.drawRect(skia.Rect.MakeXYWH(cx - 8, cy - 80, 16, 520), fill("#5a3c22")); c.drawCircle(cx, cy - 90, 14, fill("#5a3c22"))
        hat_icon(c, cx, cy - 60, 2.2, rim=GOLD, a=ap(t, .1))
        text(c, "THE HAT", cx, 170, 110, "disp", GOLD, ap(t, .2))
        label(c, "ACCOUNTS DIFFER ON THE YEAR, AND WHOSE HAT", cx, 1010, 26, seg(t, d * .3, d * .3 + 1.2), DIM)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#141720"))
        c.drawRect(skia.Rect.MakeLTRB(0, H * .84, W, H), fill("#0d0f14"))
        sx = cx - 100; on = ap(t, .2, .8) * (1 - seg(t, d * .6, d * .68)); wear = seg(t, d * .6, d * .68)
        c.drawRect(skia.Rect.MakeXYWH(sx - 8, H * .3, 16, H * .54), fill("#5a3c22")); c.drawRect(skia.Rect.MakeXYWH(sx - 90, H * .84 - 12, 180, 14), fill("#5a3c22"))
        c.drawLine(sx - 70, H * .3 + 30, sx + 70, H * .3 + 30, stroke("#5a3c22", 10))
        coat(c, sx, H * .3 + 34, .62, a=on); hat_icon(c, sx, H * .3 + 10, 1.0, a=on)
        lw = 1 - seg(t, d * .35, d * .5)
        person(c, cx - 560 - 300 * (1 - lw), H * .9, 460, rim=POL, a=lw, step=t * .6 * (1 - lw))
        q = ap(t, d * .4)
        person(c, cx + 420, H * .9, 460, rim=PARK, a=q * (1 - wear), arms=seg(t, d * .5, d * .6))
        coat_person(c, cx + 420, H * .9, 460, a=q * wear)
        text(c, "SET DOWN", sx, H * .22, 40, "sansb", DIM, ap(t, .5) * (1 - wear), spacing=4)
        text(c, "PICKED UP", cx + 420, H * .22, 40, "sansb", GOLD, ap(t, d * .62), spacing=4)
        label(c, "IN FROM THE COLD", cx, 110, 32, seg(t, .1, 1.2))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#141720")); c.drawRect(skia.Rect.MakeLTRB(0, H * .84, W, H), fill("#0d0f14"))
        for k in range(6): c.drawRect(skia.Rect.MakeXYWH(k * 340 + 60, H * .2, 220, H * .64), stroke("#232737", 6))
        c.drawRect(skia.Rect.MakeXYWH(W - 260, H * .3, 200, H * .54), fill("#ffcf7a", .5 * ap(t, d * .5)))
        figure(c, cx - 160, H * .9, .9, rim="#6b7290", hat=False); text(c, "GUARD", cx - 160, H * .9 - 330, 26, "sansb", DIM, 1, spacing=3)
        coat_person(c, -200 + (W + 300) * seg(t, 0, d), H * .9, 480, step=t * .8)
        text(c, "NOBODY STOPS HIM", cx, 150, 90, "disp", WHITE, ap(t, d * .4))
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        c.drawCircle(cx, cy + 100, 420, fill("#ffcf7a", .12, 80))
        coat_person(c, cx, H * .98, 620)
        stamp(c, "THE WARDEN", cx, 230, 110, seg(t, d * .55, d * .55 + .3), rot=-6)
        text(c, "CAUGHT. MORE TIME.", cx, 90, 44, "sansb", DIM, ap(t, .1), spacing=4)
        c.restore()

def sc_trap(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        text(c, "NEW YORK · 1926", cx, 150, 50, "sansb", GOLD, ap(t, .1), spacing=6)
        for k in range(4):
            q = seg(t, .4 + k * d * .12, .6 + k * d * .12); x = cx - 330 + k * 220
            panel(c, x, cy - 20, 180, 220, q); text(c, ["I", "II", "III", "IV"][k], x, cy + 20, 90, "disp", GOLD if k == 3 else WHITE, q)
        text(c, "FOURTH FELONY", cx, cy + 210, 64, "disp", WHITE, ap(t, d * .6))
        stamp(c, "LIFE", cx, cy + 360, 90, seg(t, d * .75, d * .75 + .3), rot=-6)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        hatman(c, cx - 380, H + 40, 1.7, rim="#bfa46a")
        panel(c, cx + 360, cy, 600, 300, ap(t, .1)); text(c, "1928", cx + 360, cy + 50, 150, "disp", GOLD, ap(t, .2))
        text(c, "STILL AT WORK", cx + 360, cy + 260, 52, "disp", WHITE, ap(t, d * .4))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#1d2230"))
        P = skia.Path(); P.moveTo(cx + 460, -10); P.cubicTo(cx + 400, cy - 100, cx + 520, cy + 200, cx + 450, H + 10); P.lineTo(W + 10, H + 10); P.lineTo(W + 10, -10); P.close()
        c.drawPath(P, fill("#0b0e17")); c.drawPath(P, stroke("#c9b48a", 4, .5))
        for k in range(8):
            yy = 120 + k * 120; c.drawLine(cx + 560 + (k % 2) * 60, yy, cx + 700 + (k % 2) * 60, yy, stroke("#2c3550", 4))
        text(c, "OCEAN", cx + 720, cy + 10, 36, "sansb", "#3c4766", 1, spacing=8)
        for k in range(4): c.drawLine(0, 300 + k * 200, cx + 420, 300 + k * 200, stroke("#262c3c", 10))
        lots(c, cx - 80, cy + 60, 5, 2, 150, 150, p=seg(t, .1, d * .5))
        label(c, "ASBURY PARK, NEW JERSEY", cx - 80, 130, 34, seg(t, .1, 1.2))
        counter(c, 17000 * eo(seg(t, d * .3, d * .6)), cx - 80, 260, 100, ap(t, d * .3))
        stamp(c, "NOT HIS", cx - 80, cy + 60, 100, seg(t, d * .72, d * .72 + .3), rot=-10)
        text(c, "ILLUSTRATION", cx + 560, 1050, 18, "sansb", DIM, 1)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        text(c, "WHAT BROUGHT HIM DOWN", cx, 140, 70, "disp", WHITE, ap(t, .1))
        cheque(c, cx, cy + 80, 1000, rot=-3, a=ap(t, d * .25), amount="$150.00")
        stamp(c, "WORTHLESS", cx + 60, cy + 200, 100, seg(t, d * .7, d * .7 + .3), rot=-10)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        c.drawRect(skia.Rect.MakeXYWH(cx - 420, 120, 840, 420), fill("#20273c"))
        c.save(); c.clipRect(skia.Rect.MakeXYWH(cx - 420, 120, 840, 420)); sky(c, W, H, dawn=.4); bbridge(c, cx, 470, 1000, lit=.6); c.restore()
        c.drawRect(skia.Rect.MakeXYWH(cx - 420, 120, 840, 420), stroke("#3a2618", 20, cap=False)); c.drawLine(cx, 120, cx, 540, stroke("#3a2618", 12))
        bench(c, cx, H + 20, 1500, lab="KINGS COUNTY COURT · BROOKLYN")
        gavel(c, cx + 520, H * .66, 1.1)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        prison(ctx)
        text(c, "SING SING", cx, 170, 100, "disp", WHITE, ap(t, .1))
        label(c, "LATE 1928", cx, 260, 32, seg(t, .2, 1.2))
        stamp(c, "LIFE", cx, cy + 120, 160, seg(t, d * .45, d * .45 + .3), rot=-6)
        c.restore()

def sc_twist(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        newspaper(ctx, cx - 380 - (1 - ap(t, .1)) * 300, cy + 60, 620, 720, -4, ["CONFIDENCE", "MAN JAILED"], "", "JULY 1928", a=.9)
        newspaper(ctx, cx + 380 + (1 - ap(t, .4)) * 300, cy + 60, 620, 720, 4, ["SENT UP", "FOR LIFE"], "", "DECEMBER 1928", a=.9)
        magnifier(c, cx + 60, cy - 40, 150, a=ap(t, d * .5))
        text(c, "LOOK CLOSER", cx, 110, 70, "disp", GOLD, ap(t, d * .3))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        newspaper(ctx, cx - 300, cy + 30, 820, 880, -2, ["CONFIDENCE", "MAN JAILED"], "McCloundy, who once sold the bridge, faces life", "JULY 1928 · NEW YORK", hp=seg(t, .1, d * .5), circle=seg(t, d * .55, d * .8))
        text(c, "WILLIAM", cx + 560, cy - 120, 60, "disp", WHITE, ap(t, d * .4)); text(c, "McCLOUNDY", cx + 560, cy - 40, 70, "disp", GOLD, ap(t, d * .45))
        text(c, "AGE 68", cx + 560, cy + 60, 52, "sansb", WHITE, ap(t, d * .6)); text(c, "ASBURY PARK", cx + 560, cy + 130, 40, "sansb", DIM, ap(t, d * .65), spacing=3)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        newspaper(ctx, cx + 300, cy + 30, 820, 880, 2, ["SENT TO SING", "SING FOR LIFE"], "George C. Parker · same Brooklyn court", "DECEMBER 1928 · NEW YORK", hp=seg(t, .1, d * .5), circle=seg(t, d * .55, d * .8))
        text(c, "GEORGE C.", cx - 560, cy - 120, 60, "disp", WHITE, ap(t, d * .4)); text(c, "PARKER", cx - 560, cy - 40, 80, "disp", GOLD, ap(t, d * .45))
        text(c, "SOLD THE BRIDGE", cx - 560, cy + 60, 44, "sansb", WHITE, ap(t, d * .6))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        panel(c, cx, cy - 10, 1180, 720, ap(t, .05))
        text(c, "McCLOUNDY", cx - 60, cy - 270, 40, "sansb", WHITE, ap(t, .1), spacing=2); text(c, "PARKER", cx + 360, cy - 270, 40, "sansb", GOLD, ap(t, .1), spacing=2)
        rows = (("YEAR", "1928", "1928"), ("COURT", "BROOKLYN", "BROOKLYN"), ("CLAIM", "THE BRIDGE", "THE BRIDGE"), ("PRISON", "SING SING", "SING SING"), ("AGE", "68", "58?"))
        for i, (k, l, r) in enumerate(rows):
            y = cy - 170 + i * 105; q = ap(t, .3 + i * d * .14)
            text(c, k, cx - 520, y, 34, "sansb", DIM, q, align="l", spacing=3)
            text(c, l, cx - 60, y, 44, "disp", WHITE, q); text(c, r, cx + 360, y, 44, "disp", GOLD if i < 4 else RED, q)
        text(c, "SAME MAN?", cx, 110, 64, "disp", WHITE, ap(t, d * .8))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        nametag(c, "GEORGE C. PARKER", cx - 380, cy - 150, 54, rot=-4, strike=seg(t, d * .45, d * .6))
        nametag(c, "WILLIAM McCLOUNDY", cx + 380, cy - 150, 54, rot=4, strike=seg(t, d * .5, d * .65))
        nametag(c, "JOHN McCARTHY ?", cx, cy + 140, 74, a=ap(t, d * .7), color="#f6e7c8")
        label(c, "WRITER DEAN JOBB'S READING OF THE OLD REPORTS", cx, 110, 28, seg(t, .1, 1.4))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        text(c, "EVEN THE NAME", cx, cy - 40, 120, "disp", WHITE, ap(t, .1))
        text(c, "WAS A CON", cx, cy + 110, 140, "disp", GOLD, ap(t, d * .4))
        label(c, "NOT EVERYONE AGREES", cx, 120, 30, seg(t, .1, 1.2), DIM)
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        names = ("GEORGE C. PARKER", "McCLOUNDY", "I.O.U. O'BRIEN", "MR. ROBERTS", "MR. TAYLOR", "WARDEN KENNEDY", "JAMES J. O'BRIEN", "ALBERT MURCH")
        for i, s in enumerate(names):
            rnd = random.Random(i); x = cx + (-420 if i % 2 == 0 else 420) + rnd.uniform(-60, 60); y = 230 + (i // 2) * 190 - t * 6 * (1 + i % 3)
            nametag(c, s, x, y, 48 if i else 58, a=ap(t, .1 + i * .3) * (1 if i == 0 else .75), rot=rnd.uniform(-6, 6))
        c.restore()

def sc_end(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#16181e"))
        c.drawRect(skia.Rect.MakeXYWH(cx - 300, cy - 300, 600, 460), fill("#20273c"))
        c.drawCircle(cx + 150, cy - 180, 40, fill("#e9e2c8", .6, 6))
        bars(c, cx - 300, cy - 300, 600, 460, n=6)
        hatman(c, cx, H + 60, 1.4, color="#05060a")
        label(c, "SING SING", cx, 100, 32, seg(t, .1, 1))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        for k in range(6):
            x = cx - 700 + k * 280 + (140 if k >= 3 else 0)
            if k in (0, 5): cop(c, x, H + 40, 1.0, rim="#6b7290", badge=False)
            else: figure(c, x, H + 40, 1.0, rim="#5a6078", hat=False)
        hatman(c, cx, H + 60, 1.4)
        text(c, "HIS STORIES", cx, 160, 100, "disp", GOLD, ap(t, .2))
        text(c, "DIED THERE ABOUT EIGHT YEARS LATER", cx, 260, 40, "sansb", WHITE, ap(t, d * .6), spacing=3)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        toll_board(c, cx, cy + 40, [("ON FOOT", "ENDED 1891"), ("WAGONS AND CARTS", "ENDED 1911")], 1, w=1150, strike={0: seg(t, d * .35, d * .55), 1: seg(t, d * .65, d * .85)})
        text(c, "NEVER HIS TO SELL", cx, 150, 80, "disp", WHITE, ap(t, .1))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        sky(c, W, H, dawn=.8); water(c, W, H, H * .82, t, wave="#4a4050")
        bbridge(c, cx, H * .72, 1700, lit=1)
        text(c, "STILL USED EVERY DAY", cx, 160, 70, "disp", WHITE, ap(t, d * .3))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        bbridge(c, cx, H * .82, 1200, gold=1, a=.35)
        text(c, "“IF YOU BELIEVE THAT,", cx, cy - 80, 90, "serifb", WHITE, ap(t, d * .3))
        text(c, "I HAVE A BRIDGE TO SELL YOU.”", cx, cy + 50, 84, "serifb", GOLD, ap(t, d * .55))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        sky(c, W, H, dawn=.7)
        c.drawRect(skia.Rect.MakeLTRB(0, H * .8, W, H), fill("#2a2016"))
        barrier(c, cx - 520, H * .84, .9, a=.8)
        person(c, cx - 760, H * .86, 300, rim=MARK, arms=.5 + .5 * abs(math.sin(t * 5)) * (1 - seg(t, d * .2, d * .3)))
        doc(c, cx + 300, cy - 20, 560, rot=3, head="DEED OF SALE", lines=["THE BROOKLYN BRIDGE,", "WITH ALL ITS TOLLS,", "SOLD TO THE BEARER."], p=1, sig=1 - seg(t, d * .7, d * .95), seal=True)
        stamp(c, "WORTHLESS", cx + 300, cy - 20, 80, seg(t, d * .35, d * .35 + .3), rot=-12)
        text(c, "?", cx + 450, cy + 330, 90, "disp", RED, ap(t, d * .85))
        c.restore()

def sc_outro(ctx):
    c, cx, cy, t = ctx.c, ctx.cx, ctx.cy, ctx.t
    stamp(c, "CASE CLOSED", cx, cy - 110, 150, seg(t, .15, .45), rot=-5)
    label(c, "CASE CLOSED FILES", cx, cy + 110, 30, seg(t, .6, 1.4), GOLD)
    text(c, "New case every week. Subscribe so you don't miss it.", cx, cy + 210, 40, "serif", WHITE, ap(t, 1.1))

SCENES = {k[3:]: v for k, v in list(globals().items()) if k.startswith("sc_") and callable(v)}
HITS = [("cold", 1, 0, .8), ("man", 3, 0, .62), ("trick", 5, 0, .67), ("trick", 6, 0, .62), ("landmarks", 1, 0, .72), ("landmarks", 3, 0, .62),
        ("hat", 6, 0, .57), ("trap", 0, 0, .77), ("trap", 2, 0, .74), ("trap", 3, 0, .72), ("trap", 5, 0, .47), ("end", 5, 0, .37),
        ("outro", -1, .15, 0)]
SHORT_HITS = []
WARM = {}

THUMB_WORDS = [(["FAKE", "DEED"], 150), (["NOT", "HIS"], 160), (["$1,000", "DEAL"], 130)]
def thumbnail(c, W, H, word):
    word, size = word
    sh = skia.GradientShader.MakeRadial(center=(W * .62, H * .45), radius=900, colors=[col("#3a3440"), col("#1a1c26"), col("#07080b")], positions=[0, .5, 1])
    c.drawPaint(skia.Paint(Shader=sh))
    c.drawCircle(W * .62, H * .45, 330, fill("#ffcf7a", .16, 90))
    bx, deck = W * .62, H * .7
    bbridge(c, bx, deck, 980, gold=1)
    # FOR SALE sign hanging from the main cable, mid-span
    c.save(); c.translate(bx, deck - 215); c.rotate(-4)
    c.drawLine(-90, -40, -90, 0, stroke("#c9cfdb", 5)); c.drawLine(90, -40, 90, 0, stroke("#c9cfdb", 5))
    c.drawRect(skia.Rect.MakeXYWH(-170, 0, 340, 150), fill("#000000", .6, 16))
    c.drawRect(skia.Rect.MakeXYWH(-170, 0, 340, 150), fill("#efe2c0")); c.drawRect(skia.Rect.MakeXYWH(-170, 0, 340, 150), stroke("#3a2618", 7))
    text(c, "FOR SALE", 0, 98, 66, "serifb", "#8e1f18"); c.restore()
    hatman(c, W * .93, H * 1.1, 1.05)
    for i, ln in enumerate(word):
        sz = size
        while tw(ln, "sansb", sz) > 400: sz -= 6
        big_word(c, ln, W * .2, H * .38 + i * size * 1.0, sz, "#ffd36b" if i == len(word) - 1 else "#ffffff")

# ---------------- the Short (60-100 s, 9:16) ----------------
from shorts import hook_card, cta_card
def _art(c, cx, cy, t, d):
    q = .85 * eo(seg(t, 0, .8)); c.saveLayerAlpha(None, int(255 * q)); bbridge(c, cx, cy + 420, 1000, gold=1); c.restore()
SCENES["hook_a"] = hook_card(["A BRIDGE.", "FOR SALE.", "AGAIN AND AGAIN."], stamp_text="NEW YORK", prop=_art, rim=GOLD)
SCENES["cta_a"] = cta_card("CASE 013 · THE BRIDGE", "FULL CASE")
SHORT_HITS += [("hook_a", -1, .15, .62)]
SHORT_VIEW = {}

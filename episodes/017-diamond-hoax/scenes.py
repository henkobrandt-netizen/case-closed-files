from lib import *

ARN = GOLD            # Philip Arnold
SLK = "#d08a4e"       # John Slack (copper)
BNK = "#9aa3b5"       # the bankers (grey)
KNG = "#7fd3c2"       # Clarence King and his survey (teal)
RUBY = "#e0485a"
SAPH = "#5b7fe0"
EMER = "#3fbf7f"
SAND = "#7a5e3c"
SAND2 = "#5c452b"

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
def counter_text(c, v, x, y, size, a=1.0, fmt="{:,}", color=WHITE, kind="disp"):
    text(c, fmt.format(int(round(v))), x, y, size, kind, color, a)
def quote_card(c, cx, cy, w, quote, who, a=1.0, p=1.0, size=46):
    lines = wrap(quote, "serifb", size, w - 140); h = 130 + len(lines) * size * 1.3 + 90
    panel(c, cx, cy, w, h, a)
    text(c, "\u201c", cx - w / 2 + 70, cy - h / 2 + 130, 160, "serifb", GOLD, a * .8)
    y0 = cy - h / 2 + 110
    for i, ln in enumerate(lines): text(c, ln, cx, y0 + i * size * 1.3, size, "serifb", WHITE, a * clamp(p * len(lines) * 1.2 - i))
    label(c, who, cx, cy + h / 2 - 50, 22, seg(p, .5, 1), GOLD, a)

# ------------------------------------------------------------------ copied from earlier episodes (reusable)
def scribble(c, x, y, w, a=1.0, color="#1f2a5a", seed=1, size=1.0):
    rnd = random.Random(seed); P = skia.Path(); P.moveTo(x, y); n = 14
    for k in range(1, n + 1):
        xx = x + w * k / n; yy = y + rnd.uniform(-18, 14) * size
        P.quadTo(xx - w / n * .5, y + rnd.uniform(-28, 22) * size, xx, yy)
    c.drawPath(P, stroke(color, 2.6 * size, a))

def doc(c, x, y, w, rot=0, a=1.0, head="NOTE", lines=(), p=1.0, sig=1.0, tag_="RECONSTRUCTION", seal=False, hsize=.075, lsize=.042, hl=None):
    h = w * 1.2; card(c, x, y, w, h, rot=rot, a=a, color="#efe6cc", r=3)
    text(c, head, w / 2, h * .12, w * hsize, "serifb", "#2a2216", a, spacing=w * .006)
    c.drawLine(w * .1, h * .16, w * .9, h * .16, stroke("#5a4320", 2, a))
    for i, l in enumerate(lines):
        if hl is not None and i == hl[0] and hl[1] > 0:
            c.drawRect(skia.Rect.MakeXYWH(w * .08, h * (.27 + i * .08) - w * lsize * 1.0, w * .84 * eo(hl[1]), w * lsize * 1.35), fill("#e8c45a", .55 * a))
        typed(c, l, w * .1, h * (.27 + i * .08), w * lsize, clamp(p * len(lines) - i), "type", "#1d1a14", a)
    if sig > 0:
        c.save(); c.clipRect(skia.Rect.MakeXYWH(w * .45, h * .7, w * .5 * eo(sig), h * .2)); scribble(c, w * .5, h * .8, w * .38, a=a, seed=11, size=w / 700); c.restore()
    if seal: c.drawCircle(w * .2, h * .82, w * .07, fill("#8e1f18", .85 * a))
    if tag_: text(c, tag_, w * .06, h - w * .03, max(10, w * .022), "sansb", "#8c7d60", a, align="l", spacing=2)
    c.restore()

def magnifier(c, x, y, r, a=1.0):
    c.drawCircle(x, y, r, fill("#ffffff", .06 * a)); c.drawCircle(x, y, r, stroke("#c9cfdb", r * .1, a))
    c.drawLine(x + r * .72, y + r * .72, x + r * 1.5, y + r * 1.5, stroke("#6b4a2b", r * .18, a))

def man(c, x, y, s, a=1.0, rim=BNK, tie=True, glasses=False, beard=False):
    """Bareheaded bust in a suit (silhouette)."""
    if a <= 0: return
    figure(c, x, y, s, a=a, hat=False, rim=rim)
    c.save(); c.translate(x, y); c.scale(s, s)
    if tie:
        P = skia.Path(); P.moveTo(-30, -160); P.lineTo(0, -110); P.lineTo(30, -160); c.drawPath(P, stroke(rim or "#3a4152", 3, a * .7))
        T = skia.Path(); T.moveTo(-8, -150); T.lineTo(8, -150); T.lineTo(12, -70); T.lineTo(0, -55); T.lineTo(-12, -70); T.close(); c.drawPath(T, fill("#1a1d26", a))
    if glasses:
        for k in (-22, 22): c.drawCircle(k, -236, 14, stroke(rim, 3, a * .9))
        c.drawLine(-8, -236, 8, -236, stroke(rim, 3, a * .9))
    if beard:
        B = skia.Path(); B.moveTo(-46, -215); B.cubicTo(-50, -150, 50, -150, 46, -215); B.close()
        c.drawPath(B, fill("#07080b", a)); c.drawPath(B, stroke(rim, 2, a * .6))
    c.restore()

def hatman(c, x, y, s, a=1.0, rim=BNK, color="#07080b", wide_brim=False):
    """Bust in a bowler (or wide western) hat, silhouette only."""
    if a <= 0: return
    figure(c, x, y, s, color=color, a=a, hat=False, rim=rim)
    c.save(); c.translate(x, y); c.scale(s, s)
    if wide_brim:
        B = skia.Path(); B.addOval(skia.Rect.MakeLTRB(-122, -266, 122, -236))
        C = skia.Path(); C.moveTo(-56, -252); C.lineTo(-50, -318); C.cubicTo(-20, -330, 20, -330, 50, -318); C.lineTo(56, -252); C.close()
    else:
        B = skia.Path(); B.addOval(skia.Rect.MakeLTRB(-90, -262, 90, -238))
        C = skia.Path(); C.moveTo(-58, -250); C.cubicTo(-62, -336, 62, -336, 58, -250); C.close()
    if rim:
        for Q in (B, C): c.drawPath(Q, fill(rim, a * .45, 14))
    for Q in (B, C): c.drawPath(Q, fill(color, a))
    if rim:
        for Q in (B, C): c.drawPath(Q, stroke(rim, 2.5, a * .85))
    c.restore()

def general(c, x, y, s, a=1.0, rim=BNK, color="#07080b"):
    """Bust in a 19th-century officer's kepi with epaulettes (silhouette)."""
    if a <= 0: return
    figure(c, x, y, s, color=color, a=a, hat=False, rim=rim)
    c.save(); c.translate(x, y); c.scale(s, s)
    P = skia.Path(); P.moveTo(-54, -258); P.lineTo(-48, -318); P.lineTo(46, -326); P.lineTo(54, -258); P.close()
    V = skia.Path(); V.moveTo(-58, -258); V.lineTo(62, -258); V.lineTo(80, -246); V.lineTo(-40, -246); V.close()
    for Q in (P, V):
        c.drawPath(Q, fill(color, a))
        if rim: c.drawPath(Q, stroke(rim, 2.5, a * .8))
    for k in (-1, 1):
        c.drawRoundRect(skia.Rect.MakeXYWH(k * 118 - 34, -128, 68, 22), 10, 10, fill(GOLD, a * .85))
        for j in range(5): c.drawLine(k * 118 - 28 + j * 14, -106, k * 118 - 28 + j * 14, -86, stroke(GOLD, 3, a * .7))
    for j in range(4): c.drawCircle(0, -120 + j * 28, 5, fill(GOLD, a * .8))
    c.restore()

def bank(c, cx, base, w=820, a=1.0, name="BANK", lit=0.0):
    h = w * .62
    c.drawRect(skia.Rect.MakeXYWH(cx - w / 2, base - h, w, h), fill("#262a36", a))
    P = skia.Path(); P.moveTo(cx - w / 2 - 30, base - h); P.lineTo(cx, base - h - w * .2); P.lineTo(cx + w / 2 + 30, base - h); P.close()
    c.drawPath(P, fill("#323848", a))
    sz = w * .05
    while tw(name, "serifb", sz) > w * .78: sz -= 2
    text(c, name, cx, base - h + w * .085, sz, "serifb", GOLD, a, spacing=3)
    for k in range(6):
        x = cx - w * .4 + k * w * .16; c.drawRect(skia.Rect.MakeXYWH(x - w * .027, base - h + w * .12, w * .054, h - w * .16), fill("#3a4152", a))
    if lit: c.drawRect(skia.Rect.MakeXYWH(cx - w * .06, base - h * .45, w * .12, h * .45 - w * .037), fill("#ffcf7a", a * lit))
    c.drawRect(skia.Rect.MakeXYWH(cx - w / 2 - 40, base - w * .037, w + 80, w * .037), fill("#323848", a))

# ------------------------------------------------------------------ new for 017 (reusable)
def rough(c, x, y, s, a=1.0, color=ICE, seed=0, shine=0.0):
    """An uncut, rough stone: irregular rounded polygon, semi-clear. (x, y) = centre, s = size."""
    if a <= 0: return
    rnd = random.Random(seed); n = 7; P = skia.Path()
    for k in range(n):
        an = k / n * 2 * math.pi + rnd.uniform(-.2, .2); r = s * .5 * rnd.uniform(.72, 1)
        px, py = x + math.cos(an) * r, y + math.sin(an) * r * .85
        P.moveTo(px, py) if k == 0 else P.lineTo(px, py)
    P.close()
    c.drawPath(P, fill(color, .22 * a, s * .2))
    sh = skia.GradientShader.MakeLinear(points=[(x - s / 2, y - s / 2), (x + s / 2, y + s / 2)], colors=[col("#ffffff", .85 * a), col(color, .75 * a), col("#2a3040", .8 * a)])
    c.drawPath(P, skia.Paint(Shader=sh, AntiAlias=True))
    c.drawPath(P, stroke("#ffffff", max(1, s * .03), .5 * a))
    if shine > 0: sparkle(c, x - s * .15, y - s * .18, s * .35 * shine, a * shine)

def ruby(c, x, y, s, a=1.0, shine=0.0, glow=0.0, rot=0):
    if glow > 0: c.drawCircle(x, y, s * 1.4, fill(RUBY, .35 * glow * a, s * .8))
    gem(c, x, y, s, a=a, color=RUBY, rot=rot, shine=shine)

def gem_mix(c, x, y, w, h, n, a=1.0, seed=5, t=0.0, size=(18, 36), cols=(ICE, RUBY, RUBY, SAPH, EMER, RUBY)):
    rnd = random.Random(seed)
    for i in range(n):
        gx = x + rnd.uniform(0, w); gy = y + rnd.uniform(0, h); s = rnd.uniform(*size)
        tw_ = .5 + .5 * math.sin(t * 3 + i * 1.7)
        rough(c, gx, gy, s, a * rnd.uniform(.7, 1), color=cols[i % len(cols)], seed=i + seed, shine=tw_ if i % 5 == 0 else 0)

def pouch(c, x, y, s, a=1.0, open_=0.0, glow=0.0, tag_txt=None, t=0.0):
    """Small leather drawstring bag; (x, y) = bottom centre."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    if glow > 0: c.drawCircle(0, -170, 220, fill(GOLD, .18 * glow * a, 90))
    P = skia.Path(); P.moveTo(-60, -260); P.cubicTo(-170, -200, -170, 0, 0, 0); P.cubicTo(170, 0, 170, -200, 60, -260); P.close()
    sh = skia.GradientShader.MakeLinear(points=[(-150, -250), (150, 0)], colors=[col("#9a6a3c", a), col("#5a3a1e", a)])
    c.drawPath(P, skia.Paint(Shader=sh, AntiAlias=True))
    c.drawPath(P, stroke("#2c1a0c", 5, a))
    for k in range(5): c.drawLine(-50 + k * 25, -256, -40 + k * 20, -236, stroke("#2c1a0c", 4, a * .8))
    mo = 60 + 50 * open_
    c.drawOval(skia.Rect.MakeLTRB(-mo, -280 - 20 * open_, mo, -240), fill("#3a2412", a))
    if open_ > 0:
        c.drawOval(skia.Rect.MakeLTRB(-mo + 10, -276 - 18 * open_, mo - 10, -246), fill("#120a05", a))
        for k in range(5):
            rough(c, -70 * open_ + k * 35 * open_, -268 - 12 * open_ - (k % 2) * 10, 34, a * open_, color=(ICE, RUBY, ICE, SAPH, RUBY)[k], seed=k, shine=(.5 + .5 * math.sin(t * 3 + k)) if k % 2 == 0 else 0)
    c.drawLine(-60, -250, -110, -200, stroke("#c9a56a", 5, a)); c.drawLine(60, -250, 100, -190, stroke("#c9a56a", 5, a))
    if tag_txt:
        c.drawRect(skia.Rect.MakeXYWH(80, -190, 130, 60), fill(PAPER, a)); text(c, tag_txt, 145, -150, 22, "sansb", INK, a)
    c.restore()

def sky_land(c, W, H, hz=760, dusk=0.0, snow=0.0, a=1.0, mesa_w=1300, mesa_x=None, t=0.0, wind=0.0):
    """Wide western high plain at dusk with a flat mesa. hz = horizon/ground line."""
    sh = skia.GradientShader.MakeLinear(points=[(0, 0), (0, hz)], colors=[col("#0d1222", a), col(mix("#1b2540", "#5a3a3a", dusk), a)])
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W, hz), skia.Paint(Shader=sh))
    if dusk > 0: c.drawCircle(W * .78, hz - 30, 300, fill("#ff9a5a", .18 * dusk * a, 120))
    mx = W * .5 if mesa_x is None else mesa_x
    P = skia.Path(); P.moveTo(mx - mesa_w / 2 - 260, hz); P.lineTo(mx - mesa_w / 2, hz - 200); P.lineTo(mx + mesa_w / 2, hz - 210); P.lineTo(mx + mesa_w / 2 + 300, hz); P.close()
    c.drawPath(P, fill("#1e1a1c", a))
    c.drawLine(mx - mesa_w / 2, hz - 200, mx + mesa_w / 2, hz - 210, stroke("#5b4a3a", 4, a * .8))
    Q = skia.Path(); Q.moveTo(0, hz); Q.lineTo(W * .2, hz - 90); Q.lineTo(W * .32, hz - 60); Q.lineTo(W * .4, hz); Q.close(); c.drawPath(Q, fill("#161419", a))
    c.drawRect(skia.Rect.MakeLTRB(0, hz, W, H), fill("#2a2220", a))
    rnd = random.Random(9)
    for i in range(40):
        bx = rnd.uniform(0, W); by = rnd.uniform(hz + 20, H); bs = rnd.uniform(10, 26) * (by - hz) / (H - hz) + 6
        c.drawCircle(bx, by, bs, fill("#3a3a2c", .9 * a)); c.drawCircle(bx - bs * .5, by + 2, bs * .7, fill("#323224", a))
    if snow > 0:
        for i in range(70):
            sx = (rnd.uniform(0, W) + t * 160 * (1 + i % 3)) % W; sy = (rnd.uniform(0, H) + t * 60) % H
            c.drawCircle(sx, sy, 2 + i % 3, fill("#ffffff", .5 * snow * a))
    if wind > 0:
        for i in range(6):
            wy = 200 + i * 90; wx = (rnd.uniform(0, W) + t * 500) % (W + 400) - 200
            c.drawLine(wx, wy, wx + 160, wy - 6, stroke("#ffffff", 2, .12 * wind * a))

def mix(h1, h2, f):
    f = clamp(f); a_ = [int(h1[i:i + 2], 16) for i in (1, 3, 5)]; b_ = [int(h2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(int(lerp(x, y, f)) for x, y in zip(a_, b_))

def anthill(c, x, y, s, a=1.0, hole=0.0, cut=0.0, gem_a=0.0, t=0.0, grains=1.0, circ=0.0, gem_col=RUBY):
    """An ant mound; (x, y) = ground centre, s = width. hole = neat hole in the crust, cut = cutaway
    showing a shaft down to a gem at the bottom (gem_a)."""
    if a <= 0: return
    h = s * .5
    P = skia.Path(); P.moveTo(x - s / 2, y); P.cubicTo(x - s * .32, y - h * .9, x - s * .12, y - h, x, y - h); P.cubicTo(x + s * .12, y - h, x + s * .32, y - h * .9, x + s / 2, y); P.close()
    sh = skia.GradientShader.MakeLinear(points=[(x - s / 2, y - h), (x + s / 2, y)], colors=[col("#a07a4e", a), col(SAND2, a)])
    c.drawPath(P, skia.Paint(Shader=sh, AntiAlias=True))
    rnd = random.Random(int(s) + 3)
    c.save(); c.clipPath(P, skia.ClipOp.kIntersect, True)
    for i in range(int(120 * grains)):
        gx = x + rnd.uniform(-s / 2, s / 2); gy = y - rnd.uniform(0, h)
        c.drawCircle(gx, gy, max(1.2, s * .006), fill(rnd.choice(["#c49a64", "#6e5232", "#8a6a44"]), .8 * a))
    if cut > 0:
        q = eo(cut)
        c.drawRect(skia.Rect.MakeLTRB(x - s * .5 * q, y - h, x + s * .5 * q, y), fill("#2b2016", .55 * a))
        c.drawLine(x, y - h * .96, x, y - h * .96 + h * .8 * q, stroke("#0b0806", s * .03, a))
    c.restore()
    if cut > 0:
        q = eo(cut)
        c.drawPath(P, stroke("#c49a64", 3, a * .6))
        for k in range(6):
            yy = y - h * .15 - k * h * .13; xx = x + (k % 2 * 2 - 1) * s * .18 * q
            c.drawCircle(xx, yy, s * .012, fill("#14100c", a * q))
    if hole > 0:
        c.drawOval(skia.Rect.MakeXYWH(x - s * .035, y - h - s * .014, s * .07, s * .03), fill("#0b0806", a * hole))
        c.drawOval(skia.Rect.MakeXYWH(x - s * .05, y - h - s * .022, s * .1, s * .045), stroke("#d8b27a", 2, a * hole * .7))
    if gem_a > 0: ruby(c, x, y - h * .12, s * .09, a=a * gem_a, shine=.5 + .5 * math.sin(t * 3), glow=gem_a, ) if gem_col == RUBY else gem(c, x, y - h * .12, s * .09, a * gem_a, shine=.8)
    if circ > 0:
        R = skia.Path(); R.addOval(skia.Rect.MakeXYWH(x - s * .12, y - h - s * .08, s * .24, s * .14))
        pm = skia.PathMeasure(R, False); sg = skia.Path(); pm.getSegment(0, pm.getLength() * eo(circ), sg, True); c.drawPath(sg, stroke(RED, 6, a))

def stick(c, x0, y0, x1, y1, a=1.0):
    c.drawLine(x0, y0, x1, y1, stroke("#8a6a44", 12, a)); c.drawLine(x0, y0, x1, y1, stroke("#c49a64", 3, a * .6))

def hand(c, x, y, s, a=1.0, rot=0):
    """A gloved hand silhouette gripping (for the stick)."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.drawRoundRect(skia.Rect.MakeXYWH(-40, -30, 80, 60), 26, 26, fill("#07080b", a)); c.drawRoundRect(skia.Rect.MakeXYWH(-40, -30, 80, 60), 26, 26, stroke(ARN, 2.5, a * .8))
    c.drawRect(skia.Rect.MakeXYWH(30, -24, 160, 48), fill("#07080b", a)); c.drawLine(30, -24, 190, -24, stroke(ARN, 2.5, a * .6))
    c.restore()

def rider(c, x, y, s, a=1.0, t=0.0, blind=0.0, rim=BNK, move=1.0):
    """Horse and rider in silhouette heading right; (x, y) = ground. blind = blindfold band."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    col_ = "#07080b"; bob = math.sin(t * 8 * move) * 4
    B = skia.Path(); B.addOval(skia.Rect.MakeLTRB(-130, -250 + bob, 130, -150 + bob))
    N = skia.Path(); N.moveTo(90, -235 + bob); N.lineTo(170, -330 + bob); N.lineTo(215, -310 + bob); N.lineTo(140, -195 + bob); N.close()
    Hh = skia.Path(); Hh.moveTo(160, -345 + bob); Hh.lineTo(210, -330 + bob); Hh.lineTo(270, -270 + bob); Hh.lineTo(250, -252 + bob); Hh.lineTo(185, -292 + bob); Hh.close()
    E = skia.Path(); E.moveTo(172, -340 + bob); E.lineTo(178, -372 + bob); E.lineTo(192, -336 + bob); E.close()
    T = skia.Path(); T.moveTo(-125, -225 + bob); T.cubicTo(-190, -200, -180, -120, -170, -100); T.lineTo(-150, -110); T.cubicTo(-160, -150, -150, -190, -120, -200 + bob); T.close()
    for k, lx in enumerate((-100, -60, 60, 100)):
        sw = math.sin(t * 8 * move + k * 1.7) * 26 * move
        c.drawLine(lx, -170 + bob, lx + sw, 0, stroke(col_, 16, a))
    for Q in (B, N, Hh, E, T): c.drawPath(Q, fill(col_, a))
    # rider
    R = skia.Path(); R.moveTo(-40, -245 + bob); R.lineTo(-30, -360 + bob); R.lineTo(30, -360 + bob); R.lineTo(40, -245 + bob); R.close()
    c.drawPath(R, fill(col_, a)); c.drawCircle(0, -395 + bob, 30, fill(col_, a))
    c.drawOval(skia.Rect.MakeLTRB(-58, -428 + bob, 58, -412 + bob), fill(col_, a)); c.drawRect(skia.Rect.MakeXYWH(-30, -462 + bob, 60, 40), fill(col_, a))
    c.drawLine(20, -320 + bob, 150, -300 + bob, stroke(col_, 12, a))
    for Q in (B, N, Hh, R): c.drawPath(Q, stroke(rim, 2.5, a * .55))
    c.drawCircle(0, -395 + bob, 30, stroke(rim, 2.5, a * .55))
    if blind > 0: c.drawRect(skia.Rect.MakeXYWH(-34, -404 + bob, 68, 14), fill(PAPER, a * blind))
    c.restore()

def parlour(c, W, H, a=1.0, t=0.0, lamp=1.0):
    """Gaslit 1870s drawing room: panelled wall, curtains, a chandelier, a round table."""
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#1a1418", a))
    for k in range(6):
        x = 140 + k * 300; c.drawRect(skia.Rect.MakeXYWH(x, 260, 220, 460), stroke("#3a2a24", 6, a, cap=False))
        for j in range(4):
            c.drawLine(x + 30 + j * 50, 300, x + 30 + j * 50, 680, stroke("#2a1e1a", 3, a * .6))
    for k in (0, 1):
        x = 40 if k == 0 else W - 240
        c.drawRect(skia.Rect.MakeXYWH(x, 0, 200, 820), fill("#4a1f24", a)); 
        for j in range(5): c.drawLine(x + 20 + j * 40, 0, x + 20 + j * 40, 820, stroke("#2e1216", 6, a))
    c.drawRect(skia.Rect.MakeLTRB(0, 820, W, H), fill("#120d0e", a))
    if lamp > 0:
        c.drawCircle(W / 2, 150, 360, fill("#ffcf7a", .12 * lamp * a, 120))
        c.drawLine(W / 2, 0, W / 2, 110, stroke("#8a6a3a", 4, a))
        for k in range(5):
            lx = W / 2 - 120 + k * 60; c.drawCircle(lx, 150 + (k % 2) * 10, 12 + 2 * math.sin(t * 7 + k), fill("#ffd98a", .9 * lamp * a, 6))
        c.drawLine(W / 2 - 130, 160, W / 2 + 130, 160, stroke("#b08a4a", 5, a))

def table_round(c, cx, y, w, a=1.0):
    c.drawOval(skia.Rect.MakeXYWH(cx - w / 2, y - w * .09, w, w * .18), fill("#3a2416", a))
    c.drawOval(skia.Rect.MakeXYWH(cx - w / 2, y - w * .1, w, w * .18), fill("#5a3a22", a))
    c.drawRect(skia.Rect.MakeXYWH(cx - 20, y + w * .07, 40, 200), fill("#2a1a10", a))

def billiard(c, cx, cy, w, a=1.0):
    """Billiard table in perspective (top slightly visible)."""
    h = w * .32
    P = skia.Path(); P.moveTo(cx - w * .42, cy - h / 2); P.lineTo(cx + w * .42, cy - h / 2); P.lineTo(cx + w / 2, cy + h / 2); P.lineTo(cx - w / 2, cy + h / 2); P.close()
    c.drawPath(P, fill("#5a3a22", a))
    I = skia.Path(); I.moveTo(cx - w * .39, cy - h / 2 + 16); I.lineTo(cx + w * .39, cy - h / 2 + 16); I.lineTo(cx + w * .46, cy + h / 2 - 16); I.lineTo(cx - w * .46, cy + h / 2 - 16); I.close()
    c.drawPath(I, fill("#1f5a3a", a))
    for (px, py) in ((-.4, -.5), (0, -.5), (.4, -.5), (-.47, .5), (0, .5), (.47, .5)):
        c.drawCircle(cx + px * w, cy + py * (h - 22), 14, fill("#07080b", a))
    c.drawRect(skia.Rect.MakeXYWH(cx - w * .48, cy + h / 2, w * .96, 40), fill("#3a2416", a))
    for k in (-.44, .44): c.drawRect(skia.Rect.MakeXYWH(cx + k * w - 22, cy + h / 2 + 40, 44, 160), fill("#2a1a10", a))

def jeweller(c, x, y, s, a=1.0, hold=0.0, rim=GOLD, t=0.0):
    """Older bearded man in a suit holding a stone up to the light (silhouette)."""
    man(c, x, y, s, a=a, rim=rim, beard=True)
    if hold > 0:
        q = eo(hold); hx = x + s * lerp(120, 170, q); hy = y - s * lerp(140, 330, q)
        c.drawLine(x + s * 110, y - s * 120, hx, hy, stroke("#07080b", 34 * s, a)); c.drawLine(x + s * 110, y - s * 120, hx, hy, stroke(rim, 2.5, a * .5))
        c.drawCircle(hx, hy, 20 * s, fill("#07080b", a))
        rough(c, hx, hy - 34 * s, 40 * s, a=a * q, seed=3, shine=.6 + .4 * math.sin(t * 3))

def certificate(c, x, y, w, rot=0, a=1.0, head="SHARES", sub="", n="1,000", seal=True):
    h = w * .66; card(c, x, y, w, h, rot=rot, a=a, color="#eadfc0", r=4)
    c.drawRect(skia.Rect.MakeXYWH(w * .04, w * .04, w * .92, h - w * .08), stroke("#6a5a30", 3, a, cap=False))
    c.drawRect(skia.Rect.MakeXYWH(w * .06, w * .06, w * .88, h - w * .12), stroke("#8a7440", 1.5, a, cap=False))
    sz = w * .06
    while tw(head, "serifb", sz) > w * .8: sz -= 1
    text(c, head, w / 2, h * .24, sz, "serifb", "#2a2216", a)
    if sub: text(c, sub, w / 2, h * .36, w * .035, "serif", "#3b3324", a)
    text(c, n, w / 2, h * .6, w * .11, "disp", "#2a2216", a)
    text(c, "SHARES", w / 2, h * .72, w * .035, "sansb", "#5a4a2a", a, spacing=4)
    if seal: c.drawCircle(w * .18, h * .74, w * .06, fill("#8e1f18", .85 * a))
    text(c, "ILLUSTRATION", w * .06, h - w * .025, max(10, w * .02), "sansb", "#8c7d60", a, align="l", spacing=2)
    c.restore()

def west_map(c, cx, cy, w, a=1.0, band=0.0, pins=(), qm=0.0, t=0.0, line=0.0):
    """Stylised American West: Pacific coast at left, Colorado / Wyoming boxes. band = 40th parallel
    survey strip. pins: list of (name, fx, fy, p, color). fx, fy are fractions of the map box."""
    h = w * .56; x0 = cx - w / 2; y0 = cy - h / 2
    c.drawRoundRect(skia.Rect.MakeXYWH(x0, y0, w, h), 18, 18, fill("#10141f", a)); c.drawRoundRect(skia.Rect.MakeXYWH(x0, y0, w, h), 18, 18, stroke("#2e3446", 4, a))
    P = skia.Path(); P.moveTo(x0 + w * .02, y0 + h * .05)
    for fx, fy in ((.06, .2), (.04, .35), (.08, .5), (.1, .65), (.15, .8), (.2, .95)): P.lineTo(x0 + w * fx, y0 + h * fy)
    P.lineTo(x0 + w, y0 + h * .95); P.lineTo(x0 + w, y0 + h * .05); P.close()
    c.drawPath(P, fill("#1d2230", a)); c.drawPath(P, stroke("#3a4152", 3, a))
    for (fx0, fy0, fx1, fy1, nm) in ((.55, .18, .78, .45, "WYOMING"), (.58, .45, .82, .75, "COLORADO")):
        c.drawRect(skia.Rect.MakeLTRB(x0 + w * fx0, y0 + h * fy0, x0 + w * fx1, y0 + h * fy1), stroke("#4a5266", 3, a, cap=False))
        text(c, nm, x0 + w * (fx0 + fx1) / 2, y0 + h * (fy0 + fy1) / 2 + 10, w * .022, "sansb", "#6d7284", a, spacing=4)
    text(c, "PACIFIC", x0 + w * .05, y0 + h * .9, w * .018, "sansb", "#3a4a66", a, align="l", spacing=3)
    if band > 0:
        q = eo(band); by = y0 + h * .42
        c.drawRect(skia.Rect.MakeXYWH(x0 + w * .1, by - h * .06, w * .78 * q, h * .12), fill(KNG, .18 * a))
        c.drawRect(skia.Rect.MakeXYWH(x0 + w * .1, by - h * .06, w * .78 * q, h * .12), stroke(KNG, 3, a * .8, cap=False))
        text(c, "40th PARALLEL SURVEY", x0 + w * .12, by - h * .075, w * .02, "sansb", KNG, a * q, align="l", spacing=3)
    for (nm, fx, fy, p, colr) in pins:
        pin(c, x0 + w * fx, y0 + h * fy, w / 1100, nm, p, color=colr, a=a)
    if qm > 0:
        rnd = random.Random(4)
        for k in range(7):
            text(c, "?", x0 + w * rnd.uniform(.25, .9), y0 + h * rnd.uniform(.15, .85), w * .05, "disp", GOLD, a * seg(qm, k * .1, k * .1 + .3) * (.6 + .4 * math.sin(t * 3 + k)))

def river(c, x0, x1, y, a=1.0, t=0.0):
    for k in range(5):
        P = skia.Path(); P.moveTo(x0, y + k * 26)
        for i in range(1, 25):
            xx = lerp(x0, x1, i / 24); P.lineTo(xx, y + k * 26 + math.sin(i * .9 + t * 4 + k) * 8)
        c.drawPath(P, stroke("#5a7fb0", 4, a * (.8 - k * .12)))

def trench(c, cx, base, w, depth, p, a=1.0):
    """Ground cross-section with a dug trench, depth px; p reveals the dig."""
    c.drawRect(skia.Rect.MakeLTRB(cx - w / 2, base, cx + w / 2, base + depth + 120), fill(SAND2, a))
    rnd = random.Random(2)
    for i in range(160):
        c.drawCircle(cx + rnd.uniform(-w / 2, w / 2), base + rnd.uniform(0, depth + 120), 2.4, fill(rnd.choice(["#8a6a44", "#3e2e1c"]), .7 * a))
    for k in range(4): c.drawLine(cx - w / 2, base + 40 + k * depth / 3, cx + w / 2, base + 40 + k * depth / 3 + 8, stroke("#4a3622", 3, a * .7))
    q = eo(p); tw_ = w * .22
    c.drawRect(skia.Rect.MakeLTRB(cx - tw_ / 2, base, cx + tw_ / 2, base + depth * q), fill("#0c0a08", a))
    c.drawRect(skia.Rect.MakeLTRB(cx - w / 2, base - 6, cx + w / 2, base + 4), fill("#a07a4e", a))

def telegram(c, x, y, w, rot=0, a=1.0, lines=(), p=1.0, head="TELEGRAM"):
    h = w * .62; card(c, x, y, w, h, rot=rot, a=a, color="#e9dcb4", r=3)
    text(c, head, w / 2, h * .16, w * .06, "serifb", "#2a2216", a, spacing=w * .01)
    c.drawLine(w * .08, h * .22, w * .92, h * .22, stroke("#5a4320", 2, a))
    for i, l in enumerate(lines):
        typed(c, l, w * .08, h * (.38 + i * .14), w * .042, clamp(p * len(lines) - i), "type", "#1d1a14", a)
    text(c, "RECONSTRUCTION", w * .06, h - w * .025, max(10, w * .022), "sansb", "#8c7d60", a, align="l", spacing=2)
    c.restore()

def shopwindow(c, cx, base, w=900, h=560, a=1.0, t=0.0, sign="JEWELLER"):
    x0 = cx - w / 2
    c.drawRect(skia.Rect.MakeXYWH(x0, base - h, w, h), fill("#2a2026", a))
    c.drawRect(skia.Rect.MakeXYWH(x0 + w * .05, base - h + 30, w * .9, 80), fill("#141822", a)); c.drawRect(skia.Rect.MakeXYWH(x0 + w * .05, base - h + 30, w * .9, 80), stroke(GOLD, 3, a, cap=False))
    text(c, sign, cx, base - h + 88, 46, "serifb", GOLD, a, spacing=6)
    c.drawRect(skia.Rect.MakeXYWH(x0 + w * .08, base - h + 150, w * .84, h - 230), fill("#ffcf7a", .3 * a))
    c.drawRect(skia.Rect.MakeXYWH(x0 + w * .12, base - 190, w * .76, 60), fill("#3a1020", a))
    gem_mix(c, x0 + w * .14, base - 210, w * .72, 40, 16, a=a, seed=8, t=t, size=(20, 34))
    c.drawRect(skia.Rect.MakeXYWH(x0 + w * .08, base - h + 150, w * .84, h - 230), stroke("#1a1410", 12, a, cap=False))
    c.drawRect(skia.Rect.MakeXYWH(x0 - 20, base - 40, w + 40, 40), fill("#1c1618", a))

def farm(c, cx, base, w=900, a=1.0, lit=.6):
    h = w * .45
    P = skia.Path(); P.moveTo(cx - w * .3, base - h); P.lineTo(cx, base - h - w * .2); P.lineTo(cx + w * .3, base - h); P.close()
    c.drawRect(skia.Rect.MakeXYWH(cx - w * .3, base - h, w * .6, h), fill("#3a2220", a)); c.drawPath(P, fill("#2a1816", a))
    c.drawRect(skia.Rect.MakeXYWH(cx - w * .07, base - h * .55, w * .14, h * .55), fill("#1a0f0c", a))
    c.drawLine(cx - w * .07, base - h * .55, cx + w * .07, base, stroke("#5a3a2a", 6, a)); c.drawLine(cx + w * .07, base - h * .55, cx - w * .07, base, stroke("#5a3a2a", 6, a))
    c.drawRect(skia.Rect.MakeXYWH(cx - w * .05, base - h - w * .1, w * .1, w * .07), fill("#ffcf7a", a * lit))
    for k in range(12):
        fx = cx - w * .5 + k * w / 11
        c.drawLine(fx, base, fx, base - 60, stroke("#5a4a3a", 6, a))
    c.drawLine(cx - w * .5, base - 45, cx + w * .5, base - 45, stroke("#5a4a3a", 5, a)); c.drawLine(cx - w * .5, base - 20, cx + w * .5, base - 20, stroke("#5a4a3a", 5, a))

def bay(c, W, y, a=1.0, t=0.0):
    c.drawRect(skia.Rect.MakeLTRB(0, y, W, y + 400), fill("#0e1830", a))
    for k in range(8):
        P = skia.Path(); P.moveTo(0, y + 20 + k * 34)
        for i in range(1, 40): P.lineTo(W * i / 39, y + 20 + k * 34 + math.sin(i * .7 + t * 2 + k) * 6)
        c.drawPath(P, stroke("#3a5a8a", 3, a * (.6 - k * .05)))

def signpost(c, x, base, w, a=1.0, lines=("NOTICE",), p=1.0):
    c.drawRect(skia.Rect.MakeXYWH(x - 12, base - 420, 24, 420), fill("#5a3a22", a))
    card(c, x, base - 470, w, w * .6, rot=-3, a=a, color="#cdb88a", r=2)
    for i, l in enumerate(lines): typed(c, l, w * .08, w * (.14 + i * .1), w * .055, clamp(p * len(lines) - i), "type", "#1d1a14", a)
    text(c, "RECONSTRUCTION", w * .06, w * .6 - w * .025, max(10, w * .025), "sansb", "#6c5d40", a, align="l", spacing=2)
    c.restore()

def acres(c, cx, cy, w, p, small=0.0, a=1.0):
    """A big grid of claim plots, with one tiny red square (the salted acre)."""
    n = 30; s = w / n; h = s * 16
    q = eo(p)
    for i in range(n):
        for j in range(16):
            if (i + j * n) / (n * 16) > q: continue
            c.drawRect(skia.Rect.MakeXYWH(cx - w / 2 + i * s, cy - h / 2 + j * s, s - 3, s - 3), fill(GOLD, .22 * a))
    if small > 0:
        c.drawRect(skia.Rect.MakeXYWH(cx - w / 2 + 14 * s, cy - h / 2 + 7 * s, s - 3, s - 3), fill(RED, a * small))
        c.drawCircle(cx - w / 2 + 14.5 * s, cy - h / 2 + 7.5 * s, 40, stroke(RED, 5, a * small))

def ants(c, x, y, s, t, n=8, a=1.0, path_w=300, seed=1):
    rnd = random.Random(seed)
    for k in range(n):
        f = (t * .12 + k / n) % 1; ax = x - path_w / 2 + f * path_w; ay = y + math.sin(f * 12 + k) * 4
        c.drawCircle(ax, ay, 4 * s, fill("#07080b", a)); c.drawCircle(ax + 7 * s, ay, 3 * s, fill("#07080b", a)); c.drawCircle(ax - 7 * s, ay, 5 * s, fill("#07080b", a))
        c.drawCircle(ax + 11 * s, ay - 3 * s, 2.5 * s, fill("#c49a64", a))

def drillbit(c, x, y, s, a=1.0, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.drawRect(skia.Rect.MakeXYWH(-20, -200, 40, 220), fill("#5b5f69", a))
    c.drawRoundRect(skia.Rect.MakeXYWH(-50, 10, 100, 60), 12, 12, fill("#3c4250", a))
    for k in range(6): gem(c, -40 + k * 16, 72, 16, a=a, shine=0)
    c.restore()

def bars_up(c, x, base, vals, labs, p, a=1.0, w=160, scale=8.0, colr=GOLD):
    for i, (v, lb) in enumerate(zip(vals, labs)):
        q = eo(seg(p, i * .3, i * .3 + .5)); hh = v * scale * q; xx = x + i * (w + 60)
        c.drawRect(skia.Rect.MakeXYWH(xx, base - hh, w, hh), fill(colr if i else "#5a6278", a))
        text(c, lb, xx + w / 2, base - hh - 24, 50, "disp", WHITE, a * q)

# ------------------------------------------------------------------ scenes
def sc_cold(ctx):
    c, W, H, cx, cy, T = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy, ctx.t
    t, a, d = beat(ctx, 0)
    if a > 0:
        sky_land(c, W, H, hz=820, dusk=.6, snow=.5, t=T, wind=1)
        label(c, "NOVEMBER 1872", cx, 110, 34, seg(t, .1, 1.0))
        text(c, "A high mesa in north-west Colorado.", cx, 210, 54, "serifb", WHITE, ap(t, d * .3))
        chip(c, "A FEW MILES FROM WYOMING", cx, 320, a=ap(t, d * .55), size=36)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        sky_land(c, W, H, hz=700, dusk=.5, snow=.4, t=T, mesa_w=2400)
        anthill(c, cx + 230, 960, 520, t=T)
        person(c, cx - 200, 990, 420, rim=KNG, crouch=1, arms=.6)
        label(c, "A YOUNG GEOLOGIST", cx, 110, 30, seg(t, .1, 1.0), KNG)
        typed(c, "CLARENCE KING", cx, 210, 74, seg(t, d * .25, d * .55), "disp", WHITE, align="c")
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#2a2220"))
        rnd = random.Random(3)
        for i in range(30): c.drawCircle(rnd.uniform(0, W), rnd.uniform(300, H), rnd.uniform(30, 90), fill("#3a302a", .7))
        for k in range(12):
            q = eo(seg(t, .3 + k * .15, .7 + k * .15)); gx = cx - 640 + (k % 6) * 256 + (k // 6) * 120; gy = 560 + (k // 6) * 240 + (k % 2) * 40
            if k in (3, 9): rough(c, gx, gy, 60, a=q, color=ICE, seed=k, shine=.5 + .5 * math.sin(T * 3 + k))
            else: rough(c, gx, gy, 46, a=q, color=RUBY, seed=k)
        text(c, "RUBIES.", cx, 170, 90, "disp", RUBY, ap(t, d * .2))
        text(c, "AND HERE AND THERE, A DIAMOND.", cx, 280, 70, "disp", ICE, ap(t, d * .6))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#14100e"))
        c.drawRect(skia.Rect.MakeLTRB(0, 900, W, H), fill("#2a2220"))
        anthill(c, cx, 900, 1100, hole=ap(t, d * .25), circ=seg(t, d * .3, d * .5), cut=seg(t, d * .6, d * .85), gem_a=seg(t, d * .75, d * .95), t=T)
        text(c, "THIS ANTHILL IS WRONG.", cx, 150, 80, "disp", WHITE, ap(t, .1))
        label(c, "A SMALL, NEAT HOLE IN THE CRUST", cx, 250, 30, seg(t, d * .3, d * .6))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#0b0a0c"))
        anthill(c, cx, 960, 1100, hole=1, cut=1, gem_a=1, t=T)
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#05060a", .35))
        ruby(c, cx, 960 - 1100 * .5 * .12, 110, shine=1, glow=1)
        text(c, "ANTS DO NOT CARRY RUBIES.", cx, 150, 76, "disp", WHITE, ap(t, .1))
        text(c, "So who put it there?", cx, 245, 52, "serifb", GOLD, ap(t, d * .3))
        text(c, "?", cx, 560, 220, "disp", GOLD, ap(t, d * .55) * (.75 + .25 * math.sin(T * 3)))
        c.restore()

def sc_title(ctx):
    c, cx, cy, t = ctx.c, ctx.cx, ctx.cy, ctx.t
    c.drawCircle(cx, cy - 20, 420, fill(GOLD, .05, 120))
    for k in range(5): rough(c, cx - 520 + k * 260, cy + 360, 40, a=ap(t, .8 + k * .1) * .8, color=(RUBY, ICE, RUBY, ICE, RUBY)[k], seed=k, shine=.5 + .5 * math.sin(t * 3 + k))
    label(c, "CASE CLOSED FILES  ·  NO. 017", cx, cy - 170, 26, seg(t, .1, .7))
    text(c, "THE PLANTED", cx, cy - 20 + (1 - ap(t, .2, .6)) * 30, 120, "disp", WHITE, ap(t, .2, .6), spacing=4)
    text(c, "DIAMOND MINE", cx, cy + 130 + (1 - ap(t, .5, .6)) * 30, 120, "disp", GOLD, ap(t, .5, .6), spacing=4)
    text(c, "The American West, 1872 · a true story", cx, cy + 240, 34, "serif", WHITE, ap(t, 1.0) * .8)

def sc_who(ctx):
    c, W, H, cx, cy, T = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy, ctx.t
    t, a, d = beat(ctx, 0)
    if a > 0:
        c.drawCircle(W * .82, 230, 70, fill("#f1e6c8", .9)); c.drawCircle(W * .82, 230, 190, fill("#f1e6c8", .08, 60))
        P = skia.Path(); P.moveTo(0, 820); P.cubicTo(400, 620, 700, 700, 960, 760); P.cubicTo(1300, 640, 1600, 700, W, 780); P.lineTo(W, H); P.lineTo(0, H); P.close()
        c.drawPath(P, fill("#151924"))
        skyline(c, W, 900, 17, "#10131c", 1, 40, 150, lit=.25)
        bay(c, W, 940, t=T)
        label(c, "SAN FRANCISCO · 1870", cx, 120, 34, seg(t, .1, 1.0))
        text(c, "Two years earlier.", cx, 230, 60, "serifb", WHITE, ap(t, d * .3))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        hatman(c, cx - 420, H - 20, 1.45, rim=ARN, wide_brim=True)
        hatman(c, cx + 420, H - 20, 1.45, rim=SLK, wide_brim=True)
        pouch(c, cx, H - 140, 1.0, glow=.6, t=T)
        chip(c, "COUSINS · FROM KENTUCKY", cx, 140, a=ap(t, .2), size=40)
        typed(c, "PHILIP ARNOLD", cx - 420, 290, 52, seg(t, d * .3, d * .5), "disp", ARN, align="c")
        typed(c, "JOHN SLACK", cx + 420, 290, 52, seg(t, d * .5, d * .7), "disp", SLK, align="c")
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        storefront(c, cx + 180, H - 80, w=900, h=620, sign="G. D. ROBERTS", sub="SAN FRANCISCO", lit=.5, door_open=seg(t, d * .4, d * .8))
        pouch(c, cx - 560, H - 120, .9, t=T)
        label(c, "A SAFE PLACE FOR IT", cx, 100, 30, seg(t, .1, 1.0))
        text(c, "by one account", cx, 180, 40, "serif", WHITE, ap(t, d * .4) * .75)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        c.drawCircle(cx, cy + 120, 460, fill(GOLD, .1, 120))
        pouch(c, cx, H - 90, 1.6, open_=seg(t, d * .3, d * .7), glow=seg(t, d * .4, d), t=T)
        text(c, "Arnold seemed nervous.", cx, 150, 50, "serifb", WHITE, ap(t, .1))
        text(c, "ROUGH DIAMONDS.", cx, 260, 96, "disp", GOLD, ap(t, d * .5))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        hatman(c, cx, H - 20, 1.6, rim=BNK)
        stamp(c, "SWORN TO SECRECY", cx, 300, 60, seg(t, .2, .6), rot=-5, color=GOLD)
        mark(c, cx, 300, 140, seg(t, d * .55, d * .8), False)
        chip(c, "KEPT IT ABOUT A DAY", cx, 470, a=ap(t, d * .7), size=42, color=RED)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        bank(c, cx + 230, H - 90, w=980, name="BANK OF CALIFORNIA", lit=.4)
        man(c, cx - 600, H - 20, 1.3, rim=BNK)
        typed(c, "WILLIAM RALSTON", cx, 140, 64, seg(t, .2, d * .4), "disp", WHITE, align="c")
        chip(c, "THE MOST POWERFUL BANKER IN THE WEST", cx, 250, a=ap(t, d * .45), size=36)
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        A = (cx + 560, cy + 140); B = (cx - 560, cy + 140)
        pts = arc_pts(A, B, 300); dashed(c, pts, seg(t, .2, d * .7), color=GOLD, w=4)
        pin(c, A[0], A[1], 1.4, "LONDON", 1, color=BNK); pin(c, B[0], B[1], 1.4, "SAN FRANCISCO", seg(t, d * .5, d * .8))
        q = seg(t, .2, d * .7); hx, hy = pts[int(q * (len(pts) - 1))]
        telegram(c, hx, hy - 90, 260, rot=-4, lines=("COME HOME", "AT ONCE"), p=1)
        typed(c, "ASBURY HARPENDING", cx, 140, 60, seg(t, .1, d * .35), "disp", WHITE, align="c")
        label(c, "RAISING MONEY FOR A SILVER MINE", cx, 240, 28, seg(t, d * .4, d * .7))
        c.restore()
    t, a, d = beat(ctx, 7)
    if a > 0:
        west_map(c, cx, cy + 110, 1300, qm=seg(t, d * .3, d), t=T)
        text(c, "SOMEWHERE OUT IN THE WEST.", cx, 140, 70, "disp", WHITE, ap(t, .1))
        label(c, "THEY WOULD NOT SAY WHERE", cx, 230, 28, seg(t, d * .25, d * .55))
        c.restore()

def sc_bait(ctx):
    c, W, H, cx, cy, T = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy, ctx.t
    t, a, d = beat(ctx, 0)
    if a > 0:
        for k in range(3): hatman(c, cx - 680 + k * 230, H - 20, 1.05 - k * .05, rim=BNK)
        hatman(c, cx + 440, H - 20, 1.2, rim=ARN, wide_brim=True); hatman(c, cx + 700, H - 20, 1.15, rim=SLK, wide_brim=True)
        text(c, "?", cx - 450, 520, 140, "disp", BNK, ap(t, d * .3))
        text(c, "THEY PLAYED HARD TO GET.", cx, 150, 76, "disp", WHITE, ap(t, .1))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        notes_pile(ctx, seg(t, .2, d * .6), cx - 360, cy + 260, n=14, w=300)
        counter_text(c, 50000 * eo(seg(t, .3, d * .6)), cx - 360, 320, 120, fmt="${:,}", color=GOLD)
        pouch(c, cx + 400, H - 120, 1.2, tag_txt="SECURITY", t=T)
        label(c, "TO GO BACK TO THE FIELD", cx - 360, 420, 26, seg(t, d * .4, d * .7))
        label(c, "THE FIRST BAG, KEPT AS SECURITY", cx + 400, 420, 26, seg(t, d * .55, d * .85))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, 820, W, H), fill("#0e0f14")); c.drawLine(0, 822, W, 822, stroke("#3a4152", 6, cap=False))
        train(c, lerp(W + 600, cx + 300, eo(seg(t, 0, d * .5))), 818, 1.0, t=t, cars=2)
        person(c, cx - 520, 980, 300, rim=BNK); person(c, cx - 300, 980, 280, rim=ARN, step=.2); person(c, cx - 160, 980, 270, rim=SLK, step=.6)
        label(c, "LATHROP, CALIFORNIA · SUMMER 1871", cx, 110, 32, seg(t, .1, 1.2))
        text(c, "They looked worn out.", cx, 210, 52, "serifb", WHITE, ap(t, d * .5))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        river(c, 0, W, 800, t=T)
        pouch(c, cx - 380, 740, 1.0, glow=.4, t=T)
        q = eo(seg(t, d * .35, d * .8))
        pouch(c, cx + 380, lerp(740, 900, q), 1.0, a=1 - q * .85, t=T)
        counter_text(c, 2000000, cx, 180, 110, fmt="${:,}", color=GOLD, a=ap(t, .2))
        label(c, "TWO BAGS, THEY SAID", cx, 280, 28, seg(t, .3, 1.2))
        stamp(c, "LOST", cx + 380, 500, 80, seg(t, d * .7, d * .7 + .3), rot=-8)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        billiard(c, cx, 720, 1400)
        q = seg(t, d * .15, d * .6)
        pouch(c, cx - 420, lerp(640, 560, q), .8, open_=q, t=T)
        gem_mix(c, cx - 380, 640, 760 * eo(q), 150, int(40 * eo(q)), seed=3, t=T, size=(22, 40))
        for k, (s_, colr) in enumerate((("DIAMONDS", ICE), ("RUBIES", RUBY), ("SAPPHIRES", SAPH), ("EMERALDS", EMER))):
            text(c, s_, cx - 570 + k * 380, 230, 50, "disp", colr, ap(t, d * .45 + k * d * .1))
        label(c, "HARPENDING'S BILLIARD TABLE", cx, 110, 30, seg(t, .1, 1.2))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        for k in range(4): hatman(c, cx - 540 + k * 360, H - 20, 1.15, rim=BNK)
        text(c, "?", cx - 540, 560, 90, "disp", BNK, ap(t, .3)); text(c, "?", cx + 540, 560, 90, "disp", BNK, ap(t, .5))
        text(c, "THEY NEEDED A NAME", cx, 150, 80, "disp", WHITE, ap(t, d * .3))
        text(c, "everyone trusted", cx, 250, 56, "serifb", GOLD, ap(t, d * .5))
        c.restore()

def sc_tiffany(ctx):
    c, W, H, cx, cy, T = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy, ctx.t
    t, a, d = beat(ctx, 0)
    if a > 0:
        parlour(c, W, H, t=T)
        table_round(c, cx, 880, 760)
        pouch(c, cx, 860, .8, glow=.5, t=T)
        label(c, "NEW YORK · OCTOBER 1871", cx, 330, 34, seg(t, .1, 1.0))
        text(c, "A private house.", cx, 430, 56, "serifb", WHITE, ap(t, d * .3))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        parlour(c, W, H, t=T, lamp=.6)
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#05060a", .45))
        general(c, cx - 430, H - 20, 1.25, rim=BNK); general(c, cx, H - 20, 1.25, rim=BNK); man(c, cx + 430, H - 20, 1.25, rim=BNK, glasses=True, tie=False)
        for k, (nm, sub) in enumerate((("McCLELLAN", "GENERAL"), ("BUTLER", "GENERAL"), ("GREELEY", "EDITOR"))):
            x = cx - 430 + k * 430; q = ap(t, d * (.15 + k * .22))
            label(c, sub, x, 170, 26, seg(t, d * (.1 + k * .22), d * (.3 + k * .22)))
            text(c, nm, x, 250, 58, "disp", WHITE, q)
        text(c, "by several accounts", cx + 430, 320, 32, "serif", GOLD, ap(t, d * .7) * .85)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        parlour(c, W, H, t=T)
        c.drawCircle(cx, 760, 420, fill(GOLD, .12, 100))
        jeweller(c, cx, H - 20, 1.5, rim=GOLD)
        typed(c, "CHARLES LEWIS TIFFANY", cx, 330, 66, seg(t, .2, d * .5), "disp", WHITE, align="c")
        chip(c, "THE MOST FAMOUS JEWELLER IN AMERICA", cx, 430, a=ap(t, d * .5), size=34)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        parlour(c, W, H, t=T)
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#05060a", .35))
        jeweller(c, cx - 520, H - 20, 1.4, hold=seg(t, .1, d * .3), t=T)
        quote_card(c, cx + 300, cy + 40, 980, "Gentlemen, these are beyond question precious stones of enormous value.", "CHARLES LEWIS TIFFANY · AS QUOTED", p=seg(t, d * .25, d * .8), size=50)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        q = seg(t, .2, d * .35)
        pouch(c, cx - 440, H - 160, 1.25, open_=1, t=T)
        c.drawCircle(cx - 440, 330, 80, fill("#0d1016")); c.drawArc(skia.Rect.MakeXYWH(cx - 520, 250, 160, 160), -90, 36 * eo(q), True, fill(GOLD, .9))
        c.drawCircle(cx - 440, 330, 80, stroke(GOLD, 3, .6))
        label(c, "THE PART HE EXAMINED", cx - 440, 470, 26, seg(t, .3, 1.2))
        counter_text(c, 150000 * eo(seg(t, d * .3, d * .7)), cx + 300, cy + 40, 140, fmt="${:,}", color=GOLD)
        label(c, "TWO DAYS LATER", cx, 130, 32, seg(t, .1, 1.0))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        pouch(c, cx, H - 200, 1.3, open_=1, glow=1, t=T)
        text(c, "THE WHOLE BAG?", cx, 150, 64, "disp", WHITE, ap(t, .1))
        counter_text(c, 1500000 * eo(seg(t, d * .2, d * .55)), cx, 290, 140, fmt="${:,}", color=GOLD)
        stamp(c, "SOLD", cx + 520, 620, 110, seg(t, d * .7, d * .7 + .3), rot=-12, color=GOLD)
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        c.drawCircle(cx, cy + 100, 420, fill(ICE, .06, 100))
        rough(c, cx, cy + 100, 380, seed=4, shine=.6)
        magnifier(c, cx + 60, cy + 40, 230, a=ap(t, .3))
        text(c, "LITTLE EXPERIENCE", cx, 140, 80, "disp", WHITE, ap(t, d * .3))
        text(c, "with uncut stones", cx, 230, 52, "serifb", GOLD, ap(t, d * .45))
        label(c, "BY ONE LATER ACCOUNT", cx, 310, 26, seg(t, d * .55, d * .85))
        c.restore()

def sc_trick(ctx):
    c, W, H, cx, cy, T = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy, ctx.t
    t, a, d = beat(ctx, 0)
    if a > 0:
        text(c, "HOW THE TRICK WORKED", cx, 200, 96, "disp", WHITE, ap(t, .1))
        for k, s in enumerate(["BUY CHEAP", "PICK A PLACE", "PLANT", "HIDE THE ROAD", "LET THEM DIG"]):
            x = cx - 680 + k * 340; q = ap(t, .4 + k * .25)
            c.drawCircle(x, 560, 110, fill("#0d1016", q)); c.drawCircle(x, 560, 110, stroke(GOLD, 4, q))
            text(c, str(k + 1), x, 595, 100, "disp", GOLD, q)
            text(c, s, x, 730, 32, "sansb", WHITE, q, spacing=2)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        step_head(c, cx, 1, "BUY CHEAP", t)
        storefront(c, cx, H - 40, w=820, h=560, sign="GEM DEALER", sub="LONDON · JULY 1871", lit=.5)
        for k, (nm, rim) in enumerate((("AUNDEL", ARN), ("BURCHAM", SLK))):
            x = cx - 640 + k * 1280
            hatman(c, x, H - 20, 1.05, rim=rim, wide_brim=False)
            chip(c, nm, x, H - 410, a=ap(t, d * .3 + k * .3), size=36, color=rim)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        c.drawRoundRect(skia.Rect.MakeXYWH(cx - 520, 520, 1040, 340), 20, 20, fill("#2a1e1c"))
        gem_mix(c, cx - 480, 560, 960, 260, 44, seed=6, t=T, size=(26, 46))
        stamp(c, "REJECTS", cx + 300, 760, 80, seg(t, d * .6, d * .6 + .3), rot=-10)
        label(c, "IT WAS ARNOLD AND SLACK", cx, 110, 30, seg(t, .1, 1.0))
        counter_text(c, 20000 * eo(seg(t, d * .2, d * .5)), cx, 270, 120, fmt="${:,}", color=GOLD)
        text(c, "rough, low-grade stones", cx, 380, 44, "serif", WHITE, ap(t, d * .35) * .85)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        doc(c, cx - 300, cy + 120, 520, rot=-3, head="DIAMOND DRILL CO.", lines=("Ledger", "", "Asst. bookkeeper:", "P. Arnold"), p=seg(t, .2, d * .5), sig=0, hsize=.07, lsize=.055)
        drillbit(c, cx + 360, cy + 260, 1.6, rot=8)
        label(c, "THE FIRST BAG?", cx, 110, 30, seg(t, .1, .9))
        text(c, "some writers think", cx, 200, 46, "serif", GOLD, ap(t, d * .4))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        step_head(c, cx, 2, "PICK A PLACE", t)
        west_map(c, cx, cy + 180, 1150, pins=(("A LONELY MESA", .62, .44, seg(t, d * .3, d * .7), GOLD),))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        sky_land(c, W, H, hz=620, mesa_w=2600)
        step_head(c, cx, 3, "PLANT THEM", t)
        gem_mix(c, cx - 700, 760, 420, 200, 14, seed=2, t=T, size=(20, 34))
        anthill(c, cx + 150, 980, 560, hole=1, t=T)
        q = eio(seg(t, d * .35, d * .75)); tipx = cx + 150; tipy = lerp(600, 980 - 280, q)
        stick(c, tipx + 380, tipy - 300, tipx, tipy)
        hand(c, tipx + 380, tipy - 300, .9, rot=-38)
        ruby(c, tipx, tipy + 10, 46, a=1 - seg(t, d * .75, d * .85), shine=.6)
        label(c, "ONE AT A TIME", cx + 560, 980, 28, seg(t, d * .45, d * .7))
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        step_head(c, cx, 4, "HIDE THE ROAD", t)
        pts = []
        for i in range(60):
            f = i / 59; pts.append((lerp(cx - 560, cx + 560, f), 600 + math.sin(f * 11) * 110))
        dashed(c, pts, seg(t, .2, d * .8), color=GOLD, w=5)
        q = seg(t, .2, d * .8); hx, hy = pts[int(q * 59)]
        rider(c, hx, hy + 330, .7, t=T, blind=seg(t, d * .4, d * .6), rim=BNK)
        stamp(c, "BLINDFOLDED", cx - 300, 930, 60, seg(t, d * .6, d * .6 + .3), rot=-6)
        c.restore()
    t, a, d = beat(ctx, 7)
    if a > 0:
        sky_land(c, W, H, hz=620, mesa_w=2600)
        step_head(c, cx, 5, "LET THEM DIG", t)
        person(c, cx - 150, 990, 380, rim=BNK, crouch=1, arms=.6 + .3 * math.sin(T * 4))
        q = seg(t, d * .4, d * .8)
        rough(c, cx + 60, lerp(980, 860, eo(q)), 60, a=q, color=ICE, seed=2, shine=q)
        text(c, "Never sell anyone a diamond.", cx, 400, 50, "serifb", GOLD, ap(t, d * .3))
        c.restore()

def sc_janin(ctx):
    c, W, H, cx, cy, T = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy, ctx.t
    t, a, d = beat(ctx, 0)
    if a > 0:
        doc(c, cx, cy + 140, 520, rot=2, head="REPORT ON THE FIELD", lines=("By an independent", "mining engineer", "", "Inspected on site"), p=seg(t, .2, d * .6), sig=seg(t, d * .6, d), hsize=.065, lsize=.05)
        magnifier(c, cx + 230, cy + 60, 110, a=ap(t, d * .4))
        text(c, "ONE MORE CHECK.", cx, 150, 80, "disp", WHITE, ap(t, .1))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        c.drawCircle(cx - 360, cy + 120, 360, fill(GOLD, .08, 100))
        hatman(c, cx - 360, H - 20, 1.5, rim="#e9d29a")
        typed(c, "HENRY JANIN", cx + 340, 300, 76, seg(t, .1, d * .3), "disp", WHITE, align="c")
        chip(c, "MINING ENGINEER", cx + 340, 410, a=ap(t, d * .25), size=38)
        chip(c, "FEE: $2,500", cx + 340, 600, a=ap(t, d * .5), size=48, color=WHITE)
        chip(c, "+ RIGHT TO BUY 1,000 SHARES", cx + 340, 730, a=ap(t, d * .7), size=34, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        sky_land(c, W, H, hz=800, dusk=.2, mesa_w=1000, mesa_x=W * .8)
        if t < d * .4: train(c, lerp(-900, W + 300, seg(t, 0, d * .5)), 796, .8, t=t, cars=2)
        for k in range(3):
            rider(c, lerp(-300, cx + 200, eo(seg(t, d * .3, d))) - k * 330, 1000, .5, t=T, blind=seg(t, d * .7, d * .85), rim=(BNK, "#e9d29a", ARN)[k])
        label(c, "JUNE 1872 · RAWLINS, WYOMING", cx, 110, 32, seg(t, .1, 1.2))
        chip(c, "4 DAYS ON HORSEBACK", cx, 230, a=ap(t, d * .35), size=42)
        text(c, "the last part blindfolded", cx, 330, 42, "serif", WHITE, ap(t, d * .65) * .85)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        sky_land(c, W, H, hz=620, mesa_w=2600)
        for k in range(3):
            x = cx - 520 + k * 520
            person(c, x, 1000, 300, rim=(BNK, "#e9d29a", ARN)[k], crouch=1, arms=.5 + .3 * math.sin(T * 4 + k))
            for j in range(3):
                q = seg(t, d * (.3 + .15 * j + k * .05), d * (.5 + .15 * j + k * .05))
                rough(c, x + 120 + j * 50, 960 - j * 20, 34, a=q, color=(ICE, RUBY, RUBY)[j], seed=k * 3 + j, shine=q * (j == 0))
        label(c, "4 JUNE 1872 · THE MESA", cx, 110, 32, seg(t, .1, 1.0))
        text(c, "Almost everywhere they looked.", cx, 220, 54, "serifb", GOLD, ap(t, d * .45))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        label(c, "JANIN WAS WILDLY ENTHUSIASTIC", cx, 120, 30, seg(t, .1, 1.2))
        quote_card(c, cx, cy + 60, 1200, "Twenty men could wash out a million dollars a month.", "HENRY JANIN · BY ONE ACCOUNT", p=seg(t, d * .2, d * .7), size=56)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        acres(c, cx, cy + 120, 1500, seg(t, .1, d * .45), small=seg(t, d * .6, d * .75))
        text(c, "3,000 ACRES STAKED", cx - 360, 180, 64, "disp", WHITE, ap(t, .1))
        text(c, "1 ACRE SALTED", cx + 420, 180, 64, "disp", RED, ap(t, d * .6))
        label(c, "BY ONE ESTIMATE", cx + 420, 260, 24, seg(t, d * .6, d * .75), RED)
        c.restore()

def sc_boom(ctx):
    c, W, H, cx, cy, T = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy, ctx.t
    t, a, d = beat(ctx, 0)
    if a > 0:
        certificate(c, cx, cy + 150, 980, rot=-2, head="SAN FRANCISCO AND NEW YORK", sub="Mining and Commercial Company", n="10,000")
        label(c, "THE PLAN: RAISE", cx, 110, 30, seg(t, .1, 1.0))
        counter_text(c, 10000000 * eo(seg(t, d * .3, d * .7)), cx, 250, 120, fmt="${:,}", color=GOLD)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        hatman(c, cx - 420, H - 20, 1.45, rim=BNK); hatman(c, cx + 420, H - 20, 1.45, rim=BNK)
        typed(c, "WILLIAM LENT", cx - 420, 230, 54, seg(t, .1, d * .3), "disp", WHITE, align="c")
        chip(c, "PRESIDENT", cx - 420, 330, a=ap(t, d * .3), size=36)
        typed(c, "HARPENDING", cx + 420, 230, 54, seg(t, d * .5, d * .7), "disp", WHITE, align="c")
        chip(c, "GENERAL MANAGER", cx + 420, 330, a=ap(t, d * .65), size=36)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        shopwindow(c, cx, H - 60, w=1000, h=640, t=T)
        queue(c, cx - 900, cx - 560, H - 40, 4, h=300, t=T, papers=1)
        queue(c, cx + 560, cx + 900, H - 40, 4, h=300, t=T, papers=1, seed=3)
        label(c, "GEMS ON SHOW · SHARES ON SALE", cx, 110, 30, seg(t, .1, 1.2))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        general(c, cx - 450, H - 20, 1.4, rim=BNK)
        for k in range(3): certificate(c, cx + 260 + k * 30, cy + 120 + k * 30, 600, rot=-6 + k * 5, a=ap(t, d * .2 + k * .2), head="MINING COMPANY", n="1,000")
        text(c, "GENERAL BUTLER", cx - 450, 220, 54, "disp", WHITE, ap(t, .1))
        label(c, "BY SEVERAL ACCOUNTS", cx - 450, 300, 24, seg(t, d * .2, d * .5))
        chip(c, "BY SOME ACCOUNTS: EVEN A ROTHSCHILD", cx + 320, 180, a=ap(t, d * .6), size=34)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, 900, W, H), fill("#0e0f14"))
        for k, rim in enumerate((ARN, SLK)):
            x = lerp(cx - 300, cx + 700, eo(seg(t, .3, d))) - k * 180
            person(c, x, 990, 380 - k * 20, rim=rim, step=T * 1.2 + k * .5)
        notes_pile(ctx, 1, cx - 560, 960, n=12, w=260)
        text(c, "WELL OVER $500,000", cx, 170, 84, "disp", GOLD, ap(t, d * .3))
        label(c, "ACCOUNTS DIFFER · NEARLY ALL TO ARNOLD", cx, 270, 28, seg(t, d * .4, d * .8))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        bars_up(c, cx - 380, 900, (10, 40), ("$10", "$40"), seg(t, .2, d * .6), scale=13)
        text(c, "JANIN'S SHARES", cx, 140, 70, "disp", WHITE, ap(t, .1))
        chip(c, "PROFIT: $30,000", cx + 420, 520, a=ap(t, d * .6), size=50)
        label(c, "BY ONE ACCOUNT", cx + 420, 620, 24, seg(t, d * .6, d * .75))
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        sky_land(c, W, H, hz=800, dusk=0, mesa_w=1200, mesa_x=W * .25)
        train(c, lerp(-700, W + 300, seg(t, 0, d * 1.1)), 796, .95, t=t, cars=3)
        text(c, "EVERYONE WAS GETTING RICH.", cx, 160, 76, "disp", WHITE, ap(t, .1))
        text(c, "Then the wrong person saw the diamonds.", cx, 260, 50, "serifb", GOLD, ap(t, d * .5))
        c.restore()

def sc_king(ctx):
    c, W, H, cx, cy, T = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy, ctx.t
    t, a, d = beat(ctx, 0)
    if a > 0:
        west_map(c, cx + 300, cy + 140, 1100, band=seg(t, d * .35, d * .8))
        man(c, cx - 640, H - 20, 1.3, rim=KNG)
        typed(c, "CLARENCE KING", cx, 120, 64, seg(t, .1, d * .3), "disp", WHITE, align="c")
        chip(c, "AGE 30", cx - 640, 520, a=ap(t, d * .2), size=44, color=KNG)
        label(c, "5 YEARS MAPPING THE WEST", cx, 210, 28, seg(t, d * .3, d * .6), KNG)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#141822"))
        for k in range(3):
            x = cx - 640 + k * 640
            c.drawRoundRect(skia.Rect.MakeXYWH(x - 250, 300, 500, 420), 30, 30, fill("#0a0c12")); c.drawRoundRect(skia.Rect.MakeXYWH(x - 250, 300, 500, 420), 30, 30, stroke("#3a4152", 10))
        for k in range(6):
            yy = 340 + (k * 97 + T * 600) % 360; c.drawLine(cx - 880, yy, cx - 400, yy, stroke("#2a3042", 3, .6))
        man(c, cx - 640, 720, .9, rim=KNG, glasses=True)
        hatman(c, cx + 640, 720, .9, rim="#e9d29a"); hatman(c, cx, 720, .9, rim=BNK, a=.7)
        q = ap(t, d * .5); rough(c, cx + 400, 560, 50, a=q, seed=2, shine=q); rough(c, cx + 460, 590, 40, a=q, color=RUBY, seed=5)
        label(c, "6 OCTOBER 1872 · ON A TRAIN", cx, 120, 32, seg(t, .1, 1.0))
        text(c, "SAMUEL EMMONS", cx - 640, 830, 44, "disp", KNG, ap(t, d * .2))
        text(c, "JANIN", cx + 640, 830, 44, "disp", WHITE, ap(t, d * .45))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        west_map(c, cx, cy + 150, 1200, band=1, pins=(("THE FIELD", .64, .43, seg(t, d * .2, d * .5), RED),))
        text(c, "INSIDE HIS OWN SURVEY.", cx, 130, 76, "disp", WHITE, ap(t, .1))
        text(c, "And they had missed it?", cx, 220, 50, "serifb", KNG, ap(t, d * .4))
        stamp(c, "GO AND SEE", cx + 520, 940, 54, seg(t, d * .75, d * .75 + .3), rot=-6, color=KNG)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        sky_land(c, W, H, hz=820, dusk=.3, snow=.3, t=T, mesa_w=900, mesa_x=W * .82)
        A = (cx - 760, 560); B = (cx + 620, 560)
        c.drawLine(A[0], A[1], B[0], B[1], stroke("#3a4152", 3, .8))
        dashed(c, [(lerp(A[0], B[0], i / 30), A[1]) for i in range(31)], seg(t, .2, d * .8), color=KNG, w=5)
        pin(c, A[0], A[1], 1.3, "FORT BRIDGER", 1, color=KNG); pin(c, B[0], B[1], 1.3, "THE MESA", seg(t, d * .7, d), color=RED)
        for k in range(3): rider(c, lerp(cx - 700, cx + 400, eo(seg(t, .2, d))) - k * 240, 1010, .42, t=T, rim=KNG)
        counter_text(c, 150 * eo(seg(t, .3, d * .8)), cx, 230, 120, fmt="{:,} MILES", color=WHITE)
        label(c, "LATE OCTOBER 1872", cx, 110, 30, seg(t, .1, 1.0), KNG)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        sky_land(c, W, H, hz=660, dusk=.4, snow=.3, t=T, mesa_w=2600)
        signpost(c, cx - 400, 1000, 560, lines=("NOTICE.", "Water rights", "claimed for", "this ground.", "  -- H. JANIN"), p=seg(t, .2, d * .6))
        gem_mix(c, cx + 150, 860, 600, 140, 14, seed=4, t=T, size=(24, 40))
        label(c, "THEY FOUND GEMS TOO", cx + 450, 760, 28, seg(t, d * .6, d * .9))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        sky_land(c, W, H, hz=700, dusk=.5, snow=.4, t=T, mesa_w=2400)
        anthill(c, cx + 230, 960, 520, t=T, hole=1)
        person(c, cx - 200, 990, 420, rim=KNG, crouch=1, arms=.6)
        text(c, "AND THIS IS WHERE", cx, 170, 80, "disp", WHITE, ap(t, .1))
        text(c, "WE CAME IN.", cx, 270, 80, "disp", GOLD, ap(t, d * .35))
        c.restore()

def sc_unravel(ctx):
    c, W, H, cx, cy, T = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy, ctx.t
    t, a, d = beat(ctx, 0)
    if a > 0:
        c.drawCircle(cx, cy + 120, 380, fill(ICE, .06, 100))
        gem(c, cx, cy + 110, 150, shine=.8)
        for k in range(12):
            an = k / 12 * 2 * math.pi; q = seg(t, d * (.15 + k * .03), d * (.25 + k * .03))
            ruby(c, cx + math.cos(an) * 320, cy + 120 + math.sin(an) * 250, 60, a=q)
        text(c, "1 DIAMOND. 12 RUBIES.", cx, 150, 80, "disp", WHITE, ap(t, .1))
        text(c, "Nature does not mix them like that.", cx, 245, 48, "serifb", KNG, ap(t, d * .65))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#14100e"))
        c.drawRect(skia.Rect.MakeLTRB(0, 920, W, H), fill("#2a2220"))
        for k in range(3):
            x = cx - 560 + k * 560; s_ = 460 if k != 1 else 560
            anthill(c, x, 920, s_, hole=ap(t, d * .15 + k * .2), cut=seg(t, d * (.35 + k * .1), d * (.55 + k * .1)), gem_a=seg(t, d * (.5 + k * .1), d * (.65 + k * .1)), t=T)
        text(c, "THE ANTHILLS.", cx, 160, 86, "disp", WHITE, ap(t, .1))
        label(c, "A HOLE IN THE CRUST · A GEM AT THE BOTTOM", cx, 255, 28, seg(t, d * .4, d * .8))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, 1010, W, H), fill("#2a2220"))
        anthill(c, cx - 60, 1010, 560, hole=1, t=T)
        q = eio(seg(t, .2, d * .6)); tipx = cx - 60; tipy = lerp(600, 1010 - 270, q)
        stick(c, tipx + 330, tipy - 220, tipx, tipy); ruby(c, tipx, tipy + 10, 40, a=1 - seg(t, d * .6, d * .7))
        hand(c, tipx + 330, tipy - 220, .8, rot=-34)
        quote_card(c, cx, 250, 1000, "Some one must have pushed in a ruby or two on the end of a stick.", "SAMUEL EMMONS", p=seg(t, .2, d * .7), size=46)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        trench(c, cx - 200, 480, 1100, 440, seg(t, .1, d * .45))
        label(c, "A TRENCH 10 FEET DEEP", cx - 200, 160, 30, seg(t, .1, 1.0))
        text(c, "0 DIAMONDS", cx - 200, 300, 96, "disp", RED, ap(t, d * .4))
        q = ap(t, d * .6)
        c.drawCircle(cx + 640, 640, 220, fill("#0d1016", q)); c.drawCircle(cx + 640, 640, 220, stroke(GOLD, 4, q))
        gem(c, cx + 640, 630, 200, a=q, shine=.3)
        text(c, "CUTTER'S MARKS", cx + 640, 920, 38, "sansb", GOLD, q, spacing=2)
        label(c, "BY ONE ACCOUNT", cx + 640, 980, 22, seg(t, d * .6, d * .75))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        sky_land(c, W, H, hz=760, dusk=.4, mesa_w=700, mesa_x=W * .8)
        rider(c, cx + 330, 560, .5, t=T, move=0, rim="#e9d29a")
        for k in range(3): person(c, cx - 420 + k * 170, 1000, 300, rim=KNG, crouch=1, arms=.4)
        c.drawLine(cx + 430, 340, cx + 560, 320, stroke("#c9cfdb", 12, ap(t, .2)))
        panel(c, cx, 200, 1100, 160, ap(t, d * .25))
        text(c, "\u201cHave you found any carats around here?\u201d", cx, 220, 50, "serifb", WHITE, ap(t, d * .3))
        label(c, "A NEW YORK DIAMOND DEALER", cx, 330, 26, seg(t, .1, 1.0))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        telegram(c, cx, cy + 120, 1100, rot=-1.5, lines=("TO THE COMPANY.", "FIELD FRAUDULENTLY", "AND PLAINLY SALTED.", "    -- C. KING"), p=seg(t, .2, d * .6))
        label(c, "11 NOVEMBER 1872", cx, 110, 32, seg(t, .1, 1.0))
        stamp(c, "UTTERLY VALUELESS", cx + 240, cy + 360, 70, seg(t, d * .75, d * .75 + .3), rot=-7)
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        if t < d * .4:
            c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#2a2220"))
            gem_mix(c, cx - 600, 500, 1200, 400, 24, seed=7, t=T, cols=(RUBY,), size=(28, 44))
            label(c, "A SECOND PARTY · RUBIES ON BARE ROCK", cx, 200, 32, seg(t, .1, 1.0))
        else:
            q = seg(t, d * .4, d * .5)
            newspaper(ctx, cx, cy + 30, 900, 900, -2, ["UNMASKED!"], "The diamond fields a fraud", "SAN FRANCISCO · 26 NOVEMBER 1872", a=q, hp=seg(t, d * .45, d * .7))
        c.restore()

def sc_end(ctx):
    c, W, H, cx, cy, T = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy, ctx.t
    t, a, d = beat(ctx, 0)
    if a > 0:
        certificate(c, cx - 380, cy + 150, 760, rot=-3, head="SAN FRANCISCO AND NEW YORK", sub="Mining and Commercial Company", n="10,000")
        stamp(c, "DISSOLVED", cx - 380, cy + 150, 90, seg(t, .2, .6), rot=-10)
        label(c, "THE WHOLE LOT, RE-VALUED", cx + 470, 380, 26, seg(t, d * .35, d * .7))
        counter_text(c, 30000 * eo(seg(t, d * .4, d * .75)), cx + 470, 520, 110, fmt="${:,}", color=GOLD)
        text(c, "by one account", cx + 470, 600, 38, "serif", WHITE, ap(t, d * .6) * .8)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        man(c, cx - 560, H - 20, 1.35, rim=BNK)
        for k in range(5):
            q = seg(t, .3 + k * .3, 1.2 + k * .3)
            if q > 0: banknote(c, lerp(cx - 400, cx + 300 + k * 90, eo(q)), lerp(700, 560 + (k % 2) * 100, eo(q)), 200, rot=-8 + k * 4, a=1 - seg(q, .85, 1) * .3, txt="$")
        queue(c, cx + 300, cx + 820, H - 40, 4, h=300)
        text(c, "RALSTON PAID THEM BACK", cx, 150, 76, "disp", WHITE, ap(t, .1))
        label(c, "BY SEVERAL ACCOUNTS · HE LOST ABOUT $250,000", cx, 250, 28, seg(t, d * .4, d * .8))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        sky_land(c, W, H, hz=900, dusk=.4, mesa_w=0)
        farm(c, cx, 930, w=900)
        hatman(c, cx - 680, H - 20, 1.1, rim=ARN, wide_brim=True)
        label(c, "ELIZABETHTOWN, KENTUCKY", cx, 100, 30, seg(t, .1, 1.0))
        chip(c, "INDICTED · NEVER TRIED", cx - 300, 220, a=ap(t, d * .3), size=38, color=WHITE)
        chip(c, "PAID BACK $150,000", cx + 380, 220, a=ap(t, d * .6), size=38)
        text(c, "and kept the rest", cx + 380, 320, 40, "serif", GOLD, ap(t, d * .8))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        bank(c, cx + 250, H - 80, w=800, name="ARNOLD'S BANK", lit=.4)
        hatman(c, cx - 560, H - 20, 1.25, rim=ARN, wide_brim=True)
        label(c, "1878", cx, 110, 34, seg(t, .1, .8))
        text(c, "Shot in a fight with a rival banker.", cx, 210, 52, "serifb", WHITE, ap(t, d * .2))
        text(c, "Months later: pneumonia.", cx, 290, 46, "serif", GOLD, ap(t, d * .6))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        storefront(c, cx + 200, H - 60, w=860, h=600, sign="UNDERTAKER", sub="WHITE OAKS · NEW MEXICO", lit=.3)
        hatman(c, cx - 600, H - 20, 1.2, rim=SLK, wide_brim=True)
        label(c, "JOHN SLACK · BY MOST ACCOUNTS", cx, 100, 30, seg(t, .1, 1.2), SLK)
        chip(c, "DIED 1896 · WITH VERY LITTLE", cx, 200, a=ap(t, d * .5), size=38, color=SLK)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        if t < d * .5:
            bank(c, cx, H - 140, w=1000, name="BANK OF CALIFORNIA", lit=0)
            bay(c, W, H - 120, t=T)
            stamp(c, "FAILED · 1875", cx, cy - 40, 90, seg(t, .3, .7), rot=-8)
            label(c, "THE NEXT DAY, RALSTON DROWNED IN THE BAY", cx, 120, 28, seg(t, d * .2, d * .45))
        else:
            q = seg(t, d * .5, d * .6)
            c.drawCircle(cx - 420, cy + 120, 380, fill(KNG, .1 * q, 100))
            man(c, cx - 420, H - 20, 1.5, rim=KNG, a=q)
            text(c, "CLARENCE KING", cx + 380, 380, 64, "disp", WHITE, q)
            chip(c, "FIRST DIRECTOR", cx + 380, 500, a=q, size=44, color=KNG)
            text(c, "U.S. GEOLOGICAL SURVEY", cx + 380, 620, 44, "sansb", KNG, q, spacing=3)
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        for k, s_ in enumerate(["THE RICHEST BANKERS IN THE WEST", "A FAMOUS GENERAL", "THE BEST JEWELLER IN AMERICA"]):
            item(c, s_, cx - 660, 230 + k * 120, 54, t, .2 + k * d * .18, ok=True)
        pouch(c, cx, H - 40, 1.0, open_=1, t=T)
        stamp(c, "A BAG OF REJECTS", cx + 470, H - 220, 60, seg(t, d * .75, d * .75 + .3), rot=-6)
        c.restore()
    t, a, d = beat(ctx, 7)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#14100e"))
        c.drawRect(skia.Rect.MakeLTRB(0, 940, W, H), fill("#2a2220"))
        anthill(c, cx, 940, 1000, grains=lerp(.3, 1, eo(seg(t, 0, d * .4))), hole=seg(t, d * .5, d * .6), cut=seg(t, d * .6, d * .8), gem_a=seg(t, d * .7, d * .9), t=T)
        ants(c, cx - 300, 990, 1.4, T, n=10, path_w=600)
        text(c, "GRAIN BY GRAIN.", cx, 150, 84, "disp", WHITE, ap(t, d * .2))
        text(c, "Not a neat hole, with a ruby at the bottom.", cx, 250, 48, "serifb", GOLD, ap(t, d * .55))
        c.restore()

def sc_outro(ctx):
    c, cx, cy, t = ctx.c, ctx.cx, ctx.cy, ctx.t
    stamp(c, "CASE CLOSED", cx, cy - 110, 150, seg(t, .15, .45), rot=-5)
    label(c, "CASE CLOSED FILES", cx, cy + 110, 30, seg(t, .6, 1.4), GOLD)
    text(c, "New case every week. Subscribe so you don't miss it.", cx, cy + 210, 40, "serif", WHITE, ap(t, 1.1))

SCENES = {k[3:]: v for k, v in list(globals().items()) if k.startswith("sc_") and callable(v)}
HITS = [("cold", 3, 0, .45), ("who", 3, 0, .5), ("who", 4, 0, .6), ("bait", 3, 0, .72), ("tiffany", 5, 0, .72), ("trick", 2, 0, .62),
        ("trick", 6, 0, .67), ("janin", 5, 0, .62), ("king", 2, 0, .77), ("unravel", 3, 0, .42), ("unravel", 5, 0, .77), ("unravel", 6, 0, .42),
        ("end", 0, 0, .22), ("end", 5, 0, .32), ("end", 6, 0, .77), ("outro", -1, .15, 0)]
SHORT_HITS = [("tiffany", 5, 0, .72), ("trick", 2, 0, .62), ("unravel", 3, 0, .42), ("unravel", 6, 0, .42)]
WARM = {}

THUMB_WORDS = [(["PLANTED", "BY HAND."], 140), (["ANTS DON'T", "DO THIS."], 120), (["$20K OF", "REJECTS"], 140)]
def thumbnail(c, W, H, word):
    word, size = word
    sh = skia.GradientShader.MakeRadial(center=(W * .34, H * .55), radius=900, colors=[col("#3a2a20"), col("#16121a"), col("#07080b")], positions=[0, .5, 1])
    c.drawPaint(skia.Paint(Shader=sh))
    c.drawRect(skia.Rect.MakeLTRB(0, H * .86, W, H), fill("#2a2220"))
    anthill(c, W * .33, H * .86, 760, hole=1, cut=1, gem_a=0, grains=1)
    ruby(c, W * .33, H * .86 - 760 * .5 * .12 - 10, 150, shine=1, glow=1.4)
    rough(c, W * .12, H * .8, 70, seed=2, shine=1); rough(c, W * .53, H * .82, 60, color=RUBY, seed=4)
    person(c, W * .59, H * .92, 300, rim=KNG, crouch=1, arms=.5)
    for i, ln in enumerate(word):
        sz = size
        while tw(ln, "sansb", sz) > 400: sz -= 6
        big_word(c, ln, W * .8, H * .3 + i * size * 1.02, sz, "#ffd36b" if i == len(word) - 1 else "#ffffff")

# ---------------- the Short (60-100 s, 9:16) ----------------
from shorts import hook_card, cta_card
def _art(c, cx, cy, t, d):
    q = .45 * eo(seg(t, 0, .8)); c.saveLayerAlpha(None, int(255 * q))
    anthill(c, cx, cy + 620, 760, hole=1, cut=1, gem_a=1, t=t); c.restore()
SCENES["hook_a"] = hook_card(["THEY SOLD BANKERS", "A DIAMOND MINE.", "THEY PLANTED", "EVERY STONE."], stamp_text="CASE 017", prop=_art, rim=GOLD)
SCENES["cta_a"] = cta_card("CASE 017 · DIAMOND HOAX", "FULL CASE")
SHORT_HITS += [("hook_a", -1, .15, .62)]
SHORT_VIEW = {}

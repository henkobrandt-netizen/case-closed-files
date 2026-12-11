from lib import *

COP = "#8fb3e0"       # the two fake policemen (pale police blue)
GRD = "#d8cfae"       # the night guards (pale khaki)
ISA = "#d9a7c7"       # Isabella Stewart Gardner (mauve)
LAW = "#8fa0c8"       # FBI, officials
WALLC = "#3a3424"     # Dutch Room wallpaper base
CROWD = "#2b3044"

def beat(ctx, i):
    t, a, d = ctx.ph(i)
    if a > 0: ctx.layer(a)
    return t, a, d
def panel(c, cx, cy, w, h, a=1.0):
    c.drawRoundRect(skia.Rect.MakeXYWH(cx - w / 2, cy - h / 2, w, h), 20, 20, fill("#0d1016", .92 * a))
    c.drawRoundRect(skia.Rect.MakeXYWH(cx - w / 2, cy - h / 2, w, h), 20, 20, stroke("#2e3446", 4, a))

# ------------------------------------------------------------------ copied from 011 / 007 (reusable)
def scribble(c, x, y, w, a=1.0, color="#1f2a5a", seed=1, size=1.0):
    rnd = random.Random(seed); P = skia.Path(); P.moveTo(x, y); n = 14
    for k in range(1, n + 1):
        xx = x + w * k / n; yy = y + rnd.uniform(-18, 14) * size
        P.quadTo(xx - w / n * .5, y + rnd.uniform(-28, 22) * size, xx, yy)
    c.drawPath(P, stroke(color, 2.6 * size, a))

def doc(c, x, y, w, rot=0, a=1.0, head="NOTE", lines=(), p=1.0, sig=1.0, tag="RECONSTRUCTION", seal=False, hsize=.075):
    h = w * 1.2; card(c, x, y, w, h, rot=rot, a=a, color="#efe6cc", r=3)
    text(c, head, w / 2, h * .12, w * hsize, "serifb", "#2a2216", a, spacing=w * .006)
    c.drawLine(w * .1, h * .16, w * .9, h * .16, stroke("#5a4320", 2, a))
    for i, l in enumerate(lines): typed(c, l, w * .1, h * (.27 + i * .08), w * .042, clamp(p * len(lines) - i), "type", "#1d1a14", a)
    if sig > 0:
        c.save(); c.clipRect(skia.Rect.MakeXYWH(w * .45, h * .7, w * .5 * eo(sig), h * .2)); scribble(c, w * .5, h * .8, w * .38, a=a, seed=11, size=w / 700); c.restore()
    if seal: c.drawCircle(w * .2, h * .82, w * .07, fill("#8e1f18", .85 * a))
    if tag: text(c, tag, w * .06, h - w * .03, max(10, w * .022), "sansb", "#8c7d60", a, align="l", spacing=2)
    c.restore()

def quote_card(c, cx, cy, lines, who, a=1.0, size=58, w=1500):
    h = len(lines) * size * 1.35 + 150
    panel(c, cx, cy, w, h, a)
    text(c, "“", cx - w / 2 + 70, cy - h / 2 + 120, 160, "disp", GOLD, a * .6)
    for i, l in enumerate(lines): text(c, l, cx, cy - h / 2 + 90 + i * size * 1.35, size, "serifb", WHITE, a)
    text(c, who, cx, cy + h / 2 - 40, 32, "sansb", GOLD, a, spacing=2)

def lady(c, x, y, s, a=1.0, rim=ISA, color="#07080b"):
    """Bust of a woman with hair up and a high collar (Isabella Stewart Gardner, silhouette only)."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    P = skia.Path(); P.moveTo(-135, 0); P.cubicTo(-135, -100, -70, -140, -30, -150); P.lineTo(-26, -186); P.lineTo(26, -186); P.lineTo(30, -150)
    P.cubicTo(70, -140, 135, -100, 135, 0); P.close()
    Hd = skia.Path(); Hd.addOval(skia.Rect.MakeLTRB(-48, -280, 48, -166))
    Bun = skia.Path(); Bun.addOval(skia.Rect.MakeLTRB(-40, -322, 40, -262))
    for Q in (P, Hd, Bun):
        if rim: c.drawPath(Q, fill(rim, a * .5, 16))
    for Q in (P, Hd, Bun): c.drawPath(Q, fill(color, a))
    for k in range(5): c.drawCircle(-36 + k * 18, -150 + abs(k - 2) * 6, 6, fill("#efe6cc", a * .85))   # pearls
    if rim:
        for Q in (P, Hd, Bun): c.drawPath(Q, stroke(rim, 2.5, a * .8))
    c.restore()

def tophat(c, x, y, s, a=1.0, rim=LAW, color="#07080b"):
    figure(c, x, y, s, a=a, hat=False, rim=rim, color=color)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawOval(skia.Rect.MakeLTRB(-80, -270, 80, -248), fill(color, a))
    c.drawRect(skia.Rect.MakeLTRB(-50, -372, 50, -258), fill(color, a))
    if rim: c.drawRect(skia.Rect.MakeLTRB(-50, -284, 50, -270), fill(rim, a * .8))
    c.restore()

def gavel(c, x, y, s, a=1.0, rot=-20):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.drawRect(skia.Rect.MakeXYWH(-8, -10, 16, 170), fill("#6b4a2b", a))
    c.drawRoundRect(skia.Rect.MakeXYWH(-60, -50, 120, 50), 10, 10, fill("#8a5e34", a)); c.drawRect(skia.Rect.MakeXYWH(-46, -50, 10, 50), fill(GOLD, a))
    c.drawRect(skia.Rect.MakeXYWH(36, -50, 10, 50), fill(GOLD, a)); c.restore()

def magnifier(c, x, y, r, a=1.0):
    c.drawCircle(x, y, r, fill("#ffffff", .06 * a)); c.drawCircle(x, y, r, stroke("#c9cfdb", r * .1, a))
    c.drawLine(x + r * .72, y + r * .72, x + r * 1.5, y + r * 1.5, stroke("#6b4a2b", r * .18, a))

# ------------------------------------------------------------------ new for 012: people
def cop(c, x, y, s, a=1.0, rim=COP, color="#07080b", badge=True):
    """Bust of a policeman in a peaked cap with a badge (the fake officers; silhouettes only)."""
    if a <= 0: return
    figure(c, x, y, s, color=color, a=a, hat=False, rim=rim)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawOval(skia.Rect.MakeLTRB(-70, -318, 70, -274), fill(color, a))
    c.drawRect(skia.Rect.MakeLTRB(-54, -298, 54, -262), fill(color, a))
    V = skia.Path(); V.moveTo(-56, -266); V.cubicTo(-30, -246, 40, -244, 64, -258); V.lineTo(54, -270); V.lineTo(-54, -272); V.close()
    c.drawPath(V, fill("#1a1d26", a))
    if rim: c.drawOval(skia.Rect.MakeLTRB(-70, -318, 70, -274), stroke(rim, 2.5, a * .8)); c.drawRect(skia.Rect.MakeLTRB(-54, -282, 54, -270), fill(rim, a * .3))
    c.drawCircle(0, -288, 9, fill("#c9cfdb", a * .9))
    if badge:
        S = skia.Path()
        for k in range(10):
            r = 22 if k % 2 == 0 else 10; ang = -math.pi / 2 + k * math.pi / 5
            px, py = -70 + r * math.cos(ang), -110 + r * math.sin(ang)
            S.moveTo(px, py) if k == 0 else S.lineTo(px, py)
        S.close(); c.drawPath(S, fill("#c9cfdb", a * .9))
    c.restore()

def guard(c, x, y, s, a=1.0, rim=GRD, color="#07080b"):
    figure(c, x, y, s, color=color, a=a, hat=False, rim=rim)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawRoundRect(skia.Rect.MakeXYWH(-118, -118, 46, 30), 6, 6, fill(rim, a * .7))   # shoulder patch
    c.restore()

# ------------------------------------------------------------------ new for 012: frames + paintings (all invented)
def wallpaper(c, x, y, w, h, a=1.0, base=WALLC):
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), fill(base, a))
    c.save(); c.clipRect(skia.Rect.MakeXYWH(x, y, w, h))
    step = max(26, w / 9)
    j = 0; yy = y + step * .3
    while yy < y + h + step:
        xx = x + (step / 2 if j % 2 else 0) - step
        while xx < x + w + step:
            P = skia.Path(); P.moveTo(xx, yy - step * .32); P.lineTo(xx + step * .2, yy); P.lineTo(xx, yy + step * .32); P.lineTo(xx - step * .2, yy); P.close()
            c.drawPath(P, stroke("#8a7440", max(1.5, step * .04), a * .55)); c.drawCircle(xx, yy, step * .05, fill("#8a7440", a * .5))
            xx += step
        yy += step * .55; j += 1
    c.restore()

def gframe(c, x, y, w, h, a=1.0, inner=None, glow=0.0, fw=None):
    """Ornate gold frame, (x, y) = centre. inner(c, ix, iy, iw, ih) draws what is inside; None = the empty wallpaper."""
    if a <= 0: return
    fw = fw or max(18, min(w, h) * .09)
    if glow: c.drawRect(skia.Rect.MakeXYWH(x - w / 2 - 40, y - h / 2 - 40, w + 80, h + 80), fill("#ffcf7a", .2 * glow * a, 60))
    c.drawRect(skia.Rect.MakeXYWH(x - w / 2 + 10, y - h / 2 + 16, w, h), fill("#000000", .55 * a, 22))
    sh = skia.GradientShader.MakeLinear(points=[(x - w / 2, y - h / 2), (x + w / 2, y + h / 2)], colors=[col("#f0cf75", a), col("#8a6326", a), col("#e2bb5f", a), col("#7a5520", a)])
    c.drawRect(skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h), skia.Paint(Shader=sh, AntiAlias=True))
    for k in (.3, .62): c.drawRect(skia.Rect.MakeXYWH(x - w / 2 + fw * k, y - h / 2 + fw * k, w - fw * k * 2, h - fw * k * 2), stroke("#5a3e14", max(1.5, fw * .07), a, cap=False))
    for sx in (-1, 1):
        for sy in (-1, 1):
            c.drawCircle(x + sx * (w / 2 - fw * .5), y + sy * (h / 2 - fw * .5), fw * .34, fill("#ffe39a", a * .8))
    c.drawCircle(x, y - h / 2 + fw * .5, fw * .3, fill("#ffe39a", a * .7))
    ix, iy, iw, ih = x - w / 2 + fw, y - h / 2 + fw, w - 2 * fw, h - 2 * fw
    wallpaper(c, ix, iy, iw, ih, a)
    if inner:
        c.save(); c.clipRect(skia.Rect.MakeXYWH(ix, iy, iw, ih)); inner(c, ix, iy, iw, ih); c.restore()
    c.drawRect(skia.Rect.MakeXYWH(ix, iy, iw, ih), stroke("#3a2810", max(2, fw * .12), a, cap=False))

def canvas_cut(c, x, y, w, h, inner, a=1.0, cut=0.0, lift=0.0, fw=None, blade_on=True):
    """A framed painting being cut out: cut 0..1 traces a blade round the inside edge, lift 0..1 pulls the canvas away."""
    fw = fw or max(18, min(w, h) * .09)
    gframe(c, x, y, w, h, a=a, fw=fw)
    ix, iy, iw, ih = x - w / 2 + fw, y - h / 2 + fw, w - 2 * fw, h - 2 * fw
    if lift < 1:
        q = eo(lift)
        c.save(); c.translate(iw * .1 * q, -ih * .3 * q); c.rotate(-8 * q)
        c.saveLayerAlpha(None, int(255 * a * (1 - seg(lift, .4, 1))))
        c.save(); c.clipRect(skia.Rect.MakeXYWH(ix + 6, iy + 6, iw - 12, ih - 12)); inner(c, ix, iy, iw, ih); c.restore()
        c.restore(); c.restore()
    if 0 < cut and lift <= 0:
        P = skia.Path(); P.addRect(skia.Rect.MakeXYWH(ix + 6, iy + 6, iw - 12, ih - 12))
        pm = skia.PathMeasure(P, False); L = pm.getLength(); sg = skia.Path(); pm.getSegment(0, L * eo(cut), sg, True)
        c.drawPath(sg, stroke(RED, 5, a)); c.drawPath(sg, stroke("#ffb0a0", 12, a * .3, blur=6))
        if blade_on and cut < 1:
            pos, tan = pm.getPosTan(L * eo(cut)); blade(c, pos.x(), pos.y(), 1.0, a=a)

def blade(c, x, y, s, a=1.0, rot=-35):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    P = skia.Path(); P.moveTo(0, 0); P.lineTo(26, -14); P.lineTo(46, -14); P.lineTo(46, 8); P.lineTo(10, 8); P.close()
    c.drawPath(P, fill("#d7dce4", a)); c.drawRoundRect(skia.Rect.MakeXYWH(44, -18, 120, 30), 8, 8, fill("#c9a24a", a))
    c.drawRoundRect(skia.Rect.MakeXYWH(44, -18, 120, 30), 8, 8, stroke("#6b4a2b", 3, a)); c.restore()

def sea_inner(c, ix, iy, iw, ih, t=0.0):
    """An original stormy seascape with a tiny boat (ILLUSTRATION, not a copy of any painting)."""
    sh = skia.GradientShader.MakeRadial(center=(ix + iw * .3, iy + ih * .25), radius=iw * .8, colors=[col("#c9b88a"), col("#4a4a3a"), col("#141612")], positions=[0, .4, 1])
    c.drawRect(skia.Rect.MakeXYWH(ix, iy, iw, ih), skia.Paint(Shader=sh))
    for k in range(4):
        P = skia.Path(); y0 = iy + ih * (.55 + k * .12)
        P.moveTo(ix - 10, ih + iy + 10); P.lineTo(ix - 10, y0)
        for j in range(9):
            xx = ix + iw * j / 8; P.lineTo(xx, y0 + math.sin(j * 1.3 + t * 1.1 + k) * ih * .05 - (ih * .25 if (k == 0 and 3 <= j <= 5) else 0))
        P.lineTo(ix + iw + 10, iy + ih + 10); P.close()
        c.drawPath(P, fill(["#2c3a34", "#1f2a26", "#18201c", "#0f1411"][k]))
    for j in range(6): c.drawCircle(ix + iw * (.38 + j * .05), iy + ih * (.33 + math.sin(j) * .02), iw * .012, fill("#e9e2c8", .7))
    bx, by = ix + iw * .5, iy + ih * .42; rk = math.sin(t * 1.4) * 9
    c.save(); c.translate(bx, by); c.rotate(-22 + rk)
    B = skia.Path(); B.moveTo(-iw * .1, 0); B.lineTo(iw * .1, 0); B.lineTo(iw * .07, ih * .05); B.lineTo(-iw * .07, ih * .05); B.close()
    c.drawPath(B, fill("#3a2614")); c.drawLine(0, 0, 0, -ih * .22, stroke("#2a1a0e", max(2, iw * .01)))
    S = skia.Path(); S.moveTo(2, -ih * .21); S.lineTo(iw * .09, -ih * .05); S.lineTo(2, -ih * .04); S.close(); c.drawPath(S, fill("#d9cba9", .85))
    c.restore()

def couple_inner(c, ix, iy, iw, ih, t=0.0):
    c.drawRect(skia.Rect.MakeXYWH(ix, iy, iw, ih), fill("#3a2c1c"))
    c.drawRect(skia.Rect.MakeXYWH(ix, iy + ih * .75, iw, ih * .25), fill("#2a1f14"))
    for k, fx in enumerate((.36, .64)):
        X = ix + iw * fx; Y = iy + ih * .9
        P = skia.Path(); P.moveTo(X - iw * .14, Y); P.cubicTo(X - iw * .14, Y - ih * .45, X + iw * .14, Y - ih * .45, X + iw * .14, Y); P.close()
        c.drawPath(P, fill("#0c0b0a")); c.drawCircle(X, Y - ih * .52, iw * .06, fill("#c9a882"))
        c.drawRect(skia.Rect.MakeXYWH(X - iw * .07, Y - ih * .46, iw * .14, ih * .04), fill("#efe6d6"))

def obelisk_inner(c, ix, iy, iw, ih, t=0.0):
    sh = skia.GradientShader.MakeLinear(points=[(ix, iy), (ix, iy + ih)], colors=[col("#9a8f6a"), col("#4a4632"), col("#1c1b14")])
    c.drawRect(skia.Rect.MakeXYWH(ix, iy, iw, ih), skia.Paint(Shader=sh))
    c.drawRect(skia.Rect.MakeXYWH(ix, iy + ih * .62, iw, ih * .4), fill("#1d1c14"))
    P = skia.Path(); P.moveTo(ix + iw * .66, iy + ih * .62); P.lineTo(ix + iw * .69, iy + ih * .2); P.lineTo(ix + iw * .72, iy + ih * .62); P.close(); c.drawPath(P, fill("#0e0d09"))
    c.drawRect(skia.Rect.MakeXYWH(ix, iy + ih * .7, iw * .6, ih * .05), fill("#8a8466", .6))

def cafe_inner(c, ix, iy, iw, ih, t=0.0):
    """An original café scene: a man in a top hat writing at a table (ILLUSTRATION)."""
    sh = skia.GradientShader.MakeLinear(points=[(ix, iy), (ix + iw, iy + ih)], colors=[col("#6a6a52"), col("#2f3024"), col("#1a1a14")])
    c.drawRect(skia.Rect.MakeXYWH(ix, iy, iw, ih), skia.Paint(Shader=sh))
    X, Y = ix + iw * .45, iy + ih * .95
    P = skia.Path(); P.moveTo(X - iw * .2, Y); P.cubicTo(X - iw * .2, Y - ih * .45, X + iw * .16, Y - ih * .45, X + iw * .16, Y); P.close(); c.drawPath(P, fill("#0d0d0b"))
    c.drawCircle(X, Y - ih * .55, iw * .07, fill("#c8a888"))
    c.drawRect(skia.Rect.MakeXYWH(X - iw * .07, Y - ih * .86, iw * .14, ih * .22), fill("#0a0a08")); c.drawRect(skia.Rect.MakeXYWH(X - iw * .12, Y - ih * .66, iw * .24, ih * .03), fill("#0a0a08"))
    c.drawOval(skia.Rect.MakeXYWH(X + iw * .05, Y - ih * .3, iw * .45, ih * .08), fill("#e4dcc8", .85))
    c.drawRect(skia.Rect.MakeXYWH(X + iw * .25, Y - ih * .4, iw * .04, ih * .1), fill("#c9d6c0", .7))

def portrait_inner(c, ix, iy, iw, ih, t=0.0):
    c.drawRect(skia.Rect.MakeXYWH(ix, iy, iw, ih), fill("#2a2016"))
    sh = skia.GradientShader.MakeRadial(center=(ix + iw * .5, iy + ih * .35), radius=iw * .6, colors=[col("#6a4e30"), col("#2a2016")])
    c.drawRect(skia.Rect.MakeXYWH(ix, iy, iw, ih), skia.Paint(Shader=sh))
    figure(c, ix + iw * .5, iy + ih * 1.02, iw / 360, color="#0e0b08", hat=True)
    c.drawCircle(ix + iw * .5, iy + ih * .42, iw * .1, fill("#b88f68", .8))

def painted(seed):
    def f(c, ix, iy, iw, ih, t=0.0): painting(c, ix + iw / 2, iy + ih / 2, iw, ih, seed=seed, frame=False)
    return f

def ill_tag(c, x, y, a=1.0, s="ILLUSTRATION"):
    text(c, s, x, y, 18, "sansb", "#8a96b0", a, spacing=3)

def beaker(c, x, base, h, a=1.0, glow=0.0):
    """An ancient bronze beaker (gu): tall trumpet mouth, narrow waist."""
    w = h * .55
    if glow: c.drawCircle(x, base - h / 2, h * .7, fill("#9fd3b0", .12 * glow * a, 40))
    P = skia.Path(); P.moveTo(x - w / 2, base - h); P.cubicTo(x - w * .12, base - h * .6, x - w * .12, base - h * .5, x - w * .16, base - h * .42)
    P.lineTo(x - w * .2, base - h * .2); P.cubicTo(x - w * .22, base - h * .08, x - w * .3, base, x - w * .3, base); P.lineTo(x + w * .3, base)
    P.cubicTo(x + w * .3, base, x + w * .22, base - h * .08, x + w * .2, base - h * .2); P.lineTo(x + w * .16, base - h * .42)
    P.cubicTo(x + w * .12, base - h * .5, x + w * .12, base - h * .6, x + w / 2, base - h); P.close()
    c.drawPath(P, fill("#4f6e5c", a)); c.drawPath(P, stroke("#8fb39a", 2.5, a))
    for k in range(3): c.drawLine(x - w * .17, base - h * (.38 - k * .07), x + w * .17, base - h * (.38 - k * .07), stroke("#2c4034", 3, a))
    c.drawOval(skia.Rect.MakeXYWH(x - w / 2, base - h - h * .03, w, h * .06), fill("#1b2a22", a))

def etching(c, x, y, w, a=1.0, rot=0):
    """A tiny paper self-portrait etching (generic hatched head)."""
    h = w * 1.15; card(c, x, y, w, h, rot=rot, a=a, color="#e8dfc8", r=2)
    for k in range(9): c.drawLine(w * .2, h * (.25 + k * .06), w * .8, h * (.2 + k * .06), stroke("#5a4a36", 1, a * .4))
    c.drawCircle(w * .5, h * .42, w * .16, stroke("#2a2016", 2, a)); c.drawLine(w * .3, h * .85, w * .5, h * .6, stroke("#2a2016", 2, a)); c.drawLine(w * .7, h * .85, w * .5, h * .6, stroke("#2a2016", 2, a))
    c.drawCircle(w * .5, h * .3, w * .2, fill("#2a2016", a * .5))
    c.restore()

def playing_card(c, x, y, w, a=1.0, rot=0):
    h = w * 1.4; card(c, x, y, w, h, rot=rot, a=a, color="#f4f1ea", r=8)
    c.drawRoundRect(skia.Rect.MakeXYWH(w * .06, h * .05, w * .88, h * .9), 6, 6, stroke("#b03a2e", 2, a))
    text(c, "A", w * .15, h * .16, w * .14, "sansb", "#b03a2e", a)
    P = skia.Path(); P.moveTo(w * .5, h * .4); P.lineTo(w * .62, h * .5); P.lineTo(w * .5, h * .6); P.lineTo(w * .38, h * .5); P.close(); c.drawPath(P, fill("#b03a2e", a))
    c.restore()

def cabinet(c, x, base, w, h, a=1.0):
    c.drawRect(skia.Rect.MakeXYWH(x - w / 2, base - h, w, h), fill("#3a2616", a))
    c.drawRect(skia.Rect.MakeXYWH(x - w / 2 - 12, base - h - 16, w + 24, 18), fill("#5a3c22", a))
    for k in range(2): c.drawRect(skia.Rect.MakeXYWH(x - w / 2 + 20 + k * (w - 40) / 2, base - h + 30, (w - 40) / 2 - 16, h - 60), stroke("#24170e", 5, a, cap=False))

def eagle(c, x, y, s, a=1.0, glow=0.0, t=0.0):
    """A small gilded eagle with raised wings on a ball, (x, y) = bottom of the ball socket."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    if glow: c.drawCircle(0, -90, 150, fill("#ffd36b", .22 * glow * a, 50))
    gold = skia.GradientShader.MakeLinear(points=[(-80, -200), (80, 0)], colors=[col("#ffe7a0", a), col("#c9962e", a), col("#8a6320", a)])
    gp = skia.Paint(Shader=gold, AntiAlias=True)
    c.drawRect(skia.Rect.MakeXYWH(-12, -30, 24, 30), gp); c.drawCircle(0, -42, 20, gp)
    B = skia.Path(); B.moveTo(-22, -58); B.cubicTo(-30, -100, -10, -130, 0, -134); B.cubicTo(14, -130, 30, -100, 22, -58); B.close(); c.drawPath(B, gp)
    for sx in (-1, 1):
        Wg = skia.Path(); Wg.moveTo(sx * 10, -110); Wg.cubicTo(sx * 60, -120, sx * 90, -170, sx * 84, -220)
        Wg.cubicTo(sx * 70, -190, sx * 60, -180, sx * 46, -176); Wg.cubicTo(sx * 58, -160, sx * 50, -140, sx * 34, -132)
        Wg.cubicTo(sx * 30, -112, sx * 20, -96, sx * 10, -90); Wg.close(); c.drawPath(Wg, gp)
        for k in range(4): c.drawLine(sx * (40 + k * 10), -140 - k * 16, sx * (60 + k * 6), -150 - k * 18, stroke("#7a5520", 2, a * .7))
    Hd = skia.Path(); Hd.moveTo(-6, -130); Hd.cubicTo(-14, -152, 10, -166, 20, -150); Hd.lineTo(34, -146); Hd.lineTo(18, -138); Hd.cubicTo(14, -130, 4, -126, -6, -130); Hd.close()
    c.drawPath(Hd, gp); c.drawCircle(10, -148, 2.5, fill("#2a1a0a", a))
    if glow: c.drawCircle(-30 + 60 * ((t * .5) % 1), -170, 6, fill("#ffffff", .8 * a * glow, 4))
    c.restore()

def flag(c, x, base, h, a=1.0, t=0.0, top=1.0, lift=0.0):
    """A worn regimental flag on a pole (no real insignia); top draws the eagle finial, lift raises it off."""
    c.drawLine(x, base, x, base - h, stroke("#5a3c22", 14, a))
    fw, fh = h * .62, h * .42; fy = base - h + 30
    P = skia.Path(); P.moveTo(x + 6, fy)
    for k in range(9): P.lineTo(x + 6 + fw * k / 8, fy + math.sin(k * .8 + t * 1.6) * 12)
    for k in range(8, -1, -1): P.lineTo(x + 6 + fw * k / 8, fy + fh + math.sin(k * .8 + t * 1.6 + .4) * 12)
    P.close(); c.drawPath(P, fill("#cdbf98", a * .85)); c.drawPath(P, stroke("#8a7a50", 3, a))
    for k in range(9): c.drawLine(x + 6 + fw * k / 8, fy + fh + math.sin(k * .8 + t * 1.6 + .4) * 12, x + 6 + fw * k / 8, fy + fh + 26 + math.sin(k * .8 + t * 1.6 + .4) * 12, stroke(GOLD, 4, a))
    c.drawRect(skia.Rect.MakeXYWH(x + 6 + fw * .15, fy + fh * .3, fw * .7, fh * .4), stroke("#9a7a3a", 3, a * .6, cap=False))
    if top > 0:
        q = eo(lift); eagle(c, x - q * 60, base - h - q * h * .35, h / 900, a=a * top * (1 - seg(lift, .7, 1)), glow=.5 + .5 * q, t=t)

def sketch(c, x, y, w, a=1.0, kind=0, rot=0):
    """A small Degas-style sketch on paper: a generic horse and rider or a decorative programme (invented lines)."""
    h = w * .75; card(c, x, y, w, h, rot=rot, a=a, color="#e6dcc2", r=2)
    st = stroke("#3a3226", 2.2, a)
    if kind % 2 == 0:
        P = skia.Path(); P.moveTo(w * .25, h * .62); P.cubicTo(w * .3, h * .45, w * .6, h * .45, w * .7, h * .55); P.lineTo(w * .8, h * .42); c.drawPath(P, st)
        for lx in (.3, .4, .6, .68): c.drawLine(w * lx, h * .6, w * (lx - .02), h * .82, st)
        c.drawCircle(w * .48, h * .32, w * .04, st); c.drawLine(w * .48, h * .36, w * .5, h * .5, st)
    else:
        for k in range(4): scribble(c, w * .15, h * (.3 + k * .14), w * .7, a=a * .7, color="#3a3226", seed=k + kind, size=.4)
        c.drawRect(skia.Rect.MakeXYWH(w * .1, h * .1, w * .8, h * .8), stroke("#3a3226", 1.5, a * .6, cap=False))
    c.restore()

def chair(c, x, base, s, a=1.0):
    c.save(); c.translate(x, base); c.scale(s, s)
    st = stroke("#4a3220", 14, a)
    c.drawLine(-80, 0, -80, -150, st); c.drawLine(80, 0, 80, -150, st); c.drawLine(-80, -150, 80, -150, stroke("#5a3c22", 22, a))
    c.drawLine(80, -150, 90, -380, st); c.drawLine(-60, -150, -50, -380, st); c.drawLine(-50, -370, 90, -380, stroke("#5a3c22", 20, a))
    c.restore()

def printout(c, x, y, w, lines, p=1.0, a=1.0, hi=-1, rot=0):
    """Tractor-feed computer printout (motion detector log)."""
    h = 90 + len(lines) * 56; card(c, x, y, w, h, rot=rot, a=a, color="#eef0e6", r=0)
    for k in range(int(h / 30)):
        c.drawCircle(18, 20 + k * 30, 6, fill("#b8bcb0", a)); c.drawCircle(w - 18, 20 + k * 30, 6, fill("#b8bcb0", a))
    for k in range(len(lines)): c.drawRect(skia.Rect.MakeXYWH(36, 50 + k * 56, w - 72, 50), fill("#d4e6d0" if k % 2 == 0 else "#eef0e6", a))
    for i, l in enumerate(lines):
        q = clamp(p * len(lines) - i)
        if i == hi: c.drawRect(skia.Rect.MakeXYWH(36, 50 + i * 56, w - 72, 50), fill(RED, .25 * a * q))
        typed(c, l, 56, 86 + i * 56, 30, q, "type", "#1d1a14", a)
    text(c, "RECONSTRUCTION", w - 40, h - 14, 13, "sansb", "#8c8f80", a, align="r", spacing=3)
    c.restore()

def handcuffs(c, x, y, s, a=1.0, rot=0, color="#c9cfdb"):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    for sx in (-1, 1):
        c.drawCircle(sx * 70, 0, 50, stroke(color, 14, a)); c.drawCircle(sx * 70, 0, 50, stroke("#000000", 2, a * .4))
    for k in range(3): c.drawOval(skia.Rect.MakeXYWH(-24 + k * 16, -8, 18, 16), stroke(color, 5, a))
    c.restore()

def tape(c, x, y, w, a=1.0, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot)
    c.drawRect(skia.Rect.MakeXYWH(-w / 2, -22, w, 44), fill("#9ea3ab", a * .92))
    for k in range(int(w / 18)): c.drawLine(-w / 2 + k * 18, -22, -w / 2 + k * 18 + 6, 22, stroke("#b9bec6", 1.5, a * .5))
    c.restore()

def button(c, x, y, r, press=0.0, a=1.0, lit=0.0):
    c.drawCircle(x, y + 10, r * 1.25, fill("#000000", .5 * a, 14)); c.drawCircle(x, y, r * 1.25, fill("#2a2d36", a))
    if lit: c.drawCircle(x, y, r * 2, fill("#ff6a4a", .25 * lit * a, 40))
    c.drawCircle(x, y + r * .18 * press, r, fill("#b8322a" if lit < .5 else "#ff5a40", a)); c.drawCircle(x - r * .3, y - r * .3 + r * .18 * press, r * .25, fill("#ffffff", .25 * a))

def palace(c, cx, base, w=1100, a=1.0, lit=.25, door_lit=0.0, night=1.0, seed=3):
    """A three-storey museum building with arched windows and a plain side door (generic, no signage)."""
    h = w * .55; L = cx - w / 2; rnd = random.Random(seed)
    c.drawRect(skia.Rect.MakeXYWH(L, base - h, w, h), fill("#262a36" if night else "#5a5246", a))
    c.drawRect(skia.Rect.MakeXYWH(L - 14, base - h - 22, w + 28, 26), fill("#1a1d26" if night else "#463e34", a))
    for row in range(3):
        for k in range(7):
            wx = L + w * (.08 + k * .127); wy = base - h + h * (.12 + row * .28); ww, wh = w * .06, h * .17
            on = rnd.random() < lit
            P = skia.Path(); P.addRect(skia.Rect.MakeXYWH(wx, wy + ww * .5, ww, wh - ww * .5)); P.addOval(skia.Rect.MakeXYWH(wx, wy, ww, ww))
            c.drawPath(P, fill(GOLD if on else ("#0e1016" if night else "#2a2a2a"), a * (.55 if on else 1)))
    dx = L + w * .93; dw, dh = w * .07, h * .3
    if door_lit: c.drawRect(skia.Rect.MakeXYWH(dx - dw / 2 - 30, base - dh - 30, dw + 60, dh + 30), fill("#ffe2a0", .2 * door_lit * a, 30))
    c.drawRect(skia.Rect.MakeXYWH(dx - dw / 2, base - dh, dw, dh), fill("#f3dfae" if door_lit > .5 else "#3a2a1c", a))
    c.drawCircle(dx + dw * .75, base - dh * .55, 6, fill(RED, a))

def desk(c, cx, base, w=900, a=1.0, t=0.0, buzz=0.0):
    """Night security desk with monitors and a call light for the side door."""
    h = w * .32
    for k in range(3):
        mx = cx - w * .3 + k * w * .3; my = base - h - w * .2
        c.drawRect(skia.Rect.MakeXYWH(mx - w * .12, my - w * .09, w * .24, w * .18), fill("#14171e", a))
        c.drawRect(skia.Rect.MakeXYWH(mx - w * .1, my - w * .075, w * .2, w * .15), fill("#2d4a3c", a * (.7 + .1 * math.sin(t * 7 + k))))
        for j in range(4): c.drawLine(mx - w * .1, my - w * .06 + j * w * .04, mx + w * .1, my - w * .06 + j * w * .04, stroke("#3f6652", 2, a * .5))
    c.drawRect(skia.Rect.MakeXYWH(cx - w / 2, base - h, w, h), fill("#2a1e14", a)); c.drawRect(skia.Rect.MakeXYWH(cx - w / 2 - 14, base - h - 14, w + 28, 18), fill("#4a3424", a))
    on = buzz * (math.sin(t * 12) > 0)
    c.drawCircle(cx + w * .38, base - h * .55, 18, fill(RED if on else "#4a1a16", a))
    if on: c.drawCircle(cx + w * .38, base - h * .55, 50, fill(RED, .3 * a, 20))
    text(c, "SIDE DOOR", cx + w * .38, base - h * .2, 22, "sansb", GOLD, a, spacing=3)

def basement(ctx, a=1.0):
    c = ctx.c; W, H = ctx.W, ctx.H
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#20232a", a))
    for k in range(0, int(W), 120):
        for j in range(0, int(H), 60): c.drawRect(skia.Rect.MakeXYWH(k + (60 if (j // 60) % 2 else 0), j, 116, 56), stroke("#2a2e37", 3, a, cap=False))
    c.drawLine(0, 140, W, 140, stroke("#4a4f5a", 26, a)); c.drawLine(0, 190, W, 190, stroke("#3c414c", 16, a))
    c.drawRect(skia.Rect.MakeLTRB(0, H * .86, W, H), fill("#15171c", a))

def floorplan(c, cx, cy, s=1.0, a=1.0, p=1.0, hi=None, steps=0.0):
    """Schematic two-floor plan (ILLUSTRATIVE): Dutch Room and Short Gallery upstairs, Blue Room downstairs."""
    rooms = [("DUTCH ROOM", -360, -150, 420, 220), ("SHORT GALLERY", 160, -150, 520, 120), ("BLUE ROOM", -360, 170, 420, 200)]
    text(c, "SECOND FLOOR", cx - 680 * s, cy - 290 * s, 26 * s, "sansb", GOLD, a, align="l", spacing=3)
    text(c, "FIRST FLOOR", cx - 680 * s, cy + 40 * s, 26 * s, "sansb", GOLD, a, align="l", spacing=3)
    c.drawLine(cx - 700 * s, cy + 2 * s, cx + 700 * s, cy + 2 * s, stroke("#3a4258", 3, a))
    for i, (n, rx, ry, rw, rh) in enumerate(rooms):
        q = a * seg(p, i * .2, i * .2 + .4); hl = hi is not None and i in (hi if isinstance(hi, (list, tuple)) else [hi])
        R = skia.Rect.MakeXYWH(cx + (rx - rw / 2) * s, cy + (ry - rh / 2) * s, rw * s, rh * s)
        c.drawRect(R, fill(RED if hl else "#1c2232", q * (.35 if hl else .9))); c.drawRect(R, stroke(RED if hl else "#6a7898", 4, q, cap=False))
        text(c, n, cx + rx * s, cy + (ry + 10) * s, 30 * s, "sansb", WHITE, q, spacing=2)
    if steps > 0:
        pts = [(-600, 330), (-520, 260), (-440, 70), (-440, -40), (-380, -100)]
        for k in range(int(24 * steps)):
            u = k / 24; seg_i = min(3, int(u * 4)); f = u * 4 - seg_i
            px = lerp(pts[seg_i][0], pts[seg_i + 1][0], f); py = lerp(pts[seg_i][1], pts[seg_i + 1][1], f)
            c.drawCircle(cx + (px + (8 if k % 2 else -8)) * s, cy + py * s, 7 * s, fill(COP, a * .9))
    text(c, "ILLUSTRATIVE PLAN, NOT TO SCALE", cx + 680 * s, cy + 400 * s, 16 * s, "sansb", "#8a96b0", a, align="r", spacing=3)

def street_party(ctx, t, a=1.0):
    c = ctx.c; W, H = ctx.W, ctx.H
    for k in range(3):
        y0 = 120 + k * 70
        for j in range(26):
            x = j * W / 25; y = y0 + math.sin(j / 25 * math.pi) * 60
            on = (j + k + int(t * 3)) % 3 == 0
            c.drawCircle(x, y, 9, fill("#7fd38a" if (j + k) % 2 else GOLD, a * (.95 if on else .4)))
            if on: c.drawCircle(x, y, 26, fill("#7fd38a", .18 * a, 12))

def police_lights(c, x, y, t, a=1.0, s=1.0):
    on = math.sin(t * 9) > 0
    c.drawCircle(x - 40 * s, y, 70 * s, fill(RED, (.45 if on else .1) * a, 40)); c.drawCircle(x + 40 * s, y, 70 * s, fill("#3a6aff", (.1 if on else .45) * a, 40))

def clockface(c, x, y, r, hh, mm, a=1.0):
    c.drawCircle(x, y, r, fill("#e9e2c8", a)); c.drawCircle(x, y, r, stroke("#3a2a1a", r * .07, a))
    for k in range(12):
        an = k * math.pi / 6; c.drawLine(x + r * .82 * math.sin(an), y - r * .82 * math.cos(an), x + r * .92 * math.sin(an), y - r * .92 * math.cos(an), stroke(INK, 3, a))
    ah = (hh % 12 + mm / 60) * math.pi / 6; am = mm * math.pi / 30
    c.drawLine(x, y, x + r * .5 * math.sin(ah), y - r * .5 * math.cos(ah), stroke(INK, r * .07, a)); c.drawLine(x, y, x + r * .75 * math.sin(am), y - r * .75 * math.cos(am), stroke(INK, r * .04, a))

def podium(c, cx, base, a=1.0, t=0.0, flashes=True):
    c.drawRect(skia.Rect.MakeXYWH(cx - 160, base - 300, 320, 300), fill("#1a2233", a)); c.drawRect(skia.Rect.MakeXYWH(cx - 190, base - 320, 380, 30), fill("#2a3550", a))
    c.drawCircle(cx, base - 160, 54, stroke(GOLD, 5, a)); text(c, "PRESS", cx, base - 150, 22, "sansb", GOLD, a, spacing=3)
    for k in range(5):
        mx = cx - 100 + k * 50; c.drawLine(mx, base - 320, mx + (k - 2) * 12, base - 420, stroke("#2a2d36", 6, a)); c.drawCircle(mx + (k - 2) * 12, base - 430, 16, fill("#15171c", a))
    if flashes:
        for k in range(6):
            rnd = random.Random(k); fx = cx + rnd.uniform(-800, 800); fy = base - rnd.uniform(100, 600)
            on = (int(t * 4 + k * 1.7) % 5 == 0)
            if on: c.drawCircle(fx, fy, 60, fill("#ffffff", .45 * a, 30))

def map_ne(c, cx, cy, s=1.0, a=1.0, p=1.0, cold=0.0):
    """Schematic north-east US (ILLUSTRATIVE): Boston -> Connecticut -> Philadelphia."""
    P = skia.Path(); pts = [(-520, 380), (-380, 300), (-300, 180), (-160, 120), (0, 60), (160, 0), (260, -60), (330, -40), (300, -140), (360, -240), (420, -330)]
    for i, (px, py) in enumerate(pts): P.moveTo(cx + px * s, cy + py * s) if i == 0 else P.lineTo(cx + px * s, cy + py * s)
    c.drawPath(P, stroke("#6a7898", 5, a))
    text(c, "ATLANTIC OCEAN", cx + 260 * s, cy + 260 * s, 26 * s, "sansb", "#4a5878", a, spacing=4)
    places = [("BOSTON", 300, -130), ("CONNECTICUT", 20, -10), ("PHILADELPHIA AREA", -370, 250)]
    for i, (n, px, py) in enumerate(places):
        q = seg(p, i * .3, i * .3 + .25)
        pin(c, cx + px * s, cy + py * s, 1.2 * s, n, q, color=GOLD if i < 2 else RED)
    dashed(c, [(cx + 300 * s, cy - 130 * s), (cx + 20 * s, cy - 10 * s), (cx - 370 * s, cy + 250 * s)], seg(p, .1, .9), color=GOLD, w=5)
    text(c, "ILLUSTRATIVE MAP", cx - 520 * s, cy - 330 * s, 18 * s, "sansb", "#8a96b0", a, align="l", spacing=3)

def money(c, s, x, y, size, a=1.0, color=GOLD):
    text(c, s, x, y, size, "disp", color, a, spacing=2)

# ------------------------------------------------------------------ cold open
def sc_cold(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        skyline(c, W, H * .7, 7, "#141824", lit=.18)
        palace(c, cx, H * .82, 1000, lit=.08)
        c.drawRect(skia.Rect.MakeLTRB(0, H * .82, W, H), fill("#0c0e14"))
        for k in range(6):
            rnd = random.Random(k); x0 = rnd.uniform(-200, W); sp = rnd.uniform(40, 90) * (1 if k % 2 else -1)
            person(c, (x0 + t * sp) % (W + 300) - 150, H * .95, rnd.uniform(220, 260), rim=CROWD, step=t * .9 + k * .3)
        label(c, "BOSTON · 18 MARCH 1990", cx, 90, 34, seg(t, .1, 1.3))
        text(c, "1:24 AM", cx, 190, 90, "disp", GOLD, ap(t, .5))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#0e1118"))
        desk(c, cx + 220, H * .95, 900, t=t, buzz=seg(t, d * .55, d * .6))
        guard(c, cx - 520, H + 30, 1.7)
        label(c, "THE NIGHT GUARD · AGE 23", cx - 520, 150, 30, seg(t, .1, 1.3))
        text(c, "BZZZZ", cx + 560, 230, 80, "disp", RED, ap(t, d * .6) * (.6 + .4 * math.sin(t * 12)))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, H * .86, W, H), fill("#101218"))
        door(c, cx - 400, H * .86, 260, 560)
        c.drawRect(skia.Rect.MakeXYWH(cx - 230, H * .5, 40, 60), fill("#2a2d36")); c.drawCircle(cx - 210, H * .5 + 20, 8, fill(RED))
        cop(c, cx + 80, H + 20, 1.35, a=ap(t, .1)); cop(c, cx + 420, H + 30, 1.45, a=ap(t, .3))
        quote_card(c, cx + 250, 200, ["We're here about the disturbance."], "AT THE SIDE DOOR", a=ap(t, d * .4), size=50, w=1000)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        doc(c, cx - 380, cy + 20, 480, rot=-3, head="NIGHT RULES", lines=["NOBODY COMES IN", "AFTER HOURS.", "NOT FOR ANYONE."], p=seg(t, .1, d * .4), sig=0, tag="ILLUSTRATION")
        button(c, cx + 360, cy + 60, 120, press=seg(t, d * .6, d * .66) * (1 - seg(t, d * .8, d * .86)), lit=seg(t, d * .6, d * .65))
        text(c, "BUT THESE ARE THE POLICE", cx + 360, cy - 200, 46, "sansb", WHITE, ap(t, d * .3))
        stamp(c, "UNLOCKED", cx + 360, cy + 290, 70, seg(t, d * .7, d * .7 + .3), rot=-6, color=GREEN)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, H * .86, W, H), fill("#101218"))
        door(c, cx, H * .86, 300, 620, open_=1)
        person(c, cx - 50, H * .86, 420, rim=COP, step=t * .5); person(c, cx + 60, H * .86, 430, rim=COP, step=t * .5 + .5)
        text(c, "THE BIGGEST ART THEFT IN HISTORY", cx, 110, 60, "disp", WHITE, ap(t, .2))
        text(c, "WHO WERE THEY?", cx, 200, 64, "disp", GOLD, ap(t, d * .5))
        text(c, "AND WHY IS NOBODY CHARGED?", cx, 265, 40, "disp", GOLD, ap(t, d * .65))
        c.restore()

def sc_title(ctx):
    c, cx, cy, t = ctx.c, ctx.cx, ctx.cy, ctx.t
    gframe(c, cx, cy - 90, 640 * (1 + .02 * t), 460, a=ap(t, .05, .6), glow=.4)
    label(c, "CASE CLOSED FILES  ·  NO. 012", cx, cy - 380, 26, seg(t, .1, .7))
    text(c, "THE EMPTY", cx, cy + 230 + (1 - ap(t, .2, .6)) * 30, 110, "disp", WHITE, ap(t, .2, .6), spacing=4)
    text(c, "FRAMES", cx, cy + 360 + (1 - ap(t, .5, .6)) * 30, 140, "disp", GOLD, ap(t, .5, .6), spacing=8)
    text(c, "A true story · Boston, 1990", cx, cy + 440, 34, "serif", WHITE, ap(t, 1.0) * .8)

# ------------------------------------------------------------------ Isabella
def sc_isabella(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#1b2233"))
        palace(c, cx, H * .86, 1200, lit=.0, night=0)
        c.drawRect(skia.Rect.MakeLTRB(0, H * .86, W, H), fill("#151820"))
        label(c, "THE WOMAN WHO BUILT THE PLACE", cx, 90, 32, seg(t, .1, 1.3))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        gallery_wall(ctx, a=1)
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#07080b", .6))
        lady(c, cx - 520, H + 30, 1.9)
        panel(c, cx - 520, 128, 820, 96, ap(t, .1)); text(c, "ISABELLA STEWART GARDNER", cx - 520, 145, 44, "disp", WHITE, ap(t, .1))
        for i, n in enumerate(("REMBRANDT", "VERMEER", "TITIAN", "DEGAS")):
            chip(c, n, cx + 380, 280 + i * 130, a=ap(t, d * (.2 + i * .12)), size=44, color=GOLD)
        ill_tag(c, W - 140, H - 30)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        lady(c, cx - 520, H + 30, 1.9, a=1)
        text(c, "DIED 1924", cx - 520, 160, 70, "disp", WHITE, ap(t, .1))
        doc(c, cx + 330, cy + 30, 560, rot=2, head="LAST WILL", lines=["THE COLLECTION", "SHALL STAY", "AS I LEFT IT."], p=seg(t, d * .3, d * .8), sig=seg(t, d * .8, d), seal=True)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        for i, w in enumerate(("NOTHING MOVED.", "NOTHING ADDED.", "NOTHING SOLD.")):
            text(c, w, cx, 330 + i * 190, 110, "disp", WHITE if i < 2 else GOLD, ap(t, .2 + i * d * .22))
        text(c, "ONE STRICT RULE", cx, 150, 40, "sansb", GOLD, ap(t, .05), spacing=6)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        gavel(c, cx - 520, cy - 80, 1.6, a=ap(t, .1))
        text(c, "AUCTION IN PARIS", cx - 480, cy + 300, 54, "disp", WHITE, ap(t, .3))
        dashed(c, [(cx - 120, cy + 40), (cx + 200, cy + 40)], seg(t, d * .3, d * .55), color=GOLD, w=6)
        for k in range(5): banknote(c, cx + 480 + k * 16, cy - 40 + k * 22, 300, rot=-6 + k * 3, a=ap(t, d * .5 + k * .1))
        text(c, "THE MONEY TO HARVARD", cx + 500, cy + 300, 54, "disp", GOLD, ap(t, d * .6))
        label(c, "IF ANYONE BROKE THE RULE", cx, 110, 32, seg(t, .1, 1.3))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        gframe(c, cx, cy + 40, 620, 460, inner=painted(7), glow=.3)
        text(c, "REMEMBER THAT RULE", cx, 150, 70, "disp", WHITE, ap(t, .1))
        yr = int(lerp(1924, 1990, eio(seg(t, d * .3, d * .9))))
        text(c, str(yr), cx, H - 80, 90, "disp", GOLD, ap(t, d * .3))
        c.restore()

# ------------------------------------------------------------------ the night
def sc_night(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        skyline(c, W, H * .7, 9, "#141824", lit=.1)
        palace(c, cx, H * .84, 1100, lit=.05)
        c.drawRect(skia.Rect.MakeLTRB(0, H * .84, W, H), fill("#0c0e14"))
        label(c, "BOSTON · 1990", cx, 80, 30, seg(t, .1, 1.2))
        text(c, "SOME OF THE MOST VALUABLE PAINTINGS ON EARTH", cx, 170, 50, "disp", WHITE, ap(t, .3))
        chip(c, "AT NIGHT: 2 GUARDS", cx, H * .93, a=ap(t, d * .5), size=36)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        doc(c, cx - 300, cy + 30, 560, rot=-2, head="A WARNING", lines=["A GANG IS PLANNING", "TO ROB THE MUSEUM,", "USING MEN DRESSED", "AS POLICE."], p=seg(t, d * .2, d * .7), sig=0)
        text(c, "NINE YEARS EARLIER", cx + 460, cy - 100, 60, "disp", WHITE, ap(t, .2))
        text(c, "the FBI heard of a plan", cx + 460, cy - 20, 44, "serifb", GOLD, ap(t, .4))
        chip(c, "BY ONE ACCOUNT", cx + 460, cy + 100, a=ap(t, d * .4), size=30, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        skyline(c, W, H * .78, 4, "#141824", lit=.3)
        street_party(ctx, t)
        crowd(c, cx, H + 40, n=11, s=.8, rim="#2f5a3a", spread=170, t=t)
        police_lights(c, cx + 640, H * .6, t, a=.8)
        text(c, "ST. PATRICK'S WEEKEND", cx, cy - 40, 80, "disp", WHITE, ap(t, .1))
        text(c, "the police are spread thin", cx, cy + 40, 46, "serifb", GOLD, ap(t, d * .4))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#0e1118"))
        q = eo(seg(t, d * .35, d * .8))
        desk(c, cx - 300, H * .95, 760, t=t)
        guard(c, cx - 300 + q * 480, H + 30, 1.25)
        cop(c, cx + 640, H + 30, 1.5); cop(c, cx + 340, H + 30, 1.35, a=ap(t, .1))
        text(c, "COME OUT FROM BEHIND THE DESK", cx, 110, 52, "disp", WHITE, ap(t, .2))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#0e1118"))
        guard(c, cx - 160, H + 30, 1.25)
        person(c, cx - 900 + eo(seg(t, .1, d * .45)) * 400, H * .98, 520, rim=GRD, step=t * .9 * (1 - seg(t, d * .45, d * .5)))
        cop(c, cx + 360, H + 30, 1.35); cop(c, cx + 680, H + 30, 1.5)
        label(c, "HIS PARTNER · AGE 25", cx - 560, 100, 30, seg(t, .1, 1.2))
        handcuffs(c, cx + 200, cy - 200, 1.1, rot=-10, a=ap(t, d * .65))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        basement(ctx)
        # sink (left) and workbench (right), forty yards apart
        c.drawRect(skia.Rect.MakeXYWH(220, H * .55, 220, 80), fill("#c9cfd6")); c.drawRect(skia.Rect.MakeXYWH(300, H * .55 + 80, 60, 260), fill("#8a909a"))
        c.drawRect(skia.Rect.MakeXYWH(W - 620, H * .62, 460, 40), fill("#6b4a2b")); c.drawRect(skia.Rect.MakeXYWH(W - 600, H * .62 + 40, 30, 230), fill("#4a3220")); c.drawRect(skia.Rect.MakeXYWH(W - 210, H * .62 + 40, 30, 230), fill("#4a3220"))
        guard(c, 520, H * .98, 1.0); guard(c, W - 300, H * .98, 1.0)
        for k in range(3): tape(c, 520, H * .78 + k * 50, 260, rot=-6 + k * 5, a=seg(t, d * .2 + k * .2, d * .2 + k * .2 + .3))
        for k in range(3): tape(c, W - 300, H * .78 + k * 50, 260, rot=6 - k * 5, a=seg(t, d * .3 + k * .2, d * .3 + k * .2 + .3))
        dashed(c, [(700, H * .45), (W - 520, H * .45)], seg(t, d * .5, d * .8), color=GOLD, w=5)
        text(c, "40 YARDS APART", cx, H * .42, 50, "disp", GOLD, ap(t, d * .7))
        label(c, "THE BASEMENT", cx, 80, 32, seg(t, .1, 1.2))
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#0b0d12"))
        for k, (fx, fw) in enumerate(((.15, 300), (.4, 240), (.62, 340), (.86, 260))):
            gframe(c, W * fx, cy - 60, fw, fw * 1.2, inner=painted(20 + k), a=.55)
        for k in range(2):
            ang = math.sin(t * .8 + k * 2) * .5
            P = skia.Path(); ox, oy = cx - 200 + k * 400, H + 40
            P.moveTo(ox, oy); P.lineTo(ox + math.sin(ang - .15) * 1500, oy - math.cos(ang - .15) * 1500); P.lineTo(ox + math.sin(ang + .15) * 1500, oy - math.cos(ang + .15) * 1500); P.close()
            c.drawPath(P, fill("#fff2c8", .12))
        text(c, "THE WHOLE MUSEUM TO THEMSELVES", cx, 120, 56, "disp", WHITE, ap(t, .2))
        quote_card(c, cx, H - 170, ["...something nobody can explain."], "COMING UP", a=ap(t, d * .5), size=48, w=1100)
        c.restore()

# ------------------------------------------------------------------ the Dutch Room
STORM = "REMBRANDT · THE STORM ON THE SEA OF GALILEE"
def sc_dutch(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        floorplan(c, cx, cy + 20, 1.0, p=seg(t, 0, 1.2), hi=0, steps=seg(t, .4, d * .9))
        label(c, "MOTION DETECTORS RECORD EVERY STEP", cx, 70, 30, seg(t, d * .3, d * .3 + 1.2))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        wallpaper(c, 0, 0, W, H * .88)
        gframe(c, cx, cy - 30, 600, 760, inner=lambda c_, ix, iy, iw, ih: sea_inner(c_, ix, iy, iw, ih, t), glow=.3)
        label_plate(c, STORM, cx, H - 50, a=ap(t, .3))
        chip(c, "HIS ONLY SEASCAPE", cx, 70, a=ap(t, d * .5), size=36)
        ill_tag(c, cx - 560, H - 50)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        wallpaper(c, 0, 0, W, H * .88)
        inner = lambda c_, ix, iy, iw, ih: sea_inner(c_, ix, iy, iw, ih, t)
        canvas_cut(c, cx - 260, cy - 30, 520, 660, inner, cut=seg(t, .2, d * .38), lift=seg(t, d * .4, d * .55))
        canvas_cut(c, cx + 400, cy - 60, 420, 520, couple_inner, cut=seg(t, d * .55, d * .75), lift=seg(t, d * .76, d * .86))
        c.save(); c.translate(cx + 680, H * .93); c.rotate(-72 * eo(seg(t, d * .86, d * .96))); gframe(c, -120, -120, 240, 300, a=ap(t, d * .86)); c.restore()
        panel(c, cx, 62, 820, 90, ap(t, d * .35)); text(c, "CUT FROM THEIR FRAMES", cx, 82, 56, "disp", RED, ap(t, d * .35))
        label_plate(c, "REMBRANDT · A LADY AND GENTLEMAN IN BLACK", cx + 400, cy + 280, a=ap(t, d * .55), size=18)
        ill_tag(c, cx - 560, H - 50)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        wallpaper(c, 0, 0, W, H * .88)
        lift = eo(seg(t, d * .55, d * .9))
        gframe(c, cx, cy + 60, 520, 520)
        c.save(); c.translate(0, -lift * 140); c.saveLayerAlpha(None, int(255 * (1 - seg(t, d * .75, d * .95))))
        painting(c, cx, cy + 60, 430, 430, seed=31, frame=False); c.restore(); c.restore()
        label_plate(c, "VERMEER · THE CONCERT", cx, cy + 370, a=ap(t, .2))
        panel(c, cx, 125, 900, 170, ap(t, d * .25))
        text(c, "1 OF ABOUT 36", cx, 125, 80, "disp", GOLD, ap(t, d * .25))
        text(c, "known Vermeers in the world", cx, 185, 38, "serifb", WHITE, ap(t, d * .35))
        ill_tag(c, cx + 400, H - 40)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        gframe(c, cx - 520, cy + 10, 440, 330, inner=obelisk_inner, a=ap(t, .1))
        label_plate(c, "FLINCK · LANDSCAPE WITH AN OBELISK", cx - 520, cy + 240, a=ap(t, .2), size=18)
        beaker(c, cx + 20, cy + 200, 320, a=ap(t, d * .3), glow=ap(t, d * .3))
        text(c, "3,000+ YEARS OLD", cx + 20, cy + 260, 34, "sansb", GOLD, ap(t, d * .35), spacing=2)
        etching(c, cx + 500, cy - 20, 120, a=ap(t, d * .6)); playing_card(c, cx + 660, cy - 10, 160, a=ap(t, d * .65), rot=6)
        text(c, "SMALLER THAN A PLAYING CARD", cx + 560, cy + 220, 30, "sansb", WHITE, ap(t, d * .7), spacing=2)
        ill_tag(c, cx, H - 40)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, H * .84, W, H), fill("#1a1310"))
        cabinet(c, cx + 140, H * .84, 520, 330)
        c.save(); c.translate(cx - 230, H * .84); c.rotate(-8 * eo(seg(t, .2, d * .5)))
        gframe(c, 0, -330, 420, 560, inner=portrait_inner); c.restore()
        stamp(c, "LEFT BEHIND", cx + 400, cy - 240, 84, seg(t, d * .55, d * .55 + .35), rot=-6)
        label_plate(c, "A LARGE REMBRANDT SELF-PORTRAIT", cx - 230, H - 40, a=ap(t, .3), size=18)
        c.restore()

# ------------------------------------------------------------------ how it worked
STEPS = [("THE UNIFORMS", "nobody says no to the police"), ("THE NIGHT", "a busy city, police elsewhere"), ("THE GUARDS", "taped up in the basement"),
         ("THE EVIDENCE", "camera tapes + detector printout"), ("TIME", "81 minutes · two trips to the car")]
def step_card(c, cx, cy, i, t, d, W, H):
    for k in range(5):
        x = cx - 320 + k * 160; on = k <= i
        c.drawCircle(x, 90, 26, fill(GOLD if on else "#2e3446")); text(c, str(k + 1), x, 102, 32, "sansb", INK if on else DIM)
    text(c, f"STEP {i + 1}", cx + 300, cy - 110, 40, "sansb", GOLD, ap(t, .1), spacing=6)
    text(c, STEPS[i][0], cx + 300, cy, 96, "disp", WHITE, ap(t, .2))
    text(c, STEPS[i][1], cx + 300, cy + 80, 44, "serifb", GOLD, ap(t, .4))

def sc_trick(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        text(c, "HOW IT WORKED", cx, 200, 110, "disp", WHITE, ap(t, .1))
        for i, (n, _) in enumerate(STEPS):
            x = cx - 680 + i * 340; q = ap(t, .4 + i * .2)
            panel(c, x, cy + 120, 300, 200, q); text(c, str(i + 1), x, cy + 90, 70, "disp", GOLD, q); text(c, n, x, cy + 170, 30, "sansb", WHITE, q, spacing=2)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        cop(c, cx - 520, H + 30, 1.9); cop(c, cx - 200, H + 30, 1.5, a=.8)
        step_card(c, cx, cy, 0, t, d, W, H)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        skyline(c, W, H * .82, 4, "#141824", lit=.3)
        street_party(ctx, t, a=.7)
        police_lights(c, cx - 760, H * .7, t, a=.6)
        step_card(c, cx, cy, 1, t, d, W, H)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        handcuffs(c, cx - 480, cy - 40, 1.6, rot=-12)
        tape(c, cx - 480, cy + 160, 420, rot=4); tape(c, cx - 470, cy + 230, 380, rot=-5)
        step_card(c, cx, cy, 2, t, d, W, H)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        videotape(c, cx - 560, cy - 120, 300, rot=-8); videotape(c, cx - 420, cy - 20, 300, rot=6)
        printout(c, cx - 500, cy + 230, 440, ["DUTCH RM   MOTION", "SHORT GAL  MOTION"], p=1, rot=-3)
        stamp(c, "TAKEN", cx - 480, cy + 40, 80, seg(t, d * .5, d * .5 + .3), rot=-8)
        step_card(c, cx, cy, 3, t, d, W, H)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        tot = int(84 + 81 * seg(t, .2, d * .8)); clockface(c, cx - 520, cy - 80, 180, tot // 60, tot % 60)
        car(c, cx - 520, cy + 330, 1.0)
        for k in range(2):
            q = seg(t, d * (.4 + k * .25), d * (.55 + k * .25))
            if q > 0: person(c, cx - 900 + q * 260, cy + 360, 200, rim=COP, step=t)
        text(c, "81", cx - 520, cy + 160, 60, "disp", GOLD, ap(t, d * .6))
        step_card(c, cx, cy, 4, t, d, W, H)
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        text(c, "BUT...", cx, cy - 80, 140, "disp", WHITE, ap(t, .1))
        text(c, "choices nobody has ever understood", cx, cy + 60, 52, "serifb", GOLD, ap(t, .5))
        c.restore()

# ------------------------------------------------------------------ the eagle
def sc_eagle(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        wallpaper(c, 0, 0, W, H * .88, base="#2a2a34")
        cabinet(c, cx, H * .92, 1200, 260)
        for k in range(5):
            gone = seg(t, d * (.62 + k * .06), d * (.68 + k * .06))
            sketch(c, cx - 520 + k * 260, cy - 120 + (k % 2) * 30, 220, a=1 - gone, kind=k, rot=-3 + k * 1.5)
        label(c, "THE SHORT GALLERY", cx, 70, 30, seg(t, .1, 1.2))
        text(c, "5 WORKS ON PAPER BY EDGAR DEGAS", cx, H * .78, 44, "disp", WHITE, ap(t, .4))
        ill_tag(c, cx, H - 40)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        c.drawCircle(cx, cy, 380, fill(GOLD, .05, 100))
        text(c, "?", cx, cy + 120, 380, "disp", GOLD, ap(t, .1) * .35)
        text(c, "THE THING NOBODY", cx, cy - 40, 90, "disp", WHITE, ap(t, .2))
        text(c, "CAN EXPLAIN", cx, cy + 70, 90, "disp", GOLD, ap(t, .45))
        text(c, "puzzling investigators for 30+ years", cx, cy + 170, 40, "serif", WHITE, ap(t, d * .5))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        wallpaper(c, 0, 0, W, H * .9, base="#2a2a34")
        flag(c, cx - 220, H * .95, 700, t=t)
        q = ap(t, d * .45)
        c.drawLine(cx - 60, 120, cx - 60, 330, stroke(GOLD, 3, q)); c.drawLine(cx - 80, 120, cx - 40, 120, stroke(GOLD, 3, q)); c.drawLine(cx - 80, 330, cx - 40, 330, stroke(GOLD, 3, q))
        text(c, "ABOUT 10 INCHES", cx + 150, 190, 44, "sansb", GOLD, q, spacing=2)
        label(c, "NAPOLEON'S IMPERIAL GUARD", cx + 160, H * .75, 30, seg(t, .2, 1.4))
        text(c, "a gilded bronze eagle", cx + 160, H * .75 + 80, 44, "serifb", WHITE, ap(t, .4))
        ill_tag(c, cx + 160, H - 40)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        wallpaper(c, 0, 0, W, H * .9, base="#2a2a34")
        lift = seg(t, d * .2, d * .7)
        flag(c, cx - 220, H * .95, 700, t=t, top=1 - seg(t, d * .7, d * .75))
        if lift > 0: eagle(c, cx - 220 + eo(lift) * 620, H * .95 - 700 + eo(lift) * 300, 1.0, glow=.8, t=t)
        stamp(c, "FLAG: LEFT", cx - 160, H * .6, 60, seg(t, .2, .5), rot=-6, color=GREEN)
        stamp(c, "EAGLE: TAKEN", cx + 420, H * .3, 64, seg(t, d * .6, d * .6 + .3), rot=-6)
        chip(c, "ONE GUESS: IT LOOKED LIKE GOLD", cx + 420, H * .85, a=ap(t, d * .75), size=30, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        wallpaper(c, 0, 0, W, H * .88, base="#3a2420")
        gframe(c, cx - 300, cy - 20, 700, 560, inner=painted(44), glow=.4)
        label_plate(c, "TITIAN · EUROPA", cx - 300, cy + 300, a=ap(t, .1))
        for k in range(2):
            gframe(c, cx + 440, cy - 220 + k * 400, 300, 340, inner=painted(51 + k), a=ap(t, d * (.35 + k * .1)))
            label_plate(c, "RAPHAEL", cx + 440, cy - 30 + k * 400 - 220 + 220, a=ap(t, d * (.35 + k * .1)), size=18)
        stamp(c, "LEFT ON THE WALL", cx - 300, cy - 20, 76, seg(t, d * .7, d * .7 + .3), rot=-7, color=GREEN)
        text(c, "THEY WALKED PAST", cx, 70, 50, "disp", WHITE, ap(t, .2))
        ill_tag(c, cx - 300, H - 40)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        eagle(c, cx - 360, cy + 320, 2.4, glow=1, t=t)
        money(c, "$100,000", cx + 380, cy + 20, 150, a=ap(t, .2))
        text(c, "for the eagle alone", cx + 380, cy + 110, 52, "serifb", WHITE, ap(t, .5))
        label(c, "THE MUSEUM'S REWARD TODAY", cx + 380, cy - 150, 30, seg(t, .1, 1.2))
        c.restore()

# ------------------------------------------------------------------ the Blue Room
def sc_blue(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        wallpaper(c, 0, 0, W, H * .88, base="#22324e")
        gframe(c, cx, cy - 20, 520, 420, inner=cafe_inner, glow=.3)
        label_plate(c, "MANET · CHEZ TORTONI", cx, cy + 250, a=ap(t, .2))
        label(c, "DOWNSTAIRS · THE BLUE ROOM", cx, 70, 30, seg(t, .1, 1.3))
        ill_tag(c, cx, H - 40)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, H * .86, W, H), fill("#14161c"))
        chair(c, cx + 200, H * .86, 1.4)
        c.save(); c.translate(cx + 200, H * .86 - 210); c.rotate(-6); gframe(c, 0, -120, 300, 240, a=ap(t, d * .3)); c.restore()
        text(c, "AN EMPTY FRAME", cx - 460, cy - 60, 80, "disp", WHITE, ap(t, .2))
        text(c, "on the security director's chair", cx - 460, cy + 20, 42, "serifb", GOLD, ap(t, d * .4))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        printout(c, cx - 330, cy - 280, 700, ["DUTCH ROOM     MOTION", "SHORT GALLERY  MOTION", "BLUE ROOM      ?"], p=seg(t, .1, d * .6), hi=2, rot=-1)
        text(c, "BUT THERE WAS", cx + 520, cy - 40, 70, "disp", WHITE, ap(t, d * .4))
        text(c, "A PROBLEM", cx + 520, cy + 50, 80, "disp", RED, ap(t, d * .55))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        printout(c, cx - 330, cy - 280, 700, ["DUTCH ROOM     MOTION", "SHORT GALLERY  MOTION", "BLUE ROOM      1 PERSON"], p=1, hi=2, rot=-1)
        guard(c, cx + 520, H + 30, 1.7, rim=GRD)
        text(c, "THE GUARD WHO OPENED THE DOOR", cx + 300, 120, 48, "disp", GOLD, ap(t, d * .35))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        guard(c, cx - 560, H + 30, 1.8)
        for i, s in enumerate(("NEVER CHARGED", "ALWAYS DENIED ANY PART", "FBI: NOTHING SUSPICIOUS IN HIS MONEY", "DIED 2024")):
            chip(c, s, cx + 320, 200 + i * 130, a=ap(t, d * (.1 + i * .14)), size=36, color=WHITE if i else GREEN)
        text(c, "his lawyer: he believed the police had told him to", cx + 320, H - 120, 36, "serif", GOLD, ap(t, d * .75))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        night = 1 - seg(t, d * .55, d * .7)
        c.drawRect(skia.Rect.MakeLTRB(0, H * .86, W, H), fill("#101218"))
        palace(c, cx - 160, H * .86, 1300, lit=.05, door_lit=night)
        for k in range(2):
            q = seg(t, .2 + k * .3, d * .5)
            person(c, cx + 450 + q * 500 + k * 90, H * .93, 300, rim=COP, step=t * .9, a=night)
        car(c, cx + 760, H * .95, 1.0, a=night)
        clockface(c, cx - 620, 220, 120, 2 if night > .5 else 8, 45 if night > .5 else 15)
        text(c, "2:45 AM" if night > .5 else "8:15 AM", cx - 620, 400, 64, "disp", GOLD)
        police_lights(c, cx + 600, H * .7, t, a=1 - night)
        text(c, "THE REAL POLICE", cx + 300, 160, 70, "disp", WHITE, 1 - night)
        c.restore()

# ------------------------------------------------------------------ the reward
WORKS = [("REMBRANDT", 3), ("VERMEER", 1), ("MANET", 1), ("DEGAS", 5), ("FLINCK", 1), ("BEAKER", 1), ("EAGLE", 1)]
def tiles(c, cx, cy, p, a=1.0, empty=0.0):
    k = 0
    for n, m in WORKS:
        for j in range(m):
            x = cx - 600 + (k % 7) * 200; y = cy - 120 + (k // 7) * 250; q = seg(p, k / 13 * .8, k / 13 * .8 + .2)
            if q > 0:
                c.drawRoundRect(skia.Rect.MakeXYWH(x - 85, y - 100, 170, 200), 10, 10, fill("#1c2232", a * q))
                c.drawRoundRect(skia.Rect.MakeXYWH(x - 85, y - 100, 170, 200), 10, 10, stroke(GOLD if not empty else "#3a4258", 3, a * q))
                if not empty: text(c, n, x, y + 75, 20, "sansb", WHITE, a * q, spacing=1)
                if empty: text(c, "?", x, y + 30, 90, "disp", "#3a4258", a * q)
                elif n == "EAGLE": eagle(c, x, y + 50, .35, a=a * q)
                elif n == "BEAKER": beaker(c, x, y + 50, 110, a=a * q)
                elif n == "DEGAS": sketch(c, x, y - 20, 120, a=a * q, kind=j)
                else: gframe(c, x, y - 20, 120, 110, a=a * q, inner=(sea_inner if j == 0 and n == "REMBRANDT" else painted(60 + k)), fw=12)
            k += 1

def sc_reward(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        tiles(c, cx, cy + 20, seg(t, .2, d * .6))
        text(c, "13 WORKS", cx, 110, 80, "disp", WHITE, ap(t, .1))
        money(c, "ABOUT $500 MILLION", cx, H - 60, 80, a=ap(t, d * .65))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        label(c, "DAYS LATER · 1990", cx, 200, 32, seg(t, .1, 1.2))
        money(c, "$1,000,000", cx, cy + 40, 170, a=ap(t, .3))
        text(c, "REWARD", cx, cy + 140, 50, "sansb", WHITE, ap(t, .5), spacing=8)
        text(c, "nobody came forward with the art", cx, H - 120, 44, "serifb", GOLD, ap(t, d * .55))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        for i, (yr, v, s) in enumerate((("1990", .1, "$1M"), ("1997", .5, "$5M"), ("2017", 1.0, "$10M"))):
            x = cx - 400 + i * 400; q = eo(seg(t, i * d * .25, i * d * .25 + .8)); hh = 620 * v * q
            c.drawRect(skia.Rect.MakeXYWH(x - 110, H * .86 - hh, 220, hh), fill(GOLD if i == 2 else "#8a93ad"))
            text(c, yr, x, H * .86 + 60, 40, "sansb", WHITE, seg(t, i * d * .25, i * d * .25 + .3))
            text(c, s, x, H * .86 - hh - 30, 60, "disp", GOLD if i == 2 else WHITE, q)
        label(c, "THE REWARD", cx, 70, 30, seg(t, .1, 1.2))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        clockface(c, cx - 520, cy - 40, 200, 11, int(59 * seg(t, 0, d * .4)))
        text(c, "1995", cx - 520, cy + 260, 80, "disp", GOLD, ap(t, .2))
        text(c, "THE TIME LIMIT RAN OUT", cx + 340, cy - 300, 56, "disp", WHITE, ap(t, .3))
        doc(c, cx + 340, cy + 130, 420, rot=3, head="IMMUNITY", lines=["FOR ANYONE WHO", "GIVES THE ART", "BACK."], p=seg(t, d * .45, d * .8), sig=0, tag="ILLUSTRATION")
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, H * .84, W, H), fill("#101218"))
        c.drawRoundRect(skia.Rect.MakeXYWH(cx - 760, H * .84 - 300, 640, 260), 20, 20, fill("#3a4152")); c.drawRect(skia.Rect.MakeXYWH(cx - 760, H * .84 - 300, 200, 160), fill("#2a3040"))
        for k in (-660, -220): c.drawCircle(cx + k, H * .84 - 30, 50, fill("#0b0c10")); c.drawCircle(cx + k, H * .84 - 30, 20, fill("#5b5f69"))
        text(c, "ARMORED CAR", cx - 400, H * .84 - 180, 40, "sansb", "#c9cfdb", 1, spacing=3)
        handcuffs(c, cx + 400, cy - 120, 1.4, a=ap(t, .3))
        label(c, "1999 · AN FBI STING", cx + 400, 90, 32, seg(t, .1, 1.3))
        chip(c, "BY HIS LAWYER'S ACCOUNT", cx + 400, cy + 60, a=ap(t, d * .3), size=30, color=WHITE)
        text(c, "leverage to get the paintings back?", cx + 400, cy + 170, 40, "serifb", GOLD, ap(t, d * .4))
        stamp(c, "IT DID NOT WORK", cx + 400, cy + 310, 64, seg(t, d * .75, d * .75 + .3), rot=-5)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        tiles(c, cx, cy + 20, 1, empty=1)
        text(c, "STILL, NOTHING CAME BACK", cx, 110, 70, "disp", WHITE, ap(t, .2))
        c.restore()

# ------------------------------------------------------------------ the FBI
def sc_fbi(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        podium(c, cx, H * .95, t=t)
        label(c, "2013 · THE ANNIVERSARY", cx, 90, 34, seg(t, .1, 1.3))
        text(c, "AN ANNOUNCEMENT", cx, 200, 80, "disp", WHITE, ap(t, .4))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        quote_card(c, cx, cy - 120, ["...a high degree of confidence..."], "THE FBI, 2013", a=ap(t, .1), size=64, w=1300)
        text(c, "a criminal organization", cx, cy + 150, 60, "disp", GOLD, ap(t, d * .4))
        text(c, "based in the mid-Atlantic states and New England", cx, cy + 230, 42, "serif", WHITE, ap(t, d * .5))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        map_ne(c, cx, cy + 40, 1.1, p=seg(t, .2, d * .8))
        chip(c, "SOMEONE TRIED TO SELL IT", cx - 420, H - 120, a=ap(t, d * .7), size=30, color=WHITE)
        stamp(c, "TRAIL WENT COLD", cx + 420, H - 160, 64, seg(t, d * .85, d * .85 + .3), rot=-6, color="#5a8ad8")
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        g = seg(t, d * .2, d * .6)
        for k in range(2):
            person(c, cx - 260 + k * 520, H * .9, 560, rim=COP if g < .5 else "#4a4f5a", color="#07080b", a=1 - .6 * g)
        text(c, "BELIEVED DEAD", cx, 160, 100, "disp", WHITE, ap(t, d * .3))
        label(c, "THE FBI, 2015", cx, 260, 30, seg(t, d * .3, d * .3 + 1.2))
        chip(c, "SEVERAL PEOPLE WITH LINKS TO THE CASE DIED VIOLENTLY", cx, H - 60, a=ap(t, d * .6), size=28, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        for i, (n, s) in enumerate((("0", "CHARGED"), ("0", "WORKS RETURNED"))):
            x = cx - 380 + i * 760
            text(c, n, x, cy + 60, 300, "disp", RED, ap(t, .2 + i * .4)); text(c, s, x, cy + 160, 48, "sansb", WHITE, ap(t, .3 + i * .4), spacing=4)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        money(c, "CLOSE TO $1 BILLION", cx, 150, 90, a=ap(t, .1))
        text(c, "no credible sign the art was destroyed", cx, 240, 40, "serifb", WHITE, ap(t, d * .3))
        gframe(c, cx, cy + 160, 440, 520, inner=lambda c_, ix, iy, iw, ih: sea_inner(c_, ix, iy, iw, ih, t))
        magnifier(c, cx + 120, cy + 100, 130, a=ap(t, d * .55))
        chip(c, "CREDIBLE SIGHTINGS · A FORMER AGENT", cx + 560, cy + 160, a=ap(t, d * .65), size=26, color=WHITE)
        ill_tag(c, cx, H - 20)
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        figure(c, cx - 560, H + 30, 1.8, hat=False, rim=LAW)
        label(c, "THE MUSEUM'S SECURITY DIRECTOR", cx + 250, 140, 30, seg(t, .1, 1.3))
        text(c, "20+ YEARS ON THE CASE", cx + 250, 230, 48, "disp", GOLD, ap(t, .3))
        quote_card(c, cx + 250, cy + 120, ["...a search for the location", "of the art."], "NOT UNSOLVABLE, HE SAYS", a=ap(t, d * .4), size=52, w=1100)
        c.restore()

# ------------------------------------------------------------------ the end
def sc_end(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        lady(c, cx - 520, H + 30, 1.9)
        doc(c, cx + 330, cy + 30, 560, rot=2, head="LAST WILL", lines=["THE COLLECTION", "SHALL STAY", "AS I LEFT IT."], p=1, sig=1, seal=True)
        stamp(c, "NOTHING COULD CHANGE", cx + 330, cy + 380, 56, seg(t, d * .4, d * .4 + .3), rot=-5)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        wallpaper(c, 0, 0, W, H * .88)
        hooks(c, cx - 300, cy - 40, 420, 520)
        gframe(c, cx + 420, cy - 40, 360, 440, inner=painted(70), a=.35 * (1 - seg(t, d * .5, d * .7)))
        stamp(c, "NO SUBSTITUTES", cx + 420, cy - 40, 64, seg(t, d * .6, d * .6 + .3), rot=-6)
        text(c, "COULD NOT FILL THE GAPS", cx, 90, 60, "disp", WHITE, ap(t, .2))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        wallpaper(c, 0, 0, W, H * .88)
        for k, (fx, fw, fh) in enumerate(((.2, 340, 440), (.5, 420, 520), (.8, 340, 420))):
            q = eo(seg(t, .1 + k * .3, .7 + k * .3))
            gframe(c, W * fx, cy - 60 - (1 - q) * 200, fw, fh, a=q)
        text(c, "THE EMPTY FRAMES WENT BACK UP", cx, H - 50, 56, "disp", GOLD, ap(t, d * .5))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        wallpaper(c, 0, 0, W, H * .88)
        for k, (fx, fw, fh) in enumerate(((.14, 300, 380), (.38, 380, 480), (.62, 340, 300), (.86, 300, 380))):
            gframe(c, W * fx, cy - 80, fw, fh)
        label(c, "THE DUTCH ROOM · TODAY", cx, 70, 30, seg(t, .1, 1.3))
        chip(c, "TIP LINE OPEN · NAMES KEPT SECRET", cx, H - 70, a=ap(t, d * .7), size=34, color=WHITE)
        text(c, "it still believes the art will come home", cx, H * .78, 44, "serifb", GOLD, ap(t, d * .4))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        z = 1 + .15 * seg(t, 0, d)
        c.save(); c.translate(cx, cy); c.scale(z, z); c.translate(-cx, -cy)
        wallpaper(c, 0, 0, W, H); gframe(c, cx, cy - 70, 640, 760, glow=.25)
        c.restore()
        text(c, "THE GAPS HAVE BECOME PART OF IT", cx, H - 60, 56, "disp", WHITE, ap(t, d * .3))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#0e1118"))
        text(c, "1:24 AM", cx - 520, 230, 110, "disp", GOLD, ap(t, .1))
        button(c, cx - 520, cy + 120, 130, press=seg(t, .5, .6) * (1 - seg(t, .8, .9)), lit=seg(t, .5, .6))
        gframe(c, cx + 400, cy, 520, 620, inner=lambda c_, ix, iy, iw, ih: sea_inner(c_, ix, iy, iw, ih, t * 1.5), a=ap(t, d * .45))
        ill_tag(c, cx + 400, H - 40, a=ap(t, d * .45))
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        wallpaper(c, 0, 0, W, H * .88)
        gframe(c, cx, cy - 120, 520, 600, glow=.5)
        money(c, "$10,000,000", cx, H - 150, 100, a=ap(t, .2))
        text(c, "THE FRAMES ARE STILL WAITING", cx, H - 60, 50, "disp", WHITE, ap(t, d * .45))
        c.restore()

def sc_outro(ctx):
    c, cx, cy, t = ctx.c, ctx.cx, ctx.cy, ctx.t
    stamp(c, "CASE CLOSED", cx, cy - 110, 150, seg(t, .15, .45), rot=-5)
    label(c, "CASE CLOSED FILES", cx, cy + 110, 30, seg(t, .6, 1.4), GOLD)
    text(c, "New case every week. Subscribe so you don't miss it.", cx, cy + 210, 40, "serif", WHITE, ap(t, 1.1))

SCENES = {k[3:]: v for k, v in list(globals().items()) if k.startswith("sc_") and callable(v)}
HITS = [("cold", 3, 0, .72), ("night", 4, 0, .67), ("dutch", 2, 0, .2), ("dutch", 5, 0, .57), ("trick", 4, 0, .52),
        ("eagle", 3, 0, .62), ("eagle", 4, 0, .72), ("blue", 2, 0, .5), ("reward", 4, 0, .77), ("fbi", 2, 0, .87), ("end", 1, 0, .62),
        ("outro", -1, .15, 0)]
SHORT_HITS = []
WARM = {}

THUMB_WORDS = [(["STILL", "MISSING"], 130), (["WHO", "DID IT?"], 140), (["NEVER", "FOUND"], 140)]
def thumbnail(c, W, H, word):
    word, size = word
    sh = skia.GradientShader.MakeRadial(center=(W * .6, H * .5), radius=900, colors=[col("#2a2a34"), col("#171820"), col("#07080b")], positions=[0, .5, 1])
    c.drawPaint(skia.Paint(Shader=sh))
    c.drawCircle(W * .55, H * .5, 330, fill("#ffcf7a", .14, 90))
    gframe(c, W * .6, H * .52, 450, 540, glow=.9, fw=44)
    cop(c, W * .92, H * 1.06, 1.4)
    for i, ln in enumerate(word):
        sz = size
        while tw(ln, "sansb", sz) > 400: sz -= 6
        big_word(c, ln, W * .2, H * .36 + i * size * 1.0, sz, "#ffd36b" if i == len(word) - 1 else "#ffffff")

# ---------------- the Short (60-100 s, 9:16) ----------------
from shorts import hook_card, cta_card
def _art(c, cx, cy, t, d):
    q = .9 * eo(seg(t, 0, .8)); gframe(c, cx, cy + 300, 520, 620, a=q, glow=.5)
SCENES["hook_a"] = hook_card(["1:24 AM.", "TWO POLICEMEN.", "81 MINUTES."], stamp_text="BOSTON 1990", prop=_art, rim=COP)
SCENES["cta_a"] = cta_card("CASE 012 · GARDNER", "FULL CASE")
SHORT_HITS += [("hook_a", -1, .15, .62)]
SHORT_VIEW = {}

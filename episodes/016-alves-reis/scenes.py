from lib import *

REIS = GOLD           # Alves Reis (gold rim)
PRINT = "#8fb3e0"     # the London printer (pale blue)
OFF = "#9aa3b5"       # bank officials / police (grey)
NOTE_C = "#c3bcd6"    # the 500 escudo note (lilac paper)
NOTE_INK = "#3d3466"
SERIAL = "1AN 07135"

def beat(ctx, i):
    t, a, d = ctx.ph(i)
    if a > 0: ctx.layer(a)
    return t, a, d
def mix(h1, h2, f):
    f = clamp(f); a_ = [int(h1[i:i + 2], 16) for i in (1, 3, 5)]; b_ = [int(h2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(int(lerp(x, y, f)) for x, y in zip(a_, b_))
def panel(c, cx, cy, w, h, a=1.0):
    c.drawRoundRect(skia.Rect.MakeXYWH(cx - w / 2, cy - h / 2, w, h), 20, 20, fill("#0d1016", .92 * a))
    c.drawRoundRect(skia.Rect.MakeXYWH(cx - w / 2, cy - h / 2, w, h), 20, 20, stroke("#2e3446", 4, a))
def step_head(c, cx, n, s, t, y=110):
    label(c, f"STEP {n}", cx, y, 30, seg(t, .05, .8))
    text(c, s, cx, y + 100, 80, "disp", WHITE, ap(t, .15))
def counter_text(c, v, x, y, size, a=1.0, fmt="{:,}", color=WHITE, kind="disp"):
    text(c, fmt.format(int(round(v))), x, y, size, kind, color, a)

# ------------------------------------------------------------------ copied from earlier episodes (reusable)
def scribble(c, x, y, w, a=1.0, color="#1f2a5a", seed=1, size=1.0):
    rnd = random.Random(seed); P = skia.Path(); P.moveTo(x, y); n = 14
    for k in range(1, n + 1):
        xx = x + w * k / n; yy = y + rnd.uniform(-18, 14) * size
        P.quadTo(xx - w / n * .5, y + rnd.uniform(-28, 22) * size, xx, yy)
    c.drawPath(P, stroke(color, 2.6 * size, a))

def doc(c, x, y, w, rot=0, a=1.0, head="NOTE", lines=(), p=1.0, sig=1.0, tag_="RECONSTRUCTION", seal=False, hsize=.075, lsize=.042):
    h = w * 1.2; card(c, x, y, w, h, rot=rot, a=a, color="#efe6cc", r=3)
    text(c, head, w / 2, h * .12, w * hsize, "serifb", "#2a2216", a, spacing=w * .006)
    c.drawLine(w * .1, h * .16, w * .9, h * .16, stroke("#5a4320", 2, a))
    for i, l in enumerate(lines): typed(c, l, w * .1, h * (.27 + i * .08), w * lsize, clamp(p * len(lines) - i), "type", "#1d1a14", a)
    if sig > 0:
        c.save(); c.clipRect(skia.Rect.MakeXYWH(w * .45, h * .7, w * .5 * eo(sig), h * .2)); scribble(c, w * .5, h * .8, w * .38, a=a, seed=11, size=w / 700); c.restore()
    if seal: c.drawCircle(w * .2, h * .82, w * .07, fill("#8e1f18", .85 * a))
    if tag_: text(c, tag_, w * .06, h - w * .03, max(10, w * .022), "sansb", "#8c7d60", a, align="l", spacing=2)
    c.restore()

def magnifier(c, x, y, r, a=1.0):
    c.drawCircle(x, y, r, fill("#ffffff", .06 * a)); c.drawCircle(x, y, r, stroke("#c9cfdb", r * .1, a))
    c.drawLine(x + r * .72, y + r * .72, x + r * 1.5, y + r * 1.5, stroke("#6b4a2b", r * .18, a))

def bars(c, x0, y0, w, h, a=1.0, n=7, color="#2a2e3a"):
    for i in range(n): c.drawRect(skia.Rect.MakeXYWH(x0 + (i + .5) * w / n - 12, y0, 24, h), fill(color, a))
    c.drawRect(skia.Rect.MakeXYWH(x0, y0 + h * .2, w, 18), fill(color, a)); c.drawRect(skia.Rect.MakeXYWH(x0, y0 + h * .8, w, 18), fill(color, a))

def man(c, x, y, s, a=1.0, rim=REIS, tie=True, glasses=False):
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
    c.restore()

def hatman(c, x, y, s, a=1.0, rim=OFF, color="#07080b"):
    """Bust in a bowler hat (silhouette only)."""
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
    c.restore()

def soldier(c, x, y, s, a=1.0, rim=OFF, color="#07080b"):
    figure(c, x, y, s, color=color, a=a, hat=False, rim=rim)
    c.save(); c.translate(x, y); c.scale(s, s)
    P = skia.Path(); P.moveTo(-58, -262); P.lineTo(-50, -300); P.cubicTo(-10, -312, 30, -312, 60, -296); P.lineTo(58, -262); P.close()
    c.drawPath(P, fill(color, a))
    if rim: c.drawPath(P, stroke(rim, 2.5, a * .8))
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

def mansion(c, cx, base, w=820, a=1.0, lit=.6, glow=0.0):
    h = w * 1.0; L = cx - w / 2
    if glow: c.drawCircle(cx, base - h * .5, w * .7, fill("#ffcf7a", .07 * glow * a, 100))
    c.drawRect(skia.Rect.MakeXYWH(L, base - h, w, h), fill("#2a2d38", a))
    c.drawRect(skia.Rect.MakeXYWH(L - 16, base - h - 20, w + 32, 28), fill("#1c1f28", a))
    rnd = random.Random(4)
    for r in range(3):
        yy = base - h + 70 + r * h * .25
        c.drawRect(skia.Rect.MakeXYWH(L - 10, yy + h * .17, w + 20, 10), fill("#3a3f4e", a))
        for k in range(5):
            wx = L + w * (.1 + k * .18); on = rnd.random() < lit
            c.drawRect(skia.Rect.MakeXYWH(wx, yy, w * .1, h * .15), fill("#ffcf7a" if on else "#141720", a * (.85 if on else 1)))
    c.drawRect(skia.Rect.MakeXYWH(cx - w * .08, base - h * .2, w * .16, h * .2), fill("#140f0b", a))
    c.drawArc(skia.Rect.MakeXYWH(cx - w * .08, base - h * .2 - w * .08, w * .16, w * .16), 180, 180, True, fill("#140f0b", a))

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

def check(c, x, y, w, rot=0, a=1.0, amount="$", payee="AMBACA", n=1, bank_="NEW YORK"):
    h = w * .42; card(c, x, y, w, h, rot=rot, a=a, color="#e3ecdf", r=4)
    text(c, bank_ + " · CHECK", w * .06, h * .2, w * .05, "sansb", "#2c4a3a", a, align="l", spacing=2)
    text(c, f"No. {417 + n * 13}", w * .94, h * .2, w * .04, "type", "#2c4a3a", a, align="r")
    text(c, "PAY TO", w * .06, h * .46, w * .035, "sansb", "#5a6a5a", a, align="l")
    text(c, payee, w * .25, h * .46, w * .05, "type", "#1d1a14", a, align="l")
    c.drawRoundRect(skia.Rect.MakeXYWH(w * .68, h * .34, w * .27, h * .17), 4, 4, stroke("#2c4a3a", 2, a))
    text(c, amount, w * .815, h * .47, w * .05, "typeb", "#1d1a14", a)
    scribble(c, w * .55, h * .78, w * .35, a=a, seed=3 + n, size=w / 900)
    text(c, "ILLUSTRATION", w * .06, h * .92, max(9, w * .022), "sansb", "#7d8c7d", a, align="l", spacing=2)
    c.restore()

# ------------------------------------------------------------------ new for 016
def explorer(c, x, y, r, color=NOTE_INK, a=1.0):
    """Generic bearded explorer in profile (facing right), inside a medallion. Not a copy of any engraving."""
    c.save(); c.translate(x, y)
    P = skia.Path(); P.moveTo(-r * .85, r * .95); P.cubicTo(-r * .8, r * .35, -r * .3, r * .2, 0, r * .18)
    P.cubicTo(r * .35, r * .22, r * .8, r * .4, r * .85, r * .95); P.close(); c.drawPath(P, fill(color, a))   # shoulders
    c.drawCircle(-r * .02, -r * .28, r * .36, fill(color, a))                                                   # head
    B = skia.Path(); B.moveTo(r * .05, -r * .2); B.cubicTo(r * .42, -r * .12, r * .38, r * .22, r * .08, r * .36)
    B.cubicTo(-r * .05, r * .2, -r * .1, 0, r * .05, -r * .2); B.close(); c.drawPath(B, fill(color, a))        # beard
    N = skia.Path(); N.moveTo(r * .3, -r * .36); N.lineTo(r * .44, -r * .24); N.lineTo(r * .3, -r * .2); N.close(); c.drawPath(N, fill(color, a))  # nose
    H = skia.Path(); H.moveTo(-r * .46, -r * .44); H.cubicTo(-r * .4, -r * .82, r * .32, -r * .84, r * .4, -r * .5)
    H.lineTo(r * .48, -r * .44); H.lineTo(-r * .5, -r * .38); H.close(); c.drawPath(H, fill(color, a))        # cap
    c.restore()

def escudo(c, x, y, w, rot=0, a=1.0, serial=SERIAL, sglow=0.0, circ=0.0, tint=0.0, over=0.0, tag_=True, ghost=False, perfect=0.0):
    """A 500 escudo note in the spirit of the 1922 'Vasco da Gama' issue. ILLUSTRATION, not a copy."""
    if a <= 0: return
    h = w * .52
    c.save(); c.translate(x, y); c.rotate(rot)
    paper = mix(NOTE_C, "#d99a86", tint); ink = mix(NOTE_INK, "#6a2a2a", tint)
    c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2 + 6, -h / 2 + 10, w, h), 6, 6, fill("#000000", .45 * a, 10))
    c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), 6, 6, fill(paper, a))
    lw = max(1, w * .003)
    c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2 + w * .03, -h / 2 + w * .03, w * .94, h - w * .06), 4, 4, stroke(ink, lw * 2.2, a * .9))
    c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2 + w * .045, -h / 2 + w * .045, w * .91, h - w * .09), 3, 3, stroke(ink, lw, a * .6))
    for band in (-1, 1):   # guilloche bands
        for k in range(4):
            P = skia.Path(); yy = band * (h / 2 - w * .075)
            for i in range(0, 121):
                xx = -w * .44 + w * .88 * i / 120
                v = yy + math.sin(i * .55 + k * 1.3) * w * .012
                P.moveTo(xx, v) if i == 0 else P.lineTo(xx, v)
            c.drawPath(P, stroke(ink, lw * .8, a * .45))
    mx = -w * .26
    c.drawOval(skia.Rect.MakeXYWH(mx - h * .3, -h * .34, h * .6, h * .68), fill(mix(paper, "#ffffff", .35), a))
    c.save(); P = skia.Path(); P.addOval(skia.Rect.MakeXYWH(mx - h * .3, -h * .34, h * .6, h * .68)); c.clipPath(P, True)
    explorer(c, mx, h * .02, h * .3, ink, a * .9); c.restore()
    c.drawOval(skia.Rect.MakeXYWH(mx - h * .3, -h * .34, h * .6, h * .68), stroke(ink, lw * 2.4, a))
    text(c, "BANCO DE PORTUGAL", w * .16, -h * .1, h * .078, "serifb", ink, a, spacing=w * .003)
    text(c, "QUINHENTOS", w * .16, h * .09, h * .11, "disp", ink, a, spacing=w * .003)
    text(c, "ESCUDOS", w * .16, h * .2, h * .072, "serifb", ink, a, spacing=w * .006)
    for (px, py) in ((-w * .40, -h * .27), (w * .40, h * .36)): text(c, "500", px, py, h * .11, "disp", ink, a)
    sx, sy = w * .29, -h * .27
    if sglow > 0:
        c.drawRoundRect(skia.Rect.MakeXYWH(sx - w * .13, sy - h * .085, w * .26, h * .12), 6, 6, fill(GOLD, .55 * sglow * a, 8))
    text(c, serial, sx, sy, h * .07, "typeb", "#a3241c", a)
    text(c, serial, -w * .02, h * .36, h * .07, "typeb", "#a3241c", a)
    if circ > 0:
        R = skia.Path(); R.addOval(skia.Rect.MakeXYWH(sx - w * .15, sy - h * .11, w * .3, h * .16))
        pm = skia.PathMeasure(R, False); sg = skia.Path(); pm.getSegment(0, pm.getLength() * eo(circ), sg, True)
        c.drawPath(sg, stroke(RED, max(3, w * .008), a))
    if over > 0:
        c.save(); c.rotate(-14)
        f = h * .2; s_ = "ANGOLA"
        if ghost:
            ww = tw(s_, "sansb", f)
            c.drawRoundRect(skia.Rect.MakeXYWH(-ww / 2 - 20, -f * .9, ww + 40, f * 1.2), 8, 8, stroke(RED, 3, a * over * .8))
            text(c, s_, 0, 0, f, "sansb", RED, a * over * .35, spacing=f * .1)
        else:
            text(c, s_, 0, 0, f, "sansb", RED, a * over * .85, spacing=f * .1)
        c.restore()
    if perfect > 0:
        c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), 6, 6, stroke(GOLD, max(3, w * .008), a * perfect))
    if tag_: text(c, "ILLUSTRATION", w * .45, h * .47, max(9, w * .016), "sansb", mix(ink, paper, .4), a, align="r", spacing=2)
    c.restore()

def table_top(c, W, H, y=700, a=1.0, lamp=1.0):
    if lamp: 
        L = skia.Path(); L.moveTo(W / 2 - 80, -20); L.lineTo(W / 2 + 80, -20); L.lineTo(W / 2 + 760, y + 40); L.lineTo(W / 2 - 760, y + 40); L.close()
        sh = skia.GradientShader.MakeLinear(points=[(0, 0), (0, y)], colors=[col("#ffe2a0", .16 * a * lamp), col("#ffe2a0", .03 * a * lamp)])
        c.drawPath(L, skia.Paint(Shader=sh, AntiAlias=True))
    P = skia.Path(); P.moveTo(160, y); P.lineTo(W - 160, y); P.lineTo(W + 80, H + 10); P.lineTo(-80, H + 10); P.close()
    sh = skia.GradientShader.MakeLinear(points=[(0, y), (0, H)], colors=[col("#3a2618", a), col("#1e140d", a)])
    c.drawPath(P, skia.Paint(Shader=sh, AntiAlias=True))
    for k in range(6):
        yy = y + 40 + k * 60; c.drawLine(0, yy, W, yy, stroke("#2a1b11", 2, a * .6, cap=False))

def plate(c, x, y, w, rot=0, a=1.0, shine=0.0):
    """Copper engraving plate (mirrored note design, schematic)."""
    h = w * .56
    c.save(); c.translate(x, y); c.rotate(rot)
    c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2 + 8, -h / 2 + 12, w, h), 8, 8, fill("#000000", .5 * a, 14))
    sh = skia.GradientShader.MakeLinear(points=[(-w / 2, -h / 2), (w / 2, h / 2)], colors=[col("#c98a52", a), col("#7a4a2a", a), col("#b57844", a)], positions=[0, .55, 1])
    c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), 8, 8, skia.Paint(Shader=sh, AntiAlias=True))
    c.save(); c.scale(-1, 1)
    c.drawRoundRect(skia.Rect.MakeXYWH(-w * .44, -h * .4, w * .88, h * .8), 4, 4, stroke("#4a2a14", 3, a * .8))
    c.drawOval(skia.Rect.MakeXYWH(-w * .26 - h * .26, -h * .3, h * .52, h * .6), stroke("#4a2a14", 3, a * .8))
    explorer(c, -w * .26, h * .02, h * .26, "#4a2a14", a * .55)
    for k in range(5): c.drawRect(skia.Rect.MakeXYWH(w * .0, -h * .2 + k * h * .09, w * .36, h * .025), fill("#4a2a14", a * .6))
    c.restore()
    if shine > 0:
        xx = lerp(-w * .7, w * .7, shine)
        c.save(); P = skia.Path(); P.addRoundRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), 8, 8); c.clipPath(P, True)
        c.drawRect(skia.Rect.MakeXYWH(xx - 40, -h, 80, h * 2), fill("#ffffff", .3 * a, 20)); c.restore()
    c.restore()

def press(c, cx, base, w=900, a=1.0, t=0.0, run=1.0, out=0.0):
    """A printing press: frame, rollers turning, notes sliding out onto a stack."""
    h = w * .55; L = cx - w / 2
    c.drawRect(skia.Rect.MakeXYWH(L, base - h, w, h), fill("#232733", a))
    c.drawRect(skia.Rect.MakeXYWH(L - 20, base - 24, w + 40, 24), fill("#30364a", a))
    for k, (rx, ry, rr) in enumerate(((cx - w * .18, base - h * .62, w * .12), (cx + w * .1, base - h * .62, w * .12))):
        c.drawCircle(rx, ry, rr, fill("#3a4152", a)); c.drawCircle(rx, ry, rr, stroke("#7d8bab", 4, a))
        ang = t * 2.4 * run * (1 if k == 0 else -1)
        for s_ in range(6):
            q = ang + s_ * math.pi / 3
            c.drawLine(rx, ry, rx + math.cos(q) * rr * .85, ry + math.sin(q) * rr * .85, stroke("#5a6275", 5, a))
        c.drawCircle(rx, ry, rr * .18, fill(GOLD, a))
    c.drawRect(skia.Rect.MakeXYWH(cx - w * .32, base - h * .62 - w * .005, w * .6, w * .01), fill(NOTE_C, a * .8))
    text(c, "PRESS", cx, base - h * .18, w * .04, "sansb", "#5a6275", a, spacing=8)
    if out > 0 or run > 0:
        sx = L + w + 30
        n = int(14 * clamp(out))
        for i in range(n): escudo(c, sx + 160, base - 40 - i * 9, 300, rot=random.Random(i).uniform(-4, 4), a=a, tag_=False)
        if run > 0:
            ph = (t * 1.3) % 1
            escudo(c, lerp(cx + w * .2, sx + 160, eo(ph)), lerp(base - h * .62, base - 40 - n * 9, eo(ph)), 300, a=a * run, tag_=False)

def suitcase(c, x, y, w, a=1.0, open_=0.0, tag_txt=None, notes=True, rot=0):
    h = w * .62
    c.save(); c.translate(x, y); c.rotate(rot)
    c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2 + 8, -h / 2 + 14, w, h), 14, 14, fill("#000000", .5 * a, 14))
    top = -h / 2
    if open_ > 0:
        c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2, top - h * .62 * eo(open_), w, h * .62 * eo(open_) + 10), 12, 12, fill("#3e2414", a))
        if notes:
            for j in range(4):
                escudo(c, -w * .33 + j * w * .22, top - w * .06 * eo(open_), w * .24, rot=(j - 1.5) * 4, a=a * clamp(open_ * 2), tag_=False)
    c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2, top, w, h), 14, 14, fill("#5a3620", a))
    c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2, top, w, h), 14, 14, stroke("#2a180c", 5, a))
    for k in (-.28, .28): c.drawRect(skia.Rect.MakeXYWH(w * k - w * .04, top, w * .08, h), fill("#2a180c", a * .8))
    if open_ <= 0:
        c.drawRoundRect(skia.Rect.MakeXYWH(-w * .14, top - h * .16, w * .28, h * .2), 10, 10, stroke("#2a180c", w * .03, a))
    if tag_txt:
        c.drawRoundRect(skia.Rect.MakeXYWH(w * .18, -h * .08, w * .4, h * .26), 4, 4, fill(PAPER, a))
        sz = h * .085
        while tw(tag_txt, "sansb", sz) > w * .36: sz -= 1
        text(c, tag_txt, w * .38, h * .08, sz, "sansb", RED, a)
    c.restore()

def lemon(c, x, y, s, a=1.0, half=False):
    if half:
        c.drawCircle(x, y, s, fill("#e8c53a", a)); c.drawCircle(x, y, s * .86, fill("#f6e58a", a))
        for k in range(8):
            q = k * math.pi / 4; c.drawLine(x, y, x + math.cos(q) * s * .8, y + math.sin(q) * s * .8, stroke("#e8c53a", 3, a))
    else:
        c.drawOval(skia.Rect.MakeXYWH(x - s, y - s * .72, s * 2, s * 1.44), fill("#e8c53a", a))
        c.drawCircle(x + s * .98, y, s * .12, fill("#e8c53a", a)); c.drawCircle(x - s * .98, y, s * .1, fill("#d4b02a", a))

def shrimp(c, x, y, s, a=1.0, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot)
    for k in range(7):
        q = k / 6; ang = math.pi * .2 + q * math.pi * 1.1; r = s * (1 - q * .35)
        c.drawCircle(math.cos(ang) * s * .6, math.sin(ang) * s * .6, r * .32, fill(mix("#e8735a", "#f0a088", q), a))
    for k in range(4): c.drawLine(s * .5, -s * .35, s * 1.3, -s * .9 - k * s * .15, stroke("#e8735a", 2.5, a))
    c.restore()

def ring_stamp(c, s, x, y, r, p, color=RED, rot=-8):
    if p <= 0: return
    sc = lerp(2.2, 1, eo(p)); al = .9 * seg(p, 0, .5)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc)
    c.drawCircle(0, 0, r, stroke(color, r * .08, al)); c.drawCircle(0, 0, r * .78, stroke(color, r * .03, al))
    text(c, s, 0, r * .1, r * .3, "sansb", color, al); text(c, "CONSULATE", 0, r * .45, r * .14, "sansb", color, al, spacing=2)
    c.restore()

def parliament(c, cx, base, w=1500, a=1.0, lit=.5):
    """Generic gothic parliament building with a clock tower (silhouette)."""
    h = w * .22; L = cx - w / 2; rnd = random.Random(8)
    c.drawRect(skia.Rect.MakeXYWH(L, base - h, w, h), fill("#1c2030", a))
    for k in range(int(w / 30)):
        xx = L + 15 + k * 30
        P = skia.Path(); P.moveTo(xx - 8, base - h); P.lineTo(xx, base - h - 26); P.lineTo(xx + 8, base - h); P.close(); c.drawPath(P, fill("#1c2030", a))
        if k % 2 == 0:
            on = rnd.random() < lit
            c.drawRect(skia.Rect.MakeXYWH(xx - 5, base - h + 30, 10, 40), fill("#ffcf7a" if on else "#111420", a * (.7 if on else 1)))
            c.drawRect(skia.Rect.MakeXYWH(xx - 5, base - h + 100, 10, 40), fill("#ffcf7a" if rnd.random() < lit else "#111420", a * .7))
    tx = L + w * .86; th = h * 2.3
    c.drawRect(skia.Rect.MakeXYWH(tx - w * .03, base - th, w * .06, th), fill("#1c2030", a))
    P = skia.Path(); P.moveTo(tx - w * .034, base - th); P.lineTo(tx, base - th - w * .07); P.lineTo(tx + w * .034, base - th); P.close(); c.drawPath(P, fill("#1c2030", a))
    c.drawCircle(tx, base - th + w * .05, w * .022, fill("#f1e6c8", a * .85)); c.drawCircle(tx, base - th + w * .05, w * .022, stroke("#1c2030", 3, a))
    c.drawLine(tx, base - th + w * .05, tx, base - th + w * .034, stroke("#1c2030", 3, a)); c.drawLine(tx, base - th + w * .05, tx + w * .012, base - th + w * .05, stroke("#1c2030", 3, a))
    t2 = L + w * .12; c.drawRect(skia.Rect.MakeXYWH(t2 - w * .04, base - h * 1.7, w * .08, h * 1.7), fill("#1c2030", a))
    c.drawRect(skia.Rect.MakeLTRB(0, base, 4000, base + 600), fill("#0a0b10", a))

def chain(c, x, y, s, a=1.0):
    """Gold chain of office over a bust drawn at (x, y) with scale s."""
    c.save(); c.translate(x, y); c.scale(s, s)
    for k in range(13):
        q = k / 12; ang = math.pi * (.1 + .8 * q)
        px = math.cos(ang) * 110; py = -150 + math.sin(ang) * 95
        c.drawCircle(px, py, 9, stroke(GOLD, 4, a))
    c.drawCircle(0, -45, 22, fill(GOLD, a)); c.drawCircle(0, -45, 12, fill("#8a6a2a", a))
    c.restore()

def two_notes(c, cx, cy, w, t, sp=None, glow=0.0, circ=0.0, labs=None, lab_a=1.0, tint2=0.0):
    sp = sp or w * .56
    escudo(c, cx - sp, cy, w, rot=-3, sglow=glow, circ=circ)
    escudo(c, cx + sp, cy + 20, w, rot=2.5, sglow=glow, circ=circ, tint=tint2)
    if labs:
        for k, (s, colr) in enumerate(labs):
            chip(c, s, cx + (-sp if k == 0 else sp), cy + w * .36, a=lab_a, color=colr, size=36)

def queue_people(c, x0, x1, y, n, a=1.0, t=0.0, s=1.0):
    rnd = random.Random(9)
    for i in range(n):
        x = lerp(x0, x1, i / max(1, n - 1)) + math.sin(t * .8 + i) * 4
        h = rnd.uniform(.62, .78) * s
        if i % 2 == 0: hatman(c, x, y, h, a=a, rim="#2b3044")
        else: figure(c, x, y, h, a=a, hat=False, rim="#2b3044")
        escudo(c, x + 50 * h, y - 120 * h, 110 * h, rot=-10, a=a, tag_=False)

# ================================================================== scenes
def sc_cold(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        man(c, cx, 760, 1.05, rim=OFF, glasses=True)
        table_top(c, W, H, y=700)
        for k in range(5):
            q = eo(seg(t, 1.0 + k * .8, 1.6 + k * .8))
            if q > 0: escudo(c, cx - 680 + k * 340, lerp(1200, 860, q), 300, rot=-5 + k * 2.5, a=q, tag_=False)
        label(c, "PORTO · DECEMBER 1925", cx, 90, 32, seg(t, .2, 1.6))
        text(c, "Bank of Portugal. A back office.", cx, 170, 50, "serifb", WHITE, ap(t, d * .3))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        c.drawCircle(cx, cy + 90, 520, fill(GOLD, .07, 120))
        escudo(c, cx, cy + 110, 1000, rot=-1.5, perfect=seg(t, d * .8, d * .95))
        mx = lerp(cx - 380, cx + 380, eio(seg(t, d * .35, d * .85)))
        magnifier(c, mx, cy + 70, 110, a=ap(t, d * .3))
        for k, s in enumerate(["PAPER", "INK", "ENGRAVING"]):
            x = cx - 470 + k * 400
            text(c, s, x + 30, 200, 44, "sansb", WHITE, ap(t, d * .4 + k * d * .14), align="c", spacing=3)
            mark(c, x - tw(s, "sansb", 44) / 2 - 30, 186, 40, seg(t, d * .45 + k * d * .14, d * .55 + k * d * .14), True)
        label(c, "500 ESCUDOS · VASCO DA GAMA", cx, 90, 30, seg(t, .1, 1.2))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        two_notes(c, cx, cy + 120, 760, t, glow=seg(t, d * .45, d * .65), circ=seg(t, d * .55, d * .85))
        text(c, "Then he reads the serial numbers.", cx, 150, 52, "serifb", WHITE, ap(t, .1))
        text(c, "THE SAME NUMBER.", cx, 250, 80, "disp", GOLD, ap(t, d * .6))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        two_notes(c, cx, cy + 90, 760, t, glow=.6)
        stamp(c, "REAL", cx - 425, cy + 345, 70, seg(t, d * .32, d * .32 + .3), rot=-6, color=GOLD)
        stamp(c, "REAL", cx + 425, cy + 365, 70, seg(t, d * .45, d * .45 + .3), rot=5, color=GOLD)
        text(c, "NOT A FORGERY.", cx, 150, 80, "disp", WHITE, ap(t, .1))
        label(c, "SAME PAPER · SAME PLATES · SAME PRINTER", cx, 250, 30, seg(t, d * .55, d * .85))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#05060a", .5))
        sp = lerp(430, 120, eio(seg(t, 0, d * .5)))
        escudo(c, cx - sp, cy + 140, 700, rot=-4, sglow=.8)
        escudo(c, cx + sp, cy + 170, 700, rot=3, sglow=.8)
        text(c, "?", cx, cy + 200, 260, "disp", GOLD, ap(t, d * .45) * (.75 + .25 * math.sin(t * 3)))
        text(c, "TWO REAL NOTES. ONE NUMBER.", cx, 150, 76, "disp", WHITE, ap(t, .1))
        text(c, "Who printed the second one?", cx, 240, 50, "serifb", GOLD, ap(t, d * .55))
        c.restore()

def sc_title(ctx):
    c, cx, cy, t = ctx.c, ctx.cx, ctx.cy, ctx.t
    c.drawCircle(cx, cy - 20, 420, fill(GOLD, .05, 120))
    label(c, "CASE CLOSED FILES  ·  NO. 016", cx, cy - 170, 26, seg(t, .1, .7))
    text(c, "THE REAL", cx, cy - 20 + (1 - ap(t, .2, .6)) * 30, 120, "disp", WHITE, ap(t, .2, .6), spacing=4)
    text(c, "FAKE MONEY", cx, cy + 130 + (1 - ap(t, .5, .6)) * 30, 120, "disp", GOLD, ap(t, .5, .6), spacing=4)
    text(c, "Portugal, 1925 · a true story", cx, cy + 240, 34, "serif", WHITE, ap(t, 1.0) * .8)

def sc_who(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        c.drawRect(skia.Rect.MakeXYWH(cx - 420, 300, 840, 780), fill("#0d1018"))
        c.drawRect(skia.Rect.MakeXYWH(cx + 120, 360, 200, 160), fill("#8fa3c8", .18))
        man(c, cx - 60, H - 20, 1.35, rim=REIS, a=.9)
        bars(c, cx - 420, 300, 840, 780, n=9, color="#3a4152")
        label(c, "PORTO · 1924", cx, 110, 32, seg(t, .1, 1.0))
        text(c, "A year earlier. A prison cell.", cx, 210, 56, "serifb", WHITE, ap(t, d * .3))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        c.drawCircle(cx, cy + 60, 400, fill(GOLD, .1, 110))
        man(c, cx, H - 20, 1.8, rim=REIS)
        chip(c, "AGE 27", cx + 420, cy + 60, a=ap(t, .3), size=44)
        label(c, "THE PRISONER", cx, 100, 30, seg(t, .1, 1.0))
        typed(c, "ARTUR VIRGÍLIO ALVES REIS", cx, 200, 64, seg(t, d * .3, d * .62), "disp", WHITE, align="c")
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        storefront(c, cx, H - 120, w=900, h=560, sign="UNDERTAKER", a=1, lit=.3, sub="LISBON")
        stamp(c, "BANKRUPT", cx, cy + 40, 96, seg(t, d * .55, d * .55 + .3), rot=-9)
        label(c, "HIS FATHER'S BUSINESS", cx, 100, 30, seg(t, .1, 1.0))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        doc(c, cx, cy + 90, 560, rot=-2, head="OXFORD UNIVERSITY", lines=("Polytechnic School", "of Engineering", "", "Diploma No. 2148", "A. V. Alves Reis"), p=seg(t, .3, d * .55), seal=True, hsize=.062, lsize=.05)
        label(c, "1916 · HE MADE HIMSELF A DIPLOMA", cx, 100, 30, seg(t, .1, 1.2))
        stamp(c, "DID NOT EXIST", cx, cy + 120, 76, seg(t, d * .82, d * .82 + .3), rot=-12)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, H - 230, W, H), fill("#0a0b10"))
        c.drawLine(0, H - 232, W, H - 232, stroke("#3a4152", 6, cap=False))
        train(c, lerp(300, W + 900, seg(t, 0, d * 1.3)), H - 236, 1.1, t=t, cars=3)
        label(c, "ANGOLA", cx, 100, 34, seg(t, .1, 1.0))
        chip(c, "ACTING CHIEF ENGINEER · AGE 22", cx, 220, a=ap(t, d * .35), size=44)
        text(c, "by one account", cx, 320, 36, "serif", WHITE, ap(t, d * .5) * .7)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        A = (cx - 520, cy + 120); B = (cx + 520, cy + 120)
        pts = arc_pts(A, B, 260)
        dashed(c, pts, 1, color="#3a4152", w=4)
        q = seg(t, d * .15, d * .75); hx, hy = pts[int(q * (len(pts) - 1))]
        check(c, hx, hy - 40, 330, rot=-6, amount="$ ???", payee="RAILWAY CO.", n=2)
        pin(c, A[0], A[1] + 60, 1.4, "NEW YORK ACCOUNT", 1, color=PRINT)
        pin(c, B[0], B[1] + 60, 1.4, "LISBON", 1)
        notes_pile(ctx, seg(t, d * .5, d), cx + 520, cy + 330, n=8, w=200)
        text(c, "CHECKS HE COULD NOT COVER", cx, 150, 64, "disp", WHITE, ap(t, .1))
        label(c, "COVERED WITH THE COMPANY'S OWN CASH", cx, 240, 28, seg(t, d * .55, d * .9), GOLD)
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        c.drawRect(skia.Rect.MakeXYWH(cx - 420, 330, 840, 750), fill("#0d1018"))
        man(c, cx, H - 20, 1.3, rim=REIS, a=.85)
        bars(c, cx - 420, 330, 840, 750, n=9, color="#3a4152")
        counter_text(c, 54 * eo(seg(t, .2, d * .6)), cx, 200, 110, color=GOLD)
        text(c, "DAYS", cx + 150, 200, 60, "disp", WHITE, ap(t, .3), align="l")
        label(c, "JULY 1924", cx, 80, 30, seg(t, .1, .9))
        stamp(c, "RELEASED · A TECHNICALITY", cx, 300, 44, seg(t, d * .7, d * .7 + .3), rot=-4, color=GOLD)
        c.restore()
    t, a, d = beat(ctx, 7)
    if a > 0:
        c.drawRect(skia.Rect.MakeXYWH(cx - 420, 330, 840, 750), fill("#0d1018"))
        g = ap(t, d * .3)
        c.drawCircle(cx, 470, 260, fill(GOLD, .22 * g, 90))
        man(c, cx, H - 20, 1.3, rim=REIS)
        bars(c, cx - 420, 330, 840, 750, n=9, color="#3a4152")
        escudo(c, cx, 470, 420, a=g, sglow=.5 * g, tag_=False)
        text(c, "AN IDEA SO BIG", cx, 160, 90, "disp", WHITE, ap(t, .2))
        text(c, "it still sounds impossible", cx, 250, 46, "serif", GOLD, ap(t, d * .5))
        c.restore()

def sc_idea(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        bank(c, cx, H - 90, w=980, name="BANCO DE PORTUGAL", lit=.5)
        for k in range(4):
            q = ap(t, d * .45 + k * .25)
            doc(c, cx - 690 + k * 50, H - 350 + k * 12, 230, rot=-12 + k * 6, a=q, head="SHARE", lines=("Banco de", "Portugal"), p=1, sig=1, tag_="ILLUSTRATION", hsize=.12, lsize=.08)
        label(c, "WHO ISSUED THE MONEY", cx, 90, 30, seg(t, .1, 1.0))
        text(c, "A private company. With shareholders.", cx, 180, 52, "serifb", WHITE, ap(t, d * .45))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        skyline(c, W, H - 80, 13, "#141826", 1, 80, 260, lit=.12)
        press(c, cx - 150, H - 80, w=820, t=t, run=ap(t, .3), out=seg(t, .3, d))
        label(c, "LONDON", cx, 90, 34, seg(t, .1, .9))
        chip(c, "WATERLOW & SONS", cx, 200, a=ap(t, d * .35), size=52, color=PRINT)
        text(c, "a famous security printer", cx, 300, 40, "serif", WHITE, ap(t, d * .5) * .85)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        escudo(c, cx - 470, cy + 170, 560, rot=-6, tint=.15)
        stamp(c, "FORGERY", cx - 470, cy + 170, 64, seg(t, .3, .7), rot=-14)
        magnifier(c, cx - 380, cy + 110, 90, a=ap(t, .5))
        press(c, cx + 330, H - 60, w=560, t=t, run=ap(t, d * .5), out=0)
        text(c, "FORGERS GET CAUGHT.", cx, 140, 64, "disp", WHITE, ap(t, .1))
        text(c, "What if the real printer", cx, 240, 56, "serifb", GOLD, ap(t, d * .5))
        text(c, "printed it for him?", cx, 310, 56, "serifb", GOLD, ap(t, d * .6))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        plate(c, cx + 220, cy + 120, 700, rot=6, shine=seg(t, .2, 2))
        escudo(c, cx - 200, cy + 170, 720, rot=-4)
        for k, s in enumerate(["OWN PLATES", "OWN DESIGN", "OWN PRINTER"]):
            chip(c, s, cx - 520 + k * 520, 230, a=ap(t, d * .25 + k * d * .2), size=40)
        text(c, "NOT FAKE. REAL.", cx, 120, 76, "disp", WHITE, ap(t, .1))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        c.drawCircle(cx, cy + 130, 480, fill(GOLD, .12, 120))
        escudo(c, cx, cy + 150, 900, rot=-2, perfect=ap(t, d * .5), sglow=.3)
        text(c, "NO EXPERT COULD TELL.", cx, 130, 76, "disp", WHITE, ap(t, .1))
        text(c, "It would be the real thing.", cx, 220, 52, "serifb", GOLD, ap(t, d * .55))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        storefront(c, cx + 250, H - 90, w=880, h=600, sign="WATERLOW & SONS", a=1, lit=.4, sub="LONDON")
        man(c, cx - 560, H - 20, 1.25, rim=REIS)
        text(c, "?", cx - 560, H - 470, 120, "disp", GOLD, ap(t, d * .4))
        label(c, "ONE OF THE MOST CAREFUL PRINTERS IN EUROPE", cx, 100, 28, seg(t, .1, 1.4))
        text(c, "He had to convince them.", cx, 190, 54, "serifb", WHITE, ap(t, d * .45))
        c.restore()

def sc_trick(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        text(c, "HOW HE DID IT", cx, 260, 110, "disp", WHITE, ap(t, .1))
        for k in range(5):
            x = cx - 560 + k * 280; q = ap(t, .3 + k * .25)
            c.drawCircle(x, cy + 160, 90, fill(GOLD, .15 * q, 30)); c.drawCircle(x, cy + 160, 80, stroke(GOLD, 5, q))
            text(c, str(k + 1), x, cy + 192, 90, "disp", WHITE, q)
        label(c, "STEP BY STEP", cx, 360, 32, seg(t, .5, 1.4))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        step_head(c, cx, 1, "WRITE THE CONTRACT", t)
        doc(c, cx, cy + 200, 520, rot=-2, head="CONTRACT", lines=("Banco de Portugal", "backs a loan for", "Angola: £1,000,000", "Notes to be printed", "for the colony"), p=seg(t, .4, d * .7), seal=True)
        stamp(c, "FORGED", cx + 60, cy + 260, 96, seg(t, d * .8, d * .8 + .3), rot=-14)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        step_head(c, cx, 2, "MAKE IT LOOK OFFICIAL", t)
        doc(c, cx - 200, cy + 170, 460, rot=-2, head="CONTRACT", lines=("Banco de Portugal", "backs a loan for", "Angola: £1,000,000"), p=1, seal=True)
        for k, s in enumerate(["BRITISH", "GERMAN", "FRENCH"]):
            ring_stamp(c, s, cx - 360 + k * 160, cy + 110 + (k % 2) * 60, 74, seg(t, .4 + k * d * .12, .7 + k * d * .12), color=[RED, "#2f5aa8", "#2f7a4a"][k])
        escudo(c, cx + 500, cy + 230, 520, rot=4, a=ap(t, d * .5))
        q = seg(t, d * .65, d * .95)
        if q > 0: dashed(c, [(cx + 520, cy + 300), (cx + 250, cy + 380), (cx - 40, cy + 420)], q, color=GOLD, w=4)
        text(c, "signatures copied from his own banknotes · by one account", cx, H - 22, 30, "serif", WHITE, ap(t, d * .7) * .85)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        step_head(c, cx, 3, "FIND FRONT MEN", t)
        X = [cx - 560, cx, cx + 560]
        hatman(c, X[0], H - 40, 1.15, a=ap(t, d * .1), rim=PRINT)
        man(c, X[1], H - 40, 1.15, a=ap(t, d * .35), rim=PRINT, glasses=True)
        man(c, X[2], H - 40, 1.15, a=ap(t, d * .6), rim=PRINT)
        for k, (n, s) in enumerate([("KAREL MARANG", "DUTCH BUSINESSMAN"), ("ADOLF HENNIES", "GERMAN TRADER"), ("JOSÉ BANDEIRA", "BROTHER OF A DIPLOMAT")]):
            q = ap(t, d * (.15 + k * .25))
            chip(c, n, X[k], 420, a=q, size=34, color=PRINT)
            text(c, s, X[k], 490, 26, "sansb", WHITE, q * .85, spacing=2)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        X = [cx - 600, cx + 600, cx + 380]
        for k, x in enumerate((cx - 620, cx - 360, cx + 620)):
            if k == 0: hatman(c, x, H - 40, .95, a=.5, rim="#2b3044")
            else: figure(c, x, H - 40, .95, a=.5, hat=False, rim="#2b3044")
            text(c, "?", x, H - 400, 90, "disp", PRINT, ap(t, d * .4 + k * .2))
        c.drawCircle(cx, cy + 80, 330, fill(GOLD, .1, 100))
        man(c, cx + 60, H - 20, 1.5, rim=REIS)
        text(c, "ONLY REIS KNEW.", cx, 150, 90, "disp", WHITE, ap(t, .1))
        label(c, "THE OTHERS BELIEVED THE BANK WAS BEHIND IT", cx, 250, 28, seg(t, d * .45, d * .95))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        step_head(c, cx, 4, "EXPLAIN THE SECRECY", t)
        escudo(c, cx, cy + 200, 860, rot=-2, over=seg(t, d * .5, d * .75), ghost=True)
        chip(c, "POLITICALLY SENSITIVE", cx - 420, 340, a=ap(t, d * .25), size=34, color=RED)
        chip(c, "TO BE OVERPRINTED: ANGOLA", cx + 390, 340, a=ap(t, d * .5), size=34)
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        step_head(c, cx, 5, "WALK INTO LONDON", t)
        skyline(c, W, H - 60, 21, "#141826", 1, 90, 300, lit=.15)
        person(c, lerp(cx - 700, cx + 200, seg(t, 0, d + .5)), H - 60, 360, rim=PRINT, step=t * 2.2)
        c.restore()

def sc_london(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        two(ctx, lrim=PRINT, rrim=OFF)
        label(c, "LONDON · 4 DECEMBER 1924", cx, 90, 30, seg(t, .1, 1.2))
        chip(c, "MARANG", cx - 330, 300, a=ap(t, d * .2), size=36, color=PRINT)
        chip(c, "SIR WILLIAM WATERLOW", cx + 330, 300, a=ap(t, d * .55), size=36, color=OFF)
        text(c, "The chairman himself.", cx, 190, 50, "serifb", WHITE, ap(t, d * .6))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        plate(c, cx - 260, cy + 140, 760, rot=-4, shine=seg(t, d * .4, d * .9))
        escudo(c, cx + 360, cy + 190, 600, rot=5, a=ap(t, d * .3))
        text(c, "THE PLATES WERE RIGHT THERE.", cx, 150, 72, "disp", WHITE, ap(t, d * .4))
        label(c, "THE 500 ESCUDO NOTE · VASCO DA GAMA", cx, 240, 28, seg(t, .2, 1.2))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        doc(c, cx - 480, cy + 150, 480, rot=-3, head="PRINTING ORDER", lines=("Waterlow & Sons", "6 January 1925", "500 escudo notes", "Vasco da Gama"), p=seg(t, .2, d * .3))
        label(c, "THE CONTRACT IS SIGNED", cx + 320, 140, 30, seg(t, .1, 1.0))
        counter_text(c, 200000 * eo(seg(t, d * .2, d * .45)), cx + 320, 300, 110, color=GOLD)
        text(c, "NOTES", cx + 320, 360, 36, "sansb", WHITE, ap(t, d * .3), spacing=4)
        counter_text(c, 100000000 * eo(seg(t, d * .45, d * .7)), cx + 320, 520, 90)
        text(c, "ESCUDOS FACE VALUE", cx + 320, 575, 32, "sansb", WHITE, ap(t, d * .5), spacing=4)
        chip(c, "PRINTING FEE: ABOUT £1,500", cx + 320, 720, a=ap(t, d * .78), size=40, color=PRINT)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        two_notes(c, cx, cy + 160, 700, t, glow=seg(t, d * .2, d * .4))
        q = seg(t, d * .6, d * .85)
        if q > 0:
            escudo(c, cx + 392, cy + 180, 700, rot=2.5, a=0, over=q)
            c.save(); c.translate(cx + 392, cy + 180); c.rotate(-14); text(c, "ANGOLA", 0, 0, 72, "sansb", RED, .7 * q, spacing=8); c.restore()
        text(c, "BUT THERE WAS A PROBLEM.", cx, 130, 76, "disp", WHITE, ap(t, .1))
        label(c, "THE SERIAL NUMBERS WOULD REPEAT", cx, 220, 30, seg(t, d * .15, d * .5), RED)
        label(c, "HIS ANSWER: THE OVERPRINT", cx, H - 60, 30, seg(t, d * .6, d * .9))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        A = (cx - 460, cy + 200); B = (cx + 460, cy + 140)
        pts = arc_pts(A, B, 280)
        q = seg(t, d * .1, d * .6)
        hx, hy = dashed(c, pts[:int(len(pts) * .62)], q, w=4)
        pin(c, A[0], A[1], 1.5, "LONDON", 1, color=PRINT); pin(c, B[0], B[1], 1.5, "LISBON", 1)
        envelope(c, hx, hy, 150, rot=-8, a=1 - seg(t, d * .6, d * .8))
        text(c, "?", pts[int(len(pts) * .62)][0], pts[int(len(pts) * .62)][1] + 40, 140, "disp", GOLD, ap(t, d * .65))
        text(c, "A LETTER TO CHECK.", cx, 140, 76, "disp", WHITE, ap(t, .1))
        stamp(c, "NEVER ARRIVED", cx, H - 170, 70, seg(t, d * .75, d * .75 + .3), rot=-6)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        hotel(ctx, t=t)
        label(c, "THE RITZ HOTEL · LONDON", cx, 90, 32, seg(t, .1, 1.0))
        text(c, "10 February 1925", cx, 170, 50, "serifb", WHITE, ap(t, .4))
        for k in range(3): suitcase(c, cx - 380 + k * 380, H - 150, 320, open_=seg(t, d * .35 + k * .3, d * .35 + k * .3 + .8))
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        route(ctx, seg(t, d * .2, d * .9), "LONDON", "LISBON", sp=520)
        suitcase(c, cx, H - 170, 380, tag_txt="DIPLOMATIC")
        text(c, "NO OVERPRINT.", cx, 150, 90, "disp", WHITE, ap(t, .1))
        label(c, "REAL BANKNOTES · CARRIED AS DIPLOMATIC BAGGAGE", cx, 250, 28, seg(t, d * .4, d * .9))
        c.restore()

def sc_spend(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        table_top(c, W, H, y=640)
        notes_pile_esc(c, cx, H - 170, seg(t, 0, d * .8))
        text(c, "NOW, SPEND IT.", cx, 170, 96, "disp", WHITE, ap(t, .1))
        label(c, "WITHOUT ANYONE NOTICING", cx, 270, 30, seg(t, d * .4, d * .9), GOLD)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        bank(c, cx - 480, H - 220, w=520, name="LISBON", lit=.4)
        bank(c, cx + 480, H - 220, w=520, name="PORTO", lit=.4)
        q = seg(t, d * .3, d * .6)
        escudo(c, cx, cy + 90, 380, a=1 - q * .8)
        for k in range(5):
            banknote(c, cx - 260 + k * 130, lerp(cy + 90, H - 120, eo(q)), 130, rot=-10 + k * 5, a=q, txt=str([20, 50, 10, 100, 20][k]), color="#b8c79a")
        for k, s in enumerate(["£", "$", "FR"]):
            text(c, s, cx - 200 + k * 200, 330, 80, "disp", GOLD, ap(t, d * .7 + k * .2))
        label(c, "MIDDLEMEN · ACCOUNTS · THE BLACK MARKET", cx, 110, 30, seg(t, .1, 1.4))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        tt = seg(t, d * .18, d * .45)
        escudo(c, cx, cy + 40, 760, rot=-2, tint=tt)
        lemon(c, cx - 610, cy + 260, 90, a=ap(t, .3)); lemon(c, cx - 470, cy + 330, 70, a=ap(t, .5), half=True)
        c.drawRoundRect(skia.Rect.MakeXYWH(cx + 470, cy + 190, 90, 170), 14, 14, fill("#8fa3c8", .5 * ap(t, .4)))
        text(c, "CAMPHOR", cx + 515, cy + 400, 22, "sansb", WHITE, ap(t, .4), spacing=2)
        sq = ap(t, d * .55)
        if sq > 0:
            for k in range(3): shrimp(c, cx - 300 + k * 300, cy + 360, 60, a=sq, rot=k * 20)
        text(c, "\u201cYou see what a magician I am?", cx, 140, 50, "serifb", WHITE, ap(t, d * .55))
        text(c, "I turn money into shrimps.\u201d", cx, 210, 50, "serifb", GOLD, ap(t, d * .7))
        label(c, "BY ONE ACCOUNT · CAMPHOR, WATER AND LEMON JUICE", cx, H - 50, 26, seg(t, .2, 1.4))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        doc(c, cx, cy + 150, 560, rot=-1.5, head="PUBLIC NOTICE", lines=("Banco de Portugal", "May 1925", "", "No forged notes", "are circulating."), p=seg(t, .4, d * .55), seal=True)
        label(c, "RUMOURS OF FORGERIES", cx, 90, 30, seg(t, .1, 1.0), RED)
        stamp(c, "IN A WAY, IT WAS RIGHT", cx, cy + 260, 54, seg(t, d * .8, d * .8 + .3), rot=-6, color=GOLD)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        bank(c, cx, H - 110, w=980, name="BANCO ANGOLA E METROPOLE", lit=.8)
        for k in range(6):
            q = seg(t, d * .4 + k * .25, d * .4 + k * .25 + 1.2)
            if 0 < q < 1: banknote(c, lerp(cx, cx + (k - 2.5) * 260, q), lerp(H - 200, H - 40, q), 110, rot=k * 7, a=1 - q * .5, txt="500", color=NOTE_C)
        label(c, "JUNE 1925 · A BANK OF THEIR OWN", cx, 90, 30, seg(t, .1, 1.2))
        chip(c, "CHEAP LOANS", cx, 190, a=ap(t, d * .5), size=48)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        mansion(c, cx, H - 90, w=640, lit=.7, glow=1)
        car(c, cx - 640, H - 110, 1.1, a=ap(t, d * .3))
        gem(c, cx + 560, cy - 40, 70, a=ap(t, .3), shine=.5 + .5 * math.sin(t * 3))
        gem(c, cx + 680, cy + 60, 46, a=ap(t, .5), shine=.5 + .5 * math.sin(t * 3 + 1))
        label(c, "THE PALACE OF THE GOLDEN BOY · LISBON", cx, 90, 30, seg(t, d * .3, d * .9))
        text(c, "Jewellery. Cars. Farms.", cx, 170, 50, "serifb", WHITE, ap(t, .2))
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        c.drawCircle(cx, cy + 60, 420, fill(GOLD, .14, 120))
        man(c, cx, H - 20, 1.8, rim=REIS)
        text(c, "AGE 29.", cx, 150, 96, "disp", WHITE, ap(t, .1))
        text(c, "NOT FINISHED.", cx, 260, 96, "disp", GOLD, ap(t, d * .5))
        c.restore()

def notes_pile_esc(c, x, y, p, n=16, w=300):
    rnd = random.Random(4)
    for i in range(n):
        q = seg(p, i / n * .85, i / n * .85 + .15); r = rnd.uniform(-16, 16); ox = rnd.uniform(-160, 160); oy = -i * 8
        if q > 0: escudo(c, x + ox, lerp(y - 700, y + oy, eo(q)), w, rot=lerp(r * 4, r, q), a=seg(q, 0, .3), tag_=False)

def sc_grab(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        man(c, cx - 250, H - 20, 1.6, rim=REIS)
        mx = cx + 330 + math.sin(t * .9) * 40
        magnifier(c, mx, cy - 20, 200, a=ap(t, d * .25))
        c.drawCircle(mx, cy - 20, 200, fill(RED, .12 * ap(t, d * .25)))
        text(c, "ONE FEAR:", cx, 140, 70, "disp", WHITE, ap(t, .1))
        text(c, "AN INVESTIGATION.", cx, 230, 80, "disp", RED, ap(t, d * .3))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        bank(c, cx + 260, H - 100, w=900, name="BANCO DE PORTUGAL", lit=.6)
        for k in range(5):
            q = seg(t, d * .2 + k * .3, d * .2 + k * .3 + 1.0)
            if q > 0: doc(c, lerp(cx + 260, cx - 560, eio(q)), lerp(H - 340, cy + 80 + k * 20, eio(q)), 200, rot=lerp(0, -10 + k * 5, q), head="SHARE", lines=("Banco de", "Portugal"), p=1, tag_="ILLUSTRATION", hsize=.12, lsize=.08)
        text(c, "BUY THE BANK.", cx, 150, 96, "disp", WHITE, ap(t, d * .3))
        label(c, "THEN NOBODY COULD LOOK INTO THE MONEY", cx, 250, 28, seg(t, d * .6, d * .95), GOLD)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        q = seg(t, d * .45, d * .9)
        label(c, "SHARES NEEDED FOR CONTROL · BY ONE ESTIMATE", cx, 200, 28, seg(t, .1, 1.2))
        counter_text(c, 45000, cx, 330, 100, a=ap(t, d * .15))
        c.drawRoundRect(skia.Rect.MakeXYWH(cx - 700, cy + 60, 1400, 90), 45, 45, fill("#ffffff", .1))
        c.drawRoundRect(skia.Rect.MakeXYWH(cx - 700, cy + 60, max(90, 1400 * 10 / 45 * eo(q)), 90), 45, 45, fill(GOLD, .95 * clamp(q * 5)))
        text(c, "{:,}".format(int(10000 * eo(q))), cx - 700 + 1400 * 10 / 45 * eo(q) + 30, cy + 128, 56, "disp", GOLD, clamp(q * 5), align="l")
        text(c, "BY THE AUTUMN: ABOUT 10,000", cx, cy + 300, 50, "sansb", WHITE, ap(t, d * .8), spacing=2)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        press(c, cx - 220, H - 90, w=820, t=t, run=1, out=seg(t, 0, d))
        label(c, "JULY 1925 · A SECOND ORDER", cx, 100, 32, seg(t, .1, 1.0))
        text(c, "+", cx - 330, 260, 110, "disp", GOLD, ap(t, d * .3))
        counter_text(c, 380000 * eo(seg(t, d * .3, d * .8)), cx + 60, 260, 120, color=GOLD)
        text(c, "MORE NOTES", cx, 340, 36, "sansb", WHITE, ap(t, d * .5), spacing=4)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        n = int(58 * eo(seg(t, .1, d * .5)))
        for i in range(n):
            r_, k = divmod(i, 10)
            escudo(c, cx - 760 + k * 168, H - 120 - r_ * 72, 150, rot=0, a=1, tag_=False)
        label(c, "IN ALL", cx, 80, 30, seg(t, .1, .8))
        counter_text(c, 580000 * eo(seg(t, .1, d * .5)), cx, 190, 100, color=GOLD)
        text(c, "NOTES", cx, 240, 34, "sansb", WHITE, ap(t, .4), spacing=4)
        text(c, "290,000,000 ESCUDOS", cx, 330, 64, "disp", WHITE, ap(t, d * .55))
        label(c, "CLOSE TO £3 MILLION", cx, 395, 30, seg(t, d * .7, d * .9), GOLD)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        newspaper(ctx, cx, cy + 120, 900, 700, -2, ["WHERE DOES", "THE MONEY", "COME FROM?"], "Questions about a new bank", "O SÉCULO · LISBON", hp=seg(t, .3, d * .5), circle=seg(t, d * .7, d * .95))
        label(c, "THE NEW BANK HAD MADE ENEMIES", cx, 70, 28, seg(t, .1, 1.2), RED)
        c.restore()

def sc_unravel(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        hatman(c, cx - 480, H - 30, 1.35, rim=OFF)
        man(c, cx + 480, H - 30, 1.35, rim=OFF)
        chip(c, "A MONEY CHANGER · PORTO", cx - 480, 480, a=ap(t, d * .2), size=32, color=OFF)
        chip(c, "A BANKER · LISBON", cx + 480, 480, a=ap(t, d * .35), size=32, color=OFF)
        text(c, "?", cx, cy + 180, 200, "disp", GOLD, ap(t, d * .3))
        text(c, "ACCOUNTS DIFFER.", cx, 150, 84, "disp", WHITE, ap(t, .1))
        label(c, "4 DECEMBER 1925 · THE ALARM REACHES THE BANK", cx, 250, 28, seg(t, d * .6, d * .95), RED)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        newspaper(ctx, cx - 160, cy + 110, 880, 680, -2, ["THE BANKNOTE", "SCANDAL"], "5 December 1925", "O SÉCULO · LISBON", hp=seg(t, .2, d * .4))
        pin(c, cx + 600, cy + 40, 1.5, "PORTO", seg(t, d * .5, d * .8), color=RED)
        label(c, "AND THIS IS WHERE WE CAME IN", cx, 70, 28, seg(t, d * .7, d), GOLD)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        table_top(c, W, H, y=300)
        q = seg(t, d * .45, d * .8)
        for k in range(4):
            for j in range(2):
                x = cx - 660 + k * 440; y = 520 + j * 290
                escudo(c, x, y, 380, rot=(-3 if j else 3) + k, a=ap(t, .2 + k * .2 + j * .1), serial=f"1A{'BCDF'[k]} 0{2 + k}{7 - k}1{k}", sglow=q, tag_=False)
            if q > 0: c.drawLine(cx - 660 + k * 440 + 100, 470, cx - 660 + k * 440 + 100, 760, stroke(RED, 6, eo(q)))
        label(c, "FOUR NOTES, EACH IN DUPLICATE", cx, 90, 34, seg(t, .1, 1.0), RED)
        text(c, "EIGHT NOTES IN ALL", cx, 190, 60, "disp", WHITE, ap(t, d * .55))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        two_notes(c, cx, cy + 100, 720, t, glow=.8, circ=seg(t, .3, 1.0), labs=[("FOR THE BANK", OFF), ("FOR ALVES REIS", GOLD)], lab_a=ap(t, d * .45))
        text(c, "TWO NOTES. ONE NUMBER.", cx, 150, 84, "disp", WHITE, ap(t, .1))
        label(c, "SAME PRINTER · SAME PLATES", cx, 240, 30, seg(t, d * .6, d * .9))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        bank(c, cx, 560, w=760, name="BANCO DE PORTUGAL", lit=.8)
        queue_people(c, 120, W - 120, H + 10, 8, t=t, s=1.15)
        label(c, "EVERY 500 ESCUDO NOTE CALLED IN", cx, 80, 30, seg(t, .1, 1.2), RED)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        x0 = cx - 700; full = 1100
        q1 = eo(seg(t, .2, d * .35)); q2 = eo(seg(t, d * .4, d * .9))
        label(c, "ISSUED BY THE BANK", x0, 300, 28, seg(t, .1, .8), OFF, align="l")
        c.drawRoundRect(skia.Rect.MakeXYWH(x0, 330, full * q1, 90), 20, 20, fill(OFF, .9))
        text(c, "{:,}".format(int(600000 * q1)), x0 + full * q1 + 30, 395, 56, "disp", WHITE, ap(t, .3), align="l")
        v = 715577 * q2; w2 = full * v / 600000
        label(c, "HANDED IN BY 16 DECEMBER", x0, 560, 28, seg(t, d * .35, d * .5), GOLD, align="l")
        c.drawRoundRect(skia.Rect.MakeXYWH(x0, 590, min(w2, full), 90), 20, 20, fill(GOLD, .95))
        if w2 > full: c.drawRoundRect(skia.Rect.MakeXYWH(x0 + full, 590, w2 - full, 90), 20, 20, fill(RED, .95))
        text(c, "{:,}".format(int(v)), x0 + w2 + 30, 655, 56, "disp", RED if w2 > full else WHITE, clamp(q2 * 4), align="l")
        c.drawLine(x0 + full, 300, x0 + full, 720, stroke(WHITE, 3, .5 * q1, cap=False))
        text(c, "MORE NOTES THAN IT EVER ISSUED", cx, 150, 64, "disp", WHITE, ap(t, d * .75))
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        c.drawCircle(cx, cy, 460, fill(GOLD, .1, 120))
        counter_text(c, 209718 * eo(seg(t, .1, d * .5)), cx, cy + 40, 200, color=GOLD)
        text(c, "OF THEM WERE HIS", cx, cy + 140, 50, "sansb", WHITE, ap(t, d * .3), spacing=6)
        label(c, "MORE THAN 100 MILLION ESCUDOS · SPENT IN LESS THAN A YEAR", cx, cy + 260, 28, seg(t, d * .5, d * .95))
        label(c, "THE FINAL COUNT", cx, 150, 30, seg(t, .1, .8))
        c.restore()

def sc_fall(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        liner(ctx, t, d + 2, lab="HOME FROM ANGOLA · DECEMBER 1925")
        stamp(c, "ARRESTED", cx - 200, 280, 80, seg(t, d * .3, d * .3 + .3), rot=-8)
        q = seg(t, d * .5, d * .9)
        if q > 0: dashed(c, arc_pts((cx + 120, H * .55), (W - 140, 430), 90), q, color=PRINT, w=4)
        label(c, "HENNIES · SLIPPED AWAY TO GERMANY", W - 420, 490, 24, seg(t, d * .6, d * .85), PRINT)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        notes_pile_esc(c, cx - 300, H - 160, seg(t, 0, d * .5), n=18, w=320)
        stamp(c, "SEIZED", cx - 300, cy + 140, 100, seg(t, d * .45, d * .45 + .3), rot=-10)
        bars(c, cx + 300, 330, 480, 650, n=6, color="#3a4152")
        hatman(c, cx + 540, H - 40, .95, rim=PRINT, a=ap(t, d * .5))
        chip(c, "MARANG · ARRESTED", cx + 540, 300, a=ap(t, d * .6), size=34, color=PRINT)
        label(c, "TENS OF THOUSANDS OF UNSPENT NOTES", cx, 100, 30, seg(t, .1, 1.2))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        q = seg(t, d * .4, d * .55)
        man(c, cx - 450, H - 30, 1.3, rim=OFF, a=1 - .5 * q)
        chip(c, "THE GOVERNOR · BRIEFLY ARRESTED", cx - 450, 300, a=ap(t, .3) * (1 - .5 * q), size=30, color=OFF)
        doc(c, cx + 400, cy + 160, 420, rot=3, a=ap(t, d * .4), head="STATEMENT", lines=("The bank's leaders", "knew all along."), p=seg(t, d * .45, d * .7), tag_="RECONSTRUCTION")
        stamp(c, "REJECTED", cx + 400, cy + 200, 76, seg(t, d * .82, d * .82 + .3), rot=-10)
        label(c, "FROM PRISON, REIS CLAIMED", cx + 400, 300, 26, seg(t, d * .4, d * .6), GOLD)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        bench(c, cx, H - 120, w=1300, lab="LISBON · MAY 1930")
        gavel(c, cx + 520, H - 470, 1.4, rot=-20 + 20 * eo(seg(t, d * .75, d * .8)))
        text(c, "HE PLANNED IT ALONE.", cx, 150, 84, "disp", WHITE, ap(t, d * .35))
        label(c, "HIS CONFESSION", cx, 240, 30, seg(t, d * .3, d * .6), GOLD)
        stamp(c, "20 YEARS", cx - 120, 420, 90, seg(t, d * .78, d * .78 + .3), rot=-6)
        text(c, "by most accounts", cx - 120, 520, 32, "serif", WHITE, ap(t, d * .85) * .8)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        for k in range(7): soldier(c, cx - 720 + k * 240, H - 20 + (k % 2) * 20, 1.0, rim=OFF, a=ap(t, d * .25 + k * .1))
        label(c, "28 MAY 1926 · A MILITARY COUP", cx, 90, 30, seg(t, d * .2, d * .5), RED)
        q = eo(seg(t, d * .6, d * .95))
        c.drawRoundRect(skia.Rect.MakeXYWH(cx - 700, 170, 1400 * q, 70), 35, 35, fill(RED, .85))
        text(c, "1926", cx - 700, 280, 40, "disp", WHITE, ap(t, d * .6), align="l")
        text(c, "1974", cx + 700, 280, 40, "disp", WHITE, ap(t, d * .9), align="r")
        text(c, "DICTATORSHIP", cx, 220, 40, "sansb", WHITE, clamp(q * 2) * 1, spacing=6)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        panel(c, cx, cy + 40, 1200, 400)
        text(c, "A TRIGGER,", cx, cy + 10, 100, "disp", WHITE, ap(t, d * .3))
        text(c, "NOT THE CAUSE.", cx, cy + 130, 100, "disp", GOLD, ap(t, d * .45))
        label(c, "ONE STUDY · LONDON SCHOOL OF ECONOMICS, 2004", cx, cy + 300, 24, seg(t, d * .5, d * .9))
        label(c, "STILL DEBATED", cx, 130, 32, seg(t, .1, 1.0))
        c.restore()

def sc_end(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        c.drawCircle(W * .6, 330, 46, fill("#f1e6c8", .9)); c.drawCircle(W * .6, 330, 160, fill("#f1e6c8", .08, 60))
        parliament(c, cx, H - 80, w=1400)
        label(c, "LONDON · THE HOUSE OF LORDS", cx, 90, 30, seg(t, d * .4, d * .9))
        text(c, "And the printer?", cx, 180, 56, "serifb", WHITE, ap(t, .1))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        label(c, "APRIL 1932 · THE VOTE", cx, 100, 30, seg(t, .1, 1.0))
        for k in range(5):
            q = ap(t, .3 + k * .25); colr = GOLD if k < 3 else "#4a5166"
            c.drawCircle(cx - 400 + k * 200, 300, 60 * q, fill(colr, q))
        text(c, "3 FOR THE BANK · 2 AGAINST", cx, 430, 40, "sansb", WHITE, ap(t, d * .3), spacing=3)
        counter_text(c, 610392 * eo(seg(t, d * .45, d * .85)), cx, cy + 360, 140, color=GOLD, fmt="£{:,}")
        label(c, "WATERLOW HAD TO PAY", cx, cy + 210, 30, seg(t, d * .45, d * .7), RED)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        c.drawCircle(cx, cy + 60, 380, fill(PRINT, .08, 110))
        man(c, cx, H - 20, 1.7, rim=OFF)
        chain(c, cx, H - 20, 1.7, a=ap(t, d * .45))
        chip(c, "SIR WILLIAM WATERLOW", cx, 110, a=ap(t, .1), size=40, color=PRINT)
        text(c, "Lord Mayor of London. Died 1931.", cx, 210, 48, "serifb", WHITE, ap(t, d * .55))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        q = eo(seg(t, .2, d * .3))
        c.drawRect(skia.Rect.MakeXYWH(cx - 700, 330, 460, 750), fill("#0d1018"))
        c.save(); c.clipRect(skia.Rect.MakeXYWH(cx - 700 - 460 * q, 330, 460, 750)); bars(c, cx - 700 - 460 * q, 330, 460, 750, n=5, color="#3a4152"); c.restore()
        man(c, cx + 80, H - 20, 1.55, rim="#b8a27a")
        text(c, "1945", cx - 470, 260, 80, "disp", WHITE, ap(t, .2))
        chip(c, "OFFERED A BANK JOB · TURNED IT DOWN", cx + 380, 320, a=ap(t, d * .4), size=30)
        text(c, "Died 1955 · with almost nothing", cx + 380, 440, 40, "serifb", WHITE, ap(t, d * .7) * .9)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        doc(c, cx - 440, cy + 170, 460, rot=-3, head="CONTRACT", lines=("Banco de Portugal", "backs a loan for", "Angola: £1,000,000"), p=1, seal=True)
        stamp(c, "FORGED", cx - 400, cy + 240, 80, seg(t, .2, .5), rot=-12)
        press(c, cx + 340, H - 80, w=600, t=t, run=1, out=seg(t, d * .3, d))
        text(c, "NOT ONE FORGED BANKNOTE.", cx, 140, 76, "disp", WHITE, ap(t, .1))
        text(c, "One forged contract.", cx, 230, 52, "serifb", GOLD, ap(t, d * .4))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        table_top(c, W, H, y=380)
        two_notes(c, cx, cy + 170, 700, t, glow=.6, circ=seg(t, d * .3, d * .7))
        label(c, "PORTO · 1925", cx, 100, 30, seg(t, .1, .8))
        text(c, "BOTH OF THEM REAL.", cx, 220, 84, "disp", GOLD, ap(t, d * .6))
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        c.drawCircle(cx - 250, cy + 100, 400, fill(GOLD, .1, 110))
        c.drawRoundRect(skia.Rect.MakeXYWH(cx - 700, cy - 130, 900, 500), 14, 14, fill("#ffffff", .07))
        c.drawRoundRect(skia.Rect.MakeXYWH(cx - 700, cy - 130, 900, 500), 14, 14, stroke("#c9cfdb", 4, .5))
        escudo(c, cx - 250, cy + 120, 780, rot=0)
        gavel(c, cx + 520, cy + 120, 1.6, rot=-30 + 30 * eo(seg(t, d * .35, d * .4)))
        counter_text(c, 7500 * eo(seg(t, .3, d * .4)), cx + 520, cy - 120, 100, color=GOLD, fmt="${:,}+")
        label(c, "AT AUCTION · 2016", cx + 520, cy - 230, 28, seg(t, .2, 1.0))
        text(c, "Money that was never supposed to exist.", cx, H - 60, 48, "serifb", WHITE, ap(t, d * .6))
        c.restore()

def sc_outro(ctx):
    c, cx, cy, t = ctx.c, ctx.cx, ctx.cy, ctx.t
    stamp(c, "CASE CLOSED", cx, cy - 110, 150, seg(t, .15, .45), rot=-5)
    label(c, "CASE CLOSED FILES", cx, cy + 110, 30, seg(t, .6, 1.4), GOLD)
    text(c, "New case every week. Subscribe so you don't miss it.", cx, cy + 210, 40, "serif", WHITE, ap(t, 1.1))

SCENES = {k[3:]: v for k, v in list(globals().items()) if k.startswith("sc_") and callable(v)}
HITS = [("cold", 3, 0, .34), ("cold", 3, 0, .47), ("who", 2, 0, .57), ("who", 3, 0, .84), ("trick", 1, 0, .82), ("london", 4, 0, .77),
        ("spend", 3, 0, .82), ("unravel", 2, 0, .5), ("fall", 0, 0, .32), ("fall", 1, 0, .47), ("fall", 2, 0, .84), ("fall", 3, 0, .8),
        ("end", 1, 0, .85), ("end", 4, 0, .05), ("outro", -1, .15, 0)]
SHORT_HITS = [("london", 4, 0, .77), ("unravel", 2, 0, .5)]
WARM = {}

THUMB_WORDS = [(["SAME", "NUMBER."], 150), (["NOT", "FAKE."], 190), (["2 NOTES", "1 NUMBER"], 140)]
def thumbnail(c, W, H, word):
    word, size = word
    sh = skia.GradientShader.MakeRadial(center=(W * .36, H * .52), radius=900, colors=[col("#3a3220"), col("#16141c"), col("#07080b")], positions=[0, .5, 1])
    c.drawPaint(skia.Paint(Shader=sh))
    c.drawCircle(W * .34, H * .55, 330, fill(GOLD, .22, 90))
    escudo(c, W * .30, H * .40, 640, rot=-7, sglow=1.0, tag_=False)
    escudo(c, W * .36, H * .70, 640, rot=4, sglow=1.0, circ=1.0, tag_=False)
    man(c, W * .93, H + 40, 1.15, rim=GOLD)
    for i, ln in enumerate(word):
        sz = size
        while tw(ln, "sansb", sz) > 420: sz -= 6
        big_word(c, ln, W * .73, H * .3 + i * size * 1.02, sz, "#ffd36b" if i == len(word) - 1 else "#ffffff")

# ---------------- the Short (60-100 s, 9:16) ----------------
from shorts import hook_card, cta_card
def _art(c, cx, cy, t, d):
    q = .4 * eo(seg(t, 0, .8)); c.saveLayerAlpha(None, int(255 * q)); escudo(c, cx, cy + 330, 820, rot=-5, sglow=1, tag_=False); c.restore()
SCENES["hook_a"] = hook_card(["HE NEVER FORGED", "A SINGLE NOTE.", "HE HAD REAL ONES", "PRINTED."], stamp_text="CASE 016", prop=_art, rim=GOLD)
SCENES["cta_a"] = cta_card("CASE 016 · REAL MONEY", "FULL CASE")
SHORT_HITS += [("hook_a", -1, .15, .62)]
SHORT_VIEW = {}

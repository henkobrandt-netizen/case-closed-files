from lib import *

CASSIE = "#c9a0dc"    # Cassie's rim colour (lavender)
LAW = "#8fa0c8"       # bankers, lawyers, officials
CARN = "#e8d9a8"      # Andrew Carnegie (pale gold)
CROWD = "#2b3044"
KRAFT = "#b4884e"     # brown envelope

def beat(ctx, i):
    t, a, d = ctx.ph(i)
    if a > 0: ctx.layer(a)
    return t, a, d
def xfade(c, k, draw_a, draw_b):
    if k < 1:
        c.saveLayerAlpha(None, int(255 * (1 - k))); draw_a(); c.restore()
    if k > 0:
        c.saveLayerAlpha(None, int(255 * k)); draw_b(); c.restore()
def panel(c, cx, cy, w, h, a=1.0):
    c.drawRoundRect(skia.Rect.MakeXYWH(cx - w / 2, cy - h / 2, w, h), 20, 20, fill("#0d1016", .92 * a))
    c.drawRoundRect(skia.Rect.MakeXYWH(cx - w / 2, cy - h / 2, w, h), 20, 20, stroke("#2e3446", 4, a))
def counter(c, v, x, y, size, a=1.0, color=GOLD, prefix="$", suffix=""):
    text(c, f"{prefix}{int(v):,}{suffix}", x, y, size, "disp", color, a)

# ------------------------------------------------------------------ copied from 007 (reusable)
def lady(c, x, y, s, a=1.0, rim=CASSIE, color="#07080b", plume=1.0, t=0.0):
    """Bust silhouette of a woman in a wide Belle Epoque hat with a feather plume. (x, y) = bottom centre."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    P = skia.Path(); P.moveTo(-135, 0); P.cubicTo(-135, -100, -70, -140, -30, -150); P.lineTo(-26, -180); P.lineTo(26, -180); P.lineTo(30, -150)
    P.cubicTo(70, -140, 135, -100, 135, 0); P.close()
    Hd = skia.Path(); Hd.addOval(skia.Rect.MakeLTRB(-48, -280, 48, -166))
    Hair = skia.Path(); Hair.addOval(skia.Rect.MakeLTRB(-62, -300, 62, -220))
    if rim:
        for Q in (P, Hd, Hair): c.drawPath(Q, fill(rim, a * .5, 16))
    for Q in (P, Hd, Hair): c.drawPath(Q, fill(color, a))
    c.drawOval(skia.Rect.MakeLTRB(-150, -312, 150, -262), fill(color, a))
    c.drawOval(skia.Rect.MakeLTRB(-70, -352, 70, -290), fill(color, a))
    if rim: c.drawOval(skia.Rect.MakeLTRB(-150, -312, 150, -262), stroke(rim, 3, a * .8))
    if plume > 0:
        sw = math.sin(t * 1.3) * 6
        Pl = skia.Path(); Pl.moveTo(30, -340); Pl.cubicTo(90 + sw, -430, 190 + sw, -420, 210 + sw, -360)
        Pl.cubicTo(160 + sw, -390, 100, -370, 52, -320); Pl.close()
        c.drawPath(Pl, fill(rim or "#e9dfc6", a * plume * .85))
        for k in range(6): c.drawLine(60 + k * 22, -350 - k * 6 + sw * k / 6, 80 + k * 22, -372 - k * 4 + sw * k / 6, stroke("#07080b", 2, a * plume * .4))
    if rim:
        c.drawPath(P, stroke(rim, 2.5, a * .8)); c.drawPath(Hd, stroke(rim, 2.5, a * .8))
    c.restore()

def girl(c, x, y, s, a=1.0, rim=CASSIE, color="#07080b"):
    """Bust of a young girl with her hair tied back (no hat)."""
    if a <= 0: return
    figure(c, x, y, s * .8, color=color, a=a, hat=False, rim=rim, wide=.8)
    c.save(); c.translate(x, y); c.scale(s * .8, s * .8)
    c.drawCircle(52, -236, 26, fill(color, a))
    if rim: c.drawCircle(52, -236, 26, stroke(rim, 2.5, a * .8))
    c.restore()

def tophat(c, x, y, s, a=1.0, rim=LAW):
    """Bust in a tall top hat (bankers, lawyers)."""
    figure(c, x, y, s, a=a, hat=False, rim=rim)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawOval(skia.Rect.MakeLTRB(-80, -270, 80, -248), fill("#07080b", a))
    c.drawRect(skia.Rect.MakeLTRB(-50, -372, 50, -258), fill("#07080b", a))
    if rim: c.drawRect(skia.Rect.MakeLTRB(-50, -284, 50, -270), fill(rim, a * .8)); c.drawRect(skia.Rect.MakeLTRB(-50, -372, 50, -258), stroke(rim, 2.5, a * .7))
    c.restore()

def carnegie(c, x, y, s, a=1.0, rim=CARN):
    """Silhouette of a short, bearded older man (Andrew Carnegie as a silhouette only)."""
    if a <= 0: return
    figure(c, x, y, s, a=a, hat=False, rim=rim, wide=.95)
    c.save(); c.translate(x, y); c.scale(s, s)
    B = skia.Path(); B.moveTo(-46, -212); B.cubicTo(-50, -160, -24, -126, 0, -122); B.cubicTo(24, -126, 50, -160, 46, -212)
    B.cubicTo(30, -196, 14, -200, 0, -192); B.cubicTo(-14, -200, -30, -196, -46, -212); B.close()
    c.drawPath(B, fill(rim, a * .85))
    c.drawArc(skia.Rect.MakeLTRB(-50, -296, 50, -250), 180, 180, False, stroke(rim, 9, a * .7))   # white hair
    c.restore()

def mansion(c, cx, base, w=820, a=1.0, lit=.6, glow=0.0):
    """Tall town-house facade with balconies and a stoop."""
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
            c.drawLine(wx - 8, yy + h * .15, wx + w * .1 + 8, yy + h * .15, stroke("#0e1016", 6, a))
    c.drawRect(skia.Rect.MakeXYWH(cx - w * .08, base - h * .2, w * .16, h * .2), fill("#140f0b", a))
    c.drawArc(skia.Rect.MakeXYWH(cx - w * .08, base - h * .2 - w * .08, w * .16, w * .16), 180, 180, True, fill("#140f0b", a))
    for k in range(3): c.drawRect(skia.Rect.MakeXYWH(cx - w * .14 + k * 8, base - 18 * (k + 1) + 18, w * .28 - k * 16, 18), fill("#3a3f4e", a))

def bank(c, cx, base, w=820, a=1.0, name="BANK", crack=0.0, lit=0.0):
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
    if crack > 0:
        u = w / 820; P = skia.Path(); P.moveTo(cx + 40 * u, base - h - w * .18)
        pts = [(cx + 10 * u, base - h), (cx + 60 * u, base - h * .7), (cx - 20 * u, base - h * .45), (cx + 30 * u, base - h * .2), (cx - 10 * u, base)]
        for px, py in pts[:int(len(pts) * crack + .999)]: P.lineTo(px, py)
        c.drawPath(P, stroke(RED, 7 * u, a))

def bench(c, cx, base, w=1400, a=1.0, lab="U.S. COURT"):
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

def necklace(c, x, y, r, a=1.0, color="#f4efe4", n=21):
    for k in range(n):
        an = math.pi * (.08 + .84 * k / (n - 1)); c.drawCircle(x + math.cos(an) * r, y + math.sin(an) * r * .8, r * .065, fill(color, a))
        c.drawCircle(x + math.cos(an) * r - r * .02, y + math.sin(an) * r * .8 - r * .02, r * .02, fill("#ffffff", a * .8))

def piano(c, x, y, w, a=1.0):
    h = w * .6
    c.drawRect(skia.Rect.MakeXYWH(x - w / 2, y - h, w, h * .72), fill("#0d0f15", a))
    c.drawRect(skia.Rect.MakeXYWH(x - w / 2, y - h, w, h * .72), stroke(GOLD, max(1.5, w * .008), a * .6))
    c.drawRect(skia.Rect.MakeXYWH(x - w / 2, y - h * .3, w, h * .08), fill("#f4efe4", a))
    for k in range(22): c.drawLine(x - w / 2 + k * w / 22, y - h * .3, x - w / 2 + k * w / 22, y - h * .22, stroke("#0d0f15", 2, a))
    for k in range(22):
        if k % 7 not in (2, 6): c.drawRect(skia.Rect.MakeXYWH(x - w / 2 + k * w / 22 + w / 34, y - h * .3, w / 44, h * .05), fill("#0d0f15", a))
    for lx in (x - w * .45, x + w * .42): c.drawRect(skia.Rect.MakeXYWH(lx, y - h * .22, w * .04, h * .22), fill("#0d0f15", a))

# ------------------------------------------------------------------ new pieces (reusable)
def scribble(c, x, y, w, a=1.0, color="#1f2a5a", seed=1, size=1.0):
    """An illegible handwritten signature line, starting at (x, y), width w."""
    rnd = random.Random(seed); P = skia.Path(); P.moveTo(x, y); n = 14
    for k in range(1, n + 1):
        xx = x + w * k / n; yy = y + rnd.uniform(-18, 14) * size
        P.quadTo(xx - w / n * .5, y + rnd.uniform(-28, 22) * size, xx, yy)
    c.drawPath(P, stroke(color, 2.6 * size, a))
    c.drawLine(x + w * .05, y + 20 * size, x + w * .9, y + 14 * size, stroke(color, 2 * size, a * .8))

def brown_envelope(c, x, y, w, rot=0, a=1.0, seal=1.0, open_=0.0, glow=0.0, papers=0.0, label=None, t=0.0):
    """Big brown kraft envelope with a red wax seal. open_ lifts the flap (and breaks the seal),
    papers 0..1 slides documents out of the top."""
    if a <= 0: return
    h = w * .7
    c.save(); c.translate(x, y); c.rotate(rot)
    if glow: c.drawCircle(0, 0, w * .75, fill("#ffcf7a", .16 * glow * a, w * .18))
    c.drawRect(skia.Rect.MakeXYWH(-w / 2 + 10, -h / 2 + 16, w, h), fill("#000000", .5 * a, 16))
    if papers > 0:
        for k in range(3):
            q = eo(seg(papers, k * .2, .6 + k * .2)); py = -h / 2 + h * .2 - q * h * (.55 + k * .12)
            c.save(); c.rotate(-5 + k * 5)
            c.drawRect(skia.Rect.MakeXYWH(-w * .4 + k * w * .04, py, w * .74, h * .8), fill(("#efe6cc", "#e3d6b2", "#f4ecd6")[k], a))
            for j in range(5): c.drawLine(-w * .34 + k * w * .04, py + h * (.12 + j * .1), w * .26 + k * w * .04, py + h * (.12 + j * .1), stroke("#8a7c62", 2, a * .6))
            c.restore()
    sh = skia.GradientShader.MakeLinear(points=[(0, -h / 2), (0, h / 2)], colors=[col("#c49a5e", a), col("#9c7240", a)])
    c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), skia.Paint(Shader=sh, AntiAlias=True))
    c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), stroke("#6e4e26", max(1.5, w * .006), a))
    # bottom folds
    P = skia.Path(); P.moveTo(-w / 2, h / 2); P.lineTo(0, h * .02); P.lineTo(w / 2, h / 2)
    c.drawPath(P, stroke("#7a5a2e", max(1.5, w * .006), a * .7))
    # flap
    fo = eo(open_); fy = lerp(h * .18, -h * .9, fo)
    P = skia.Path(); P.moveTo(-w / 2, -h / 2); P.lineTo(0, fy); P.lineTo(w / 2, -h / 2); P.close()
    c.drawPath(P, fill("#b48a50" if fo < .5 else "#8a6436", a)); c.drawPath(P, stroke("#6e4e26", max(1.5, w * .006), a))
    if label: text(c, label, 0, h * .3, w * .06, "typeb", "#3a2612", a * .85)
    if seal > 0:
        sy = lerp(h * .16, -h * .86, fo); br = seg(open_, .05, .3)
        r = w * .075 * back(clamp(seal))
        for side in ((-1, 1) if br > 0 else (0,)):
            c.save(); c.translate(side * br * w * .05, side * br * w * .02)
            c.drawCircle(0, sy, r, fill("#8e1f18", a)); c.drawCircle(0, sy, r, stroke("#c0392b", max(1.5, w * .006), a))
            c.drawCircle(0, sy, r * .5, stroke("#e0675a", max(1, w * .004), a * .8))
            c.restore()
    c.restore()

def promissory_note(c, x, y, w, rot=0, a=1.0, amount="$2,000,000", sig=1.0, circle=0.0, to="Mrs. C. L. Chadwick", by="Andrew Carnegie", city="New York"):
    """Promissory note 'signed' Andrew Carnegie (RECONSTRUCTION; the signature is an illegible scribble)."""
    h = w * .5; card(c, x, y, w, h, rot=rot, a=a, color="#f2ead2", r=3)
    c.drawRect(skia.Rect.MakeXYWH(w * .025, w * .025, w * .95, h - w * .05), stroke("#5a4320", max(1.5, w * .004), a, cap=False))
    text(c, "PROMISSORY NOTE", w / 2, h * .17, w * .045, "serifb", "#2a2216", a, spacing=w * .006)
    text(c, city + ",  ________  19__", w * .94, h * .3, w * .026, "serif", "#3a3020", a, align="r")
    text(c, "I promise to pay to the order of " + to, w * .07, h * .46, w * .03, "serif", "#2a2216", a, align="l")
    text(c, amount, w * .5, h * .66, w * .085, "disp", "#2a2216", a)
    if sig > 0:
        c.save(); c.clipRect(skia.Rect.MakeXYWH(w * .5, h * .7, w * .45 * eo(sig), h * .25))
        scribble(c, w * .55, h * .84, w * .36, a=a, seed=7, size=w / 900)
        c.restore()
        text(c, by, w * .73, h * .95, w * .022, "sansb", "#5a4d38", a * seg(sig, .7, 1), spacing=2)
    if circle > 0:
        for (ex, ey) in ((w * .3, h * .46), (w * .7, h * .84)):
            P = skia.Path(); P.addOval(skia.Rect.MakeXYWH(ex - w * .12, ey - h * .1, w * .24, h * .16))
            pm = skia.PathMeasure(P, False); sg = skia.Path(); pm.getSegment(0, pm.getLength() * eo(circle), sg, True)
            c.drawPath(sg, stroke(RED, max(3, w * .006), a))
    text(c, "RECONSTRUCTION", w * .04, h - w * .012, max(10, w * .016), "sansb", "#8c7d60", a, align="l", spacing=2)
    c.restore()

def receipt(c, x, y, w, rot=0, a=1.0, p=1.0, amount="$5,000,000", sig=1.0):
    """Bank receipt for a sealed envelope (RECONSTRUCTION)."""
    h = w * .62; card(c, x, y, w, h, rot=rot, a=a, color="#eef0e6", r=3)
    text(c, "WADE PARK BANKING CO.", w / 2, h * .14, w * .05, "serifb", "#1d2a22", a, spacing=w * .004)
    text(c, "CLEVELAND, OHIO", w / 2, h * .22, w * .026, "sans", "#4a5a50", a, spacing=4)
    c.drawLine(w * .06, h * .27, w * .94, h * .27, stroke("#1d2a22", 2, a))
    lines = ["RECEIVED of Mrs. C. L. Chadwick", "one sealed envelope, said to contain", "securities to the value of"]
    for i, l in enumerate(lines): typed(c, l, w * .07, h * (.38 + i * .1), w * .034, clamp(p * 4 - i), "type", "#1d1a14", a)
    if p > .75: text(c, amount, w / 2, h * .76, w * .09, "disp", "#1d2a22", a * seg(p, .75, .9))
    if sig > 0:
        c.save(); c.clipRect(skia.Rect.MakeXYWH(w * .55, h * .78, w * .4 * eo(sig), h * .2)); scribble(c, w * .6, h * .88, w * .3, a=a, seed=3, size=w / 1100); c.restore()
        text(c, "Treasurer", w * .75, h * .96, w * .022, "sansb", "#4a5a50", a * seg(sig, .6, 1))
    text(c, "RECONSTRUCTION", w * .04, h - w * .015, max(10, w * .016), "sansb", "#8c7d60", a, align="l", spacing=2)
    c.restore()

def calling_card(c, x, y, w, rot=0, a=1.0, p=1.0):
    h = w * .56; card(c, x, y, w, h, rot=rot, a=a, color="#f6f1e4", r=4)
    c.drawRect(skia.Rect.MakeXYWH(w * .04, w * .04, w * .92, h - w * .08), stroke(GOLD, max(1.5, w * .005), a, cap=False))
    text(c, "Miss Bigley", w / 2, h * .45, w * .1, "serifb", "#1d1a14", a * seg(p, 0, .4))
    text(c, "Heiress to $15,000", w / 2, h * .68, w * .062, "serif", "#5a3a22", a * seg(p, .35, .8))
    text(c, "ILLUSTRATION", w * .05, h - w * .025, max(10, w * .02), "sansb", "#8c7d60", a, align="l", spacing=2)
    c.restore()

def bank_book(c, x, y, w, rot=0, a=1.0, name="CITIZENS NATIONAL BANK"):
    h = w * 1.3; c.save(); c.translate(x, y); c.rotate(rot)
    c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2 + 6, -h / 2 + 10, w, h), 6, 6, fill("#000000", .5 * a, 10))
    c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), 6, 6, fill("#3a2a4a", a))
    c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2 + w * .08, -h / 2 + w * .08, w * .84, h - w * .16), 4, 4, stroke(GOLD, max(1.5, w * .02), a * .8))
    text(c, "PASS BOOK", 0, -h * .18, w * .13, "serifb", GOLD, a, spacing=w * .01)
    sz = w * .08
    while tw(name, "sansb", sz) > w * .8: sz -= 1
    text(c, name, 0, h * .02, sz, "sansb", "#e9d29a", a)
    text(c, "OBERLIN, OHIO", 0, h * .14, w * .07, "sans", "#e9d29a", a * .8)
    c.restore()

def notice(c, x, y, w, a=1.0, p=1.0):
    """Paper notice nailed to a door."""
    h = w * .72; card(c, x, y, w, h, rot=1.5, a=a, color="#f1ead6", r=2)
    text(c, "NOTICE", w / 2, h * .2, w * .1, "serifb", "#1d1a14", a, spacing=w * .01)
    ls = ["THIS BANK IS IN THE", "CHARGE OF THE NATIONAL", "BANK EXAMINER"]
    for i, l in enumerate(ls): typed(c, l, w / 2, h * (.42 + i * .14), w * .062, clamp(p * 3 - i), "typeb", "#1d1a14", a, align="c")
    for nx in (w * .06, w * .94): c.drawCircle(nx, h * .06, w * .012, fill("#5a5a5a", a))
    text(c, "ILLUSTRATION", w * .05, h - w * .025, max(10, w * .02), "sansb", "#8c7d60", a, align="l", spacing=2)
    c.restore()

def carriage(c, x, y, s=1.0, a=1.0, t=0.0, lit=.7, horse=True, move=1.0):
    """Closed horse-drawn carriage in silhouette, heading right; (x, y) = road level under the cab."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    col_ = "#07080b"
    for wx, r in ((-120, 70), (110, 56)):
        c.drawCircle(wx, -r, r, stroke("#2c3142", 8, a)); c.drawCircle(wx, -r, 10, fill("#2c3142", a))
        for k in range(8):
            an = t * 5 * move + k * math.pi / 4
            c.drawLine(wx, -r, wx + math.cos(an) * r, -r + math.sin(an) * r, stroke("#2c3142", 3, a))
    P = skia.Path(); P.moveTo(-200, -100); P.lineTo(170, -100); P.lineTo(190, -260); P.cubicTo(160, -320, -180, -320, -210, -260); P.close()
    c.drawPath(P, fill(col_, a)); c.drawPath(P, stroke(GOLD, 3, a * .7))
    c.drawRect(skia.Rect.MakeXYWH(-120, -260, 150, 110), fill("#ffcf7a", a * lit)); c.drawRect(skia.Rect.MakeXYWH(-120, -260, 150, 110), stroke("#2c3142", 6, a, cap=False))
    c.drawLine(-45, -260, -45, -150, stroke("#2c3142", 5, a))
    c.drawLine(80, -230, 80, -140, stroke(GOLD, 3, a * .6))
    c.drawRect(skia.Rect.MakeXYWH(-230, -330, 460, 14), fill(col_, a))
    if horse:
        bob = math.sin(t * 9 * move) * 4
        c.drawLine(170, -130, 300, -150, stroke("#2c3142", 6, a))
        B = skia.Path(); B.addOval(skia.Rect.MakeLTRB(290, -250 + bob, 520, -150 + bob)); c.drawPath(B, fill(col_, a))
        N = skia.Path(); N.moveTo(480, -230 + bob); N.lineTo(560, -330 + bob); N.lineTo(610, -310 + bob); N.lineTo(530, -200 + bob); N.close(); c.drawPath(N, fill(col_, a))
        Hh = skia.Path(); Hh.moveTo(545, -345 + bob); Hh.lineTo(600, -330 + bob); Hh.lineTo(665, -270 + bob); Hh.lineTo(645, -252 + bob); Hh.lineTo(575, -292 + bob); Hh.close(); c.drawPath(Hh, fill(col_, a))
        E = skia.Path(); E.moveTo(560, -340 + bob); E.lineTo(566, -372 + bob); E.lineTo(580, -338 + bob); E.close(); c.drawPath(E, fill(col_, a))
        for k, lx in enumerate((310, 350, 460, 500)):
            sw = math.sin(t * 9 * move + k * 1.7) * 22 * move
            c.drawLine(lx, -170 + bob, lx + sw, 0, stroke(col_, 13, a))
        c.drawLine(300, -220 + bob, 270, -120, stroke(col_, 10, a))
        for Q in (B, N, Hh): c.drawPath(Q, stroke(GOLD, 2.5, a * .5))
    c.restore()

def crystal_ball(c, x, y, r, a=1.0, t=0.0):
    c.drawCircle(x, y, r * 1.5, fill("#9fb7ff", .12 * a, r * .6))
    sh = skia.GradientShader.MakeRadial(center=(x - r * .3, y - r * .35), radius=r * 1.3, colors=[col("#d9e4ff", a * .9), col("#5a6aa8", a * .7), col("#1a1f3a", a)])
    c.drawCircle(x, y, r, skia.Paint(Shader=sh, AntiAlias=True))
    for k in range(3):
        an = t * .8 + k * 2.1; c.drawCircle(x + math.cos(an) * r * .4, y + math.sin(an * 1.3) * r * .3, r * .12, fill("#ffffff", .25 * a, r * .08))
    P = skia.Path(); P.moveTo(x - r * .7, y + r * .95); P.lineTo(x + r * .7, y + r * .95); P.lineTo(x + r * .9, y + r * 1.3); P.lineTo(x - r * .9, y + r * 1.3); P.close()
    c.drawPath(P, fill("#3a2a1a", a)); c.drawPath(P, stroke(GOLD, max(2, r * .03), a))

def bars(c, W, H, a=1.0, n=9, color="#2a2e3a", x0=0):
    for i in range(n): c.drawRect(skia.Rect.MakeXYWH(x0 + (i + .5) * W / n - 14, 0, 28, H), fill(color, a))
    c.drawRect(skia.Rect.MakeXYWH(x0, H * .18, W, 22), fill(color, a)); c.drawRect(skia.Rect.MakeXYWH(x0, H * .8, W, 22), fill(color, a))

def doc(c, x, y, w, rot=0, a=1.0, head="PAROLE", lines=(), p=1.0, sig=1.0, signer="", tag="RECONSTRUCTION", seal=False):
    """Generic paper document with a heading, typed lines and a scribbled signature."""
    h = w * 1.2; card(c, x, y, w, h, rot=rot, a=a, color="#efe6cc", r=3)
    text(c, head, w / 2, h * .12, w * .075, "serifb", "#2a2216", a, spacing=w * .006)
    c.drawLine(w * .1, h * .16, w * .9, h * .16, stroke("#5a4320", 2, a))
    for i, l in enumerate(lines): typed(c, l, w * .1, h * (.27 + i * .08), w * .042, clamp(p * len(lines) - i), "type", "#1d1a14", a)
    if sig > 0:
        c.save(); c.clipRect(skia.Rect.MakeXYWH(w * .45, h * .7, w * .5 * eo(sig), h * .2)); scribble(c, w * .5, h * .8, w * .38, a=a, seed=11, size=w / 700); c.restore()
        if signer: text(c, signer, w * .7, h * .88, w * .036, "sansb", "#5a4d38", a * seg(sig, .6, 1))
    if seal: c.drawCircle(w * .2, h * .82, w * .07, fill("#8e1f18", .85 * a))
    if tag: text(c, tag, w * .06, h - w * .03, max(10, w * .022), "sansb", "#8c7d60", a, align="l", spacing=2)
    c.restore()

def certificate(c, x, y, w, rot=0, a=1.0, title="BOND", sub="", amount="", icon="fish"):
    """Small company certificate with an icon (ILLUSTRATION)."""
    h = w * .66; card(c, x, y, w, h, rot=rot, a=a, color="#e7e0c8", r=3)
    c.drawRect(skia.Rect.MakeXYWH(w * .03, w * .03, w * .94, h - w * .06), stroke("#3a5a4a", max(1.5, w * .008), a, cap=False))
    sz = w * .07
    while tw(title, "serifb", sz) > w * .8: sz -= 1
    text(c, title, w / 2, h * .2, sz, "serifb", "#1d2a22", a)
    if sub: text(c, sub, w / 2, h * .3, w * .035, "sans", "#4a5a50", a, spacing=3)
    ix, iy, s = w * .3, h * .6, w / 400
    if icon == "fish":
        F = skia.Path(); F.addOval(skia.Rect.MakeXYWH(ix - 60 * s, iy - 26 * s, 110 * s, 52 * s)); c.drawPath(F, fill("#3a5a4a", a))
        T = skia.Path(); T.moveTo(ix + 40 * s, iy); T.lineTo(ix + 80 * s, iy - 28 * s); T.lineTo(ix + 80 * s, iy + 28 * s); T.close(); c.drawPath(T, fill("#3a5a4a", a))
        c.drawCircle(ix - 36 * s, iy - 6 * s, 5 * s, fill("#e7e0c8", a))
    else:
        c.drawLine(ix, iy - 60 * s, ix, iy + 50 * s, stroke("#3a5a4a", 8 * s, a)); c.drawLine(ix - 40 * s, iy - 40 * s, ix + 40 * s, iy - 40 * s, stroke("#3a5a4a", 6 * s, a))
        for k in (-1, 1): c.drawLine(ix + k * 40 * s, iy - 40 * s, ix + k * 120 * s, iy - 20 * s, stroke("#3a5a4a", 2.5 * s, a))
    if amount: text(c, amount, w * .66, h * .66, w * .09, "disp", "#1d2a22", a)
    text(c, "ILLUSTRATION", w * .05, h - w * .025, max(10, w * .02), "sansb", "#8c7d60", a, align="l", spacing=2)
    c.restore()

def pipe_organ(c, x, y, w, a=1.0, glow=0.0):
    """Pipe organ: a row of gold pipes over a dark console; (x, y) = bottom centre."""
    if glow: c.drawCircle(x, y - w * .5, w * .7, fill("#ffcf7a", .1 * glow * a, w * .2))
    n = 13
    for k in range(n):
        f = abs(k - (n - 1) / 2) / ((n - 1) / 2); ph = w * (.95 - .45 * f); px = x - w / 2 + k * w / n + w / n * .15; pw = w / n * .7
        sh = skia.GradientShader.MakeLinear(points=[(px, 0), (px + pw, 0)], colors=[col("#8a6a34", a), col("#f0d590", a), col("#8a6a34", a)])
        c.drawRect(skia.Rect.MakeXYWH(px, y - w * .3 - ph, pw, ph), skia.Paint(Shader=sh, AntiAlias=True))
        c.drawRect(skia.Rect.MakeXYWH(px + pw * .2, y - w * .3 - ph * .2, pw * .6, pw * .25), fill("#2a1e10", a))
    c.drawRect(skia.Rect.MakeXYWH(x - w * .55, y - w * .32, w * 1.1, w * .32), fill("#2a1c12", a))
    c.drawRect(skia.Rect.MakeXYWH(x - w * .55, y - w * .32, w * 1.1, w * .32), stroke(GOLD, 3, a * .6))
    c.drawRect(skia.Rect.MakeXYWH(x - w * .35, y - w * .22, w * .7, w * .05), fill("#f4efe4", a))

def money_belt(c, x, y, w, a=1.0, p=1.0):
    """Cloth money belt with pockets, notes peeking out."""
    h = w * .16
    c.save(); c.translate(x, y)
    c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2 + 6, -h / 2 + 10, w, h), h / 3, h / 3, fill("#000000", .5 * a, 10))
    for k in range(4):
        bx = -w * .36 + k * w * .24; q = eo(seg(p, k * .15, .5 + k * .15))
        banknote(c, bx, -h * .5 - q * h * .5, w * .2, rot=-4 + k * 3, a=a * q, txt="100")
    c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), h / 3, h / 3, fill("#6a5a44", a))
    for k in range(4): c.drawRoundRect(skia.Rect.MakeXYWH(-w * .46 + k * w * .24, -h * .4, w * .2, h * .8), 8, 8, stroke("#3a3022", 4, a))
    c.drawRect(skia.Rect.MakeXYWH(w * .46, -h * .3, w * .06, h * .6), fill(GOLD, a))
    c.restore()

def library(c, cx, base, w=900, a=1.0, p=1.0, color=GOLD):
    """Gold-outline college library with a dome and columns, drawing itself in (p)."""
    if a <= 0: return
    st = stroke(color, 4, a * .9); gl = fill(color, .05 * a, 30); h = w * .4
    c.save(); c.clipRect(skia.Rect.MakeLTRB(cx - w, base - w * .8 * eo(p) - 10, cx + w, base + 4))
    c.drawRect(skia.Rect.MakeXYWH(cx - w / 2, base - h, w, h), gl); c.drawRect(skia.Rect.MakeXYWH(cx - w / 2, base - h, w, h), st)
    P = skia.Path(); P.moveTo(cx - w * .2, base - h); P.lineTo(cx, base - h - w * .12); P.lineTo(cx + w * .2, base - h); c.drawPath(P, st)
    for k in range(6): c.drawLine(cx - w * .17 + k * w * .068, base - h + 20, cx - w * .17 + k * w * .068, base - 10, st)
    for k in range(4):
        for sx in (-1, 1): c.drawRect(skia.Rect.MakeXYWH(cx + sx * (w * .26 + k * w * .055) - 14, base - h * .7, 28, h * .34), st)
    c.drawLine(cx - w * .7, base, cx + w * .7, base, st)
    c.restore()

def us_map(ctx, a=1.0):
    """Stylised north-east US: graticule + the Great Lakes as soft shapes; cities are pinned by the scene."""
    c = ctx.c; cx, cy = ctx.cx, ctx.cy
    for i in range(-7, 8): c.drawLine(cx + i * 140, 60, cx + i * 140 + 60, ctx.H - 60, stroke("#ffffff", 1, .05 * a, cap=False))
    for j in range(-4, 5): c.drawLine(80, cy + j * 120, ctx.W - 80, cy + j * 120 - 40, stroke("#ffffff", 1, .05 * a, cap=False))
    for pts in (((-760, -330), (-520, -380), (-420, -300), (-560, -240), (-740, -260)),          # Lake Michigan-ish
                ((-420, -160), (-120, -230), (60, -180), (-200, -110), (-400, -110)),            # Lake Erie
                ((60, -330), (330, -350), (360, -290), (120, -270))):                            # Lake Ontario
        P = skia.Path(); P.moveTo(cx + pts[0][0], cy + pts[0][1])
        for px, py in pts[1:]: P.lineTo(cx + px, cy + py)
        P.close(); c.drawPath(P, fill("#1b2436", a)); c.drawPath(P, stroke("#2e3a52", 3, a))
    P = skia.Path(); P.moveTo(cx + 700, cy - 420); P.cubicTo(cx + 640, cy - 100, cx + 760, cy + 140, cx + 620, cy + 460)
    c.drawPath(P, stroke("#2e3a52", 6, a)); text(c, "ATLANTIC", cx + 800, cy + 200, 22, "sansb", "#2e3a52", a, spacing=6)

CITY = {"CLEVELAND": (-250, -60), "OBERLIN": (-360, -10), "NEW YORK": (560, 160), "BOSTON": (720, -170), "PITTSBURGH": (-40, 180), "ONTARIO": (-120, -330)}
def cpos(ctx, k): return ctx.cx + CITY[k][0], ctx.cy + CITY[k][1]

def nametag(c, s, x, y, size, a=1.0, rot=0, color=PAPER, ink=INK, strike=0.0):
    w = tw(s, "typeb", size) + size * 1.2; h = size * 1.7
    c.save(); c.translate(x, y); c.rotate(rot)
    c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2 + 5, -h / 2 + 8, w, h), 6, 6, fill("#000000", .45 * a, 8))
    c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), 6, 6, fill(color, a))
    text(c, s, 0, size * .35, size, "typeb", ink, a)
    if strike > 0: c.drawLine(-w / 2 + 10, 0, -w / 2 + 10 + (w - 20) * eo(strike), 0, stroke(RED, size * .14, a))
    c.restore()

def calendar_years(c, x, y, years, p, a=1.0, size=120):
    """Years flipping by; p 0..1 picks the current one."""
    i = min(len(years) - 1, int(p * len(years)))
    panel(c, x, y - size * .35, size * 3.2, size * 1.6, a)
    text(c, years[i], x, y + size * .1, size, "disp", GOLD, a)

def magnifier(c, x, y, r, a=1.0):
    c.drawCircle(x, y, r, fill("#ffffff", .06 * a)); c.drawCircle(x, y, r, stroke("#c9cfdb", r * .1, a))
    c.drawLine(x + r * .72, y + r * .72, x + r * 1.5, y + r * 1.5, stroke("#6b4a2b", r * .18, a))

# ------------------------------------------------------------------ cold open
def depositors(ctx, t, a=1.0, move=1.0, n=11):
    c, W, H, cx = ctx.c, ctx.W, ctx.H, ctx.cx
    c.drawRect(skia.Rect.MakeLTRB(0, H * .86, W, H), fill("#11141c", a))
    queue(c, cx + 120, W + 200, H * .93, n, h=300, a=a, t=t, rim=CROWD, move=-(1 - eo(seg(t, 0, 3))) * 300 * move, papers=1)

def sc_cold(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        skyline(c, W, H * .86, 5, "#141722", 1, 40, 120)
        bank(c, cx - 380, H * .86, 900, name="CITIZENS NATIONAL BANK", lit=.5)
        depositors(ctx, t)
        label(c, "SATURDAY 26 NOVEMBER 1904 · OBERLIN, OHIO", cx, 70, 28, seg(t, .2, 1.8))
        text(c, "a small college town", cx + 500, 160, 40, "serifb", GOLD, ap(t, d * .45))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        queue(c, cx - 760, cx + 760, H * 1.02, 7, h=700, rim=CROWD, papers=0)
        bank_book(c, cx, cy - 40, 250, rot=-6, a=ap(t, .2))
        label(c, "DEPOSITORS", cx, 80, 30, seg(t, .1, 1.1))
        panel(c, cx, H - 150, 1240, 150, ap(t, d * .45))
        text(c, "THE RUMOUR: one woman from Cleveland", cx, H - 165, 46, "serifb", WHITE, ap(t, d * .45))
        text(c, "has borrowed heavily from this bank", cx, H - 105, 46, "serifb", GOLD, ap(t, d * .55))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        c.drawRect(skia.Rect.MakeXYWH(cx - 420, 120, 840, 960), fill("#2b2218"))
        c.drawRect(skia.Rect.MakeXYWH(cx - 360, 180, 720, 900), fill("#1d1610"))
        for k in range(2): c.drawRect(skia.Rect.MakeXYWH(cx - 330 + k * 340, 210, 320, 360), fill("#2a3242", .9))
        notice(c, cx, cy + 50, 560, a=ap(t, d * .15), p=seg(t, d * .25, d * .8))
        label(c, "MONDAY 28 NOVEMBER", cx, 70, 30, seg(t, .1, 1.1), RED)
        stamp(c, "CLOSED", cx + 540, cy - 200, 90, seg(t, d * .8, d * .8 + .35), rot=-8)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        k = seg(t, d * .45, d * .52)
        def A():
            label(c, "ONE WOMAN'S LOANS vs THE BANK'S CAPITAL", cx, 80, 28, seg(t, .1, 1.2))
            bar(c, cx - 700, cy - 120, 1400, 90, .25 * eo(seg(t, .2, .8)), "#7a8aa8")
            text(c, "CAPITAL  $60,000", cx - 700, cy - 150, 38, "sansb", WHITE, ap(t, .3), align="l")
            bar(c, cx - 700, cy + 110, 1400, 90, eo(seg(t, .8, d * .4)), RED)
            text(c, "LENT TO HER  $240,000", cx - 700, cy + 80, 38, "sansb", WHITE, ap(t, .8), align="l")
            text(c, "×4", cx + 560, cy + 340, 120, "disp", RED, ap(t, d * .3))
        def B():
            c.drawCircle(cx, cy + 30, 460, fill("#ffcf7a", .06, 120))
            brown_envelope(c, cx, cy + 90, 640, rot=-3, glow=.6 + .4 * math.sin(t * 2))
            text(c, "WHAT WAS INSIDE?", cx, 150, 90, "disp", WHITE, ap(t, d * .55))
            text(c, "for years, no banker ever opened it", cx, H - 50, 42, "serifb", GOLD, ap(t, d * .75))
        xfade(c, k, A, B)
        c.restore()

def sc_title(ctx):
    c, cx, cy, t = ctx.c, ctx.cx, ctx.cy, ctx.t
    c.drawCircle(cx, cy - 20, 420, fill("#ffcf7a", .05, 120))
    brown_envelope(c, cx, cy - 250, 200, a=ap(t, .1, .6), rot=-4)
    label(c, "CASE CLOSED FILES  ·  NO. 010", cx, cy - 110, 26, seg(t, .1, .7))
    text(c, "CARNEGIE'S", cx, cy + 30 + (1 - ap(t, .2, .6)) * 30, 120, "disp", WHITE, ap(t, .2, .6), spacing=4)
    text(c, "DAUGHTER", cx, cy + 170 + (1 - ap(t, .5, .6)) * 30, 140, "disp", GOLD, ap(t, .5, .6), spacing=8)
    text(c, "A true story · Ohio, 1902–1907", cx, cy + 260, 34, "serif", WHITE, ap(t, 1.0) * .8)

# ------------------------------------------------------------------ the girl
def farm(ctx, a=1.0):
    c, W, H, cx = ctx.c, ctx.W, ctx.H, ctx.cx
    c.drawRect(skia.Rect.MakeLTRB(0, H * .72, W, H), fill("#141a14", a))
    for k in range(9): c.drawLine(0, H * .72 + k * 34, W, H * .72 + k * 40 - 60, stroke("#2a3a26", 3, .6 * a))
    hx = cx + 560
    c.drawRect(skia.Rect.MakeXYWH(hx - 160, H * .72 - 200, 320, 200), fill("#3a2a1e", a))
    P = skia.Path(); P.moveTo(hx - 190, H * .72 - 200); P.lineTo(hx, H * .72 - 330); P.lineTo(hx + 190, H * .72 - 200); P.close(); c.drawPath(P, fill("#6a3424", a))
    c.drawRect(skia.Rect.MakeXYWH(hx - 30, H * .72 - 110, 60, 110), fill("#1a120c", a))
    for k in range(5): tree(c, cx - 820 + k * 130, H * .72, .8 + (k % 2) * .25, a=a, seed=k)

def sc_girl(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        farm(ctx)
        text(c, "MORE THAN 40 YEARS EARLIER", cx, 170, 60, "disp", WHITE, ap(t, .2))
        label(c, "A FARM IN ONTARIO, CANADA", cx, 250, 28, seg(t, .5, 1.6))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, H * .84, W, H), fill("#101218"))
        for k in range(24): c.drawRect(skia.Rect.MakeXYWH(k * 90 - 20, H * .86, 50, 16), fill("#3a2a1e"))
        c.drawLine(0, H * .855, W, H * .855, stroke("#5a6070", 5, cap=False)); c.drawLine(0, H * .9, W, H * .9, stroke("#5a6070", 5, cap=False))
        girl(c, cx - 520, H * .84, 1.6, a=ap(t, .1))
        panel(c, cx + 330, cy - 120, 900, 170, ap(t, .3))
        text(c, "ELIZABETH BIGLEY", cx + 330, cy - 90, 72, "serifb", CASSIE, ap(t, .35))
        chip(c, "BORN 1857, BY MOST ACCOUNTS", cx + 330, cy + 60, a=ap(t, d * .25), size=30, color=WHITE)
        text(c, "father: a railway worker", cx + 330, cy + 170, 38, "serif", GOLD, ap(t, d * .35))
        text(c, "deaf in one ear · called “Betty”", cx + 330, cy + 230, 38, "serif", WHITE, ap(t, d * .6))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        label(c, "AN EARLY TALENT", cx, 80, 32, seg(t, .1, 1.1))
        doc(c, cx - 150, cy + 60, 560, rot=-3, a=ap(t, .2), head="LETTER", lines=["...informing you that Miss", "Bigley has inherited...", ""], p=seg(t, .4, d * .6), sig=seg(t, d * .5, d * .8), signer="", tag="RECONSTRUCTION")
        qx, qy = cx + 150 + math.sin(t * 6) * 18, cy + 180 + math.cos(t * 5) * 8; qa = ap(t, .4)
        P = skia.Path(); P.moveTo(qx, qy); P.cubicTo(qx + 20, qy - 140, qx + 120, qy - 300, qx + 250, qy - 380)
        P.cubicTo(qx + 210, qy - 260, qx + 120, qy - 120, qx + 14, qy - 20); P.close()
        c.drawPath(P, fill("#e9dfc6", qa)); c.drawLine(qx, qy, qx + 200, qy - 330, stroke("#9a8e74", 3, qa))
        text(c, "writing other", cx + 560, cy - 20, 56, "serifb", GOLD, ap(t, .5))
        text(c, "people's names", cx + 560, cy + 50, 56, "serifb", GOLD, ap(t, .7))
        chip(c, "AS A YOUNG TEEN, BY SOME ACCOUNTS", cx - 150, H - 80, a=ap(t, d * .5), size=28, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        label(c, "AGE 22", cx, 80, 34, seg(t, .1, 1.0))
        calling_card(c, cx - 380, cy - 60, 640, rot=-4, a=ap(t, .2), p=seg(t, .4, 2.4))
        necklace(c, cx + 420, cy - 220, 150, a=ap(t, d * .35))
        q = ap(t, d * .4)
        for k, (bx, by, bw, bh) in enumerate(((cx + 250, cy + 40, 200, 160), (cx + 420, cy - 10, 180, 210))):
            c.drawRect(skia.Rect.MakeXYWH(bx, by, bw, bh), fill(("#8a6a44", "#3a4a6a")[k], q))
            c.drawLine(bx + bw / 2, by, bx + bw / 2, by + bh, stroke(GOLD, 5, q)); c.drawLine(bx, by + bh / 2, bx + bw, by + bh / 2, stroke(GOLD, 5, q))
        text(c, "SHOPS GAVE HER CREDIT", cx + 420, cy + 290, 40, "sansb", WHITE, ap(t, d * .4), spacing=2)
        stamp(c, "BAD CHEQUES", cx + 420, cy + 400, 70, seg(t, d * .75, d * .75 + .35), rot=-6)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        bench(c, cx + 200, H * .62, 1100, lab="COURT")
        girl(c, cx - 620, H + 30, 1.6, a=ap(t, .2))
        stamp(c, "RELEASED", cx + 200, 170, 110, seg(t, d * .3, d * .3 + .35), rot=-6, color=GREEN)
        text(c, "found insane, by one account", cx + 200, H - 120, 48, "serifb", GOLD, ap(t, d * .55))
        c.restore()

# ------------------------------------------------------------------ the names
def sc_names(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        us_map(ctx, a=.8)
        pin(c, *cpos(ctx, "ONTARIO"), 1.2, "ONTARIO", seg(t, .1, .8))
        cl = cpos(ctx, "CLEVELAND"); on = cpos(ctx, "ONTARIO")
        dashed(c, arc_pts(on, cl, 60), seg(t, .5, 1.6), w=5)
        pin(c, *cl, 1.4, "CLEVELAND, OHIO", seg(t, 1.4, 2.0))
        for k, s in enumerate(("Lydia DeVere", "Mrs. Hoover", "Marie Rosa", "Mrs. Scott")):
            nametag(c, s, cx + 420 + (k % 2) * 300, cy + 140 + k * 70, 38, a=ap(t, d * .4 + k * .25), rot=-4 + k * 3)
        text(c, "collecting names", cx + 560, cy + 30, 50, "serifb", GOLD, ap(t, d * .35))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        crystal_ball(c, cx - 450, cy + 60, 190, t=t, a=ap(t, .1))
        text(c, "MADAME LYDIA DeVERE", cx - 450, cy - 230, 50, "serifb", CASSIE, ap(t, .3))
        text(c, "fortune teller", cx - 450, cy - 170, 36, "serif", WHITE, ap(t, .5))
        nametag(c, "MRS. HOOVER", cx + 420, cy - 160, 54, a=ap(t, d * .4), rot=3)
        chip(c, "ONE MARRIAGE LASTED 12 DAYS", cx + 420, cy + 120, a=ap(t, d * .7), size=34)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        bars(c, W, H, a=.9)
        girl(c, cx, H + 30, 1.5, a=.6)
        text(c, "1889", cx, 200, 130, "disp", GOLD, ap(t, .1))
        label(c, "OHIO PENITENTIARY", cx, 270, 30, seg(t, .4, 1.4))
        stamp(c, "FORGERY", cx - 420, cy + 100, 90, seg(t, d * .25, d * .25 + .35), rot=-8)
        panel(c, cx + 420, cy + 100, 520, 170, ap(t, d * .5))
        text(c, "9½ YEARS", cx + 420, cy + 130, 90, "disp", WHITE, ap(t, d * .5))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        doc(c, cx - 300, cy + 20, 560, rot=-2, a=ap(t, .1), head="PAROLE", lines=["State of Ohio", "Prisoner No. ____", "is hereby paroled.", ""], p=seg(t, .3, d * .5),
            sig=seg(t, d * .45, d * .7), signer="Governor")
        text(c, "WILLIAM McKINLEY", cx + 470, cy - 60, 64, "serifb", GOLD, ap(t, d * .55))
        text(c, "Governor of Ohio", cx + 470, cy + 10, 38, "serif", WHITE, ap(t, d * .6))
        text(c, "later President of the United States", cx + 470, cy + 80, 34, "serif", LAW, ap(t, d * .75))
        chip(c, "OUT AFTER A FEW YEARS", cx - 300, H - 60, a=ap(t, .4), size=28, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        for k, x in enumerate((cx - 640, cx, cx + 640)): mansion(c, x, H * .9, 520, lit=.5 + .1 * k)
        c.drawRect(skia.Rect.MakeLTRB(0, H * .9, W, H), fill("#11141c"))
        label(c, "EUCLID AVENUE · CLEVELAND", cx, 70, 30, seg(t, .1, 1.2))
        text(c, "“MILLIONAIRES' ROW”", cx, 150, 60, "disp", GOLD, ap(t, d * .55))
        panel(c, cx, H * .78, 900, 120, ap(t, .4))
        text(c, "1897 · DR. LEROY CHADWICK", cx, H * .78 + 20, 52, "serifb", WHITE, ap(t, .4))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        lady(c, cx + 520, H + 40, 2.0, t=t)
        nametag(c, "BETTY BIGLEY", cx - 340, cy - 140, 64, rot=-3, strike=seg(t, .5, 1.2))
        nametag(c, "MRS. CASSIE CHADWICK", cx - 340, cy + 40, 64, rot=2, a=ap(t, 1.0), color=GOLD)
        text(c, "she wanted far more than a doctor's money", cx - 280, H - 110, 44, "serifb", WHITE, ap(t, d * .55))
        c.restore()

# ------------------------------------------------------------------ the carriage
def street(ctx, t, a=1.0):
    c, W, H = ctx.c, ctx.W, ctx.H
    skyline(c, W, H * .82, 13, "#141722", a, 120, 360, lit=.25)
    c.drawRect(skia.Rect.MakeLTRB(0, H * .82, W, H), fill("#11141c", a))
    for k in range(14): c.drawRect(skia.Rect.MakeXYWH(((k * 160 - t * 160) % (W + 200)) - 100, H * .9, 80, 8), fill("#2a2f3e", a))

def sc_carriage(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        storefront(c, cx, H * .82, 1300, 560, sign="HOLLAND HOUSE", lit=.55, sub="HOTEL · NEW YORK")
        c.drawRect(skia.Rect.MakeLTRB(0, H * .82, W, H), fill("#11141c"))
        lady(c, cx - 230, H + 30, 1.3, t=t, a=ap(t, .2))
        tophat(c, cx + 230, H + 30, 1.35, a=ap(t, d * .35))
        label(c, "SPRING 1902 · NEW YORK", cx, 70, 30, seg(t, .1, 1.3))
        chip(c, "DILLON · A CLEVELAND LAWYER", cx + 230, H - 60, a=ap(t, d * .5), size=30, color=LAW)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        street(ctx, t)
        carriage(c, cx - 200, H * .9, 1.15, t=t)
        text(c, "“Would you ride with me to Fifth Avenue?”", cx, 160, 52, "serifb", WHITE, ap(t, .3))
        text(c, "just a quick errand", cx, 230, 40, "serif", GOLD, ap(t, d * .55))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        c.drawCircle(cx, cy, 500, fill("#ffcf7a", .05, 120))
        mansion(c, cx, H * .88, 760, lit=.7, glow=1)
        c.drawRect(skia.Rect.MakeLTRB(0, H * .88, W, H), fill("#11141c"))
        carriage(c, cx - 690, H * .97, .75, t=0, move=0, lit=.4)
        label(c, "FIFTH AVENUE", cx, 70, 30, seg(t, .1, 1.1))
        carnegie(c, cx + 720, H + 40, 1.3, a=ap(t, d * .35))
        text(c, "ANDREW CARNEGIE", cx, 160, 70, "disp", GOLD, ap(t, d * .3))
        chip(c, "THE STEEL KING", cx + 720, cy - 100, a=ap(t, d * .55), size=30)
        chip(c, "ONE OF THE RICHEST MEN ALIVE", cx, H - 50, a=ap(t, d * .75), size=30, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), fill("#1a1712", .6))
        for k in range(5): c.drawRect(skia.Rect.MakeXYWH(140 + k * 360, 120, 18, 700), fill("#2a2418"))
        lady(c, cx - 380, H + 30, 1.6, t=t)
        lady(c, cx + 380, H + 30, 1.5, rim="#9aa0ad", plume=0)
        label(c, "INSIDE · THE HOUSEKEEPER", cx, 70, 30, seg(t, .1, 1.2), "#9aa0ad")
        text(c, "“About a maid's references ...”", cx - 300, 200, 48, "serifb", WHITE, ap(t, .4))
        stamp(c, "NEVER WORKED HERE", cx + 330, cy - 120, 64, seg(t, d * .6, d * .6 + .35), rot=-6)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        mansion(c, cx + 280, H * .88, 700, lit=.7)
        c.drawRect(skia.Rect.MakeLTRB(0, H * .88, W, H), fill("#11141c"))
        carriage(c, cx - 800, H * .97, .9, t=0, move=0, lit=.5)
        q = eo(seg(t, .3, d * .7))
        lady(c, lerp(cx + 280, cx + 20, q), H * .9, .85, t=t, a=ap(t, .2))
        brown_envelope(c, lerp(cx + 280, cx + 20, q) + 120, H * .9 - 150, 150, rot=-12, a=ap(t, .3))
        c.drawArc(skia.Rect.MakeXYWH(cx + 560, 120, 200, 200), -90, 360 * eo(seg(t, 0, d * .5)), False, stroke(GOLD, 12, ap(t, .1)))
        text(c, "≈ 20 MIN", cx + 660, 240, 44, "sansb", WHITE, ap(t, .2))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        brown_envelope(c, cx - 520, cy + 260, 420, rot=-8, papers=.4)
        promissory_note(c, cx + 80, cy - 10, 980, rot=-3 + 2 * (1 - eo(seg(t, .2, 1))), a=ap(t, .3), sig=seg(t, d * .6, d * .9))
        chip(c, "$2 MILLION, BY MOST ACCOUNTS", cx + 80, H - 70, a=ap(t, d * .4), size=30, color=WHITE)
        label(c, "A PAPER SLIPS OUT", cx, 70, 30, seg(t, .1, 1.1))
        c.restore()

# ------------------------------------------------------------------ the secret
def sc_secret(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        c.drawRect(skia.Rect.MakeXYWH(cx - 760, 140, 1520, 800), fill("#0d0f15")); c.drawRect(skia.Rect.MakeXYWH(cx - 760, 140, 1520, 800), stroke(GOLD, 4, .5))
        lady(c, cx - 380, H * .87, 1.3, t=t); tophat(c, cx + 380, H * .87, 1.3)
        text(c, "“Carnegie is my father.”", cx, 260, 72, "serifb", WHITE, ap(t, d * .3))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        carnegie(c, cx, 420, .9, a=ap(t, .1))
        dashed(c, [(cx, 440), (cx, 520)], 1, a=ap(t, .4))
        text(c, "HIS DAUGHTER?", cx, 570, 34, "sansb", CASSIE, ap(t, .7), spacing=4)
        dashed(c, [(cx, 600), (cx, 680)], 1, a=ap(t, .4))
        lady(c, cx, H + 60, .9, t=t, a=ap(t, .6))
        for k, (s, f) in enumerate((("born outside marriage", .2), ("he feels guilty", .45), ("one day: a fortune", .7))):
            text(c, s, cx + (-560 if k % 2 == 0 else 560), 380 + k * 180, 46, "serifb", GOLD if k == 2 else WHITE, ap(t, d * f))
        for k in range(3): promissory_note(c, cx - 620 + k * 60, H - 180 + k * 10, 360, rot=-8 + k * 6, a=ap(t, d * .5 + k * .2), sig=1)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        counter(c, 400000000 * eo(seg(t, .2, d * .6)), cx, cy + 20, 150)
        text(c, "what she said she would inherit", cx, cy + 120, 44, "serifb", WHITE, ap(t, .5))
        chip(c, "BY SOME ACCOUNTS", cx, cy + 240, a=ap(t, d * .5), size=30, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        lady(c, cx, H + 60, 1.65, t=t)
        text(c, "“TELL NO ONE.”", cx, 220, 120, "disp", WHITE, ap(t, .2))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        tophat(c, cx - 520, H + 30, 1.2)
        for k in range(5):
            x = cx - 160 + k * 230; tophat(c, x, H + 60, .75 + .05 * (k % 2), a=ap(t, .2 + k * .15), rim=CROWD if k % 2 else "#5a6480")
            for j in range(3): c.drawCircle(x - 20 + j * 22, H - 330 - (k % 2) * 30, 7, fill(WHITE, ap(t, .4 + k * .15) * (.5 + .5 * math.sin(t * 6 + j))))
        text(c, "so he told everyone.", cx, 200, 80, "serifb", GOLD, ap(t, .3))
        c.restore()

# ------------------------------------------------------------------ the trick
STEP_Y = 92
def step_head(c, cx, n, s, t, colr=GOLD):
    label(c, f"STEP {n}", cx, STEP_Y, 28, seg(t, .05, .8), colr)
    text(c, s, cx, STEP_Y + 90, 72, "disp", WHITE, ap(t, .15))

def sc_trick(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        text(c, "HOW THE TRICK WORKED", cx, 200, 84, "disp", WHITE, ap(t, .1))
        icons = ("THE NAME", "THE SECRET", "THE ENVELOPE", "THE RECEIPT", "THE LOOP")
        for k, s in enumerate(icons):
            x = cx - 680 + k * 340; q = ap(t, .4 + k * .25)
            panel(c, x, cy + 100, 300, 300, q)
            text(c, str(k + 1), x, cy + 110, 120, "disp", GOLD, q)
            text(c, s, x, cy + 210, 30, "sansb", WHITE, q, spacing=2)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        step_head(c, cx, 1, "THE NAME", t)
        c.drawCircle(cx, cy + 160, 380, fill(GOLD, .06, 100))
        carnegie(c, cx - 520, H + 40, 1.4)
        text(c, "CARNEGIE", cx + 180, cy + 150, 170, "disp", GOLD, ap(t, .5))
        text(c, "money nobody doubted", cx + 180, cy + 250, 46, "serifb", WHITE, ap(t, d * .5))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        step_head(c, cx, 2, "THE SECRET", t)
        doc(c, cx - 300, cy + 170, 460, rot=-4, head="LETTER", lines=["Dear Mr. Carnegie,", "is Mrs. Chadwick", "your daughter?"], p=seg(t, .3, d * .45), sig=0, tag="ILLUSTRATION")
        stamp(c, "NEVER SENT", cx - 300, cy + 200, 80, seg(t, d * .5, d * .5 + .35), rot=-12)
        text(c, "too embarrassing", cx + 420, cy + 120, 60, "serifb", WHITE, ap(t, d * .6))
        text(c, "to check", cx + 420, cy + 200, 60, "serifb", GOLD, ap(t, d * .7))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        step_head(c, cx, 3, "THE ENVELOPE", t)
        bank(c, cx - 560, H * .95, 600, name="WADE PARK BANK", lit=.4)
        tophat(c, cx - 140, H + 30, 1.05, a=ap(t, .3))
        chip(c, "REYNOLDS · TREASURER", cx - 140, H - 40, a=ap(t, d * .3), size=26, color=LAW)
        q = eo(seg(t, .4, d * .35))
        brown_envelope(c, lerp(cx + 200, cx - 60, q), cy + 30, 220, rot=-6, a=ap(t, .3))
        receipt(c, cx + 480, cy + 160, 620, rot=3, a=ap(t, d * .4), p=seg(t, d * .4, d * .8), sig=seg(t, d * .8, d * .95))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        c.drawCircle(cx, cy + 40, 420, fill("#ffcf7a", .05, 120))
        brown_envelope(c, cx, cy + 60, 620, rot=-2, glow=.5)
        stamp(c, "NEVER OPENED", cx, cy - 300, 100, seg(t, .5, .85), rot=-5)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        step_head(c, cx, 4, "THE RECEIPT", t)
        receipt(c, cx - 520, cy + 160, 560, rot=-3, sig=1)
        for k in range(3):
            q = eo(seg(t, d * .3 + k * .15, d * .55 + k * .15))
            c.drawLine(cx - 180, cy + 160, lerp(cx - 180, cx + 160, q), cy + 160, stroke(GOLD, 10, q))
        for k in range(4): notes_pile(ctx, eo(seg(t, d * .5 + k * .1, d * .8 + k * .1)), cx + 300 + k * 140, H - 120, n=10, w=150)
        text(c, "LOANS", cx + 500, cy - 60, 70, "disp", GOLD, ap(t, d * .6))
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        step_head(c, cx, 5, "KEEP IT MOVING", t)
        R = 300; ox, oy = cx - 200, cy + 200
        names_ = ("BANK A", "BANK B", "BANK C", "BANK D")
        for k, s in enumerate(names_):
            an = -math.pi / 2 + k * math.pi / 2; x, y = ox + math.cos(an) * R, oy + math.sin(an) * R
            panel(c, x, y, 220, 90, ap(t, .2 + k * .15)); text(c, s, x, y + 14, 34, "sansb", WHITE, ap(t, .2 + k * .15))
        rot_ = (t * 60) % 360
        c.drawArc(skia.Rect.MakeXYWH(ox - R * .45, oy - R * .45, R * .9, R * .9), rot_, 290, False, stroke(GOLD, 10, ap(t, .8)))
        text(c, "new loans", cx + 520, cy + 220, 50, "serifb", WHITE, ap(t, 1.0))
        text(c, "pay old loans", cx + 520, cy + 290, 50, "serifb", GOLD, ap(t, 1.3))
        chip(c, "HIGH INTEREST", cx + 520, cy + 60, a=ap(t, d * .2), size=44, color=RED)
        c.restore()
    t, a, d = beat(ctx, 7)
    if a > 0:
        calendar_years(c, cx, cy, ("1902", "1903", "1904"), seg(t, .2, d * .9))
        brown_envelope(c, cx + 600, cy + 60, 320, rot=6, glow=1)
        text(c, "AND IT WORKED", cx, H - 120, 80, "disp", GOLD, ap(t, .4))
        c.restore()

# ------------------------------------------------------------------ the Queen of Ohio
def sc_queen(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        mansion(c, cx, H * .92, 820, lit=.95, glow=1)
        c.drawRect(skia.Rect.MakeLTRB(0, H * .92, W, H), fill("#11141c"))
        text(c, "AND SHE SPENT", cx, 120, 90, "disp", GOLD, ap(t, .2))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        pipe_organ(c, cx - 560, H * .78, 420, a=ap(t, .1), glow=1)
        counter(c, 9000, cx - 560, H * .78 + 110, 64, a=ap(t, .4))
        necklace(c, cx, cy - 80, 200, a=ap(t, d * .3)); necklace(c, cx, cy - 40, 160, a=ap(t, d * .35))
        counter(c, 40000, cx, H * .78 + 110, 64, a=ap(t, d * .35))
        text(c, "pipe organ", cx - 560, H * .78 + 170, 34, "serif", WHITE, ap(t, .4))
        text(c, "rope of pearls", cx, H * .78 + 170, 34, "serif", WHITE, ap(t, d * .35))
        for k in range(6): gem(c, cx + 480 + (k % 3) * 110, cy - 60 + (k // 3) * 120, 46, a=ap(t, d * .6 + k * .08), shine=1)
        text(c, "≈ $100,000", cx + 590, H * .78 + 110, 64, "disp", GOLD, ap(t, d * .65))
        text(c, "jewels, later valued", cx + 590, H * .78 + 170, 34, "serif", WHITE, ap(t, d * .65))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        label(c, "ONE CHRISTMAS", cx, 80, 32, seg(t, .1, 1.0))
        for k in range(8):
            x = cx - 690 + (k % 4) * 460; y = 470 + (k // 4) * 380
            piano(c, x, y, 300, a=ap(t, .2 + k * .15))
            c.drawRect(skia.Rect.MakeXYWH(x - 8, y - 190, 16, 120), fill(RED, ap(t, .2 + k * .15) * .9))
        text(c, "8 PIANOS", cx, H - 60, 90, "disp", GOLD, ap(t, d * .5))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        us_map(ctx, a=.8)
        for k, (city, amt, f) in enumerate((("CLEVELAND", "BANKS", .05), ("NEW YORK", "A BANK", .2), ("PITTSBURGH", "≈ $500,000?", .35))):
            x, y = cpos(ctx, city); pin(c, x, y, 1.3, city, seg(t, d * f, d * f + .6))
            chip(c, amt, x, y - 70, a=ap(t, d * f + .3), size=26, color=WHITE if k < 2 else GOLD)
        panel(c, cx, H - 120, 900, 140, ap(t, d * .65))
        text(c, "“THE QUEEN OF OHIO”", cx, H - 100, 70, "disp", GOLD, ap(t, d * .7))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        bank(c, cx - 560, H * .62, 620, name="CITIZENS NATIONAL BANK")
        tophat(c, cx - 560, H + 30, 1.0, a=ap(t, .2))
        chip(c, "CHARLES BECKWITH · PRESIDENT", cx - 560, H - 40, a=ap(t, .4), size=26, color=LAW)
        bx = cx - 120; bw = 920
        text(c, "BANK'S CAPITAL", bx, 330, 34, "sansb", WHITE, ap(t, d * .2), align="l")
        bar(c, bx, 350, bw, 60, .25 * ap(t, d * .2), "#7a8aa8")
        text(c, "$60,000", bx + bw * .25 + 20, 395, 34, "sansb", WHITE, ap(t, d * .25), align="l")
        text(c, "LENT TO CASSIE (BANK MONEY)", bx, 500, 34, "sansb", WHITE, ap(t, d * .35), align="l")
        bar(c, bx, 520, bw, 60, ap(t, d * .35), RED)
        text(c, "$240,000 · ×4", bx + bw - 10, 565, 36, "sansb", WHITE, ap(t, d * .45), align="r")
        text(c, "PLUS HIS OWN MONEY", bx, 670, 34, "sansb", WHITE, ap(t, d * .7), align="l")
        bar(c, bx, 690, bw, 60, .425 * ap(t, d * .7), GOLD)
        text(c, "$102,000", bx + bw * .425 + 20, 735, 34, "sansb", WHITE, ap(t, d * .75), align="l")
        c.restore()

# ------------------------------------------------------------------ the doubt
def sc_doubt(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        text(c, "BUT THERE WAS A PROBLEM", cx, cy - 40, 90, "disp", WHITE, ap(t, .1))
        text(c, "a loan in Boston", cx, cy + 60, 56, "serifb", RED, ap(t, d * .5))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        tophat(c, cx - 560, H + 30, 1.5, a=ap(t, .1))
        label(c, "HERBERT NEWTON · BOSTON BANKER", cx - 560, 120, 28, seg(t, .1, 1.3), LAW)
        promissory_note(c, cx + 340, cy - 120, 760, rot=2, a=ap(t, .4), amount="$190,800", sig=1, to="H. B. Newton", by="C. L. Chadwick", city="Cleveland")
        figure(c, cx + 760, H + 40, .9, hat=False, rim="#9aa0ad", a=ap(t, d * .3))
        text(c, "met her through a Cleveland pastor", cx + 160, H - 160, 38, "serif", WHITE, ap(t, d * .35))
        text(c, "then: she owes money all over Ohio", cx + 160, H - 90, 42, "serifb", RED, ap(t, d * .7))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        tophat(c, cx - 420, H + 30, 1.4); lady(c, cx + 420, H + 30, 1.4, t=t)
        text(c, "“Pay it back.”", cx - 420, 200, 64, "serifb", WHITE, ap(t, .2))
        stamp(c, "CAN'T PAY", cx + 420, 220, 90, seg(t, d * .45, d * .45 + .35), rot=-8)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        doc(c, cx - 380, cy + 40, 600, rot=-2, head="NEWTON v. CHADWICK", lines=["U.S. Court, Cleveland", "November 1904", "Claim: $190,800", ""], p=seg(t, .2, d * .5), sig=0, tag="RECONSTRUCTION")
        brown_envelope(c, cx + 460, cy - 40, 420, rot=4)
        text(c, "$7,500,000?", cx + 460, cy + 280, 84, "disp", GOLD, ap(t, d * .6))
        text(c, "what Newton believed Reynolds held", cx + 460, cy + 340, 32, "serif", WHITE, ap(t, d * .65))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        carnegie(c, cx + 600, H + 40, 1.5, a=ap(t, .1))
        label(c, "NEW YORK · CARNEGIE'S SECRETARY", cx - 200, 110, 28, seg(t, .1, 1.3), CARN)
        panel(c, cx - 230, cy + 20, 1160, 300, ap(t, d * .35))
        text(c, "“Mr. Carnegie does not know", cx - 230, cy - 10, 64, "serifb", WHITE, ap(t, d * .4))
        text(c, "the woman at all.”", cx - 230, cy + 80, 64, "serifb", GOLD, ap(t, d * .5))
        c.restore()

# ------------------------------------------------------------------ the run
def sc_run(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        skyline(c, W, H * .86, 5, "#141722", 1, 40, 120)
        bank(c, cx - 380, H * .86, 900, name="CITIZENS NATIONAL BANK", lit=.5)
        depositors(ctx, t, move=0, n=13)
        label(c, "OBERLIN · NOVEMBER 1904", cx, 70, 30, seg(t, .1, 1.3))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        c.drawRect(skia.Rect.MakeXYWH(cx - 420, 120, 840, 960), fill("#2b2218"))
        c.drawRect(skia.Rect.MakeXYWH(cx - 360, 180, 720, 900), fill("#1d1610"))
        notice(c, cx, cy + 50, 560, p=1)
        label(c, "MONDAY 28 NOVEMBER 1904", cx, 70, 30, seg(t, .1, 1.2), RED)
        stamp(c, "CLOSED", cx + 540, cy - 200, 90, seg(t, d * .5, d * .5 + .35), rot=-8)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        bars(c, W, H, a=.7)
        tophat(c, cx - 560, H + 30, 1.4)
        label(c, "CHARLES BECKWITH · IN HER JAIL CELL", cx, 70, 28, seg(t, .1, 1.3), LAW)
        panel(c, cx + 230, cy + 20, 1200, 420, ap(t, d * .2))
        text(c, "“Mrs. Chadwick, you have ruined me,", cx + 230, cy - 40, 52, "serifb", WHITE, ap(t, d * .25))
        text(c, "but I am not so sure yet", cx + 230, cy + 40, 52, "serifb", GOLD, ap(t, d * .55))
        text(c, "you are a fraud.”", cx + 230, cy + 120, 52, "serifb", GOLD, ap(t, d * .62))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        c.drawCircle(cx, cy + 40, 450, fill("#ffcf7a", .07, 120))
        brown_envelope(c, cx, cy + 60, 600, rot=-2, glow=1)
        text(c, "THERE WAS STILL THE ENVELOPE", cx, 140, 70, "disp", WHITE, ap(t, .3))
        c.restore()

# ------------------------------------------------------------------ the opening
def sc_opening(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        c.drawCircle(cx, cy + 40, 450, fill("#ffcf7a", .07, 120))
        brown_envelope(c, cx, cy + 120, 640, rot=-2, open_=seg(t, d * .3, d * .9), glow=1)
        text(c, "DECEMBER 1904", cx, 150, 90, "disp", WHITE, ap(t, .1))
        label(c, "FINALLY OPENED", cx, 230, 30, seg(t, .5, 1.5), GOLD)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        brown_envelope(c, cx - 520, cy + 200, 440, rot=-4, open_=1, papers=seg(t, .1, 1.3))
        for k in range(3): certificate(c, cx + 300 + k * 30, cy - 60 + k * 40, 520, rot=-4 + k * 4, title="STEEL BONDS", sub="WHAT SHE CLAIMED", amount="", icon="pole", a=.9)
        stamp(c, "NONE", cx + 340, cy + 20, 130, seg(t, d * .5, d * .5 + .35), rot=-10)
        chip(c, "BY NEWSPAPER REPORTS AT THE TIME", cx, H - 60, a=ap(t, d * .3), size=28, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        certificate(c, cx - 420, cy - 20, 680, rot=-4, title="TELEGRAPH CO. BOND", sub="A SMALL COMPANY", amount="", icon="pole", a=ap(t, .2))
        certificate(c, cx + 420, cy + 40, 680, rot=3, title="BUCKEYE FISH CO.", sub="CERTIFICATE", amount="", icon="fish", a=ap(t, d * .45))
        label(c, "WHAT CAME OUT", cx, 70, 30, seg(t, .1, 1.1))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        promissory_note(c, cx, cy - 20, 1080, rot=-2, amount="$5,000,000", sig=1)
        stamp(c, "NOT WORTH A CENT", cx + 120, cy + 370, 90, seg(t, d * .55, d * .55 + .35), rot=-6)
        label(c, "THE “CARNEGIE” NOTE", cx, 70, 30, seg(t, .1, 1.2), CARN)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        tophat(c, cx - 640, H + 30, 1.3, rim="#9aa0ad")
        label(c, "A COURT-APPOINTED RECEIVER", cx - 640, 120, 26, seg(t, .1, 1.3), "#9aa0ad")
        panel(c, cx + 260, cy, 1100, 300, ap(t, d * .3))
        text(c, "“I would not care to pay much", cx + 260, cy - 20, 56, "serifb", WHITE, ap(t, d * .35))
        text(c, "for any of them.”", cx + 260, cy + 70, 56, "serifb", GOLD, ap(t, d * .5))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        bank(c, cx - 600, H * .62, 520, name="WADE PARK BANK")
        tophat(c, cx - 600, H + 30, 1.2)
        chip(c, "REYNOLDS · WHO SIGNED THE RECEIPT", cx - 600, H - 40, a=ap(t, .3), size=24, color=LAW)
        panel(c, cx + 300, cy, 1060, 330, ap(t, d * .2))
        text(c, "“She has fooled me", cx + 300, cy - 40, 60, "serifb", WHITE, ap(t, d * .25))
        text(c, "and many smarter men than me.”", cx + 300, cy + 50, 56, "serifb", GOLD, ap(t, d * .5))
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        c.drawCircle(cx, cy + 40, 450, fill("#ffcf7a", .05, 120))
        brown_envelope(c, cx, cy + 160, 520, rot=-2, open_=1, papers=1)
        v = 5000000 * (1 - eo(seg(t, d * .45, d * .8)))
        counter(c, v, cx, 230, 120, color=GOLD if v > 1 else RED)
        text(c, "because nobody looked inside", cx, H - 50, 48, "serifb", WHITE, ap(t, d * .6))
        c.restore()

# ------------------------------------------------------------------ the arrest
def sc_arrest(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, H * .8, W, H), fill("#101218"))
        c.drawLine(0, H * .8, W, H * .8, stroke("#3a4152", 6, cap=False))
        train(c, lerp(W * .1, W * 1.1, eio(seg(t, 0, d + .5))), H * .8, 1.2, t=t, cars=3)
        text(c, "SHE WAS ALREADY GONE", cx, 170, 80, "disp", WHITE, ap(t, .2))
        label(c, "TO NEW YORK", cx, 250, 30, seg(t, .6, 1.5))
        chip(c, "HER HUSBAND: AWAY IN EUROPE", cx, cy - 40, a=ap(t, d * .6), size=30, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        storefront(c, cx - 380, H * .86, 900, 620, sign="HOTEL BRESLIN", lit=.5, sub="NEW YORK")
        c.drawRect(skia.Rect.MakeLTRB(0, H * .86, W, H), fill("#11141c"))
        for k, x in enumerate((cx - 640, cx - 120)): person(c, x, H * .93, 380, rim=LAW, a=ap(t, .2 + k * .2))
        label(c, "EARLY DECEMBER 1904 · U.S. MARSHALS", cx, 70, 28, seg(t, .1, 1.3), LAW)
        money_belt(c, cx + 520, cy - 40, 620, a=ap(t, d * .45), p=seg(t, d * .5, d * .9))
        text(c, "$100,000+", cx + 520, cy + 160, 80, "disp", GOLD, ap(t, d * .6))
        chip(c, "BY ONE ACCOUNT", cx + 520, cy + 260, a=ap(t, d * .65), size=28, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        c.drawRect(skia.Rect.MakeXYWH(cx - 600, 140, 1200, 940), fill("#1a1d26"))
        for k in range(6): c.drawRect(skia.Rect.MakeXYWH(cx - 600, 600 + k * 60, 1200, 20), fill("#2a2e3a"))
        person(c, cx - 200, H * .97, 460, rim=LAW); person(c, cx + 200, H * .97, 460, rim=LAW)
        person(c, cx, H * .98, 400, rim=CASSIE, crouch=.4)
        label(c, "THE TOMBS · NEW YORK CITY JAIL", cx, 70, 28, seg(t, .1, 1.3))
        text(c, "“wan, tired and almost fainting”", cx, 170, 52, "serifb", WHITE, ap(t, d * .4))
        text(c, "— A NEWSPAPER, DECEMBER 1904", cx, 230, 24, "sansb", LAW, ap(t, d * .5), spacing=3)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, H * .8, W, H), fill("#101218"))
        c.drawLine(0, H * .8, W, H * .8, stroke("#3a4152", 6, cap=False))
        train(c, lerp(W * .25, W * 1.05, eio(seg(t, 0, d + .5))), H * .8, 1.0, t=t, cars=2)
        label(c, "BACK TO CLEVELAND", cx, 80, 32, seg(t, .1, 1.2))
        text(c, "“everything ... will be shown”", cx, 230, 64, "serifb", GOLD, ap(t, d * .4))
        c.restore()

# ------------------------------------------------------------------ the trial
def sc_trial(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        bench(c, cx + 120, H * .72, 1200, lab="U.S. COURT · CLEVELAND")
        figure(c, cx + 120, H * .72 - 312, .9, hat=False, rim=LAW)
        gavel(c, cx + 560, H * .72 - 342, .8)
        lady(c, cx - 720, H + 60, 1.1, t=t)
        label(c, "6 MARCH 1905", cx, 70, 34, seg(t, .1, 1.1))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        tophat(c, cx - 620, H + 30, 1.4)
        label(c, "THE PROSECUTOR", cx - 620, 120, 28, seg(t, .1, 1.1), LAW)
        panel(c, cx + 230, cy, 1180, 300, ap(t, d * .2))
        text(c, "“the most dangerous criminal", cx + 230, cy - 20, 58, "serifb", WHITE, ap(t, d * .25))
        text(c, "in the world today”", cx + 230, cy + 70, 58, "serifb", RED, ap(t, d * .45))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        crowd(c, cx, H * .98, n=9, s=.8, spread=200, t=t)
        carnegie(c, cx, H + 20, 1.6, a=ap(t, .3))
        label(c, "IN THE COURTROOM", cx, 70, 30, seg(t, .1, 1.1))
        text(c, "ANDREW CARNEGIE", cx, 170, 80, "disp", GOLD, ap(t, d * .35))
        text(c, "came to see his “daughter”", cx, 240, 44, "serifb", WHITE, ap(t, d * .6))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        promissory_note(c, cx - 100, cy + 40, 1100, rot=-1, circle=seg(t, d * .3, d * .55))
        mx = cx - 100 + math.sin(t * .8) * 260; magnifier(c, mx, cy + 40, 150, a=ap(t, .2))
        chip(c, "MISTAKES IN THE SPELLING? BY ONE ACCOUNT", cx, 110, a=ap(t, d * .3), size=28, color=WHITE)
        panel(c, cx, H - 90, 1300, 110, ap(t, d * .6))
        text(c, "“no note signed in 30 years,” he said", cx, H - 72, 50, "serifb", GOLD, ap(t, d * .6))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        bench(c, cx + 120, H * .72, 1200, lab="U.S. COURT · CLEVELAND")
        lady(c, cx - 720, H + 60, 1.1, t=t)
        stamp(c, "GUILTY", cx + 120, 230, 150, seg(t, d * .25, d * .25 + .35), rot=-8)
        text(c, "conspiring to defraud a national bank", cx + 120, H - 90, 44, "serifb", WHITE, ap(t, d * .45))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        panel(c, cx - 480, cy - 40, 760, 420, ap(t, .1))
        text(c, "10 YEARS", cx - 480, cy - 40, 110, "disp", GOLD, ap(t, .2))
        text(c, "by most accounts · some say 14", cx - 480, cy + 40, 36, "serif", WHITE, ap(t, d * .2))
        for k, (s, v, colr) in enumerate((("BECKWITH", "died before the trial", RED), ("HIS CASHIER", "7 years", WHITE))):
            q = ap(t, d * (.45 + k * .25)); y = cy - 120 + k * 200
            tophat(c, cx + 260, y + 120, .45, a=q, rim=LAW)
            text(c, s, cx + 380, y + 30, 44, "sansb", LAW, q, align="l", spacing=2)
            text(c, v, cx + 380, y + 90, 44, "serifb", colr, q, align="l")
        c.restore()

# ------------------------------------------------------------------ the end
def sc_end(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        bars(c, W, H, a=.8)
        lady(c, cx, H + 30, 1.6, t=t, plume=0, rim="#7a6a8a")
        label(c, "OHIO PENITENTIARY", cx, 70, 30, seg(t, .1, 1.2))
        text(c, "10 OCTOBER 1907", cx, 200, 100, "disp", WHITE, ap(t, .2))
        text(c, "her 50th birthday", cx, 280, 52, "serifb", GOLD, ap(t, d * .55))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        label(c, "HOW MUCH DID SHE BORROW?", cx, 80, 30, seg(t, .1, 1.2))
        counter(c, round(633000 * eo(seg(t, .3, d * .45)), -3), cx - 420, cy, 110)
        text(c, "most cited figure", cx - 420, cy + 80, 40, "serif", WHITE, ap(t, d * .3))
        counter(c, round(2000000 * eo(seg(t, d * .5, d * .8)), -4), cx + 420, cy, 110, suffix="+", color=RED)
        text(c, "some estimates", cx + 420, cy + 80, 40, "serif", WHITE, ap(t, d * .6))
        text(c, "NOBODY KNOWS", cx, H - 120, 70, "disp", WHITE, ap(t, d * .2))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        carnegie(c, cx - 560, H + 40, 1.6)
        text(c, "if anyone had simply asked him ...", cx + 260, cy - 80, 54, "serifb", WHITE, ap(t, d * .2))
        chip(c, "BY ONE ACCOUNT", cx + 260, cy, a=ap(t, d * .25), size=26, color=WHITE)
        text(c, "his credit was", cx + 260, cy + 160, 50, "serif", WHITE, ap(t, d * .6))
        text(c, "A1", cx + 260, cy + 330, 170, "disp", GOLD, ap(t, d * .7))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        library(c, cx, H * .82, 1000, p=seg(t, .2, d * .7))
        label(c, "OBERLIN COLLEGE · A NEW LIBRARY", cx, 80, 30, seg(t, .1, 1.3))
        text(c, "paid for by Carnegie · finished 1907", cx, H - 70, 46, "serifb", GOLD, ap(t, d * .55))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        items = ((lambda x, y, q: lady(c, x, y + 180, .9, a=q, t=t), "ONE WOMAN"),
                 (lambda x, y, q: text(c, "CARNEGIE", x, y + 40, 54, "disp", GOLD, q), "ONE FAMOUS NAME"),
                 (lambda x, y, q: brown_envelope(c, x, y + 20, 280, rot=-4, a=q), "ONE ENVELOPE"),
                 (lambda x, y, q: notice(c, x, y + 20, 280, a=q, p=1), "ONE NOTICE"))
        for k, (fn, s) in enumerate(items):
            x = cx - 690 + k * 460; q = ap(t, .2 + k * d * .18)
            panel(c, x, cy, 400, 520, q); fn(x, cy - 60, q)
            text(c, s, x, cy + 210, 30, "sansb", WHITE, q, spacing=2)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        g = eo(seg(t, .2, d * .5))
        carnegie(c, cx - 380 - g * 120, H + 40, 1.4)
        lady(c, cx + 380 + g * 120, H + 40, 1.4, t=t)
        dashed(c, [(cx - 180, cy + 160), (cx + 180, cy + 160)], 1, color=RED, a=ap(t, d * .3))
        text(c, "THEY NEVER MET", cx, 170, 96, "disp", WHITE, ap(t, d * .3))
        text(c, "at her trial, he said not a word to her", cx, 250, 42, "serifb", GOLD, ap(t, d * .6))
        chip(c, "BY ONE ACCOUNT", cx, 330, a=ap(t, d * .65), size=26, color=WHITE)
        c.restore()

def sc_outro(ctx):
    c, cx, cy, t = ctx.c, ctx.cx, ctx.cy, ctx.t
    stamp(c, "CASE CLOSED", cx, cy - 110, 150, seg(t, .15, .45), rot=-5)
    label(c, "CASE CLOSED FILES", cx, cy + 110, 30, seg(t, .6, 1.4), GOLD)
    text(c, "New case every week. Subscribe so you don't miss it.", cx, cy + 210, 40, "serif", WHITE, ap(t, 1.1))

SCENES = {k[3:]: v for k, v in list(globals().items()) if k.startswith("sc_") and callable(v)}
HITS = [("cold", 2, 0, .82), ("girl", 3, 0, .77), ("girl", 4, 0, .32), ("names", 2, 0, .27), ("carriage", 3, 0, .62),
        ("trick", 2, 0, .52), ("trick", 4, 0, .12), ("doubt", 2, 0, .47), ("run", 1, 0, .52), ("opening", 1, 0, .52),
        ("opening", 3, 0, .57), ("trial", 4, 0, .27), ("outro", -1, .15, 0)]
SHORT_HITS = []
WARM = {}

THUMB_WORDS = [(["CARNEGIE'S", "DAUGHTER?"], 110), (["NEVER", "OPENED"], 130), (["$5 MILLION", "INSIDE?"], 110)]
def thumbnail(c, W, H, word):
    word, size = word
    sh = skia.GradientShader.MakeRadial(center=(W * .55, H * .5), radius=900, colors=[col("#3a3424"), col("#1a1a22"), col("#07080b")], positions=[0, .5, 1])
    c.drawPaint(skia.Paint(Shader=sh))
    c.drawCircle(W * .55, H * .62, 330, fill("#ffcf7a", .2, 90))
    brown_envelope(c, W * .56, H * .66, 520, rot=-6, glow=.8)
    lady(c, W * .87, H * 1.06, 1.45, rim=CASSIE)
    for i, ln in enumerate(word):
        sz = size
        while tw(ln, "sansb", sz) > 560: sz -= 6
        big_word(c, ln, W * .28, H * .2 + i * size * 1.0, sz, "#ffd36b" if i == len(word) - 1 else "#ffffff")


# ---------------- the Short (60-100 s, 9:16) ----------------
from shorts import hook_card, cta_card
def _art(c, cx, cy, t, d):
    q = .9 * eo(seg(t, 0, .8)); brown_envelope(c, cx, cy + 330, 360, a=q, rot=-5, glow=.6)
SCENES["hook_a"] = hook_card(["ONE ENVELOPE.", "NEVER OPENED.", "CARNEGIE'S “DAUGHTER”."], stamp_text="OHIO 1902", prop=_art, rim=CASSIE)
SCENES["cta_a"] = cta_card("CASE 010 · CHADWICK", "FULL CASE")
SHORT_HITS += [("hook_a", -1, .15, .62)]
SHORT_VIEW = {}

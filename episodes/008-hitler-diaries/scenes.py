from lib import *
import os

KUJ = "#e0884a"     # Konrad Kujau ("Konrad Fischer")
HEID = "#7fb3c9"    # Gerd Heidemann
HIST = "#c9b8e8"    # Hugh Trevor-Roper
EXEC = "#8fa0c8"    # Stern / Gruner + Jahr managers, editors
EXP = "#8fd1b8"     # handwriting experts
MURD = "#e6c36a"    # Rupert Murdoch
STI = GOLD          # Fritz Stiefel
CROWD = "#2b3044"
LETTER = "#e2d6b4"  # the glued-on cover letters
UV = "#8a5cff"

_FR = skia.Typeface.MakeFromFile(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts", "UnifrakturMaguntia-Book.ttf"))
def frak(c, s, x, y, size, color=LETTER, a=1.0, align="c", glow=0):
    """Gothic (Fraktur) lettering. OFL font UnifrakturMaguntia, shipped in fonts/."""
    if a <= 0: return 0
    f = skia.Font(_FR, size); f.setEdging(skia.Font.Edging.kAntiAlias); w = f.measureText(s)
    x0 = x - w / 2 if align == "c" else (x - w if align == "r" else x)
    if glow: c.drawString(s, x0, y, f, fill(color, a * .7, glow))
    c.drawString(s, x0 + size * .03, y + size * .04, f, fill("#000000", a * .6, 3))
    c.drawString(s, x0, y, f, fill(color, a)); return w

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
def counter(c, v, x, y, size, a=1.0, color=GOLD, prefix="DM ", suffix=""):
    v = round(v / 1000) * 1000 if v > 20000 else v
    text(c, f"{prefix}{int(v):,}{suffix}", x, y, size, "disp", color, a)
def badge(c, s, x, y, a=1.0):
    label(c, s, x, y, 28, clamp(a * 1.5), GOLD, a)

# ------------------------------------------------------------------ new pieces (reusable)
def scribble(c, x, y, w, a=1.0, p=1.0, seed=0, color="#2a2216", size=1.0):
    """One line of illegible old-style handwriting from (x, y), width w, drawn left to right with p."""
    if p <= 0 or a <= 0: return
    rnd = random.Random(seed); P = skia.Path(); P.moveTo(x, y); xx = x; end = x + w * clamp(p)
    while xx < end:
        step = rnd.uniform(5, 11) * size; up = rnd.uniform(6, 15) * size * (2.2 if rnd.random() < .12 else 1)
        P.quadTo(xx + step * .3, y - up, xx + step * .6, y - up * .2)
        P.quadTo(xx + step * .8, y + 3 * size, xx + step, y)
        xx += step
        if rnd.random() < .1: xx += 8 * size; P.moveTo(xx, y)
    c.drawPath(P, stroke(color, 1.8 * size, a))

def notebook(c, x, y, w, rot=0, a=1.0, letters="FH", letters_p=1.0, seal=1.0, glow=0.0, ring=0.0, lab=True, tilt=0.0):
    """The black diary notebook, front cover, centred at (x, y); h = w * 1.38. Two glued-on gothic letters,
    a red wax seal on a cord. letters_p pops the letters in one by one; ring circles them in red."""
    if a <= 0: return
    h = w * 1.38
    c.save(); c.translate(x, y); c.rotate(rot)
    c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2 + w * .04, -h / 2 + w * .06, w, h), w * .03, w * .03, fill("#000000", .6 * a, w * .06))
    for k in range(4): c.drawRect(skia.Rect.MakeXYWH(-w / 2 + w * .05, -h / 2 + w * .02 + k * 2, w * .97, h - w * .03), fill("#e8dcc0" if k % 2 == 0 else "#b9ab8a", a))
    sh = skia.GradientShader.MakeLinear(points=[(-w / 2, -h / 2), (w / 2, h / 2)], colors=[col("#2a2a2e", a), col("#141416", a), col("#0b0b0d", a)], positions=[0, .55, 1])
    c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w * .96, h * .985), w * .025, w * .025, skia.Paint(Shader=sh, AntiAlias=True))
    c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w * .12, h * .985), fill("#060607", a * .9))
    c.drawLine(-w / 2 + w * .12, -h / 2 + 4, -w / 2 + w * .12, h / 2 - h * .02, stroke("#3a3a40", max(1.5, w * .006), a))
    c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2 + w * .18, -h / 2 + w * .07, w * .72, h * .985 - w * .14), w * .02, w * .02, stroke("#2c2c32", max(1.5, w * .006), a))
    lx, ly, sz = w * .05, -h * .08, w * .34
    if glow > 0: c.drawCircle(lx, ly - sz * .3, w * .36, fill("#ffe2a0", .22 * glow * a, w * .12))
    for i, ch in enumerate(letters):
        q = clamp(letters_p * len(letters) - i)
        if q <= 0: continue
        k = .5 + .5 * back(q)
        c.save(); c.translate(lx + (i - (len(letters) - 1) / 2) * w * .3, ly); c.scale(k, k)
        frak(c, ch, 0, 0, sz, LETTER, a * clamp(q * 2), glow=w * .02 if glow else 0)
        c.restore()
    if ring > 0:
        P = skia.Path(); P.addOval(skia.Rect.MakeXYWH(lx - w * .4, ly - sz * .95, w * .8, sz * 1.25))
        pm = skia.PathMeasure(P, False); sg = skia.Path(); pm.getSegment(0, pm.getLength() * eo(ring), sg, True)
        c.drawPath(sg, stroke(RED, max(3, w * .016), a * .95))
    if seal > 0:
        q = clamp(seal); sx, sy = w * .2, h * .3
        c.drawLine(-w / 2 + w * .06, h * .2, sx, sy - w * .03, stroke("#cdbb8a", max(1.5, w * .008), a * q))
        c.drawLine(-w / 2 + w * .06, h * .26, sx - w * .02, sy, stroke("#cdbb8a", max(1.5, w * .008), a * q))
        r = w * .085 * back(q)
        c.drawCircle(sx, sy, r, fill("#8e1f18", a)); c.drawCircle(sx, sy, r, stroke("#c0392b", max(1.5, w * .007), a))
        c.drawCircle(sx, sy, r * .55, stroke("#e0675a", max(1, w * .005), a * .8))
    if lab: text(c, "ILLUSTRATION", -w / 2 + w * .17, h / 2 - w * .05, max(9, w * .03), "sansb", "#6a6a72", a, align="l", spacing=2)
    c.restore()

def open_diary(c, x, y, w, a=1.0, p=1.0, head="1935", seed=1, rows=11, tea=0.0, hl=None, gap=None, red=0.0, lab="RECONSTRUCTION"):
    """Open diary, two pages, centred at (x, y); h = w * .68. p writes the scribble lines. hl=(row, prog) circles a
    line on the right page; gap=(row, prog) marks an empty day. tea browns the paper. red tints it."""
    if a <= 0: return
    h = w * .68
    c.save(); c.translate(x, y)
    c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2 - w * .02 + 12, -h / 2 + 20, w * 1.04, h * 1.04), 10, 10, fill("#000000", .6 * a, 24))
    c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2 - w * .02, -h / 2 - w * .015, w * 1.04, h + w * .03), 10, 10, fill("#121214", a))
    base = "#efe5cb"
    pc = base if tea <= 0 else "#%02x%02x%02x" % tuple(int(lerp(int(base[i:i + 2], 16), int("c9a873"[i - 1:i + 1], 16), clamp(tea))) for i in (1, 3, 5))
    for side in (-1, 1):
        L = -w / 2 if side < 0 else 0
        sh = skia.GradientShader.MakeLinear(points=[(0, 0), (side * w * .5, 0)], colors=[col("#b9ab8a", a), col(pc, a)], positions=[0, .12])
        c.drawRect(skia.Rect.MakeXYWH(L, -h / 2, w / 2, h), skia.Paint(Shader=sh, AntiAlias=True))
        if tea > 0:
            rnd = random.Random(seed + side)
            for _ in range(5): c.drawCircle(L + rnd.uniform(.1, .9) * w / 2, rnd.uniform(-.4, .4) * h, rnd.uniform(.06, .14) * w, fill("#8a5a24", .12 * tea * a, w * .03))
    if red > 0: c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), fill("#c0392b", .25 * red * a))
    c.drawLine(0, -h / 2, 0, h / 2, stroke("#8a7c62", 2, a))
    if head:
        frak(c, head, -w / 4, -h / 2 + w * .085, w * .055, "#2a2216", a * clamp(p * 3), )
    for side in (-1, 1):
        L = -w / 2 if side < 0 else 0
        for r in range(rows):
            q = clamp(p * rows * 2 - r - (0 if side < 0 else rows))
            yy = -h / 2 + w * .14 + r * (h - w * .2) / rows
            if gap and side > 0 and r == gap[0]: continue
            scribble(c, L + w * .05, yy, w * .4 * (.75 if (r + seed) % 4 == 3 else 1), a=a, p=q, seed=seed * 50 + r + (side + 1) * 13, size=w / 900)
    if hl and hl[1] > 0:
        r = hl[0]; yy = -h / 2 + w * .14 + r * (h - w * .2) / rows
        P = skia.Path(); P.addOval(skia.Rect.MakeXYWH(w * .025, yy - w * .04, w * .45, w * .055))
        pm = skia.PathMeasure(P, False); sg = skia.Path(); pm.getSegment(0, pm.getLength() * eo(hl[1]), sg, True)
        c.drawPath(sg, stroke(RED, max(3, w * .006), a))
    if gap and gap[1] > 0:
        r = gap[0]; yy = -h / 2 + w * .14 + r * (h - w * .2) / rows
        c.drawRect(skia.Rect.MakeXYWH(w * .03, yy - w * .03, w * .44, w * .04), stroke(RED, max(2, w * .004), a * eo(gap[1]), cap=False))
    if lab: text(c, lab, w * .48, h / 2 - w * .015, max(9, w * .014), "sansb", "#8c7d60", a, align="r", spacing=2)
    c.restore()

def speech_book(c, x, y, w, rot=0, a=1.0):
    """Thick published hardback: a collection of speeches (illustration, not the real cover). h = w * 1.4."""
    h = w * 1.4
    c.save(); c.translate(x, y); c.rotate(rot)
    c.drawRect(skia.Rect.MakeXYWH(-w / 2 + 14, -h / 2 + 20, w, h), fill("#000000", .55 * a, 22))
    c.drawRect(skia.Rect.MakeXYWH(-w / 2 + w * .06, -h / 2 + w * .03, w, h), fill("#e8dcc0", a))
    c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), fill("#3c2a20", a))
    c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w * .1, h), fill("#2a1c15", a))
    c.drawRect(skia.Rect.MakeXYWH(-w / 2 + w * .16, -h / 2 + w * .1, w * .76, h - w * .2), stroke(GOLD, max(1.5, w * .008), a * .8, cap=False))
    for i, (s, sz, k) in enumerate((("SPEECHES", .1, "serifb"), ("AND", .06, "serif"), ("PROCLAMATIONS", .085, "serifb"), ("1932 – 1945", .065, "serif"))):
        text(c, s, w * .04, -h * .2 + i * w * .14, w * sz * (.82 if s == "PROCLAMATIONS" else 1), k, GOLD, a)
    c.drawLine(-w * .2, h * .2, w * .28, h * .2, stroke(GOLD, 2, a * .7))
    text(c, "ed. MAX DOMARUS", w * .04, h * .3, w * .06, "sansb", GOLD, a, spacing=2)
    text(c, "ILLUSTRATION", w * .04, h / 2 - w * .05, max(9, w * .03), "sansb", "#8c7d60", a, spacing=2)
    c.restore()

def plane(c, x, y, s=1.0, a=1.0, rot=0.0, color="#0c0d12", rim=None):
    """Three-engine transport plane seen from above, nose pointing up (rot in degrees)."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    P = skia.Path(); P.addRoundRect(skia.Rect.MakeXYWH(-16, -90, 32, 190), 16, 16)
    Wg = skia.Path(); Wg.moveTo(-150, 0); Wg.lineTo(150, 0); Wg.lineTo(140, 26); Wg.lineTo(-140, 26); Wg.close()
    Tl = skia.Path(); Tl.moveTo(-55, 78); Tl.lineTo(55, 78); Tl.lineTo(50, 96); Tl.lineTo(-50, 96); Tl.close()
    for Q in (P, Wg, Tl):
        if rim: c.drawPath(Q, fill(rim, .5 * a, 10))
    for Q in (P, Wg, Tl): c.drawPath(Q, fill(color, a))
    for ex, ey in ((-70, -6), (70, -6), (0, -98)): c.drawCircle(ex, ey, 13, fill("#2a2e38", a))
    if rim:
        for Q in (P, Wg, Tl): c.drawPath(Q, stroke(rim, 2, a * .8))
    c.restore()

def fire(c, x, y, s, a=1.0, t=0.0, smoke=1.0):
    """Flames and rising smoke; (x, y) = base."""
    if a <= 0: return
    c.drawCircle(x, y - 30 * s, 110 * s, fill("#ff8a3a", .16 * a, 40 * s))
    for j in range(5):
        ph = t * 3 + j * 1.3; hh = (70 + 30 * math.sin(ph)) * s; ww = (26 + 8 * math.sin(ph * 1.7)) * s
        fx = x + (j - 2) * 22 * s
        P = skia.Path(); P.moveTo(fx - ww, y); P.quadTo(fx - ww * .6, y - hh * .6, fx + math.sin(ph) * 8 * s, y - hh); P.quadTo(fx + ww * .6, y - hh * .5, fx + ww, y); P.close()
        c.drawPath(P, fill("#ffb347" if j % 2 else "#ff6a2a", .85 * a))
    for j in range(6):
        age = (t * .25 + j / 6) % 1
        c.drawCircle(x + age * 60 * s + math.sin(j) * 20 * s, y - 80 * s - age * 320 * s, (24 + age * 60) * s, fill("#5a5f6e", .22 * a * smoke * (1 - age), 14 * s))

def wreck(c, x, base, s=1.0, a=1.0, t=0.0, burn=1.0):
    """Broken plane on the ground at night."""
    c.save(); c.translate(x, base); c.scale(s, s)
    c.drawOval(skia.Rect.MakeXYWH(-330, -20, 660, 50), fill("#000000", .5 * a, 16))
    P = skia.Path(); P.moveTo(-260, 0); P.lineTo(-40, -70); P.lineTo(-10, -40); P.lineTo(-30, 0); P.close()
    c.drawPath(P, fill("#14161c", a))
    Q = skia.Path(); Q.moveTo(20, -10); Q.lineTo(200, -110); Q.lineTo(240, -96); Q.lineTo(230, -60); Q.lineTo(60, 10); Q.close()
    c.drawPath(Q, fill("#181a21", a))
    c.drawLine(-200, -10, -120, -150, stroke("#14161c", 18, a)); c.drawLine(120, 0, 300, 30, stroke("#14161c", 14, a))
    for k in range(4): c.drawRect(skia.Rect.MakeXYWH(-180 + k * 40, -40 - k * 9, 18, 12), fill("#ffb347", .35 * a * burn))
    c.restore()
    if burn > 0: fire(c, x - 30 * s, base - 20 * s, s, a=a * burn, t=t)

def barn(c, x, base, w, a=1.0, hay=1.0, glow=0.0):
    """Barn with an open hayloft door."""
    h = w * .7
    P = skia.Path(); P.moveTo(x - w / 2, base); P.lineTo(x - w / 2, base - h * .62); P.lineTo(x, base - h); P.lineTo(x + w / 2, base - h * .62); P.lineTo(x + w / 2, base); P.close()
    c.drawPath(P, fill("#1b1712", a)); c.drawPath(P, stroke("#3a2f22", 3, a))
    for k in range(9): c.drawLine(x - w / 2 + k * w / 8, base - 6, x - w / 2 + k * w / 8, base - h * .6, stroke("#120f0b", 3, a))
    dx, dy, dw, dh = x - w * .13, base - h * .78, w * .26, h * .22
    c.drawRect(skia.Rect.MakeXYWH(dx, dy, dw, dh), fill("#0a0806", a))
    if glow: c.drawRect(skia.Rect.MakeXYWH(dx - 10, dy - 10, dw + 20, dh + 20), fill("#ffcf7a", .25 * glow * a, 20))
    if hay > 0:
        rnd = random.Random(3)
        for k in range(30): c.drawLine(dx + rnd.uniform(0, dw), dy + dh, dx + rnd.uniform(0, dw), dy + dh - rnd.uniform(dh * .3, dh * .9), stroke("#c9a85a", 2, a * hay))
    c.drawRect(skia.Rect.MakeXYWH(x - w * .12, base - h * .42, w * .24, h * .42), fill("#0d0b08", a))

def tv_camera(c, x, base, s=1.0, a=1.0, flip=False, rim="#3a4156"):
    c.save(); c.translate(x, base); c.scale(-s if flip else s, s)
    for dx in (-60, 0, 60): c.drawLine(0, -150, dx, 0, stroke("#0b0c10", 8, a))
    c.drawRoundRect(skia.Rect.MakeXYWH(-70, -230, 140, 80), 10, 10, fill("#0b0c10", a))
    c.drawRoundRect(skia.Rect.MakeXYWH(-70, -230, 140, 80), 10, 10, stroke(rim, 2.5, a))
    c.drawRect(skia.Rect.MakeXYWH(70, -215, 60, 50), fill("#0b0c10", a)); c.drawCircle(130, -190, 24, fill("#1d2230", a)); c.drawCircle(130, -190, 24, stroke(rim, 2.5, a))
    c.drawCircle(-46, -214, 6, fill(RED, a))
    c.restore()

def press_room(ctx, t, a=1.0, flash=1.0, speaker=None, books=1.0, banner="PRESSEKONFERENZ · HAMBURG"):
    """Packed press room: banner, table with a stack of black notebooks, TV cameras, crowd, camera flashes."""
    c, W, H, cx = ctx.c, ctx.W, ctx.H, ctx.cx
    c.drawRect(skia.Rect.MakeXYWH(cx - 760, 120, 1520, 520), fill("#1a1d27", a))
    for k in range(16): c.drawRect(skia.Rect.MakeXYWH(cx - 760 + k * 95, 120, 46, 520), fill("#151821", a))
    c.drawRect(skia.Rect.MakeXYWH(cx - 430, 160, 860, 70), fill("#0d1016", a))
    text(c, banner, cx, 207, 32, "sansb", GOLD, a * .9, spacing=6)
    if speaker: speaker()
    else:
        for k, xx in enumerate((cx - 300, cx + 300)): figure(c, xx, 700, .95, a=a, hat=False, rim=EXEC)
    c.drawRect(skia.Rect.MakeXYWH(cx - 640, 640, 1280, 40), fill("#2a2216", a))
    c.drawRect(skia.Rect.MakeXYWH(cx - 620, 680, 1240, 120), fill("#1d1810", a))
    if books > 0:
        for k in range(6):
            c.save(); c.translate(cx - 30 + (k % 2) * 8, 630 - k * 16); c.scale(1, .3)
            c.drawRect(skia.Rect.MakeXYWH(-110, -110, 220, 220), fill("#111113", a * books)); c.drawRect(skia.Rect.MakeXYWH(-110, -110, 220, 220), stroke("#e8dcc0", 3, a * books * .7))
            c.restore()
        notebook(c, cx + 190, 560, 110, rot=6, a=a * books, lab=False)
        notebook(c, cx - 230, 565, 104, rot=-8, a=a * books, lab=False, letters_p=1)
    tv_camera(c, cx - 760, 900, 1.2, a); tv_camera(c, cx + 760, 900, 1.2, a, flip=True)
    crowd(c, cx, H + 70, n=11, s=.9, spread=170, rim=CROWD, seed=4, t=t, a=a)
    if flash > 0:
        rnd = random.Random(int(t * 4))
        for _ in range(int(2 * flash)):
            if rnd.random() < .55:
                fx, fy = rnd.uniform(cx - 800, cx + 800), rnd.uniform(H * .7, H * .95)
                c.drawCircle(fx, fy, 90, fill("#ffffff", .35 * a, 40)); c.drawCircle(fx, fy, 14, fill("#ffffff", .9 * a, 4))

def G(lon, lat, k=118, ox=960, oy=560, lon0=10.4, lat0=51.2):
    return ox + (lon - lon0) * k * .63, oy - (lat - lat0) * k

_DE = [(6.0, 51.8), (6.9, 53.5), (8.5, 53.6), (8.9, 54.9), (10.0, 54.8), (11.0, 54.0), (12.5, 54.5), (14.2, 53.9), (14.6, 52.6), (14.8, 51.0),
       (13.9, 50.7), (12.1, 50.3), (13.8, 48.8), (13.0, 47.5), (10.2, 47.3), (7.6, 47.6), (8.2, 49.0), (6.4, 49.5), (6.1, 50.8)]
_BORDER = [(10.9, 54.0), (10.7, 53.4), (11.6, 52.9), (10.5, 52.0), (10.0, 51.4), (10.2, 50.6), (11.3, 50.3), (12.1, 50.3)]
def germany(ctx, a=1.0, border=1.0, **kw):
    """Stylised map of Germany (not to exact scale) with the East-West border dashed."""
    c = ctx.c
    for i in range(-8, 9): c.drawLine(ctx.cx + i * 140, 40, ctx.cx + i * 140 + 60, ctx.H - 40, stroke("#ffffff", 1, .05 * a, cap=False))
    P = skia.Path(); x0, y0 = G(*_DE[0], **kw); P.moveTo(x0, y0)
    for p in _DE[1:]: P.lineTo(*G(*p, **kw))
    P.close(); c.drawPath(P, fill("#1b2030", a)); c.drawPath(P, stroke("#3a4156", 3, a))
    if border > 0: dashed(c, [G(*p, **kw) for p in _BORDER], border, color="#7d8496", w=3, dash=14, a=a * .8)

def magnifier(c, x, y, r, a=1.0):
    c.drawCircle(x, y, r, fill("#cfe8ff", .08 * a)); c.drawCircle(x, y, r, stroke("#c9ccd4", r * .12, a))
    c.drawLine(x + r * .72, y + r * .72, x + r * 1.6, y + r * 1.6, stroke("#6b4a2b", r * .22, a))

def teacup(c, x, y, s=1.0, a=1.0, tilt=0.0, t=0.0):
    c.save(); c.translate(x, y); c.rotate(-tilt * 60); c.scale(s, s)
    P = skia.Path(); P.moveTo(-70, -60); P.lineTo(70, -60); P.quadTo(66, 40, 0, 46); P.quadTo(-66, 40, -70, -60); P.close()
    c.drawPath(P, fill("#e8e2d2", a)); c.drawPath(P, stroke(GOLD, 3, a))
    c.drawArc(skia.Rect.MakeXYWH(56, -40, 46, 50), -90, 180, False, stroke("#e8e2d2", 10, a))
    c.drawOval(skia.Rect.MakeXYWH(-66, -68, 132, 18), fill("#7a4a1c", a))
    c.restore()
    if tilt > .5:
        for k in range(8):
            q = (t * 2 + k / 8) % 1
            c.drawCircle(x - 90 * s - q * 30 * s, y - 40 * s + q * 220 * s, 7 * s, fill("#8a5a24", .8 * a))

def office(c, cx, base, w=520, a=1.0, sign="", lit=.5, seed=6):
    h = w * 1.5; L = cx - w / 2; rnd = random.Random(seed)
    c.drawRect(skia.Rect.MakeXYWH(L, base - h, w, h), fill("#20242f", a)); c.drawRect(skia.Rect.MakeXYWH(L, base - h, w, h), stroke("#353b4c", 3, a))
    for r in range(11):
        for k in range(6):
            on = rnd.random() < lit
            c.drawRect(skia.Rect.MakeXYWH(L + 30 + k * (w - 60) / 6, base - h + 40 + r * (h - 120) / 11, (w - 60) / 6 - 16, (h - 120) / 11 - 18), fill("#ffcf7a" if on else "#141720", a * (.8 if on else 1)))
    if sign: text(c, sign, cx, base - h - 22, 34, "sansb", GOLD, a, spacing=6)

def tv(c, x, y, w, a=1.0, inner=None):
    h = w * .75
    c.drawRoundRect(skia.Rect.MakeXYWH(x - w / 2 - 30, y - h / 2 - 30, w + 60, h + 60), 30, 30, fill("#3a2a1c", a))
    c.drawRoundRect(skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h), 40, 40, fill("#1e2a3a", a))
    if inner:
        c.save(); P = skia.Path(); P.addRoundRect(skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h), 40, 40); c.clipPath(P, True); inner(); c.restore()
    for k in range(0, int(h), 6): c.drawLine(x - w / 2, y - h / 2 + k, x + w / 2, y - h / 2 + k, stroke("#000000", 1, .15 * a, cap=False))
    c.drawRoundRect(skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h), 40, 40, stroke("#0d1016", 6, a))

def quote_card(c, x, y, w, lines, p=1.0, a=1.0, rot=0.0, src=None, size=34):
    h = 80 + len(lines) * size * 1.5 + (40 if src else 0)
    card(c, x, y, w, h, rot=rot, a=a, color="#f1e6cb")
    for i, ln in enumerate(lines): typed(c, ln, 40, 70 + i * size * 1.5, size, clamp(p * len(lines) - i), "type", "#1d1a14", a)
    if src: text(c, src, w - 40, h - 30, size * .6, "sansb", "#6a5a3a", a * seg(p, .9, 1), align="r", spacing=2)
    c.restore()

def name_card(c, x, y, w, l1, l2="", l3="", a=1.0, rot=-1.5):
    h = 120 + (50 if l2 else 0) + (44 if l3 else 0)
    card(c, x, y, w, h, rot=rot, a=a)
    text(c, l1, w / 2, 76, 46, "typeb", INK, a)
    if l2: text(c, l2, w / 2, 130, 30, "type", "#3b3324", a)
    if l3: text(c, l3, w / 2, 174, 28, "type", "#3b3324", a)
    c.restore()

def bench(c, cx, base, w=1400, a=1.0, lab="LANDGERICHT HAMBURG"):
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

def yacht(c, x, y, s=1.0, a=1.0, t=0.0):
    c.save(); c.translate(x, y + math.sin(t * 1.4) * 4); c.scale(s, s)
    P = skia.Path(); P.moveTo(-260, -40); P.lineTo(240, -40); P.lineTo(300, -70); P.lineTo(200, 20); P.lineTo(-220, 20); P.close()
    c.drawPath(P, fill("#0c0d12", a)); c.drawLine(-240, -30, 250, -30, stroke(GOLD, 3, a * .7))
    c.drawRect(skia.Rect.MakeXYWH(-140, -100, 240, 60), fill("#0c0d12", a))
    for k in range(5): c.drawRect(skia.Rect.MakeXYWH(-120 + k * 44, -86, 22, 22), fill(GOLD, a * .6))
    for k in (-200, 180): c.drawLine(k, -40, k, -230, stroke("#0c0d12", 6, a))
    c.restore()

def shield(c, x, y, s, a=1.0, color=EXEC):
    P = skia.Path(); P.moveTo(x - 60 * s, y - 70 * s); P.lineTo(x + 60 * s, y - 70 * s); P.lineTo(x + 56 * s, y + 10 * s); P.quadTo(x + 40 * s, y + 60 * s, x, y + 80 * s)
    P.quadTo(x - 40 * s, y + 60 * s, x - 56 * s, y + 10 * s); P.close()
    c.drawPath(P, fill("#1d2230", a)); c.drawPath(P, stroke(color, 5 * s, a)); c.drawCircle(x, y, 22 * s, stroke(color, 4 * s, a))

def columns(c, x, base, s, a=1.0, color="#cfc6b0"):
    c.save(); c.translate(x, base); c.scale(s, s)
    P = skia.Path(); P.moveTo(-110, -170); P.lineTo(0, -220); P.lineTo(110, -170); P.close(); c.drawPath(P, fill(color, a))
    for k in range(4): c.drawRect(skia.Rect.MakeXYWH(-90 + k * 52, -160, 26, 140), fill(color, a))
    c.drawRect(skia.Rect.MakeXYWH(-115, -20, 230, 20), fill(color, a)); c.restore()

def shelves(c, cx, cy, w, h, a=1.0, seed=2, glow_i=None):
    rnd = random.Random(seed); rows = 4
    c.drawRect(skia.Rect.MakeXYWH(cx - w / 2, cy - h / 2, w, h), fill("#15171e", a))
    for r in range(rows):
        y = cy - h / 2 + (r + 1) * h / rows
        c.drawRect(skia.Rect.MakeXYWH(cx - w / 2, y - 10, w, 12), fill("#3a2f22", a))
        x = cx - w / 2 + 20
        while x < cx + w / 2 - 40:
            bw = rnd.uniform(26, 40); bh = h / rows * rnd.uniform(.6, .85)
            colr = "#111113" if rnd.random() < .7 else "#2a2e38"
            c.drawRect(skia.Rect.MakeXYWH(x, y - 10 - bh, bw, bh), fill(colr, a)); c.drawRect(skia.Rect.MakeXYWH(x, y - 10 - bh, bw, bh), stroke("#3a3f4e", 1.5, a))
            x += bw + 4

# ------------------------------------------------------------------ cold open
def sc_cold(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        press_room(ctx, t, flash=1)
        label(c, "MONDAY 25 APRIL 1983 · HAMBURG, WEST GERMANY", cx, 70, 26, seg(t, .2, 1.6))
        chip(c, "A STACK OF BLACK NOTEBOOKS", cx, 330, a=ap(t, d * .72), size=32)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        c.drawCircle(cx, cy + 40, 480, fill("#ffcf7a", .05, 120))
        notebook(c, cx, cy + 90, 380, rot=-3, seal=seg(t, d * .3, d * .45), letters_p=ap(t, .2, .9))
        chip(c, "TWO GOTHIC INITIALS", cx - 440, cy - 40, a=ap(t, .6), size=28)
        chip(c, "WAX SEALS ON CORDS", cx + 450, cy + 300, a=ap(t, d * .3), size=28, color=RED)
        text(c, "“the secret diaries of Adolf Hitler”", cx, 130, 54, "serifb", WHITE, ap(t, d * .5))
        chip(c, "60 VOLUMES", cx + 440, cy - 40, a=ap(t, d * .82), size=36)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        label(c, "PAID BY STERN MAGAZINE", cx, 70, 26, seg(t, .1, 1.2))
        panel(c, cx, 200, 920, 160)
        counter(c, 9300000 * eo(seg(t, .3, d * .35)), cx, 236, 96)
        chip(c, "MORE THAN 9 MILLION MARKS", cx, 340, a=ap(t, d * .3), size=28, color=WHITE)
        for k in range(3):
            figure(c, cx - 640 + k * 190, H + 40, .85, hat=False, rim=EXP, a=ap(t, d * .3 + k * .15))
            mark(c, cx - 640 + k * 190, H - 330, 60, seg(t, d * .36 + k * .15, d * .36 + k * .15 + .5), True)
        chip(c, "3 HANDWRITING EXPERTS", cx - 450, H - 430, a=ap(t, d * .35), size=28)
        figure(c, cx + 450, H + 40, 1.25, hat=False, rim=HIST, a=ap(t, d * .6))
        chip(c, "HUGH TREVOR-ROPER", cx + 450, H - 470, a=ap(t, d * .62), size=30, color=HIST)
        chip(c, "VOUCHED FOR THEM IN PRINT", cx + 450, H - 390, a=ap(t, d * .75), size=26, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        k = seg(t, d * .36, d * .44)
        def A():
            press_room(ctx, t, flash=1.6, speaker=lambda: figure(c, cx, 700, 1.15, hat=False, rim=HIST))
            text(c, "and his doubts come out", cx, 330, 54, "serifb", GOLD, ap(t, d * .15))
        def B():
            c.drawCircle(cx, cy + 60, 420, fill("#ffcf7a", .06, 120))
            notebook(c, cx, cy + 120, 330, rot=2, glow=.5 + .5 * math.sin(t * 2))
            text(c, "WHO WROTE THEM?", cx, 150, 90, "disp", WHITE, ap(t, d * .45))
            chip(c, "A MISTAKE ON EVERY COVER", cx, H - 50, a=ap(t, d * .75), size=34, color=RED)
        xfade(c, k, A, B)
        c.restore()

def sc_title(ctx):
    c, cx, cy, t = ctx.c, ctx.cx, ctx.cy, ctx.t
    c.drawCircle(cx, cy - 20, 420, fill("#ffcf7a", .05, 120))
    notebook(c, cx, cy - 250, 130, a=ap(t, .1, .6), lab=False)
    label(c, "CASE CLOSED FILES  ·  NO. 008", cx, cy - 90, 26, seg(t, .1, .7))
    text(c, "THE HITLER", cx, cy + 40 + (1 - ap(t, .2, .6)) * 30, 120, "disp", WHITE, ap(t, .2, .6), spacing=4)
    text(c, "DIARIES", cx, cy + 180 + (1 - ap(t, .5, .6)) * 30, 150, "disp", GOLD, ap(t, .5, .6), spacing=8)
    text(c, "A true story · Hamburg, 1983", cx, cy + 270, 34, "serif", WHITE, ap(t, 1.0) * .8)

# ------------------------------------------------------------------ the crash
def sc_crash(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        fire(c, cx, H + 40, 2.2, a=.35, t=t)
        label(c, "38 YEARS EARLIER", cx, cy - 200, 34, seg(t, .1, 1.0))
        text(c, "1945", cx, cy + 60, 240, "disp", GOLD, ap(t, .3, .7))
        text(c, "the last days of the war", cx, cy + 170, 46, "serifb", WHITE, ap(t, .8))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        kw = dict(k=150, ox=900, oy=520, lon0=12.0, lat0=51.6)
        germany(ctx, **kw)
        bx, by = G(13.4, 52.52, **kw); px, py = G(13.85, 50.83, **kw)
        pin(c, bx, by, 1.4, "BERLIN", ap(t, .2), color=WHITE, below=False)
        label(c, "APRIL 1945 · BERLIN SURROUNDED", cx, 70, 26, seg(t, .1, 1.2))
        for j in range(5):
            q = seg(t, .6 + j * .35, d * .42 + j * .35)
            ex, ey = bx - 120 + j * 70, H + 120
            hx, hy = lerp(bx, ex, q), lerp(by, ey, q)
            if 0 < q < 1: plane(c, hx, hy, .3, rot=math.degrees(math.atan2(ex - bx, -(ey - by))), rim=GOLD)
        chip(c, "ABOUT 10 PLANES", cx + 560, 250, a=ap(t, d * .2), size=32)
        q = seg(t, d * .5, d * .75)
        if q > 0:
            hx, hy = lerp(bx, px, q), lerp(by, py, q) - math.sin(q * math.pi) * 30
            if q < 1: plane(c, hx, hy, .32, rot=170 + q * 60, rim=RED)
            else: fire(c, px, py + 10, .5, t=t)
            dashed(c, [(bx, by), (px, py)], q, color=RED, w=4)
        pin(c, px, py, 1.4, "BÖRNERSDORF, NEAR DRESDEN", seg(t, d * .72, d * .8), color=RED)
        chip(c, "21 APRIL 1945 · ONE CRASHES", cx + 560, 340, a=ap(t, d * .78), size=30, color=RED)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        c.drawRect(skia.Rect.MakeXYWH(-50, H * .78, W + 100, H), fill("#0c0e12"))
        for k in range(30): tree(c, 40 + k * 66, H * .8, .5 + (k % 3) * .1, color="#0a0c10", seed=k)
        wreck(c, cx, H * .86, 1.3, t=t)
        label(c, "BÖRNERSDORF · 21 APRIL 1945", cx, 70, 26, seg(t, .1, 1.2))
        chip(c, "CARGO: HITLER'S PAPERS?", cx, 200, a=ap(t, d * .12), size=40)
        text(c, "as his pilot, Hans Baur, later wrote", cx, 300, 36, "serifb", WHITE, ap(t, d * .25))
        stamp(c, "THE CRASH WAS REAL", cx - 420, cy + 60, 58, seg(t, d * .52, d * .52 + .35), rot=-8)
        chip(c, "WHAT WAS ON BOARD? NOBODY KNEW", cx + 330, H - 70, a=ap(t, d * .75), size=30, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        c.drawRect(skia.Rect.MakeXYWH(-50, H * .78, W + 100, H), fill("#0c0e12"))
        wreck(c, cx, H * .86, 1.3, t=t, burn=.15, a=.6)
        text(c, "?", cx, cy + 40, 300, "disp", GOLD, ap(t, .2) * (.6 + .4 * math.sin(t * 2.4) ** 2))
        text(c, "A GAP IN HISTORY", cx, 140, 70, "disp", WHITE, ap(t, d * .3))
        text(c, "exactly what a forger needs", cx, H - 70, 46, "serifb", GOLD, ap(t, d * .62))
        c.restore()

# ------------------------------------------------------------------ the forger
def sc_forger(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        figure(c, cx - 380, H + 40, 1.55, hat=False, rim=KUJ)
        name_card(c, cx + 300, cy - 120, 640, "KONRAD KUJAU", "born 1938, Löbau", "(later East Germany)", a=ap(t, .2))
        chip(c, "1957: MOVES WEST, NEAR STUTTGART", cx + 300, cy + 200, a=ap(t, d * .62), size=30)
        label(c, "THE FORGER", cx, 70, 28, seg(t, .1, 1.0), KUJ)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        label(c, "MANY BRUSHES WITH THE LAW", cx, 70, 26, seg(t, .1, 1.2), KUJ)
        q1 = ap(t, d * .15)
        if q1 > 0:
            card(c, cx - 480, cy - 30, 360, 240, rot=-4, a=q1)
            for k in range(2): scribble(c, 60, 100 + k * 70, 240, a=q1, p=1, seed=k + 3, size=2.2)
            c.restore()
            chip(c, "1960s · AUTOGRAPHS", cx - 480, cy + 170, a=q1, size=28)
        q2 = ap(t, d * .35)
        if q2 > 0:
            c.drawRoundRect(skia.Rect.MakeXYWH(cx - 170, cy - 150, 340, 240), 14, 14, fill("#2a2216", q2))
            for k in range(4): c.drawCircle(cx - 110 + k * 74, cy - 40, 26, fill(GOLD, q2 * .8)); c.drawRect(skia.Rect.MakeXYWH(cx - 120 + k * 74, cy - 120, 20, 60), fill(RED, q2 * .7))
            chip(c, "1970s · WAR MEMORABILIA", cx, cy + 170, a=q2, size=28)
        q3 = ap(t, d * .55)
        if q3 > 0:
            painting(c, cx + 480, cy - 30, 300, 240, a=q3, seed=12)
            chip(c, "PAINTINGS “BY HITLER”", cx + 480, cy + 170, a=q3, size=28)
        stamp(c, "MANY WERE HIS OWN WORK", cx, H - 120, 54, seg(t, d * .8, d * .8 + .35), rot=-4)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        name_card(c, cx, cy - 200, 620, "KONRAD FISCHER", "dealer", a=ap(t, .1), rot=2)
        stamp(c, "ALIAS", cx + 230, cy - 40, 54, seg(t, d * .22, d * .22 + .35), rot=-12)
        bx = cx
        dashed(c, [(bx, cy + 60), (bx, H - 40)], 1, color="#7d8496", w=3)
        label(c, "EAST", bx - 400, cy + 120, 30, ap(t, d * .4), WHITE, rule=False)
        label(c, "WEST", bx + 400, cy + 120, 30, ap(t, d * .4), WHITE, rule=False)
        for k in range(3):
            q = seg(t, d * .5 + k * .5, d * .5 + k * .5 + 1.6)
            if q > 0: envelope(c, lerp(bx - 520, bx + 420, eo(q)), cy + 260 + k * 60, 130, rot=-4 + k * 3, a=clamp(q * 4))
        chip(c, "“RARE PAPERS, SMUGGLED OUT”", cx, cy + 140, a=ap(t, d * .45), size=28, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        label(c, "THE LATE 1970s · SOMETHING BIGGER", cx, 70, 26, seg(t, .1, 1.3), KUJ)
        open_diary(c, cx, cy + 50, 1050, p=seg(t, .3, d * .9), head="1935", seed=2)
        chip(c, "A “HITLER DIARY” · JANUARY – JUNE 1935", cx, 170, a=ap(t, d * .45), size=30)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        figure(c, cx - 380, H + 40, 1.45, hat=False, rim=STI)
        notebook(c, cx - 300, H - 60, 120, rot=-10, lab=False)
        name_card(c, cx + 50, 200, 600, "FRITZ STIEFEL", "collector, Stuttgart", a=ap(t, .2), rot=-1)
        q = ap(t, d * .55, .6)
        figure(c, cx + 450, H + 40, 1.45, hat=False, rim=HEID, a=q)
        chip(c, "A REPORTER", cx + 450, H - 500, a=ap(t, d * .62), size=34, color=HEID)
        c.restore()

# ------------------------------------------------------------------ the reporter
def sc_reporter(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        figure(c, cx - 380, H + 40, 1.55, hat=False, rim=HEID)
        name_card(c, cx + 300, cy - 140, 640, "GERD HEIDEMANN", "reporter, Stern", "since 1955", a=ap(t, .2))
        chip(c, "TIRELESS RESEARCHER", cx + 300, cy + 140, a=ap(t, d * .45), size=30)
        chip(c, "COLLECTS THE NAZI PAST", cx + 300, cy + 240, a=ap(t, d * .7), size=30, color=WHITE)
        label(c, "THE REPORTER", cx, 70, 28, seg(t, .1, 1.0), HEID)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        sea(ctx, t, H * .7)
        yacht(c, cx, H * .7, 1.6, t=t)
        label(c, "1973 · CARIN II · ONCE HERMANN GÖRING'S YACHT", cx, 70, 26, seg(t, .1, 1.4))
        text(c, "DEBT", cx - 380, 230, 44, "sansb", RED, ap(t, d * .55))
        bar(c, cx - 300, 200, 640, 34, eo(seg(t, d * .55, d * .95)), RED)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        figure(c, cx - 460, H + 40, 1.35, hat=False, rim=STI)
        figure(c, cx + 460, H + 40, 1.35, hat=False, rim=HEID)
        c.drawCircle(cx, cy + 80, 220, fill("#ffcf7a", .1, 80))
        notebook(c, cx, cy + 90, 230, rot=-4, glow=.6)
        chip(c, "1979 OR 1980? ACCOUNTS DIFFER", cx, 110, a=ap(t, d * .25), size=30, color=WHITE)
        q = ap(t, d * .55)
        if q > 0:
            for k, (ox, oy, r) in enumerate(((cx + 340, 420, 14), (cx + 380, 370, 20))): c.drawCircle(ox, oy, r, fill("#e8e2d2", q * .8))
            c.drawRoundRect(skia.Rect.MakeXYWH(cx + 360, 180, 360, 170), 80, 80, fill("#e8e2d2", q * .9))
            plane(c, cx + 540, 265, .38, a=q, rot=100)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        label(c, "FISCHER'S STORY", cx, 70, 28, seg(t, .1, 1.0), KUJ)
        xs = [cx - 600, cx - 200, cx + 200, cx + 600]
        dashed(c, [(xs[0], cy), (xs[3], cy)], seg(t, .3, d * .75), color=GOLD, w=4)
        q = ap(t, .2)
        if q > 0: wreck(c, xs[0], cy + 60, .45, a=q, t=t); text(c, "THE WRECK", xs[0], cy + 170, 30, "sansb", WHITE, q, spacing=3)
        q = ap(t, d * .25)
        if q > 0: barn(c, xs[1], cy + 90, 260, a=q, glow=1); text(c, "A HAYLOFT", xs[1], cy + 170, 30, "sansb", WHITE, q, spacing=3)
        q = ap(t, d * .45)
        if q > 0:
            for k in range(3): notebook(c, xs[2] - 50 + k * 50, cy - 10, 90, rot=-8 + k * 8, a=q, lab=False)
            text(c, "DECADES IN THE EAST", xs[2], cy + 170, 30, "sansb", WHITE, q, spacing=3)
        q = ap(t, d * .68)
        if q > 0:
            for k in range(3): envelope(c, xs[3] - 40 + k * 40, cy - 20 + k * 20, 120, rot=-6 + k * 6, a=q)
            text(c, "A FEW AT A TIME", xs[3], cy + 170, 30, "sansb", WHITE, q, spacing=3)
        text(c, "“There were many more.”", cx, cy - 220, 56, "serifb", GOLD, ap(t, .4))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        office(c, cx + 380, H + 20, 460, sign="STERN · HAMBURG")
        figure(c, cx - 420, H + 40, 1.4, hat=False, rim=HEID)
        notebook(c, cx - 340, H - 60, 110, rot=8, lab=False)
        text(c, "THE SCOOP", cx - 180, 200, 80, "disp", WHITE, ap(t, .2))
        text(c, "OF THE CENTURY?", cx - 180, 300, 70, "disp", GOLD, ap(t, d * .3))
        c.restore()

# ------------------------------------------------------------------ the deal
def sc_deal(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        label(c, "GRUNER + JAHR · STERN'S PARENT COMPANY", cx, 70, 26, seg(t, .1, 1.4), EXEC)
        for k, (x, s) in enumerate(((cx - 520, 1.1), (cx - 220, .95), (cx + 220, .95), (cx + 520, 1.1))): figure(c, x, H * .78, s, hat=False, rim=EXEC, a=ap(t, .1 + k * .15))
        c.drawOval(skia.Rect.MakeXYWH(cx - 700, H * .72, 1400, 220), fill("#2a2216")); c.drawOval(skia.Rect.MakeXYWH(cx - 700, H * .72, 1400, 220), stroke("#4a3a26", 4))
        notebook(c, cx, H * .78, 150, rot=80, lab=False)
        stamp(c, "IN GREAT SECRECY", cx, 260, 70, seg(t, d * .45, d * .45 + .35), rot=-6)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        label(c, "THE PRICE OF ONE VOLUME", cx, 70, 26, seg(t, .1, 1.2))
        base = H - 160
        h1 = 120 * eo(seg(t, .3, 1.2)); h2 = 300 * eo(seg(t, d * .45, d * .85))
        c.drawRect(skia.Rect.MakeXYWH(cx - 420, base - h1, 260, h1), fill(GOLD))
        c.drawRect(skia.Rect.MakeXYWH(cx + 160, base - h2, 260, h2), fill(RED))
        c.drawLine(cx - 600, base, cx + 600, base, stroke("#3a4156", 4))
        text(c, "DM 85,000", cx - 290, base - h1 - 40, 64, "disp", GOLD, ap(t, .5))
        text(c, "AT FIRST", cx - 290, base + 60, 30, "sansb", WHITE, ap(t, .5), spacing=4)
        if h2 > 1: text(c, "DM 200,000+", cx + 290, base - h2 - 40, 64, "disp", RED, ap(t, d * .6))
        text(c, "LATER", cx + 290, base + 60, 30, "sansb", WHITE, ap(t, d * .6), spacing=4)
        chip(c, "BY ONE ACCOUNT", cx, 190, a=ap(t, d * .2), size=28, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        xs = (cx - 560, cx, cx + 560)
        office(c, xs[0], cy + 230, 220, lit=.6)
        text(c, "THE COMPANY", xs[0], cy + 300, 30, "sansb", EXEC, 1, spacing=3)
        figure(c, xs[1], cy + 230, .9, hat=False, rim=HEID); text(c, "HEIDEMANN", xs[1], cy + 300, 30, "sansb", HEID, 1, spacing=3)
        figure(c, xs[2], cy + 230, .9, hat=False, rim=KUJ, a=ap(t, d * .2)); text(c, "“FISCHER”", xs[2], cy + 300, 30, "sansb", KUJ, ap(t, d * .2), spacing=3)
        dashed(c, [(xs[0] + 140, cy - 220), (xs[2] - 100, cy - 220)], 1, color="#3a4156", w=3)
        for j in range(8):
            q = clamp((t - .4 - j * .35) / 2.2)
            if q <= 0 or q >= 1: continue
            stopped = j % 3 == 1
            x = lerp(xs[0] + 140, xs[2] - 100, q) if not stopped else lerp(xs[0] + 140, xs[1], clamp(q * 2))
            banknote(c, x, cy - 220, 120, rot=-6 + j * 3, txt="DM", color="#9fb0c4")
        pile = clamp((t - .8) / max(.1, d * .6))
        for k in range(int(6 * pile)): banknote(c, xs[1] + (k % 3 - 1) * 40, cy - 60 - k * 12, 110, rot=-10 + k * 5, txt="DM", color="#9fb0c4")
        chip(c, "NOT ALL OF IT REACHED THE FORGER", cx, H - 60, a=ap(t, d * .65), size=30, color=RED)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        n = int(lerp(1, 27, eo(seg(t, .2, d * .3))) if t < d * .45 else lerp(27, 60, eo(seg(t, d * .45, d * .75))))
        for i in range(n):
            col_, row = i % 15, i // 15
            notebook(c, cx - 560 + col_ * 80, 300 + row * 115, 62, lab=False, seal=0)
        text(c, f"{n} VOLUMES", cx, 200, 72, "disp", WHITE, ap(t, .2))
        chip(c, "1932 – 1945", cx + 480, 200, a=ap(t, d * .5), size=30)
        panel(c, cx, H - 120, 860, 140, a=ap(t, d * .7))
        counter(c, 9300000 * eo(seg(t, d * .72, d * .95)), cx, H - 90, 84, a=ap(t, d * .7))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        c.drawCircle(cx + 40, cy, 380, fill("#ffcf7a", .08, 120))
        c.drawRect(skia.Rect.MakeXYWH(cx - 600, H * .7, 1200, 40), fill("#3a2618"))
        figure(c, cx - 120, H * .74, 1.3, hat=False, rim=KUJ)
        pen_x = cx + 120 + math.sin(t * 9) * 60
        c.drawLine(pen_x, H * .69, pen_x + 30, H * .63, stroke(GOLD, 6))
        n = 1 + int(t / max(.4, d / 6))
        for k in range(min(n, 9)): notebook(c, cx + 420, H * .69 - 40 - k * 20, 140, rot=80 + (k % 2) * 4, lab=False, seal=0)
        text(c, "Every time Stern paid...", cx, 150, 56, "serifb", WHITE, ap(t, .1))
        text(c, "...Kujau wrote another one.", cx, 250, 64, "serifb", GOLD, ap(t, d * .4))
        c.restore()

# ------------------------------------------------------------------ the trick
def step_tiles(c, cx, y, a=1.0, hi=-1, t=0.0):
    names = ("THE BOOKS", "THE WORDS", "THE FILLER", "THE FINISH")
    for i, s in enumerate(names):
        x = cx - 540 + i * 360; q = ap(t, .2 + i * .25) if hi < 0 else 1
        colr = GOLD if (hi < 0 or hi == i) else "#3a4156"
        c.drawRoundRect(skia.Rect.MakeXYWH(x - 160, y - 90, 320, 180), 16, 16, fill("#0d1016", .9 * a * q))
        c.drawRoundRect(skia.Rect.MakeXYWH(x - 160, y - 90, 320, 180), 16, 16, stroke(colr, 4, a * q))
        text(c, str(i + 1), x, y - 6, 70, "disp", colr, a * q)
        text(c, s, x, y + 60, 28, "sansb", WHITE if colr == GOLD else DIM, a * q, spacing=3)

def sc_trick(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        text(c, "HOW HE MADE THEM", cx, 250, 80, "disp", WHITE, ap(t, .1))
        step_tiles(c, cx, cy + 120, t=t)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        badge(c, "STEP 1 · THE BOOKS", cx, 70, ap(t, .1))
        tea = eo(seg(t, d * .35, d * .9))
        open_diary(c, cx - 60, cy + 80, 1000, p=0, head="", tea=tea, lab="ILLUSTRATION")
        teacup(c, cx + 560, 240, 1.1, tilt=clamp(seg(t, d * .2, d * .35) * 1.2), t=t)
        chip(c, "AGED WITH TEA", cx - 420, 210, a=ap(t, d * .4), size=34)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        badge(c, "STEP 2 · THE WORDS", cx, 70, ap(t, .1))
        speech_book(c, cx - 560, cy + 40, 340, rot=-4, a=ap(t, .2))
        open_diary(c, cx + 260, cy + 60, 860, p=seg(t, d * .45, d), head="1935", seed=5)
        for k in range(3):
            q = seg(t, d * .4 + k * .25, d * .6 + k * .25)
            if q > 0: dashed(c, arc_pts((cx - 380, cy - 60 + k * 90), (cx + 80, cy - 40 + k * 90), 80), q, color=GOLD, w=4)
        chip(c, "A PUBLISHED BOOK", cx - 560, 190, a=ap(t, d * .2), size=28)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        speech_book(c, cx - 560, cy + 40, 340, rot=-4)
        open_diary(c, cx + 260, cy + 60, 860, p=1, head="1935", seed=5, hl=(3, seg(t, d * .25, d * .4)), gap=(8, seg(t, d * .65, d * .75)))
        chip(c, "SAME MISTAKE", cx + 260, 160, a=ap(t, d * .28), size=32, color=RED)
        chip(c, "SAME EMPTY DAYS", cx + 260, H - 80, a=ap(t, d * .68), size=32, color=WHITE)
        c.drawRect(skia.Rect.MakeXYWH(cx - 680, cy - 120, 240, 30), stroke(RED, 5, ap(t, d * .2), cap=False))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        badge(c, "STEP 3 · THE FILLER", cx, 70, ap(t, .1))
        quote_card(c, cx - 120, cy - 80, 1100, ["“Must get tickets for the Olympic", "Games for Eva.”"], p=seg(t, d * .15, d * .5), rot=-1.5, size=40)
        quote_card(c, cx + 180, cy + 250, 700, ["“My health is poorly.”"], p=seg(t, d * .6, d * .78), rot=2, size=40)
        text(c, "LINES QUOTED FROM THE FAKES · RECONSTRUCTION", cx, H - 30, 22, "sansb", DIM, ap(t, .5), spacing=3)
        chip(c, "NOBODY COULD CHECK", cx + 560, 190, a=ap(t, d * .4), size=30, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), fill("#3a0d0a", .35))
        open_diary(c, cx, cy + 90, 1000, p=1, head="1942", seed=9, red=1, lab="ILLUSTRATION")
        text(c, "the fakes made him sound unaware of his regime's crimes", cx, 150, 42, "serifb", WHITE, ap(t, d * .15))
        stamp(c, "A LIE THAT COULD REWRITE HISTORY", cx, cy + 90, 60, seg(t, d * .55, d * .55 + .35), rot=-5)
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        badge(c, "STEP 4 · THE FINISH", cx, 70, ap(t, .1))
        notebook(c, cx, cy + 90, 400, seal=seg(t, d * .25, d * .4), letters_p=seg(t, d * .45, d * .7), ring=seg(t, d * .8, d * .95))
        chip(c, "BLACK COVERS", cx - 470, cy - 60, a=ap(t, d * .1), size=30, color=WHITE)
        chip(c, "WAX SEALS", cx - 470, cy + 40, a=ap(t, d * .3), size=30, color=RED)
        chip(c, "2 LETTERS, GLUED ON", cx + 480, cy - 60, a=ap(t, d * .5), size=30)
        text(c, "REMEMBER THESE LETTERS", cx, H - 30, 48, "disp", GOLD, ap(t, d * .82))
        c.restore()

# ------------------------------------------------------------------ the experts
def sc_experts(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        label(c, "THREE HANDWRITING EXPERTS", cx, 70, 28, seg(t, .1, 1.2), EXP)
        names = (("MAX FREI-SULZER", "ex-Zurich police"), ("ORDWAY HILTON", "USA"), ("POLICE EXPERT", "West Germany"))
        for k, (n1, n2) in enumerate(names):
            x = cx - 520 + k * 520; q = ap(t, d * (.08 + k * .25))
            figure(c, x, H + 30, 1.1, hat=False, rim=EXP, a=q)
            magnifier(c, x - 20, 330, 60, a=q)
            text(c, n1, x, 500, 36, "sansb", WHITE, q, spacing=2); text(c, n2, x, 548, 28, "serif", EXP, q)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        for k, (x, lab_) in enumerate(((cx - 330, "DIARY"), (cx + 330, "SAMPLE"))):
            card(c, x, cy + 40, 460, 600, rot=(-2 if k == 0 else 2))
            for r in range(9): scribble(c, 40, 90 + r * 56, 360, p=1, seed=r + k * 30, size=1.6)
            c.restore()
            text(c, lab_, x, 150, 36, "sansb", GOLD, 1, spacing=6)
        mx = cx + math.sin(t * 1.4) * 330
        magnifier(c, mx, cy + 20, 110)
        q = seg(t, d * .4, d * .55)
        if q > 0: chip(c, "MATCH", cx, cy + 300, a=q, size=48, color=GREEN)
        text(c, "But there was a problem.", cx, H - 30, 50, "serifb", RED, ap(t, d * .8))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        for k, (x, lab_) in enumerate(((cx - 330, "DIARY"), (cx + 330, "SAMPLE"))):
            card(c, x, cy + 40, 460, 600, rot=(-2 if k == 0 else 2))
            for r in range(9): scribble(c, 40, 90 + r * 56, 360, p=1, seed=r + k * 30, size=1.6)
            c.restore()
            text(c, lab_, x, 150, 36, "sansb", GOLD, 1, spacing=6)
        stamp(c, "ALSO BY KUJAU", cx + 330, cy + 40, 60, seg(t, d * .3, d * .3 + .35), rot=-10)
        stamp(c, "BY KUJAU", cx - 330, cy + 40, 60, seg(t, d * .1, d * .1 + .35), rot=8)
        text(c, "the forger, checked against the forger", cx, H - 30, 46, "serifb", GOLD, ap(t, d * .6))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        door(c, cx - 420, H * .85, 300, 520, a=1, open_=0, knob=1)
        chip(c, "NO GERMAN WAR HISTORIANS", cx - 420, 170, a=ap(t, d * .1), size=30, color=WHITE)
        vial(c, cx + 420, H * .8, 1.4, level=.3)
        chip(c, "“CHEMICALLY TESTED”", cx + 420, 170, a=ap(t, d * .5), size=30)
        stamp(c, "IT WAS NOT", cx + 420, cy + 40, 72, seg(t, d * .8, d * .8 + .3), rot=-8)
        c.restore()

# ------------------------------------------------------------------ the sale
def masthead(c, x, y, w, name, place, a=1.0, rot=0.0):
    card(c, x, y, w, w * .62, rot=rot, a=a, r=3)
    sz = w * .1
    while tw(name, "serifb", sz) > w * .86: sz -= 2
    text(c, name, w / 2, 90, sz, "serifb", INK, a)
    c.drawLine(30, 112, w - 30, 112, stroke(INK, 2, a, cap=False))
    text(c, place, w / 2, 150, w * .055, "sansb", "#5a4d38", a, spacing=4)
    rnd = random.Random(len(name))
    for k in range(5): c.drawRect(skia.Rect.MakeXYWH(30, 180 + k * 22, (w - 60) * rnd.uniform(.6, 1), 8), fill("#8a7c62", .55 * a))
    c.restore()

def sc_sale(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        label(c, "APRIL 1983 · THE RIGHTS, SOLD ABROAD", cx, 70, 26, seg(t, .1, 1.3))
        masthead(c, cx - 420, cy - 60, 520, "NEWSWEEK", "AMERICA", a=ap(t, d * .3), rot=-3)
        masthead(c, cx + 340, cy - 60, 580, "THE SUNDAY TIMES", "LONDON", a=ap(t, d * .55), rot=2)
        figure(c, cx + 620, H + 40, 1.0, hat=False, rim=MURD, a=ap(t, d * .7))
        chip(c, "RUPERT MURDOCH", cx + 620, H - 300, a=ap(t, d * .75), size=30, color=MURD)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        def inside(c_):
            for k in range(4): notebook(c_, cx + 260 - 90 + k * 60, cy + 40, 110, rot=-6 + k * 4, lab=False)
        vault_door(c, cx + 260, cy + 40, 300, open=eo(seg(t, .3, d * .5)), rot=t * 20, inside=inside)
        figure(c, cx - 560, H + 40, 1.45, hat=False, rim=HIST)
        label(c, "8 APRIL 1983 · A SWISS BANK VAULT", cx, 70, 26, seg(t, .1, 1.3))
        chip(c, "HUGH TREVOR-ROPER", cx - 560, H - 520, a=ap(t, d * .3), size=30, color=HIST)
        chip(c, "AUTHOR, “THE LAST DAYS OF HITLER”", cx - 400, 170, a=ap(t, d * .5), size=26, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        figure(c, cx - 680, H + 40, 1.2, hat=False, rim=HIST)
        quote_card(c, cx + 140, cy - 20, 1240, ["“When I turned the pages of those volumes,", "my doubts gradually dissolved.", "I am now satisfied they are authentic.”"],
                   p=seg(t, .2, d * .7), src="HUGH TREVOR-ROPER, APRIL 1983", size=40)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        label(c, "22 APRIL 1983 · STERN ANNOUNCES THE FIND", cx, 70, 26, seg(t, .1, 1.3))
        for k in range(7):
            q = ap(t, .2 + k * .18)
            if q <= 0: continue
            card(c, cx - 380 + k * 22, cy + 60 - k * 14, 460, 600, rot=-8 + k * 2.4, a=q, r=3)
            c.drawRect(skia.Rect.MakeXYWH(0, 0, 460, 600), fill("#c0392b", .9 * q))
            c.drawRect(skia.Rect.MakeXYWH(30, 110, 400, 380), fill("#111113", q))
            frak(c, "F H", 230, 330, 90, LETTER, q)
            text(c, "HITLER'S DIARIES", 230, 560, 40, "sansb", WHITE, q)
            text(c, "DISCOVERED", 230, 80, 40, "sansb", WHITE, q)
            c.restore()
        text(c, "ILLUSTRATION OF A MAGAZINE COVER", cx - 380, H - 30, 20, "sansb", DIM, 1, spacing=3)
        panel(c, cx + 460, cy, 620, 200)
        counter(c, 2000000 * eo(seg(t, d * .3, d * .8)), cx + 460, cy + 30, 80, prefix="+")
        text(c, "EXTRA COPIES", cx + 460, cy + 80, 28, "sansb", WHITE, 1, spacing=4)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        figure(c, cx - 560, H + 40, 1.35, hat=False, rim=HIST)
        text(c, "?", cx - 560, 380, 160, "disp", HIST, ap(t, .2) * (.6 + .4 * math.sin(t * 3) ** 2))
        chip(c, "HIS DOUBTS COME BACK", cx - 560, 170, a=ap(t, .3), size=30, color=WHITE)
        figure(c, cx + 140, H + 40, 1.35, hat=False, rim=MURD, a=ap(t, d * .25))
        stamp(c, "PUBLISH.", cx + 140, 330, 90, seg(t, d * .4, d * .4 + .3), rot=-7)
        text(c, "by one account", cx + 140, 450, 30, "serif", DIM, ap(t, d * .45))
        q = ap(t, d * .68, .7)
        if q > 0: newspaper(ctx, cx + 640, cy + 40 + (1 - q) * 300, 460, 640, 4, ["HITLER'S", "DIARIES"], "Sunday 24 April 1983", "LONDON", a=q)
        c.restore()

# ------------------------------------------------------------------ the press conference
def sc_press(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        press_room(ctx, t, flash=1)
        label(c, "BACK IN HAMBURG · 25 APRIL 1983", cx, 70, 26, seg(t, .1, 1.3))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        press_room(ctx, t, flash=1.2, speaker=lambda: figure(c, cx, 700, 1.15, hat=False, rim=HIST), a=.55)
        panel(c, cx, 330, 1500, 280)
        text(c, "“I regret that the normal method of historical", cx, 300, 46, "serif", WHITE, ap(t, .2))
        text(c, "verification has been sacrificed.”", cx, 370, 52, "serifb", GOLD, ap(t, d * .3))
        text(c, "— HUGH TREVOR-ROPER · TO A SCOOP, HE MEANT", cx, 440, 24, "sansb", HIST, ap(t, d * .6), spacing=3)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        tv(c, cx - 300, cy + 40, 720, inner=lambda: figure(c, cx - 300, cy + 330, 1.25, hat=False, rim=EXEC))
        label(c, "NEW YORK · ON TELEVISION", cx, 70, 26, seg(t, .1, 1.2))
        chip(c, "PETER KOCH · STERN EDITOR", cx + 470, cy - 120, a=ap(t, d * .15), size=28, color=EXEC)
        text(c, "“I expected", cx + 470, cy + 40, 60, "serifb", WHITE, ap(t, d * .4))
        text(c, "the uproar.”", cx + 470, cy + 120, 60, "serifb", GOLD, ap(t, d * .5))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        germany(ctx)
        hx, hy = G(10.0, 53.55); kx, ky = G(7.6, 50.36)
        pin(c, hx, hy, 1.4, "HAMBURG", ap(t, .1), color=WHITE, below=False)
        dashed(c, [(hx, hy), (kx, ky)], seg(t, d * .25, d * .6), color=GOLD, w=4)
        q = eo(seg(t, d * .25, d * .6))
        for k in range(3): notebook(c, lerp(hx, kx, q) + (k - 1) * 40, lerp(hy, ky, q) - 60, 60, rot=-8 + k * 8, lab=False, seal=0)
        pin(c, kx, ky, 1.4, "KOBLENZ", seg(t, d * .58, d * .68), color=GOLD)
        chip(c, "FEDERAL ARCHIVES", kx - 260, ky + 120, a=ap(t, d * .62), size=30)
        chip(c, "3 VOLUMES", cx + 520, 250, a=ap(t, d * .3), size=34)
        c.restore()

# ------------------------------------------------------------------ the lab
def sc_lab(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        label(c, "THREE VOLUMES · THE TESTS", cx, 70, 26, seg(t, .1, 1.2))
        notebook(c, cx, 330, 170, rot=-3)
        for k, (x, s) in enumerate(((cx - 400, "BERLIN LAB"), (cx, "FEDERAL POLICE"), (cx + 400, "FEDERAL ARCHIVES"))):
            q = ap(t, d * (.15 + k * .25))
            if k == 0: vial(c, x, 820, 1.0, a=q, level=.5)
            if k == 1: shield(c, x, 700, 1.3, a=q)
            if k == 2: columns(c, x, 800, 1.0, a=q)
            text(c, s, x, 900, 28, "sansb", WHITE, q, spacing=3)
        text(c, "The answers came fast.", cx, H - 60, 46, "serifb", GOLD, ap(t, d * .8))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), fill(UV, .12))
        g = .5 + .5 * math.sin(t * 2)
        c.drawCircle(cx - 430, cy + 20, 380, fill(UV, .25, 120))
        card(c, cx - 430, cy + 20, 520, 680, rot=-2)
        c.drawRect(skia.Rect.MakeXYWH(0, 0, 520, 680), fill("#dfe6ff", .55 + .25 * g))
        for r in range(10): scribble(c, 40, 80 + r * 58, 420, p=1, seed=r + 70, size=1.6, color="#3a2d6a")
        c.restore()
        label(c, "UNDER ULTRAVIOLET LIGHT", cx, 70, 26, seg(t, .1, 1.2), "#c9b8ff")
        for i, (s, tt) in enumerate((("PAPER WHITENER: POST-WAR", .12), ("SEAL THREADS: POST-WAR", .42), ("THE INK: MODERN", .64))):
            item(c, s, cx + 60, cy - 130 + i * 140, 42, t, d * tt, ok=False)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        speech_book(c, cx - 560, cy + 40, 300, rot=-4)
        open_diary(c, cx + 230, cy + 40, 800, p=1, head="1935", seed=5, hl=(3, 1), gap=(8, 1))
        label(c, "6 MAY 1983 · THE FEDERAL ARCHIVES", cx, 70, 26, seg(t, d * .4, d * .4 + 1.2))
        stamp(c, "A CRUDE FORGERY", cx, cy + 60, 100, seg(t, d * .62, d * .62 + .35), rot=-7)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        notebook(c, cx - 420, cy + 80, 420, ring=seg(t, d * .1, d * .35), glow=.4)
        label(c, "WHAT KUJAU MEANT", cx + 400, 220, 30, ap(t, d * .3))
        text(c, "A  H", cx + 400, cy + 60, 200, "disp", WHITE, ap(t, d * .35))
        text(c, "for Adolf Hitler", cx + 400, cy + 170, 50, "serifb", GOLD, ap(t, d * .6))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        label(c, "IN OLD GERMAN SCRIPT", cx, 70, 28, seg(t, .1, 1.2))
        for k, (ch, nm, ok) in enumerate((("A", "GOTHIC A", False), ("F", "GOTHIC F", True))):
            x = cx - 420 + k * 840
            c.drawRoundRect(skia.Rect.MakeXYWH(x - 210, 160, 420, 440), 24, 24, fill("#0d1016", .92))
            c.drawRoundRect(skia.Rect.MakeXYWH(x - 210, 160, 420, 440), 24, 24, stroke(GREEN if (ok and t > d * .5) else "#2e3446", 5))
            frak(c, ch, x, 500, 300, WHITE, ap(t, .2 + k * .3))
            text(c, nm, x, 570, 30, "sansb", GOLD, ap(t, .2 + k * .3), spacing=4)
        notebook(c, cx, 420, 210, ring=1, lab=False)
        mark(c, cx - 420, 640, 60, seg(t, d * .4, d * .55), False)
        mark(c, cx + 420, 640, 60, seg(t, d * .45, d * .6), True)
        text(c, "EVERY COVER READ:  F H", cx, H - 120, 76, "disp", RED, ap(t, d * .65))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        notebook(c, cx, cy + 60, 380, ring=1, glow=.6)
        for k, (s, x, y) in enumerate((("DM 9,300,000", cx - 520, cy - 120), ("3 EXPERTS", cx + 520, cy - 120), ("1 FAMOUS HISTORIAN", cx, 110))):
            chip(c, s, x, y, a=ap(t, .1 + k * d * .15), size=38, color=WHITE if k else GOLD)
        stamp(c, "NOBODY NOTICED", cx, cy + 260, 84, seg(t, d * .65, d * .65 + .35), rot=-6)
        c.restore()

# ------------------------------------------------------------------ the fall
def sc_fall(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        germany(ctx)
        sx, sy = G(9.18, 48.78); ax, ay = G(13.6, 47.6)
        name_card(c, cx - 560, 250, 520, "K. FISCHER", "dealer", a=1, rot=-3)
        stamp(c, "VANISHED", cx - 560, 400, 60, seg(t, .2, .55), rot=-10)
        pin(c, sx, sy, 1.3, "STUTTGART", ap(t, d * .2), color=WHITE, below=False)
        dashed(c, [(sx, sy), (ax, ay)], seg(t, d * .25, d * .55), color=KUJ, w=4)
        pin(c, ax, ay, 1.3, "AUSTRIA", seg(t, d * .5, d * .6), color=KUJ)
        chip(c, "26 MAY 1983 · KUJAU CONFESSES", cx + 380, 200, a=ap(t, d * .72), size=32, color=KUJ)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        figure(c, cx + 600, H + 40, 1.4, hat=False, rim=KUJ)
        card(c, cx - 180, cy + 30, 860, 800, rot=-1.5, color="#f1e6cb")
        frak(c, "Geständnis", 430, 120, 76, "#1d1a14", 1)
        for r in range(9): scribble(c, 70, 230 + r * 58, 720, p=clamp(seg(t, .3, d * .9) * 9 - r), seed=r + 90, size=1.9)
        text(c, "ILLUSTRATION · “CONFESSION”", 40, 780, 16, "sansb", "#8c7d60", 1, align="l", spacing=3)
        c.restore()
        chip(c, "IN HITLER'S STYLE OF HANDWRITING", cx - 180, H - 40, a=ap(t, d * .45), size=28, color=WHITE)
        text(c, "by one account", cx + 600, 200, 34, "serif", DIM, ap(t, d * .3))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        figure(c, cx - 450, H + 40, 1.5, hat=False, rim=KUJ)
        figure(c, cx + 450, H + 40, 1.5, hat=False, rim=HEID)
        text(c, "KUJAU", cx - 450, H - 520, 34, "sansb", KUJ, 1, spacing=4); text(c, "HEIDEMANN", cx + 450, H - 520, 34, "sansb", HEID, 1, spacing=4)
        chip(c, "“HE KNEW ALL ALONG”", cx - 380, 220, a=ap(t, .2), size=38, color=KUJ)
        chip(c, "“I WAS FOOLED TOO”", cx + 380, 340, a=ap(t, d * .45), size=38, color=HEID)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        for k in range(3): figure(c, cx - 300 + k * 300, H * .55 - 280, .8, hat=False, rim=EXEC)
        bench(c, cx, H * .55, 1500)
        figure(c, cx - 360, H + 50, 1.15, hat=False, rim=KUJ); figure(c, cx + 360, H + 50, 1.15, hat=False, rim=HEID)
        label(c, "HAMBURG · 21 AUGUST 1984 · THE TRIAL OPENS", cx, 44, 26, seg(t, .1, 1.4))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        rnd = random.Random(8)
        for j in range(16):
            q = clamp(t / max(.5, d) * 1.3 - j * .03)
            x0, y0 = cx + rnd.uniform(-200, 200), cy + rnd.uniform(-80, 80)
            x1, y1 = x0 + rnd.uniform(-900, 900), y0 + rnd.uniform(-500, 500)
            banknote(c, lerp(x0, x1, eo(q)), lerp(y0, y1, eo(q)), 150, rot=rnd.uniform(-30, 30) + q * 90, a=1 - q * .8, txt="DM", color="#9fb0c4")
        text(c, "WHERE DID THE MONEY GO?", cx, 140, 70, "disp", WHITE, ap(t, .1))
        chip(c, "ACCOUNTS DIFFER", cx, cy + 40, a=ap(t, d * .4), size=34, color=WHITE)
        chip(c, "MILLIONS OF MARKS NEVER FOUND", cx, H - 80, a=ap(t, d * .7), size=36, color=RED)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        label(c, "JULY 1985 · THE VERDICTS", cx, 70, 26, seg(t, .1, 1.2))
        mugshot(c, cx - 300, cy - 20, 380, rot=-3, plate="4 YRS 6 MO", rim=KUJ, a=ap(t, d * .08))
        mugshot(c, cx + 300, cy - 20, 380, rot=3, plate="4 YRS 8 MO", rim=HEID, a=ap(t, d * .22))
        text(c, "KUJAU", cx - 300, 160, 32, "sansb", KUJ, ap(t, d * .08), spacing=4); text(c, "HEIDEMANN", cx + 300, 160, 32, "sansb", HEID, ap(t, d * .22), spacing=4)
        panel(c, cx, H - 110, 1500, 150, a=ap(t, d * .5))
        text(c, "Stern “acted with such naivety and negligence", cx, H - 120, 40, "serif", WHITE, ap(t, d * .5))
        text(c, "that it was virtually an accomplice” — the judge", cx, H - 68, 40, "serifb", GOLD, ap(t, d * .62))
        c.restore()

# ------------------------------------------------------------------ after
def sc_after(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        rows = (("STERN", "two top editors", "RESIGNED", .05), ("THE SUNDAY TIMES", "editor Frank Giles", "EASED OUT", .35), ("TREVOR-ROPER", "his reputation", "NEVER RECOVERED", .65))
        for k, (n1, n2, st, tt) in enumerate(rows):
            x = cx - 560 + k * 560; q = ap(t, d * tt)
            name_card(c, x, cy - 60, 480, n1, n2, a=q, rot=-2 + k * 2)
            stamp(c, st, x, cy + 170, 46, seg(t, d * tt + .4, d * tt + .75), rot=-8)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        figure(c, cx - 620, H + 40, 1.5, hat=False, rim=MURD)
        text(c, "RUPERT MURDOCH", cx - 620, H - 530, 32, "sansb", MURD, 1, spacing=4)
        panel(c, cx + 260, 300, 1180, 230)
        text(c, "“After all, we are in", cx + 260, 280, 56, "serif", WHITE, ap(t, d * .1))
        text(c, "the entertainment business.”", cx + 260, 350, 56, "serifb", GOLD, ap(t, d * .2))
        q = ap(t, d * .45)
        panel(c, cx + 260, 690, 1180, 260, a=q)
        text(c, "2012:", cx + 260, 610, 36, "sansb", RED, q, spacing=4)
        text(c, "“It was a major mistake and one I shall have", cx + 260, 690, 42, "serif", WHITE, q)
        text(c, "to live with for the rest of my life.”", cx + 260, 750, 42, "serif", WHITE, q)
        c.restore()

# ------------------------------------------------------------------ the end
def sc_end(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        label(c, "STUTTGART · HIS OWN GALLERY", cx, 70, 26, seg(t, .1, 1.2), KUJ)
        for k in range(3):
            x = cx - 520 + k * 520
            painting(c, x, cy - 60, 360, 300, seed=20 + k, a=ap(t, .2 + k * .3))
            chip(c, "“GENUINE FORGERY”", x, cy + 160, a=ap(t, d * .3 + k * .2), size=26)
        figure(c, cx + 640, H + 60, 1.0, hat=False, rim=KUJ)
        stamp(c, "THEN: FAKES OF HIS FAKES", cx, cy + 300, 50, seg(t, d * .78, d * .78 + .35), rot=-4)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        figure(c, cx - 450, H + 40, 1.3, hat=False, rim=KUJ, a=.8)
        figure(c, cx + 450, H + 40, 1.3, hat=False, rim=HEID, a=ap(t, d * .3))
        name_card(c, cx - 450, 260, 560, "KONRAD KUJAU", "1938 – 2000", a=ap(t, .1))
        name_card(c, cx + 450, 260, 560, "GERD HEIDEMANN", "1931 – 2024", "“I was a victim”", a=ap(t, d * .3))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        shelves(c, cx, cy + 80, 1500, 760)
        label(c, "2023 · THE FEDERAL ARCHIVES", cx, 70, 26, seg(t, .1, 1.2))
        panel(c, cx, cy + 60, 980, 200, a=ap(t, d * .3))
        text(c, "kept as history", cx, cy + 40, 60, "serifb", WHITE, ap(t, d * .3))
        text(c, "just not the history they claimed to be", cx, cy + 110, 40, "serif", GOLD, ap(t, d * .6))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        z = eo(seg(t, d * .35, d * .7))
        if z < 1:
            for i in range(60):
                col_, row = i % 15, i // 15
                notebook(c, cx - 560 + col_ * 80, 260 + row * 115, 62, lab=False, seal=0, a=1 - z)
        notebook(c, cx, cy + 40, lerp(62, 400, z), a=clamp(z * 3), ring=seg(t, d * .7, d * .85), glow=z * .7, lab=False)
        chips = (("60 VOLUMES", .0), ("DM 9,300,000", .1), ("3 EXPERTS + 1 HISTORIAN", .2))
        for k, (s, tt) in enumerate(chips): chip(c, s, cx - 520 + k * 520, 110, a=ap(t, d * tt) * (1 - z * .6), size=30, color=WHITE)
        text(c, "NOBODY LOOKED AT THE COVER.", cx, H - 40, 64, "disp", GOLD, ap(t, d * .82))
        c.restore()

def sc_outro(ctx):
    c, cx, cy, t = ctx.c, ctx.cx, ctx.cy, ctx.t
    stamp(c, "CASE CLOSED", cx, cy - 110, 150, seg(t, .15, .45), rot=-5)
    label(c, "CASE CLOSED FILES", cx, cy + 110, 30, seg(t, .6, 1.4), GOLD)
    text(c, "New case every week. Subscribe so you don't miss it.", cx, cy + 210, 40, "serif", WHITE, ap(t, 1.1))

SCENES = {k[3:]: v for k, v in list(globals().items()) if k.startswith("sc_") and callable(v)}
HITS = [("cold", 1, 0, .38), ("cold", 2, 0, .4), ("crash", 2, 0, .55), ("forger", 1, 0, .82), ("forger", 2, 0, .25), ("deal", 0, 0, .48),
        ("trick", 5, 0, .58), ("experts", 2, 0, .14), ("experts", 2, 0, .34), ("experts", 3, 0, .83), ("sale", 4, 0, .43),
        ("lab", 2, 0, .65), ("lab", 4, 0, .66), ("lab", 5, 0, .68), ("fall", 0, 0, .05), ("after", 0, 0, .1), ("after", 0, 0, .4), ("after", 0, 0, .7),
        ("end", 0, 0, .8), ("outro", -1, .15, 0)]
SHORT_HITS = []
WARM = {}

THUMB_WORDS = [(["WRONG", "LETTER."], 140), (["9 MILLION", "FOR FAKES"], 110), (["F,", "NOT A."], 150)]
def thumbnail(c, W, H, word):
    word, size = word
    sh = skia.GradientShader.MakeRadial(center=(W * .6, H * .5), radius=900, colors=[col("#3a2a1c"), col("#1a1a22"), col("#07080b")], positions=[0, .5, 1])
    c.drawPaint(skia.Paint(Shader=sh))
    c.drawCircle(W * .6, H * .5, 330, fill("#ffcf7a", .2, 90))
    notebook(c, W * .6, H * .56, 360, rot=-6, ring=1, glow=1, lab=False)
    figure(c, W * .9, H * 1.06, 1.45, hat=False, rim=KUJ)
    solid_stamp(c, "FAKE", W * .63, H * .9, 64, rot=-8)
    for i, ln in enumerate(word):
        sz = size
        while tw(ln, "sansb", sz) > 480: sz -= 6
        big_word(c, ln, W * .22, H * .3 + i * size * 1.0, sz, "#ffd36b" if i == len(word) - 1 else "#ffffff")


# ---------------- the Short (60-100 s, 9:16) ----------------
from shorts import hook_card, cta_card
def _art(c, cx, cy, t, d):
    q = .9 * eo(seg(t, 0, .8)); notebook(c, cx, cy + 170, 220, a=q, glow=.5, lab=False)
SCENES["hook_a"] = hook_card(["60 DIARIES.", "9 MILLION MARKS.", "ALL FAKE."], stamp_text="HAMBURG 1983", prop=_art, rim=KUJ)
SCENES["cta_a"] = cta_card("CASE 008 · KUJAU", "FULL CASE")
SHORT_HITS += [("hook_a", -1, .15, .62)]
SHORT_VIEW = {}

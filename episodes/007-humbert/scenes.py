from lib import *

THERESE = "#e39aa8"   # Thérèse's rim colour
LAW = "#8fa0c8"       # judges, magistrates, officials
NEPH = "#7fb3c9"      # the "Crawford nephews"
CROWD = "#2b3044"
F = " F"              # francs suffix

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
def counter(c, v, x, y, size, a=1.0, color=GOLD, prefix="", suffix=F):
    v = round(v / 1000) * 1000 if v > 20000 else v
    text(c, f"{prefix}{int(v):,}{suffix}", x, y, size, "disp", color, a)

# ------------------------------------------------------------------ new pieces (reusable)
def safe(c, x, y, w, a=1.0, open_=0.0, seals=1.0, shine=0.0, inside=None, drill=0.0, t=0.0, broken=0.0):
    """Tall iron strongbox on feet, (x, y) = bottom centre, h = w * 1.3. Red wax seals with a ribbon across
    the door seam (seals 0..1 pops them in, broken 0..1 tears them). open_ 0..1 swings the door on its left
    hinge; inside(c, ix, iy, iw, ih) draws the contents. shine = polish glint, drill = sparks at the lock."""
    if a <= 0: return
    h = w * 1.3; L = x - w / 2; T = y - h
    c.drawRect(skia.Rect.MakeXYWH(L + 16, T + 24, w, h), fill("#000000", .55 * a, 26))
    for fx in (L + w * .1, L + w * .82): c.drawRect(skia.Rect.MakeXYWH(fx, y - 8, w * .08, 24), fill("#0b0c10", a))
    sh = skia.GradientShader.MakeLinear(points=[(L, T), (L + w, T + h)], colors=[col("#4a505e", a), col("#2a2e38", a), col("#1b1e26", a)], positions=[0, .55, 1])
    c.drawRoundRect(skia.Rect.MakeXYWH(L, T, w, h), w * .03, w * .03, skia.Paint(Shader=sh, AntiAlias=True))
    c.drawRoundRect(skia.Rect.MakeXYWH(L, T, w, h), w * .03, w * .03, stroke(GOLD, max(2, w * .012), a * .8))
    for k in range(2):
        for yy in (T + w * .05, y - w * .05): c.drawCircle(L + w * (.05 if k == 0 else .95), yy, w * .014, fill("#8a8f9c", a))
    text(c, "COFFRE-FORT", x, T + w * .085, w * .042, "sansb", GOLD, a * .8, spacing=w * .008)
    dx, dy, dw, dh = L + w * .09, T + w * .13, w * .82, h - w * .22
    # interior
    c.drawRect(skia.Rect.MakeXYWH(dx, dy, dw, dh), fill("#07080b", a))
    if open_ > 0:
        c.drawRect(skia.Rect.MakeXYWH(dx, dy, dw, dh), fill("#ffcf7a", .12 * a * open_, 30))
        for k in (1, 2): c.drawRect(skia.Rect.MakeXYWH(dx + 10, dy + dh * k / 3, dw - 20, 8), fill("#2a2e38", a))
        if inside:
            c.save(); c.clipRect(skia.Rect.MakeXYWH(dx, dy, dw, dh)); inside(c, dx, dy, dw, dh); c.restore()
    # door: hinged on the left, foreshortens as it opens
    k = math.cos(eo(open_) * math.pi * .46); ddw = dw * k
    if ddw > 2:
        P = skia.Path(); sk = dh * .06 * (1 - k)
        P.moveTo(dx, dy); P.lineTo(dx + ddw, dy - sk); P.lineTo(dx + ddw, dy + dh + sk); P.lineTo(dx, dy + dh); P.close()
        shd = skia.GradientShader.MakeLinear(points=[(dx, dy), (dx + ddw, dy + dh)], colors=[col("#545b6b", a), col("#2c3039", a)])
        c.drawPath(P, skia.Paint(Shader=shd, AntiAlias=True)); c.drawPath(P, stroke("#14161c", max(2, w * .01), a))
        if k > .5:
            c.save(); c.translate(dx, dy); c.scale(k, 1)
            c.drawRect(skia.Rect.MakeXYWH(dw * .08, dh * .06, dw * .84, dh * .88), stroke("#6a7080", max(1.5, w * .006), a * .8, cap=False))
            dial(c, dw * .5, dh * .36, dw * .16, a=a, rot=t * 20, numbers=w > 500)
            c.drawLine(dw * .5, dh * .6, dw * .5, dh * .78, stroke("#9aa0ad", w * .03, a)); c.drawLine(dw * .38, dh * .78, dw * .62, dh * .78, stroke("#9aa0ad", w * .03, a))
            c.drawRect(skia.Rect.MakeXYWH(dw * .44, dh * .86, dw * .12, dh * .06), fill(GOLD, a * .8))
            c.restore()
    # seals across the seam on the right
    if seals > 0 and open_ < .2:
        sx = dx + dw
        for j, sy in enumerate((dy + dh * .22, dy + dh * .5, dy + dh * .78)):
            q = clamp(seals * 3 - j)
            if q <= 0: continue
            br = broken
            c.drawLine(sx - w * .12, sy - w * .03, sx - w * .02 - br * w * .05, sy, stroke("#e8dcc0", max(2, w * .008), a * q))
            c.drawLine(sx + w * .02 + br * w * .05, sy, sx + w * .06, sy + w * .03, stroke("#e8dcc0", max(2, w * .008), a * q))
            c.drawCircle(sx - br * w * .03, sy, w * .045 * back(q), fill("#8e1f18", a))
            c.drawCircle(sx - br * w * .03, sy, w * .045 * back(q), stroke("#c0392b", max(1.5, w * .006), a))
            c.drawCircle(sx - br * w * .03, sy, w * .022 * back(q), stroke("#e0675a", max(1, w * .004), a * .8))
    if shine > 0:
        gx = L + w * lerp(-.2, 1.2, (t * .35) % 1)
        c.save(); c.clipRect(skia.Rect.MakeXYWH(L, T, w, h))
        P = skia.Path(); P.moveTo(gx, T); P.lineTo(gx + w * .12, T); P.lineTo(gx - w * .2, y); P.lineTo(gx - w * .32, y); P.close()
        c.drawPath(P, fill("#ffffff", .1 * shine * a, 8)); c.restore()
        sparkle(c, L + w * .86, T + w * .2, w * .05 * shine, a=a * (.5 + .5 * math.sin(t * 4)))
    if drill > 0:
        lx, ly = dx + dw * .5, dy + dh * .4; rnd = random.Random(int(t * 30))
        for _ in range(int(14 * drill)):
            an = rnd.uniform(-math.pi, 0); r = rnd.uniform(w * .05, w * .2)
            c.drawLine(lx, ly, lx + math.cos(an) * r, ly + math.sin(an) * r, stroke("#ffd27a", max(1.5, w * .005), a * rnd.uniform(.4, 1)))
        c.drawCircle(lx, ly, w * .05, fill("#ffe2a0", .5 * a * drill, 14))

def lady(c, x, y, s, a=1.0, rim=THERESE, color="#07080b", plume=1.0, t=0.0):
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
    c.drawOval(skia.Rect.MakeLTRB(-150, -312, 150, -262), fill(color, a))                 # brim
    c.drawOval(skia.Rect.MakeLTRB(-70, -352, 70, -290), fill(color, a))                   # crown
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

def tophat(c, x, y, s, a=1.0, rim=LAW):
    """Bust in a tall top hat (bankers, lawyers)."""
    figure(c, x, y, s, a=a, hat=False, rim=rim)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawOval(skia.Rect.MakeLTRB(-80, -270, 80, -248), fill("#07080b", a))
    c.drawRect(skia.Rect.MakeLTRB(-50, -372, 50, -258), fill("#07080b", a))
    if rim: c.drawRect(skia.Rect.MakeLTRB(-50, -284, 50, -270), fill(rim, a * .8)); c.drawRect(skia.Rect.MakeLTRB(-50, -372, 50, -258), stroke(rim, 2.5, a * .7))
    c.restore()

def mansion(c, cx, base, w=820, a=1.0, lit=.6, safe_win=0.0, t=0.0):
    """Tall Paris town house facade with iron balconies; safe_win lights the upstairs window with a safe in it."""
    h = w * 1.15; L = cx - w / 2
    c.drawRect(skia.Rect.MakeXYWH(L, base - h, w, h), fill("#2a2d38", a))
    P = skia.Path(); P.moveTo(L - 20, base - h); P.lineTo(L + w * .1, base - h - w * .14); P.lineTo(L + w * .9, base - h - w * .14); P.lineTo(L + w + 20, base - h); P.close()
    c.drawPath(P, fill("#1c1f28", a))
    for k in range(3): c.drawRect(skia.Rect.MakeXYWH(L + w * (.2 + k * .25) - 24, base - h - w * .12, 48, 70), fill("#3a3f4e", a))
    rnd = random.Random(4)
    for r in range(4):
        yy = base - h + 70 + r * h * .21
        c.drawRect(skia.Rect.MakeXYWH(L - 10, yy + h * .16, w + 20, 10), fill("#3a3f4e", a))
        for k in range(5):
            wx = L + w * (.1 + k * .18); on = rnd.random() < lit
            if r == 1 and k == 2 and safe_win > 0:
                c.drawRect(skia.Rect.MakeXYWH(wx - 6, yy - 6, w * .1 + 12, h * .14 + 12), fill("#ffcf7a", .3 * a * safe_win, 26))
            c.drawRect(skia.Rect.MakeXYWH(wx, yy, w * .1, h * .14), fill("#ffcf7a" if on or (r == 1 and k == 2 and safe_win > 0) else "#141720", a * (.85 if on else 1)))
            if r == 1 and k == 2 and safe_win > 0:
                safe(c, wx + w * .05, yy + h * .13, w * .07, a=a * safe_win, seals=1)
            c.drawLine(wx - 8, yy + h * .14, wx + w * .1 + 8, yy + h * .14, stroke("#0e1016", 6, a))
            for j in range(5): c.drawLine(wx + j * w * .025, yy + h * .1, wx + j * w * .025, yy + h * .14, stroke("#0e1016", 2.5, a))
    c.drawRect(skia.Rect.MakeXYWH(cx - w * .08, base - h * .17, w * .16, h * .17), fill("#140f0b", a))
    c.drawArc(skia.Rect.MakeXYWH(cx - w * .08, base - h * .17 - w * .08, w * .16, w * .16), 180, 180, True, fill("#140f0b", a))

def street_crowd(ctx, a=1.0, t=0.0, n=1.0):
    c = ctx.c; W, H = ctx.W, ctx.H
    skyline(c, W, H * .74, 11, "#141722", a, 60, 220)
    mansion(c, W * .5, H * .86, 640, a=a, lit=.3, safe_win=1.0, t=t)
    c.drawRect(skia.Rect.MakeLTRB(0, H * .86, W, H), fill("#101218", a))
    m = int(6 + 18 * n)
    for row in range(2):
        crowd(c, W * .5, H * (.97 + row * .08), n=m, s=.5 + row * .14, spread=W / m, rim=CROWD, seed=3 + row, t=t, a=a)

def will_doc(c, x, y, w, rot=0, a=1.0, title="TESTAMENT", lines=(), p=1.0, sig="R. H. Crawford", seal=True):
    h = w * 1.25; card(c, x, y, w, h, rot=rot, a=a, color="#f1e6cb")
    text(c, title, w / 2, w * .16, w * .085, "serifb", "#2a2216", a, spacing=w * .008)
    c.drawLine(w * .15, w * .2, w * .85, w * .2, stroke("#5a4320", 2, a))
    for i, ln in enumerate(lines): typed(c, ln, w * .1, w * .34 + i * w * .1, w * .055, clamp(p * len(lines) - i), "type", "#1d1a14", a)
    for k in range(5): c.drawLine(w * .1, h * .6 + k * w * .06, w * (.9 - .1 * (k % 2)), h * .6 + k * w * .06, stroke("#9c8f72", 1.5, a * .6))
    if sig and p > .8: text(c, sig, w * .64, h * .9, w * .07, "serif", "#1d1a14", a * seg(p, .8, 1))
    if seal: c.drawCircle(w * .2, h * .88, w * .07, fill("#8e1f18", a)); c.drawCircle(w * .2, h * .88, w * .045, stroke("#e0675a", 2, a * .8))
    text(c, "RECONSTRUCTION", w * .06, h - w * .03, w * .022, "sansb", "#8c7d60", a, align="l", spacing=2)
    c.restore()

def bench(c, cx, base, w=1400, a=1.0, lab="TRIBUNAL"):
    """Courtroom judges' bench with a carved front."""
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

def scales(c, x, y, s, a=1.0, tilt=0.0, color=GOLD):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawLine(0, 0, 0, -200, stroke(color, 8, a)); c.drawRect(skia.Rect.MakeXYWH(-60, 0, 120, 14), fill(color, a))
    an = math.radians(tilt); bx, by = math.cos(an) * 120, math.sin(an) * 120
    c.drawLine(-bx, -190 - by, bx, -190 + by, stroke(color, 6, a))
    for sx, sy in ((-bx, -190 - by), (bx, -190 + by)):
        c.drawLine(sx, sy, sx - 40, sy + 80, stroke(color, 2, a)); c.drawLine(sx, sy, sx + 40, sy + 80, stroke(color, 2, a))
        c.drawArc(skia.Rect.MakeXYWH(sx - 50, sy + 50, 100, 60), 0, 180, True, fill(color, a))
    c.restore()

def button(c, x, y, r, a=1.0, glow=0.0):
    """A single trouser button: four holes."""
    if glow: c.drawCircle(x, y, r * 2.2, fill("#ffe2a0", .25 * glow * a, r))
    sh = skia.GradientShader.MakeRadial(center=(x - r * .3, y - r * .3), radius=r * 1.4, colors=[col("#6a5a48", a), col("#2e261e", a)])
    c.drawCircle(x, y, r, skia.Paint(Shader=sh, AntiAlias=True)); c.drawCircle(x, y, r * .78, stroke("#1a1510", max(1.5, r * .06), a))
    for ox, oy in ((-1, -1), (1, -1), (-1, 1), (1, 1)): c.drawCircle(x + ox * r * .22, y + oy * r * .22, r * .1, fill("#0c0a08", a))

def coin(c, x, y, r, a=1.0, txt="ITALIA", glow=0.0):
    if glow: c.drawCircle(x, y, r * 1.8, fill("#ffe2a0", .2 * glow * a, r))
    sh = skia.GradientShader.MakeRadial(center=(x - r * .3, y - r * .35), radius=r * 1.5, colors=[col("#e3c98a", a), col("#8a6a34", a)])
    c.drawCircle(x, y, r, skia.Paint(Shader=sh, AntiAlias=True)); c.drawCircle(x, y, r * .86, stroke("#6a4f22", max(1.5, r * .05), a))
    text(c, txt, x, y - r * .3, r * .26, "sansb", "#4a3616", a, spacing=r * .03)
    text(c, "1", x, y + r * .4, r * .7, "serifb", "#4a3616", a)

def old_paper(c, x, y, w, rot=0, a=1.0, head="JOURNAL"):
    h = w * .7; card(c, x, y, w, h, rot=rot, a=a, color="#d9caa0", r=2)
    text(c, head, w / 2, w * .12, w * .09, "serifb", "#3a2f1e", a, spacing=w * .01)
    c.drawLine(w * .06, w * .16, w * .94, w * .16, stroke("#3a2f1e", 2, a))
    rnd = random.Random(9)
    for k in range(3):
        yy = w * .22
        while yy < h - w * .06:
            c.drawRect(skia.Rect.MakeXYWH(w * .06 + k * w * .3, yy, w * .26 * rnd.uniform(.6, 1), w * .012), fill("#7a6a4a", .6 * a)); yy += w * .035
    c.drawRect(skia.Rect.MakeXYWH(0, 0, w, h), fill("#6a4a1a", .12 * a))
    c.restore()

def brick(c, x, y, w, a=1.0, rot=0):
    h = w * .45; c.save(); c.translate(x, y); c.rotate(rot)
    c.drawRect(skia.Rect.MakeXYWH(-w / 2 + 6, -h / 2 + 10, w, h), fill("#000000", .5 * a, 10))
    c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), fill("#8a3e2a", a))
    c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h * .2), fill("#a4553c", a))
    rnd = random.Random(2)
    for _ in range(18): c.drawCircle(rnd.uniform(-w / 2, w / 2), rnd.uniform(-h / 2, h / 2), w * .01, fill("#5a2416", a * .7))
    c.restore()

def necklace(c, x, y, r, a=1.0, color="#f4efe4", n=17):
    for k in range(n):
        an = math.pi * (.12 + .76 * k / (n - 1)); c.drawCircle(x + math.cos(an) * r, y + math.sin(an) * r * .8, r * .07, fill(color, a))
    gem(c, x, y + r * .9, r * .35, a=a, color="#e39aa8")

def piano(c, x, y, w, a=1.0):
    h = w * .6
    c.drawRect(skia.Rect.MakeXYWH(x - w / 2, y - h, w, h * .72), fill("#0d0f15", a))
    c.drawRect(skia.Rect.MakeXYWH(x - w / 2, y - h * .3, w, h * .08), fill("#f4efe4", a))
    for k in range(22): c.drawLine(x - w / 2 + k * w / 22, y - h * .3, x - w / 2 + k * w / 22, y - h * .22, stroke("#0d0f15", 2, a))
    for k in range(22):
        if k % 7 not in (2, 6): c.drawRect(skia.Rect.MakeXYWH(x - w / 2 + k * w / 22 + w / 34, y - h * .3, w / 44, h * .05), fill("#0d0f15", a))
    for lx in (x - w * .45, x + w * .42): c.drawRect(skia.Rect.MakeXYWH(lx, y - h * .22, w * .04, h * .22), fill("#0d0f15", a))

def note_glyph(c, x, y, s, a=1.0, color=GOLD):
    c.drawOval(skia.Rect.MakeXYWH(x - 14 * s, y - 10 * s, 28 * s, 20 * s), fill(color, a))
    c.drawLine(x + 12 * s, y - 2 * s, x + 12 * s, y - 70 * s, stroke(color, 4 * s, a)); c.drawLine(x + 12 * s, y - 70 * s, x + 34 * s, y - 52 * s, stroke(color, 4 * s, a))

def hat_icon(c, x, y, s, a=1.0, color="#e39aa8"):
    c.drawOval(skia.Rect.MakeXYWH(x - 90 * s, y - 16 * s, 180 * s, 32 * s), fill(color, a))
    c.drawOval(skia.Rect.MakeXYWH(x - 46 * s, y - 60 * s, 92 * s, 60 * s), fill(color, a))
    P = skia.Path(); P.moveTo(x + 20 * s, y - 50 * s); P.cubicTo(x + 60 * s, y - 110 * s, x + 120 * s, y - 100 * s, x + 130 * s, y - 70 * s); P.cubicTo(x + 90 * s, y - 84 * s, x + 60 * s, y - 70 * s, x + 30 * s, y - 40 * s)
    c.drawPath(P, fill("#f4efe4", a))

def dress_icon(c, x, y, s, a=1.0, color="#7fb3c9"):
    P = skia.Path(); P.moveTo(x - 30 * s, y - 120 * s); P.lineTo(x + 30 * s, y - 120 * s); P.lineTo(x + 24 * s, y - 60 * s)
    P.cubicTo(x + 80 * s, y, x + 90 * s, y + 20 * s, x + 90 * s, y + 40 * s); P.lineTo(x - 90 * s, y + 40 * s); P.cubicTo(x - 90 * s, y + 20 * s, x - 80 * s, y, x - 24 * s, y - 60 * s); P.close()
    c.drawPath(P, fill(color, a)); c.drawLine(x, y - 120 * s, x, y - 150 * s, stroke("#9aa0ad", 4 * s, a))

def boot_icon(c, x, y, s, a=1.0, color="#3a2614"):
    P = skia.Path(); P.moveTo(x - 20 * s, y - 120 * s); P.lineTo(x + 20 * s, y - 120 * s); P.lineTo(x + 22 * s, y - 20 * s); P.lineTo(x + 70 * s, y - 10 * s)
    P.lineTo(x + 70 * s, y + 10 * s); P.lineTo(x - 24 * s, y + 10 * s); P.close(); c.drawPath(P, fill(color, a)); c.drawPath(P, stroke(GOLD, 2, a * .6))

def chateau(c, cx, base, s=1.0, a=1.0, p=1.0, color=GOLD):
    """Gold-outline imagined château with terraces and little orange trees."""
    if a <= 0: return
    st = stroke(color, 4, a * .9); gl = fill(color, .05 * a, 30)
    c.save(); c.clipRect(skia.Rect.MakeLTRB(cx - 900 * s, base - 520 * s * eo(p) - 20, cx + 900 * s, base + 4))
    def r(x, y, w, h):
        c.drawRect(skia.Rect.MakeXYWH(cx + x * s, base - (y + h) * s, w * s, h * s), gl); c.drawRect(skia.Rect.MakeXYWH(cx + x * s, base - (y + h) * s, w * s, h * s), st)
    r(-300, 90, 600, 200); r(-380, 90, 80, 300); r(300, 90, 80, 300)
    for sx in (-340, 340):
        P = skia.Path(); P.moveTo(cx + (sx - 50) * s, base - 390 * s); P.lineTo(cx + sx * s, base - 480 * s); P.lineTo(cx + (sx + 50) * s, base - 390 * s); c.drawPath(P, st)
    P = skia.Path(); P.moveTo(cx - 300 * s, base - 290 * s); P.lineTo(cx, base - 380 * s); P.lineTo(cx + 300 * s, base - 290 * s); c.drawPath(P, st)
    for k in range(7): c.drawRect(skia.Rect.MakeXYWH(cx + (-260 + k * 80) * s, base - 250 * s, 30 * s, 60 * s), st)
    r(-520, 0, 1040, 90)                                                                   # marble terrace
    for k in range(13): c.drawLine(cx + (-500 + k * 83) * s, base - 10 * s, cx + (-500 + k * 83) * s, base - 70 * s, st)
    for tx in (-640, -760, 640, 760):
        c.drawLine(cx + tx * s, base, cx + tx * s, base - 80 * s, st); c.drawCircle(cx + tx * s, base - 120 * s, 50 * s, st)
        for k in range(4): c.drawCircle(cx + (tx + (-24, 18, -6, 26)[k]) * s, base - (130 + (-12, 6, 22, -20)[k]) * s, 9 * s, fill("#f39c3c", a))
    c.drawLine(cx - 900 * s, base, cx + 900 * s, base, st)
    c.restore()

def bank(c, cx, base, w=820, a=1.0, name="BANK", crack=0.0):
    h = w * .62
    c.drawRect(skia.Rect.MakeXYWH(cx - w / 2, base - h, w, h), fill("#262a36", a))
    P = skia.Path(); P.moveTo(cx - w / 2 - 30, base - h); P.lineTo(cx, base - h - w * .2); P.lineTo(cx + w / 2 + 30, base - h); P.close()
    c.drawPath(P, fill("#323848", a))
    sz = w * .05
    while tw(name, "serifb", sz) > w * .78: sz -= 2
    text(c, name, cx, base - h + w * .085, sz, "serifb", GOLD, a, spacing=3)
    for k in range(6):
        x = cx - w * .4 + k * w * .16; c.drawRect(skia.Rect.MakeXYWH(x - w * .027, base - h + w * .12, w * .054, h - w * .16), fill("#3a4152", a))
    c.drawRect(skia.Rect.MakeXYWH(cx - w / 2 - 40, base - w * .037, w + 80, w * .037), fill("#323848", a))
    if crack > 0:
        u = w / 820; P = skia.Path(); P.moveTo(cx + 40 * u, base - h - w * .18)
        pts = [(cx + 10 * u, base - h), (cx + 60 * u, base - h * .7), (cx - 20 * u, base - h * .45), (cx + 30 * u, base - h * .2), (cx - 10 * u, base)]
        for px, py in pts[:int(len(pts) * crack + .999)]: P.lineTo(px, py)
        c.drawPath(P, stroke(RED, 7 * u, a))

def ledger(c, x, y, w, h, a=1.0, rows=(), rot=-1.5, p=1.0, title=None):
    card(c, x, y, w, h, rot=rot, a=a)
    if title: text(c, title, w / 2, 62, 34, "typeb", INK, a)
    for k in range(int((h - 90) / 64)): c.drawLine(40, 120 + k * 64, w - 40, 120 + k * 64, stroke("#9db0c8", 1.5, a * .6, cap=False))
    c.drawLine(w * .64, 80, w * .64, h - 40, stroke(RED, 2, a * .6, cap=False))
    for i, (l, v, colr) in enumerate(rows):
        q = clamp(p * len(rows) - i)
        typed(c, l, 50, 160 + i * 84, 32, q, color="#1d1a14", a=a)
        if q >= 1: text(c, v, w - 50, 160 + i * 84, 38, "typeb", colr, a, align="r")
    text(c, "RECONSTRUCTION", 40, h - 18, 13, "sansb", "#8c7d60", a, align="l", spacing=3)
    c.restore()

def europe(ctx, a=1.0):
    """Very simple map frame: graticule + labelled pins are placed by the scene."""
    c = ctx.c; cx, cy = ctx.cx, ctx.cy
    for i in range(-7, 8): c.drawLine(cx + i * 140, 60, cx + i * 140 + 60, ctx.H - 60, stroke("#ffffff", 1, .05 * a, cap=False))
    for j in range(-4, 5): c.drawLine(80, cy + j * 120, ctx.W - 80, cy + j * 120 - 40, stroke("#ffffff", 1, .05 * a, cap=False))
    # stylised coasts: France / Iberia / Britain blobs
    for pts, colr in ((((-60, -60), (220, -120), (300, 40), (200, 220), (-40, 230), (-110, 80)), "#1b2030"),
                      (((-560, 260), (-120, 250), (-80, 420), (-300, 520), (-620, 470)), "#1b2030"),
                      (((-330, -420), (-200, -440), (-160, -200), (-300, -150), (-380, -260)), "#1b2030")):
        P = skia.Path(); P.moveTo(cx + pts[0][0], cy + pts[0][1])
        for px, py in pts[1:]: P.lineTo(cx + px, cy + py)
        P.close(); c.drawPath(P, fill(colr, a)); c.drawPath(P, stroke("#2e3446", 3, a))


def bearer_bond(c, x, y, w, rot=0, a=1.0):
    """Generic bearer bond certificate (illustration)."""
    h = w * .7; card(c, x, y, w, h, rot=rot, a=a, color="#efe3c4")
    c.drawRect(skia.Rect.MakeXYWH(w * .03, w * .03, w * .94, h - w * .06), stroke("#5a4320", w * .006, a, cap=False))
    text(c, "TITRE AU PORTEUR", w / 2, h * .2, w * .06, "serifb", "#2a2216", a, spacing=w * .004)
    text(c, "BEARER BOND", w / 2, h * .3, w * .032, "sans", "#5a4d38", a, spacing=3)
    text(c, "1,000,000 F", w / 2, h * .56, w * .1, "disp", "#2a2216", a)
    for k in range(3): c.drawLine(w * .12, h * (.68 + k * .06), w * .88, h * (.68 + k * .06), stroke("#9c8f72", 1.5, a * .6))
    c.drawCircle(w * .84, h * .82, w * .06, fill("#8e1f18", .85 * a))
    text(c, "ILLUSTRATION", w * .05, h - w * .05, w * .022, "sansb", "#8c7d60", a, align="l", spacing=2)
    c.restore()

def yacht(c, x, y, s=1.0, a=1.0, t=0.0):
    """Small steam yacht in silhouette; (x, y) = waterline centre."""
    c.save(); c.translate(x, y + math.sin(t * 1.4) * 4); c.scale(s, s)
    P = skia.Path(); P.moveTo(-260, -40); P.lineTo(240, -40); P.lineTo(300, -70); P.lineTo(200, 20); P.lineTo(-220, 20); P.close()
    c.drawPath(P, fill("#0c0d12", a)); c.drawLine(-240, -30, 250, -30, stroke(GOLD, 3, a * .7))
    c.drawRect(skia.Rect.MakeXYWH(-140, -100, 240, 60), fill("#0c0d12", a))
    for k in range(5): c.drawRect(skia.Rect.MakeXYWH(-120 + k * 44, -86, 22, 22), fill(GOLD, a * .6))
    c.drawRect(skia.Rect.MakeXYWH(-30, -170, 40, 70), fill("#0c0d12", a)); c.drawRect(skia.Rect.MakeXYWH(-30, -170, 40, 14), fill(RED, a * .9))
    for k in (-200, 180): c.drawLine(k, -40, k, -230, stroke("#0c0d12", 6, a))
    for j in range(4):
        age = (t * .5 + j / 4) % 1; c.drawCircle(-10 - age * 160, -190 - age * 70, 16 + age * 36, fill("#8d93a8", .18 * a * (1 - age), 10))
    c.restore()

# ------------------------------------------------------------------ cold open
def sc_cold(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        street_crowd(ctx, t=t, n=eo(seg(t, .2, d * .8)))
        label(c, "FRIDAY 9 MAY 1902 · AVENUE DE LA GRANDE-ARMÉE, PARIS", cx, 70, 26, seg(t, .2, 1.6))
        chip(c, "SOME SAY 10,000 PEOPLE", cx + 560, 200, a=ap(t, d * .7), size=34)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        c.drawCircle(cx, cy, 480, fill("#ffcf7a", .05, 120))
        safe(c, cx, H * .93, 520, seals=seg(t, d * .3, d * .55), shine=ap(t, d * .72), t=t)
        for k, (x, s) in enumerate(((cx - 620, 1.25), (cx - 860, 1.05), (cx + 640, 1.25), (cx + 870, 1.05))):
            tophat(c, x, H + 40, s, a=ap(t, .1 + k * .25), rim=LAW)
        label(c, "MAGISTRATES · NOTARIES · LOCKSMITHS", cx, 70, 26, seg(t, .2, 1.4), LAW)
        chip(c, "RED WAX SEALS", cx + 470, 260, a=ap(t, d * .45), size=32, color=RED)
        text(c, "polished, every single week", cx, 175, 44, "serifb", GOLD, ap(t, d * .75))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        safe(c, cx - 520, H * .92, 420, seals=1, t=t)
        for k in range(4): bearer_bond(c, cx + 420 + k * 20, cy - 150 + k * 26, 380, rot=-6 + k * 3, a=ap(t, .3 + k * .15))
        c.drawRect(skia.Rect.MakeXYWH(cx + 20, cy + 120, 820, 130), fill("#0d1016", .8))
        counter(c, 100000000 * eo(seg(t, .4, d * .45)), cx + 430, cy + 215, 84)
        label(c, "WHAT PARIS WAS TOLD", cx, 70, 28, seg(t, .1, 1.2))
        chip(c, "MINISTERS VOUCHED FOR IT", cx + 430, cy + 330, a=ap(t, d * .45), size=30, color=WHITE)
        chip(c, "FAMILIES LENT THEIR SAVINGS", cx + 430, cy + 430, a=ap(t, d * .7), size=30)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        k = seg(t, d * .38, d * .46)
        def A():
            lady(c, cx, H + 60, 2.2, a=.35, t=t)
            stamp(c, "NOT HERE", cx, cy - 40, 120, seg(t, .3, .7), rot=-8)
            label(c, "THE OWNER", cx, 80, 30, seg(t, .1, 1.1), THERESE)
        def B():
            safe(c, cx, H * .95, 540, seals=1, drill=ap(t, d * .45), t=t)
            text(c, "WHAT IS INSIDE?", cx, 140, 84, "disp", WHITE, ap(t, d * .55))
            text(c, "and why did France's richest men lend against it?", cx, H - 30, 38, "serifb", GOLD, ap(t, d * .8))
        xfade(c, k, A, B)
        c.restore()

def sc_title(ctx):
    c, cx, cy, t = ctx.c, ctx.cx, ctx.cy, ctx.t
    c.drawCircle(cx, cy - 20, 420, fill("#ffcf7a", .05, 120))
    safe(c, cx, cy - 190, 170, a=ap(t, .1, .6), seals=1, t=t)
    label(c, "CASE CLOSED FILES  ·  NO. 007", cx, cy - 130, 26, seg(t, .1, .7))
    text(c, "THE LOCKED", cx, cy + 10 + (1 - ap(t, .2, .6)) * 30, 128, "disp", WHITE, ap(t, .2, .6), spacing=4)
    text(c, "SAFE", cx, cy + 160 + (1 - ap(t, .5, .6)) * 30, 150, "disp", GOLD, ap(t, .5, .6), spacing=8)
    text(c, "A true story · Paris, 1879–1903", cx, cy + 260, 34, "serif", WHITE, ap(t, 1.0) * .8)

# ------------------------------------------------------------------ the girl
def sc_girl(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, H * .72, W, H), fill("#141a14"))
        for k in range(9): c.drawLine(0, H * .72 + k * 34, W, H * .72 + k * 40 - 60, stroke("#2a3a26", 3, .6))
        for k, hx in enumerate((cx - 700, cx - 460, cx + 520, cx + 760)):
            c.drawRect(skia.Rect.MakeXYWH(hx - 90, H * .72 - 140, 180, 140), fill("#3a2a1e")); P = skia.Path(); P.moveTo(hx - 110, H * .72 - 140); P.lineTo(hx, H * .72 - 220); P.lineTo(hx + 110, H * .72 - 140); P.close(); c.drawPath(P, fill("#6a3424"))
        c.drawRect(skia.Rect.MakeXYWH(cx - 40, H * .72 - 320, 80, 320), fill("#2a2016")); P = skia.Path(); P.moveTo(cx - 50, H * .72 - 320); P.lineTo(cx, H * .72 - 430); P.lineTo(cx + 50, H * .72 - 320); P.close(); c.drawPath(P, fill("#2a2016"))
        text(c, "ALMOST 50 YEARS EARLIER", cx, 170, 60, "disp", WHITE, ap(t, .2))
        label(c, "AUSSONNE · NEAR TOULOUSE", cx, 250, 28, seg(t, .5, 1.6))
        panel(c, cx, cy + 40, 860, 170, ap(t, d * .35))
        text(c, "THÉRÈSE DAURIGNAC", cx, cy + 70, 72, "serifb", THERESE, ap(t, d * .38))
        chip(c, "BORN 1855? 1856? ACCOUNTS DIFFER", cx, H - 90, a=ap(t, d * .7), size=30, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        figure(c, cx - 600, H + 40, 1.6, hat=False, rim="#c9b37a", a=ap(t, .1))
        label(c, "HER FATHER", cx - 600, 150, 28, seg(t, .1, 1.1), "#c9b37a")
        text(c, "“the secret son of a noblewoman”", cx - 520, 230, 36, "serif", WHITE, ap(t, d * .12))
        for k in range(3): figure(c, cx + 720 + k * 90, H + 60, .7, hat=True, a=ap(t, d * .25 + k * .1), rim=CROWD)
        text(c, "CREDITORS", cx + 810, cy + 70, 34, "sansb", RED, ap(t, d * .3), spacing=4)
        trunk(c, cx + 60, H * .86, 520, lid=0)
        c.drawCircle(cx + 60, H * .86 - 286, 34, fill(GOLD, .3, 18))
        label(c, "THE LOCKED CHEST", cx + 60, H * .86 - 420, 30, seg(t, d * .4, d * .6))
        text(c, "papers that would make the family rich ...", cx + 60, H - 40, 40, "serifb", WHITE, ap(t, d * .55))
        text(c, "ONE DAY", cx + 60, H * .86 - 340, 60, "disp", GOLD, ap(t, d * .85))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        label(c, "HIS DAUGHTER WAS WATCHING", cx, 80, 30, seg(t, .1, 1.3), THERESE)
        q = ap(t, .3)
        panel(c, cx - 450, cy + 60, 780, 720, q)
        for k in range(3): lady(c, cx - 640 + k * 190, cy + 390, .55, a=q, rim=THERESE if k == 1 else CROWD, plume=0)
        for k in range(3):
            pp = eo(seg(t, d * .12 + k * .12, d * .3 + k * .12))
            necklace(c, lerp(cx - 640 + k * 190, cx - 450, pp), lerp(cy + 290, cy - 170 + k * 70, pp), 120 - k * 18, a=q, color=("#f4efe4", GOLD, "#e39aa8")[k])
        text(c, "POOLED JEWELLERY", cx - 450, cy - 240, 40, "sansb", GOLD, q, spacing=3)
        q2 = ap(t, d * .45)
        panel(c, cx + 450, cy + 60, 780, 720, q2)
        c.drawRect(skia.Rect.MakeXYWH(cx + 450, cy - 280, 16, 700), fill("#3a3f4e", q2))
        piano(c, cx + 300, cy + 360, 300, a=q2); lady(c, cx + 300, cy + 220, .5, a=q2, rim=THERESE, plume=0)
        figure(c, cx + 640, cy + 390, .55, a=q2, hat=False, rim=CROWD)
        for k in range(4): note_glyph(c, cx + 600 - k * 70, cy - 60 - math.sin(t * 2 + k) * 20 - k * 30, .8, a=q2 * ap(t, d * .55 + k * .15))
        text(c, "THE “PIANIST”", cx + 450, cy - 240, 40, "sansb", GOLD, q2, spacing=3)
        text(c, "a friend played next door", cx + 450, cy + 400, 32, "serif", WHITE, ap(t, d * .7))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        k = seg(t, d * .5, d * .58)
        def A():
            label(c, "SHE WAS ENGAGED, SHE SAID", cx, 80, 30, seg(t, .1, 1.2))
            dress_icon(c, cx - 450, cy + 80, 1.6, a=ap(t, .3)); boot_icon(c, cx - 40, cy + 160, 1.4, a=ap(t, .6)); hat_icon(c, cx + 420, cy + 100, 1.6, a=ap(t, .9))
            text(c, "a shipowner's son · Bordeaux", cx, 190, 40, "serifb", WHITE, ap(t, .4))
            stamp(c, "ON CREDIT", cx, cy + 340, 80, seg(t, d * .3, d * .3 + .35), rot=-6)
        def B():
            chateau(c, cx, H * .82, 1.0, p=seg(t, d * .5, d * .8))
            text(c, "marble terraces · orange groves", cx, 150, 44, "serifb", GOLD, ap(t, d * .6))
            stamp(c, "NONE OF IT EXISTED", cx, cy - 20, 78, seg(t, d * .85, d * .85 + .35), rot=-6)
        xfade(c, k, A, B)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        for i, (yr, s) in enumerate((("1871", "her mother died"), ("1874", "the family home was taken"))):
            q = ap(t, .2 + i * d * .2)
            text(c, yr, cx - 520, 300 + i * 220, 96, "disp", GOLD, q)
            text(c, s, cx - 520, 360 + i * 220, 36, "serif", WHITE, q)
        lady(c, cx + 430, H + 30, 1.8, a=ap(t, d * .3), t=t)
        text(c, "nothing.", cx - 520, H - 170, 60, "serifb", WHITE, ap(t, d * .45))
        text(c, "except a story.", cx - 520, H - 90, 60, "serifb", GOLD, ap(t, d * .6))
        c.restore()

# ------------------------------------------------------------------ the marriage
def sc_marriage(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        c.drawCircle(cx, cy, 420, fill("#ffcf7a", .06, 120))
        lady(c, cx - 230, H + 30, 1.6, t=t); figure(c, cx + 230, H + 30, 1.7, hat=False, rim="#c9b37a")
        label(c, "1878", cx, 70, 40, seg(t, .1, .9))
        text(c, "FRÉDÉRIC HUMBERT", cx + 560, 400, 44, "serifb", "#c9b37a", ap(t, d * .2))
        text(c, "her cousin? some accounts say so", cx + 560, 455, 30, "serif", WHITE, ap(t, d * .45))
        text(c, "what mattered was his father", cx, 190, 50, "serifb", GOLD, ap(t, d * .75))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        tophat(c, cx - 620, H + 40, 1.7, a=ap(t, .1), rim=GOLD)
        label(c, "GUSTAVE HUMBERT", cx - 620, 140, 30, seg(t, .1, 1.2))
        steps = (("LAW PROFESSOR, TOULOUSE", .15), ("SENATOR", .45), ("1882 · MINISTER OF JUSTICE", .7))
        for i, (s, f) in enumerate(steps):
            q = ap(t, d * f); y = H - 200 - i * 230; x = cx + 40 + i * 110
            c.drawRect(skia.Rect.MakeXYWH(x - 40, y, 760, 24), fill(GOLD if i == 2 else "#3a4055", q))
            text(c, s, x + 340, y - 30, 40, "sansb", GOLD if i == 2 else WHITE, q, spacing=2)
        scales(c, cx + 760, 330, .9, a=ap(t, d * .72), tilt=math.sin(t * 1.5) * 6)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        paris(ctx, lit=.3)
        lady(c, cx - 380, H + 30, 1.3, t=t); figure(c, cx - 140, H + 30, 1.35, hat=True, rim="#c9b37a")
        label(c, "PARIS", cx, 80, 32, seg(t, .1, 1.1))
        chip(c, "A NAME JUDGES AND BANKERS TRUSTED", cx + 330, 220, a=ap(t, d * .5), size=32)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, H * .78, W, H), fill("#101218"))
        c.drawLine(0, H * .78, W, H * .78, stroke("#3a4152", 6, cap=False))
        train(c, lerp(W * .2, W * 1.15, eio(seg(t, 0, d + .6))), H * .78, 1.3, t=t, cars=3)
        text(c, "A STROKE OF LUCK.", cx, 200, 80, "disp", WHITE, ap(t, .2))
        text(c, "ON A TRAIN.", cx, 300, 80, "disp", GOLD, ap(t, d * .5))
        c.restore()

# ------------------------------------------------------------------ the Crawfords
def sc_crawford(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, H * .8, W, H), fill("#101218"))
        for k in range(30): c.drawLine(((k * 90 - t * 900) % (W + 200)) - 100, H * .8 + 20, ((k * 90 - t * 900) % (W + 200)) - 60, H * .8 + 20, stroke("#3a4152", 5))
        # one long carriage, side on, with two compartments
        c.drawRect(skia.Rect.MakeXYWH(cx - 760, H * .8 - 380, 1520, 340), fill("#0d0f15"))
        for k in range(2):
            wx = cx - 600 + k * 760; c.drawRect(skia.Rect.MakeXYWH(wx, H * .8 - 330, 440, 170), fill("#ffcf7a", .55))
        figure(c, cx - 380, H * .8 - 160, .55, hat=False, a=1, rim=THERESE, color="#3a2a22")
        figure(c, cx + 380, H * .8 - 160, .55, hat=True, a=1, rim="#c9b37a", color="#3a2a22", bow=ap(t, d * .2))
        q = eo(seg(t, d * .25, d * .6))
        person(c, lerp(cx - 120, cx + 120, q), H * .8 - 40, 260, rim=THERESE, crouch=.3, arms=.8, step=q * 2)
        c.drawLine(cx - 760, H * .8 - 300, cx + 760, H * .8 - 300, stroke("#9aa0ad", 4))
        label(c, "1879 · THE STORY WENT", cx, 80, 30, seg(t, .1, 1.2))
        text(c, "groaning next door", cx + 380, 220, 40, "serifb", WHITE, ap(t, .4))
        text(c, "along the OUTSIDE of the moving train", cx, H - 50, 40, "serifb", GOLD, ap(t, d * .35))
        stamp(c, "SHE SAVED HIS LIFE", cx + 380, 330, 46, seg(t, d * .75, d * .75 + .35), rot=-5, color=GREEN)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        figure(c, cx - 600, H + 40, 1.6, hat=True, rim="#c9b37a", a=ap(t, .1))
        text(c, "ROBERT HENRY CRAWFORD", cx - 600, 150, 42, "serifb", "#c9b37a", ap(t, .3))
        text(c, "an American millionaire · she said", cx - 600, 210, 32, "serif", WHITE, ap(t, .5))
        envelope(c, cx + 150, cy - 160, 300, rot=-5, a=ap(t, d * .45))
        will_doc(c, cx + 500, cy + 40, 460, rot=3, a=ap(t, d * .55), lines=("I leave my fortune", "to Thérèse"), p=seg(t, d * .55, d * .8))
        text(c, "~100,000,000 F", cx + 300, H - 50, 72, "disp", GOLD, ap(t, d * .78))
        label(c, "TWO YEARS LATER", cx + 300, 90, 28, seg(t, d * .4, d * .6))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        label(c, "ACCOUNTS DIFFER · A LOT", cx, 90, 32, seg(t, .1, 1.2), RED)
        for i, (h1, h2) in enumerate((("AMERICAN?", "or Portuguese?"), ("A STRANGER?", "or a friend of her mother?"), ("THE WILL'S DATE?", "it changed"))):
            q = ap(t, .3 + i * d * .18); x = cx - 560 + i * 560
            panel(c, x, cy - 40, 500, 340, q)
            text(c, h1, x, cy - 60, 50, "disp", WHITE, q); text(c, h2, x, cy + 10, 32, "serif", GOLD, q)
        figure(c, cx, H + 80, 1.1, hat=True, color="#07080b", rim=None, a=ap(t, d * .5) * .7)
        stamp(c, "NOBODY EVER MET HIM", cx, H - 210, 70, seg(t, d * .62, d * .62 + .35), rot=-5)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        for k, (x, nm) in enumerate(((cx - 760, "ROBERT"), (cx - 470, "HENRY"))):
            figure(c, x, H + 40, 1.15, hat=True, rim=NEPH, a=ap(t, .1 + k * .3))
            chip(c, nm, x, H - 380, a=ap(t, .3 + k * .3), size=28, color=NEPH)
        text(c, "“THE NEPHEWS”", cx - 615, 150, 44, "sansb", NEPH, ap(t, .3), spacing=3)
        will_doc(c, cx + 20, cy + 30, 360, rot=-3, a=ap(t, d * .2), title="2ND WILL", lines=("split three ways",), p=seg(t, d * .2, d * .4))
        px, py, r = cx + 600, cy - 30, 220; q = eo(seg(t, d * .3, d * .65))
        for i, (colr, nm) in enumerate(((THERESE, "THÉRÈSE"), ("#c9b37a", "MARIE"), (NEPH, "NEPHEWS"))):
            P = skia.Path(); P.moveTo(px, py); P.arcTo(skia.Rect.MakeXYWH(px - r, py - r, 2 * r, 2 * r), -90 + i * 120, 118 * q, False); P.close()
            c.drawPath(P, fill(colr, .9))
            an = math.radians(-30 + i * 120); text(c, nm, px + math.cos(an) * r * .58, py + math.sin(an) * r * .58 + 10, 28, "sansb", INK, seg(q, .7, 1))
        chip(c, "ONE NEPHEW WAS TO MARRY MARIE", cx + 600, H - 110, a=ap(t, d * .75), size=30)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        safe(c, cx - 420, H * .92, 460, seals=1, t=t)
        for k in range(2):
            c.drawLine(cx - 680, H * .92 - 320 + k * 200, cx - 160, H * .92 - 420 + k * 200, stroke("#9aa0ad", 14, ap(t, .3)))
        text(c, "LOCKED AWAY", cx - 420, 150, 60, "disp", WHITE, ap(t, .2))
        text(c, "until the families settled", cx - 420, 210, 36, "serif", GOLD, ap(t, .4))
        yr = 1882 + int(20 * eo(seg(t, d * .25, d * .65)))
        text(c, str(yr), cx + 520, cy - 30, 200, "disp", GOLD, ap(t, d * .25))
        text(c, "they never did", cx + 520, cy + 60, 44, "serifb", WHITE, ap(t, d * .5))
        text(c, "WHY WAIT 20 YEARS?", cx + 520, H - 140, 60, "disp", RED, ap(t, d * .78))
        c.restore()

# ------------------------------------------------------------------ how it worked
def sc_trick(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        text(c, "THE WAITING", cx, cy - 140, 130, "disp", WHITE, ap(t, .1))
        text(c, "WAS THE TRICK", cx, cy + 10, 130, "disp", GOLD, ap(t, .5))
        label(c, "HOW IT WORKED · STEP BY STEP", cx, cy + 140, 34, seg(t, d * .45, d))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        label(c, "STEP 1 · THE LAWSUIT", cx, 70, 30, seg(t, .1, 1))
        lady(c, cx - 720, H + 30, 1.0, t=t)
        for k in range(2): figure(c, cx - 300 + k * 160, H + 40, .8, hat=True, rim=NEPH)
        q = (t * .8) % 1
        will_doc(c, lerp(cx - 600, cx - 340, q), H - 420 - math.sin(q * math.pi) * 120, 110, rot=q * 30, a=ap(t, .2) * (1 - abs(q - .5) * .8), title="SUIT", lines=(), seal=False, sig="")
        text(c, "SUES · SUES BACK", cx - 470, H - 680, 40, "sansb", WHITE, ap(t, .4), spacing=2)
        courts = ("LOCAL COURT", "APPEAL COURT", "HIGHEST COURT")
        for i, s in enumerate(courts):
            q = ap(t, d * (.15 + i * .12)); y = H - 260 - i * 160
            c.drawRect(skia.Rect.MakeXYWH(cx + 40 + i * 80, y, 380, 18), fill(GOLD if i == 2 else "#3a4055", q))
            text(c, s, cx + 230 + i * 80, y - 20, 30, "sansb", GOLD if i == 2 else WHITE, q, spacing=2)
        safe(c, cx + 700, H * .9, 300, seals=seg(t, d * .55, d * .75), a=ap(t, d * .5), t=t)
        text(c, "SEALED · ORDER OF THE COURT", cx + 700, H - 40, 28, "sansb", RED, ap(t, d * .7), spacing=2)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        label(c, "STEP 2 · THE LOAN", cx, 70, 30, seg(t, .1, 1))
        lady(c, cx - 600, H + 30, 1.4, t=t); tophat(c, cx + 620, H + 40, 1.4)
        text(c, "THE BANKER", cx + 620, 170, 34, "sansb", LAW, ap(t, .3), spacing=3)
        panel(c, cx - 30, 260, 820, 200, ap(t, .3))
        text(c, "“I am heir to 100 million francs.", cx - 30, 240, 40, "serif", WHITE, ap(t, .4))
        text(c, "I just need a loan, until the case is over.”", cx - 30, 300, 36, "serif", WHITE, ap(t, d * .2))
        for k in range(4):
            q = eo(seg(t, d * .35 + k * .2, d * .6 + k * .2)); banknote(c, lerp(cx + 360, cx - 340, q), cy + 120 - k * 26, 220, rot=-4 + k * 3, txt="1000", a=seg(q, 0, .1))
        chip(c, "INTEREST: UP TO 60% · BY ONE ACCOUNT", cx, H - 70, a=ap(t, d * .72), size=32, color=RED)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        label(c, "STEP 3 · BORROW TO PAY BACK", cx, 70, 30, seg(t, .1, 1), RED)
        n = 5; prog = seg(t, .2, d * .7)
        for i in range(n):
            q = clamp(prog * n - i); w = 160 + i * 34; x = cx - 760 + i * 230
            if q <= 0: break
            c.drawRect(skia.Rect.MakeXYWH(x, H - 220 - w * .7 * eo(q), 170, w * .7 * eo(q)), fill(RED if i >= 4 else GOLD, .9))
            text(c, f"LOAN {i + 1}", x + 85, H - 180, 26, "sansb", WHITE, q)
            if i: c.drawLine(x - 50, H - 260 - w * .5, x - 10, H - 260 - w * .5, stroke(WHITE, 4, q * .7))
        text(c, "the hole gets deeper", cx - 300, 200, 44, "serifb", WHITE, ap(t, d * .3))
        safe(c, cx + 680, H * .62, 260, seals=1, shine=ap(t, d * .6), t=t)
        for k in range(3): gavel(c, cx + 520 + k * 160, H * .82, .6, a=ap(t, d * .55 + k * .2), rot=-30 + k * 10)
        text(c, "every ruling: more real", cx + 680, H - 40, 36, "serifb", GOLD, ap(t, d * .7))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        panel(c, cx, cy - 10, 1500, 520)
        text(c, "“The stronger the case looked against", cx, cy - 110, 58, "serif", WHITE, ap(t, .2))
        text(c, "her own claim, the better the evidence", cx, cy - 30, 58, "serif", WHITE, ap(t, d * .3))
        text(c, "that the money really was in existence.”", cx, cy + 50, 58, "serifb", GOLD, ap(t, d * .55))
        text(c, "— THE SPECTATOR, MAY 1902", cx, cy + 160, 30, "sansb", LAW, ap(t, d * .7), spacing=4)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        rev = eo(seg(t, d * .25, d * .45))
        for k, (x, nm) in enumerate(((cx - 340, "ÉMILE"), (cx + 340, "ROMAIN"))):
            figure(c, x, H + 40, 1.6, hat=rev < .5, rim=NEPH if rev < .5 else GOLD)
            chip(c, "A CRAWFORD NEPHEW" if rev < .5 else f"{nm} · HER BROTHER", x, 470, size=30, color=NEPH if rev < .5 else GOLD)
        text(c, "THE RICH AMERICANS?", cx, 140, 56, "disp", WHITE, ap(t, .1) * (1 - rev))
        text(c, "HER OWN BROTHERS", cx, 140, 70, "disp", GOLD, rev)
        stamp(c, "THERE WAS NO CRAWFORD", cx, 300, 80, seg(t, d * .7, d * .7 + .35), rot=-6)
        c.restore()

# ------------------------------------------------------------------ the money
def sc_money(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        skyline(c, W, H * .74, 8, "#141722", 1, 60, 200)
        mansion(c, cx - 380, H * .92, 720, lit=.6, safe_win=ap(t, d * .35), t=t)
        c.drawRect(skia.Rect.MakeLTRB(0, H * .92, W, H), fill("#101218"))
        label(c, "65 AVENUE DE LA GRANDE-ARMÉE · FROM 1885", cx, 60, 26, seg(t, .1, 1.4))
        notes_pile(ctx, seg(t, d * .5, d), cx + 560, H * .86, n=20, w=240)
        text(c, "upstairs: the safe", cx + 560, 220, 40, "serifb", GOLD, ap(t, d * .35))
        text(c, "downstairs: the money", cx + 560, 290, 40, "serifb", WHITE, ap(t, d * .6))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        ledger(c, cx - 220, cy + 30, 1080, 640, rows=(("a distiller", "2,000,000 F", INK), ("his relatives", "7,000,000 F", INK),
               ("a field marshal's widow", "~800,000 F", INK), ("an empress (one account)", "?", RED)), p=seg(t, .2, d * .85), title="LENDERS (SOME)")
        for k in range(5): banknote(c, cx + 650 + (k % 2) * 50, cy - 200 + k * 90, 260, rot=-8 + k * 4, txt="1000", a=ap(t, .3 + k * .2))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        villa(c, cx - 520, H * .5, .62, a=ap(t, .1))
        label(c, "A CHÂTEAU NEAR NARBONNE · 2,000,000 F", cx - 520, 100, 26, seg(t, .1, 1.3))
        sea(ctx, t, H * .82, a=ap(t, d * .2))
        yacht(c, cx + 560, H * .82, 1.0, a=ap(t, d * .2), t=t)
        text(c, "a steam yacht", cx + 560, H * .82 - 280, 36, "serif", WHITE, ap(t, d * .25))
        hat_icon(c, cx + 80, cy - 120, 1.6, a=ap(t, d * .35))
        text(c, "enormous hats", cx + 80, cy, 36, "serif", WHITE, ap(t, d * .38))
        chip(c, "GUESTS: MINISTERS · ARTISTS · THE CHIEF OF THE PARIS POLICE", cx, H - 50, a=ap(t, d * .6), size=28)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        card(c, cx - 480, cy + 10, 560, 720, rot=-2, a=ap(t, .1), color="#efe3c4")
        text(c, "PENSION FUND", 280, 80, 40, "serifb", "#2a2216", spacing=3)
        text(c, "1893 · for small savers", 280, 125, 26, "serif", "#5a4d38")
        c.drawOval(skia.Rect.MakeXYWH(150, 170, 260, 320), fill("#d9cba9")); c.drawOval(skia.Rect.MakeXYWH(150, 170, 260, 320), stroke("#5a4320", 4))
        figure(c, 280, 470, .8, color="#3a3020", hat=False)
        P = skia.Path(); P.moveTo(250, 255); P.lineTo(280, 190); P.lineTo(310, 255); P.close(); c.drawPath(P, fill("#f4efe4"))
        text(c, "brochures showed the Pope", 280, 560, 28, "serif", "#1d1a14")
        text(c, "ILLUSTRATION", 30, 700, 13, "sansb", "#8c7d60", align="l", spacing=3)
        c.restore()
        for i in range(5):
            x = cx + 120 + i * 150; q = ap(t, d * .2 + i * .12)
            figure(c, x, cy + 120, .45, hat=i % 2 == 0, a=q, rim=CROWD)
        dashed(c, [(cx + 820, cy - 30), (cx + 120, cy - 30)], eo(seg(t, d * .3, d * .6)), color=GOLD, w=6)
        text(c, "new deposits pay old customers", cx + 420, cy - 70, 34, "serifb", GOLD, ap(t, d * .45))
        counter(c, 40000000 * eo(seg(t, d * .55, d * .85)), cx + 420, cy + 330, 90, suffix=" F+")
        text(c, "by one account", cx + 420, cy + 390, 32, "serif", WHITE, ap(t, d * .6))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        label(c, "BORROWED IN ALL · ESTIMATES", cx, 90, 30, seg(t, .1, 1.2))
        text(c, "50,000,000 F", cx - 420, cy - 120, 100, "disp", WHITE, ap(t, .3))
        text(c, "→", cx, cy - 130, 100, "disp", GOLD, ap(t, .6))
        text(c, "100,000,000 F+", cx + 440, cy - 120, 100, "disp", GOLD, ap(t, .8))
        safe(c, cx, H * .98, 300, seals=1, t=t, a=ap(t, d * .45))
        text(c, "BUT THERE WAS A PROBLEM", cx, cy + 40, 56, "disp", RED, ap(t, d * .55))
        text(c, "?", cx + 260, H - 200, 150, "disp", WHITE, ap(t, d * .8))
        c.restore()

# ------------------------------------------------------------------ the doubt
def sc_doubt(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        newspaper(ctx, cx - 300, cy + 20, 820, 680, -2, ["ARE THE", "CRAWFORDS", "REAL?"], "the question, 1883", "LE MATIN", a=ap(t, .1), hp=seg(t, .3, d * .45))
        tophat(c, cx + 600, H + 40, 1.5, a=ap(t, d * .5), rim=GOLD)
        label(c, "HER FATHER-IN-LAW", cx + 600, 150, 26, seg(t, d * .5, d * .7))
        text(c, "Minister of Justice", cx + 600, 210, 40, "serifb", GOLD, ap(t, d * .6))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        mansion(c, cx - 300, H * .95, 640, lit=.4)
        c.drawRect(skia.Rect.MakeXYWH(cx - 300 - 110, H * .95 - 736 * .62 - 10, 70, 100), fill("#ff8a3c", .4, 20))
        text(c, "FIRE!", cx + 330, 360, 120, "disp", RED, ap(t, d * .25) * (.7 + .3 * math.sin(t * 9)))
        crowd(c, cx + 300, H + 40, n=9, s=.5, spread=120, rim=CROWD, t=t, a=ap(t, d * .35))
        c.drawRect(skia.Rect.MakeXYWH(cx + 520, H - 200, 300, 110), fill(RED, ap(t, d * .45))); c.drawCircle(cx + 580, H - 80, 30, fill("#111111", ap(t, d * .45))); c.drawCircle(cx + 760, H - 80, 30, fill("#111111", ap(t, d * .45)))
        text(c, "fire engines came", cx + 670, H - 230, 32, "serif", WHITE, ap(t, d * .45))
        chip(c, "PAID 100,000 F TO LEAVE QUIETLY", cx + 430, 200, a=ap(t, d * .7), size=32)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        tophat(c, cx - 620, H + 40, 1.5, rim=LAW)
        label(c, "JULES BIZAT · A BANKER", cx - 620, 150, 26, seg(t, .1, 1.2), LAW)
        text(c, "Where was the money invested?", cx + 260, 280, 54, "serifb", WHITE, ap(t, .3))
        text(c, "“Government bonds.”", cx + 260, 420, 60, "serif", THERESE, ap(t, d * .35))
        text(c, "He checked.", cx + 260, 560, 50, "serifb", WHITE, ap(t, d * .55))
        stamp(c, "NOT TRUE", cx + 260, 740, 100, seg(t, d * .72, d * .72 + .35), rot=-7)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        k = seg(t, d * .5, d * .58)
        def A():
            bank(c, cx, H * .9, 900, name="GIRARD · ELBEUF", crack=seg(t, d * .25, d * .4))
            label(c, "A LENDER DEMANDS HIS MONEY", cx, 80, 30, seg(t, .1, 1.2))
            stamp(c, "FAILED", cx, 260, 90, seg(t, d * .35, d * .35 + .35), rot=-7)
        def B():
            tophat(c, cx - 560, H + 40, 1.6, rim="#b7a6d9")
            label(c, "WALDECK-ROUSSEAU · LAWYER", cx - 560, 150, 26, seg(t, d * .55, d * .75), "#b7a6d9")
            panel(c, cx + 300, cy, 900, 360)
            text(c, "chasing her debts, he said in public:", cx + 300, cy - 60, 40, "serif", WHITE)
            text(c, "the whole story", cx + 300, cy + 30, 64, "serifb", GOLD, ap(t, d * .7))
            text(c, "was a fraud", cx + 300, cy + 110, 64, "serifb", RED, ap(t, d * .78))
        xfade(c, k, A, B)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        k = seg(t, d * .66, d * .74)
        def A():
            bench(c, cx, H * .9, 1500)
            label(c, "1901 · THE CREDITORS GO TO COURT", cx, 80, 30, seg(t, .1, 1.3))
            panel(c, cx, cy - 60, 1000, 260, ap(t, d * .25))
            text(c, "Where do the Crawfords live?", cx, cy - 100, 50, "serifb", WHITE, ap(t, d * .25))
            text(c, "“1302 Broadway.”", cx, cy + 10, 80, "disp", THERESE, ap(t, d * .4))
            text(c, "by one account", cx, cy + 70, 30, "serif", GOLD, ap(t, d * .45))
        def B():
            card(c, cx, cy + 20, 900, 620, rot=-1.5)
            text(c, "COURT ORDER · 1902", 450, 100, 50, "typeb", INK)
            typed(c, "The safe at 65 avenue de la", 70, 230, 40, seg(t, d * .7, d * .82), color="#1d1a14")
            typed(c, "Grande-Armée is to be opened.", 70, 290, 40, seg(t, d * .78, d * .9), color="#1d1a14")
            text(c, "RECONSTRUCTION", 50, 590, 14, "sansb", "#8c7d60", 1, align="l", spacing=3)
            c.restore()
            stamp(c, "OPEN IT", cx + 200, cy + 200, 100, seg(t, d * .88, d * .88 + .35), rot=-8)
        xfade(c, k, A, B)
        c.restore()

# ------------------------------------------------------------------ the opening
def contents(c, ix, iy, iw, ih, p=1.0, glow=0.0):
    """What the most-told version says was inside: an old newspaper, an Italian coin, a trouser button."""
    old_paper(c, ix + iw * .5, iy + ih * .84, iw * .62, rot=-4, a=seg(p, 0, .3))
    coin(c, ix + iw * .3, iy + ih * .52, iw * .09, a=seg(p, .3, .6), glow=glow)
    button(c, ix + iw * .7, iy + ih * .52, iw * .07, a=seg(p, .6, .9), glow=glow)

def sc_opening(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        k = seg(t, d * .5, d * .58)
        def A():
            street_crowd(ctx, t=t, n=1)
            label(c, "BACK TO 9 MAY 1902", cx, 70, 30, seg(t, .1, 1.2), RED)
        def B():
            safe(c, cx, H * .95, 540, seals=1, drill=1, t=t)
            person(c, cx - 420, H * .98, 380, rim=LAW, crouch=.3, arms=.7)
            wrench(c, cx - 300, H * .6, 1.2, rot=30)
            text(c, "the locksmiths at work", cx, 140, 50, "serifb", WHITE)
        xfade(c, k, A, B)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, H * .8, W, H), fill("#1c1712"))
        names = ("THÉRÈSE", "FRÉDÉRIC", "DAUGHTER", "SISTER", "ROMAIN", "ÉMILE")
        for i, nm in enumerate(names):
            x = cx - 750 + i * 300; q = 1 - eo(seg(t, d * .25 + i * .12, d * .5 + i * .12))
            if i == 0: lady(c, x, H * .86, .9, a=max(.12, q), plume=0)
            else: figure(c, x, H * .86, .9, hat=i in (1, 4, 5), a=max(.12, q), rim=CROWD)
            text(c, nm, x, H * .86 + 60, 28, "sansb", WHITE, .8)
        text(c, "THE FAMILY IS NOT THERE", cx, 180, 70, "disp", WHITE, ap(t, .2))
        stamp(c, "GONE", cx, 360, 110, seg(t, d * .72, d * .72 + .35), rot=-8)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        op = eo(seg(t, d * .35, d * .85))
        c.drawCircle(cx, cy, 500, fill("#ffcf7a", .07 * op, 120))
        safe(c, cx, H * .97, 560, seals=1, broken=seg(t, .2, d * .3), open_=op, t=t, inside=lambda c_, ix, iy, iw, ih: None)
        text(c, "100,000,000 F ?", cx, 120, 70, "disp", GOLD, ap(t, d * .6))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        safe(c, cx - 300, H * .97, 470, seals=0, open_=1, t=t, inside=lambda c_, ix, iy, iw, ih: contents(c_, ix, iy, iw, ih, p=seg(t, d * .45, d * .95), glow=1))
        X = cx + 330
        label(c, "ACCOUNTS DIFFER", X, 90, 28, seg(t, .1, 1.1), RED)
        panel(c, X, 250, 600, 150, ap(t, d * .1))
        text(c, "1902 reports: a few old papers,", X, 240, 32, "serif", WHITE, ap(t, d * .12))
        text(c, "some cheap jewellery", X, 285, 32, "serif", WHITE, ap(t, d * .15))
        text(c, "THE VERSION MOST TOLD TODAY", X, 410, 26, "sansb", GOLD, ap(t, d * .4), spacing=3)
        for i, (nm, f) in enumerate((("an old newspaper", .47), ("an Italian coin", .62), ("a single trouser button", .8))):
            text(c, nm, X, 500 + i * 90, 48 if i < 2 else 52, "serifb", WHITE if i < 2 else GOLD, ap(t, d * f))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        k = seg(t, d * .45, d * .53)
        def A():
            button(c, cx, cy + 60, 160, glow=1)
            text(c, "20 YEARS OF LOANS", cx, 160, 80, "disp", WHITE, ap(t, .2))
            text(c, "against a box that held almost nothing", cx, H - 90, 44, "serifb", GOLD, ap(t, d * .2))
        def B():
            lady(c, cx - 560, H + 40, 1.6, t=t)
            panel(c, cx + 260, cy, 1080, 360)
            text(c, "“in a sense", cx + 260, cy - 60, 56, "serif", WHITE)
            text(c, "the most popular woman in France”", cx + 260, cy + 20, 56, "serifb", GOLD, ap(t, d * .6))
            text(c, "— THE SPECTATOR, 24 MAY 1902", cx + 260, cy + 110, 28, "sansb", LAW, ap(t, d * .7), spacing=4)
        xfade(c, k, A, B)
        c.restore()

# ------------------------------------------------------------------ the manhunt
def sc_hunt(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    PAR, POR, LIV, MAD = (cx + 80, cy - 40), (cx - 560, cy + 340), (cx - 280, cy - 330), (cx - 300, cy + 360)
    t, a, d = beat(ctx, 0)
    if a > 0:
        europe(ctx)
        pin(c, *PAR, 1.6, "PARIS", 1)
        for k, (P, nm) in enumerate(((POR, "PORTUGAL?"), (LIV, "NEAR LIVERPOOL?"))):
            q = seg(t, d * (.3 + k * .3), d * (.5 + k * .3))
            if q > 0: dashed(c, arc_pts(PAR, P, 120), eo(q), color=WHITE, w=4); pin(c, *P, 1.5, nm, q, color=WHITE)
        label(c, "THE MANHUNT · SPRING 1902", cx, 70, 30, seg(t, .1, 1.2))
        text(c, "false leads", cx + 560, H - 120, 44, "serifb", RED, ap(t, d * .8))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        europe(ctx)
        pin(c, *PAR, 1.6, "PARIS", 1)
        q = seg(t, .2, d * .4)
        hx, hy = dashed(c, arc_pts(PAR, MAD, 160), eo(q), color=GOLD, w=6)
        pin(c, *MAD, 2.0, "MADRID", seg(t, d * .3, d * .5))
        chip(c, "FALSE NAMES", cx + 560, cy - 120, a=ap(t, d * .4), size=36)
        P = skia.Path(); x0, y0 = cx + 560, cy + 140
        P.moveTo(x0 - 90, y0); P.lineTo(x0 - 90, y0 - 70); P.lineTo(x0 - 45, y0 - 30); P.lineTo(x0, y0 - 90); P.lineTo(x0 + 45, y0 - 30); P.lineTo(x0 + 90, y0 - 70); P.lineTo(x0 + 90, y0); P.close()
        c.drawPath(P, fill(GOLD, ap(t, d * .6)))
        text(c, "ceremonies for the young king", cx + 560, cy + 220, 34, "serif", WHITE, ap(t, d * .62))
        text(c, "by one account", cx + 560, cy + 270, 28, "serif", GOLD, ap(t, d * .65))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        k = seg(t, d * .45, d * .53)
        def A():
            envelope(c, cx - 300, cy, 560, rot=-4)
            text(c, "ANONYMOUS", cx - 300, cy - 230, 50, "typeb", WHITE)
            text(c, "→ THE FRENCH EMBASSY, MADRID", cx + 420, cy, 40, "sansb", GOLD, ap(t, .4), spacing=2)
            label(c, "DECEMBER 1902", cx, 80, 30, seg(t, .1, 1.1))
        def B():
            door(c, cx - 560, H * .92, 340, 620, open_=eo(seg(t, d * .5, d * .62)))
            c.drawCircle(cx - 560, 200, 90, fill("#e9dfc6")); c.drawLine(cx - 560, 200, cx - 560, 130, stroke(INK, 8)); c.drawLine(cx - 560, 200, cx - 535, 150, stroke(INK, 6))
            text(c, "just after midnight", cx - 560, 340, 32, "serif", WHITE)
            for i in range(6):
                x = cx - 100 + i * 170
                if i == 0: lady(c, x, H * .9, .7, a=ap(t, d * .6 + i * .08), plume=0)
                else: figure(c, x, H * .9, .7, hat=i in (1, 4, 5), a=ap(t, d * .6 + i * .08), rim=CROWD)
            stamp(c, "6 ARRESTED", cx + 330, 280, 90, seg(t, d * .85, d * .85 + .35), rot=-7)
        xfade(c, k, A, B)
        c.restore()

# ------------------------------------------------------------------ the trial
def sc_trial(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        for k in range(3): figure(c, cx - 300 + k * 300, H * .52 - 320, .8, hat=False, rim=LAW)
        bench(c, cx, H * .52, 1500, lab="COUR D'ASSISES")
        lady(c, cx - 620, H + 40, 1.3, t=t)
        tophat(c, cx + 600, H + 40, 1.3, rim=GOLD, a=ap(t, d * .35))
        label(c, "AUGUST 1903 · PARIS", cx, 60, 28, seg(t, .1, 1.2))
        chip(c, "FERNAND LABORI · DEFENDED DREYFUS", cx + 380, H - 60, a=ap(t, d * .5), size=30, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        tophat(c, cx - 640, H + 40, 1.5, rim=GOLD)
        panel(c, cx + 240, cy, 1120, 400)
        text(c, "“The improbability of a story", cx + 240, cy - 60, 60, "serif", WHITE, ap(t, .1))
        text(c, "is no evidence of its falsehood.”", cx + 240, cy + 30, 60, "serifb", GOLD, ap(t, d * .4))
        text(c, "— LABORI'S ARGUMENT, AS REPORTED IN 1903", cx + 240, cy + 130, 26, "sansb", LAW, ap(t, d * .6), spacing=3)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        lady(c, cx - 620, H + 40, 1.7, t=t)
        text(c, "THE SECRET:", cx + 250, 200, 60, "disp", WHITE, ap(t, .2))
        text(c, "Crawford was really", cx + 250, 320, 50, "serif", WHITE, ap(t, d * .15))
        text(c, "“REGNIER”", cx + 250, 440, 100, "disp", GOLD, ap(t, d * .25))
        text(c, "a go-between for Bismarck, 1870", cx + 250, 530, 40, "serifb", WHITE, ap(t, d * .4))
        for k in range(5):
            q = ap(t, d * .72 + k * .1); chip(c, "HA", cx - 60 + k * 170, H - 140 - (k % 2) * 60, a=q, size=34, color=WHITE)
        text(c, "the audience only laughed", cx + 250, H - 30, 40, "serifb", GOLD, ap(t, d * .8))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        bench(c, cx, H * .7, 1300)
        c.drawRect(skia.Rect.MakeXYWH(cx + 300, H * .7 + 60, 150, 170), fill("#5b5f69")); c.drawRect(skia.Rect.MakeXYWH(cx + 290, H * .7 + 50, 170, 24), fill("#7a808c"))
        c.drawLine(cx + 560, H * .7 - 220, cx + 520, H * .7 + 220, stroke("#8a6a44", 14)); c.drawRect(skia.Rect.MakeXYWH(cx + 470, H * .7 + 200, 110, 50), fill("#c9b37a"))
        text(c, "the courtroom had to be", cx, 170, 56, "serifb", WHITE, ap(t, .2))
        text(c, "WASHED DOWN", cx, 270, 90, "disp", GOLD, ap(t, d * .3))
        chip(c, "A BROTHER'S NOSEBLEED · THE STORY GOES", cx, 380, a=ap(t, d * .5), size=30, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        card(c, cx, cy + 20, 1100, 720, rot=-1, a=ap(t, .1))
        text(c, "VERDICT · 22 AUGUST 1903", 550, 90, 46, "typeb", INK)
        rows = (("THÉRÈSE HUMBERT", "5 YEARS"), ("FRÉDÉRIC HUMBERT", "5 YEARS"), ("ROMAIN DAURIGNAC", "3 YEARS"), ("ÉMILE DAURIGNAC", "2 YEARS"))
        for i, (nm, s) in enumerate(rows):
            q = seg(t, d * (.3 + i * .14), d * (.4 + i * .14))
            typed(c, nm, 90, 260 + i * 100, 40, q, kind="typeb", color="#1d1a14")
            if q >= 1: text(c, s, 1010, 260 + i * 100, 44, "disp", RED, align="r")
        text(c, "solitary confinement", 90, 660, 28, "serif", "#5a4d38", ap(t, d * .5), align="l")
        c.restore()
        stamp(c, "GUILTY", cx + 300, cy + 300, 90, seg(t, d * .2, d * .2 + .35), rot=-8)
        c.restore()

# ------------------------------------------------------------------ the end
def sc_end(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        k = seg(t, d * .3, d * .38)
        def A():
            for i in range(7): c.drawRect(skia.Rect.MakeXYWH(cx - 600 + i * 200, 0, 30, H), fill("#2a2e3a"))
            person(c, lerp(cx - 200, cx + 300, eo(seg(t, .3, d * .3))), H * .95, 420, rim=THERESE, step=t * .8)
            label(c, "1908 · RENNES PRISON", cx, 80, 30, seg(t, .1, 1.2))
        def B():
            label(c, "ACCOUNTS DIFFER", cx, 80, 30, 1, RED)
            panel(c, cx - 450, cy, 780, 460, 1); panel(c, cx + 450, cy, 780, 460, 1)
            text(c, "CHICAGO, 1918?", cx - 450, cy - 100, 60, "disp", WHITE, ap(t, d * .4))
            text(c, "one story says she died there", cx - 450, cy - 20, 34, "serif", GOLD, ap(t, d * .45))
            text(c, "PARIS, 1930", cx + 450, cy - 100, 60, "disp", WHITE, ap(t, d * .6))
            text(c, "“a humble old lady,", cx + 450, cy, 40, "serif", GOLD, ap(t, d * .75))
            text(c, "who never speaks to anyone”", cx + 450, cy + 60, 40, "serif", GOLD, ap(t, d * .8))
            text(c, "— A FRENCH MAGAZINE", cx + 450, cy + 140, 24, "sansb", LAW, ap(t, d * .85), spacing=3)
        xfade(c, k, A, B)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        card(c, cx - 380, cy, 480, 680, rot=-3, a=ap(t, .1), color="#3a2f4a")
        text(c, "ARSÈNE", 240, 160, 64, "disp", GOLD); text(c, "LUPIN", 240, 240, 64, "disp", GOLD)
        c.drawLine(80, 290, 400, 290, stroke(GOLD, 3))
        text(c, "a story by Maurice Leblanc", 240, 600, 26, "serif", WHITE)
        c.restore()
        safe(c, cx + 420, H * .92, 360, seals=1, t=t, a=ap(t, d * .3))
        text(c, "“The Safe of Madame Imbert”", cx + 420, 150, 52, "serifb", WHITE, ap(t, d * .55))
        label(c, "HER SAFE BECAME A LEGEND", cx, 60, 26, seg(t, .1, 1.2))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        lid = eo(seg(t, d * .3, d * .55))
        trunk(c, cx, H * .8, 700, lid=lid)
        if lid > .3: brick(c, cx, H * .8 - 260 - 80 * lid, 300, a=seg(lid, .3, .8))
        label(c, "HER FATHER'S LOCKED CHEST", cx, 80, 30, seg(t, .1, 1.2))
        text(c, "ONLY A BRICK", cx, H - 70, 90, "disp", GOLD, ap(t, d * .65))
        text(c, "by one account", cx + 480, H - 75, 32, "serif", WHITE, ap(t, d * .7))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        k = seg(t, d * .45, d * .53)
        def A():
            trunk(c, cx - 540, H * .9, 420, lid=0, a=.8); safe(c, cx + 420, H * .93, 420, seals=1, t=t)
            text(c, "A LOCKED BOX IS WORTH", cx, 160, 70, "disp", WHITE, ap(t, .2))
            text(c, "whatever people believe is inside", cx, 240, 50, "serifb", GOLD, ap(t, .6))
        def B():
            c.drawCircle(cx, cy, 520, fill("#ffcf7a", .06, 120))
            safe(c, cx, H * .97, 600, seals=0, open_=1, t=t, inside=lambda c_, ix, iy, iw, ih: contents(c_, ix, iy, iw, ih, p=1, glow=1))
            text(c, "20 YEARS · A FORTUNE · A TROUSER BUTTON", cx, 90, 48, "disp", WHITE, ap(t, d * .7))
        xfade(c, k, A, B)
        c.restore()

def sc_outro(ctx):
    c, cx, cy, t = ctx.c, ctx.cx, ctx.cy, ctx.t
    stamp(c, "CASE CLOSED", cx, cy - 110, 150, seg(t, .15, .45), rot=-5)
    label(c, "CASE CLOSED FILES", cx, cy + 110, 30, seg(t, .6, 1.4), GOLD)
    text(c, "New case every week. Subscribe so you don't miss it.", cx, cy + 210, 40, "serif", WHITE, ap(t, 1.1))

SCENES = {k[3:]: v for k, v in list(globals().items()) if k.startswith("sc_") and callable(v)}
HITS = [("cold", 1, 0, .38), ("cold", 3, 0, .32), ("girl", 3, 0, .32), ("girl", 3, 0, .87), ("crawford", 0, 0, .77), ("crawford", 2, 0, .64),
        ("trick", 1, 0, .6), ("trick", 5, 0, .72), ("doubt", 2, 0, .74), ("doubt", 3, 0, .37), ("doubt", 4, 0, .9),
        ("opening", 1, 0, .74), ("hunt", 2, 0, .87), ("trial", 4, 0, .22), ("end", 2, 0, .45), ("outro", -1, .15, 0)]
SHORT_HITS = []
WARM = {}

THUMB_WORDS = [(["100 MILLION", "INSIDE?"], 120), (["NOTHING", "INSIDE."], 150), (["SHE LIED", "FOR 20 YEARS"], 110)]
def thumbnail(c, W, H, word):
    word, size = word
    sh = skia.GradientShader.MakeRadial(center=(W * .55, H * .5), radius=900, colors=[col("#3a3424"), col("#1a1a22"), col("#07080b")], positions=[0, .5, 1])
    c.drawPaint(skia.Paint(Shader=sh))
    c.drawCircle(W * .5, H * .6, 330, fill("#ffcf7a", .18, 90))
    def _in(c_, ix, iy, iw, ih):
        c_.drawCircle(ix + iw * .5, iy + ih * .5, iw * .45, fill("#ffd27a", .35, 40))
        button(c_, ix + iw * .5, iy + ih * .5, iw * .24, glow=1)
        c_.drawCircle(ix + iw * .5, iy + ih * .5, iw * .245, stroke("#ffd36b", 5))
    safe(c, W * .56, H * 1.04, 430, seals=0, open_=1, t=0, inside=_in)
    lady(c, W * .86, H * 1.06, 1.5, rim=THERESE)
    for i, ln in enumerate(word):
        sz = size
        while tw(ln, "sansb", sz) > 500: sz -= 6
        big_word(c, ln, W * .25, H * .2 + i * size * 1.0, sz, "#ffd36b" if i == len(word) - 1 else "#ffffff")


# ---------------- the Short (60-100 s, 9:16) ----------------
from shorts import hook_card, cta_card
def _art(c, cx, cy, t, d):
    q = .9 * eo(seg(t, 0, .8)); safe(c, cx, cy + 330, 240, a=q, seals=1, t=t)
SCENES["hook_a"] = hook_card(["20 YEARS.", "A FORTUNE.", "ONE LOCKED SAFE."], stamp_text="PARIS 1902", prop=_art, rim=THERESE)
SCENES["cta_a"] = cta_card("CASE 007 · HUMBERT", "FULL CASE")
SHORT_HITS += [("hook_a", -1, .15, .62)]
SHORT_VIEW = {}

from lib import *

GANG = "#e0884a"    # the gang / the diggers
POL = "#7fb3c9"     # federal police
BANKC = "#8fa0c8"   # Central Bank staff
TURF = "#5fae4e"; TURF2 = "#2f6b2a"; SIGN = "#1f4f2a"
SAND = "#b8956a"; EARTH = "#2a1f16"; EARTH2 = "#1a130d"
NOTEC = "#c99c6a"; NOTEI = "#5a3a1e"
PIPE = "#5b6b80"; WATER = "#3d7fb8"; CONC = "#6d6f74"; DRUM = "#2f6db0"; WOODC = "#8a6038"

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
def counter(c, v, x, y, size, a=1.0, color=GOLD, prefix="R$ ", suffix="", exact=False):
    if not exact: v = round(v / 1000) * 1000 if v > 20000 else v
    text(c, f"{prefix}{int(v):,}{suffix}", x, y, size, "disp", color, a)
def arrow(c, x0, y0, x1, y1, p=1.0, color=GOLD, w=6, a=1.0):
    if p <= 0: return
    x1, y1 = lerp(x0, x1, eo(p)), lerp(y0, y1, eo(p))
    c.drawLine(x0, y0, x1, y1, stroke(color, w, a)); an = math.atan2(y1 - y0, x1 - x0)
    P = skia.Path(); P.moveTo(x1 + math.cos(an) * w * 2.5, y1 + math.sin(an) * w * 2.5)
    P.lineTo(x1 + math.cos(an + 2.4) * w * 3, y1 + math.sin(an + 2.4) * w * 3); P.lineTo(x1 + math.cos(an - 2.4) * w * 3, y1 + math.sin(an - 2.4) * w * 3); P.close()
    c.drawPath(P, fill(color, a))

# ------------------------------------------------------------------ new pieces (reusable)
def note50(c, x, y, w, rot=0, a=1.0):
    """A generic brown 50 banknote (illustration, not the real design). h = w * .46."""
    if a <= 0: return
    h = w * .46
    c.save(); c.translate(x, y); c.rotate(rot)
    c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2 + 3, -h / 2 + 5, w, h), 3, 3, fill("#000000", .4 * a, 5))
    c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), 3, 3, fill(NOTEC, a))
    c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2 + w * .04, -h / 2 + w * .04, w * .92, h - w * .08), 2, 2, stroke(NOTEI, max(1, w * .012), a * .7))
    c.drawOval(skia.Rect.MakeXYWH(-h * .26, -h * .3, h * .52, h * .6), stroke(NOTEI, max(1, w * .012), a * .6))
    for k in range(3): c.drawLine(-w * .1, -h * .2 + k * h * .2, w * .1, -h * .2 + k * h * .2, stroke(NOTEI, max(1, w * .006), a * .35))
    text(c, "50", -w * .32, h * .13, h * .34, "serifb", NOTEI, a); text(c, "50", w * .32, h * .13, h * .34, "serifb", NOTEI, a)
    c.restore()

def bundle(c, x, y, w, a=1.0, rot=0, band=True, depth=6):
    """A wrapped stack of 50 notes, seen from the top at a slight angle. (x, y) = centre of the top face."""
    if a <= 0: return
    h = w * .46
    c.save(); c.translate(x, y); c.rotate(rot)
    c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h / 2 + 4, w, h + depth), fill("#000000", .45 * a, 6))
    for k in range(depth, 0, -2): c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h / 2 + k, w, h), fill("#e8dcc0" if k % 4 else "#b89a72", a))
    note50(c, 0, 0, w, a=a)
    if band:
        c.drawRect(skia.Rect.MakeXYWH(-w * .07, -h / 2 - 1, w * .14, h + depth + 1), fill("#eee8d8", a))
        c.drawLine(-w * .07, -h / 2, -w * .07, h / 2 + depth, stroke(RED, max(1, w * .01), a * .7))
    c.restore()

def heap(c, cx, base, w, h, a=1.0, seed=3, n=60, bw=70, glow=0.0):
    """A pile of note bundles, roughly triangular, centred on (cx, base)."""
    if a <= 0: return
    if glow > 0: c.drawCircle(cx, base - h * .4, w * .6, fill("#ffcf7a", .14 * glow * a, w * .2))
    rnd = random.Random(seed)
    for i in range(n):
        f = i / n; yy = base - f * h; half = w / 2 * (1 - f) + bw * .3
        bundle(c, cx + rnd.uniform(-half, half), yy + rnd.uniform(-6, 6), bw, a=a, rot=rnd.uniform(-14, 14))

def turf(c, x0, x1, y, a=1.0, h=26, seed=4, t=0.0):
    """A strip of bright artificial lawn along y (top edge)."""
    if a <= 0: return
    c.drawRect(skia.Rect.MakeLTRB(x0, y, x1, y + h), fill(TURF2, a))
    rnd = random.Random(seed); x = x0
    while x < x1:
        hh = rnd.uniform(.5, 1.1) * h; sw = math.sin(t * 1.5 + x * .05) * 2
        c.drawLine(x, y + h * .6, x + rnd.uniform(-4, 4) + sw, y - hh * .5, stroke(TURF if rnd.random() < .7 else "#7fd06a", 2.2, a)); x += rnd.uniform(2.5, 5)

def grass_sign(c, x, y, w, a=1.0, glow=0.0, sub=True):
    """The PS GRAMA SINTÉTICA sign board (illustration). (x, y) = centre, h = w * .26."""
    if a <= 0: return
    h = w * .26
    if glow > 0: c.drawRoundRect(skia.Rect.MakeXYWH(x - w / 2 - 20, y - h / 2 - 20, w + 40, h + 40), 20, 20, fill(TURF, .3 * glow * a, 30))
    c.drawRoundRect(skia.Rect.MakeXYWH(x - w / 2 + 6, y - h / 2 + 10, w, h), 8, 8, fill("#000000", .5 * a, 12))
    c.drawRoundRect(skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h), 8, 8, fill(SIGN, a))
    c.drawRoundRect(skia.Rect.MakeXYWH(x - w / 2 + w * .02, y - h / 2 + w * .02, w * .96, h - w * .04), 5, 5, stroke("#e9f2d8", max(1.5, w * .006), a * .8))
    sz = w * .1
    while tw("PS GRAMA SINTÉTICA", "sansb", sz) > w * .86: sz -= 1
    text(c, "PS GRAMA SINTÉTICA", x, y + (sz * .1 if sub else sz * .35), sz, "sansb", "#f4f7ea", a, spacing=sz * .04)
    if sub: text(c, "synthetic grass · lawns", x, y + h * .36, w * .045, "serif", "#cfe3b8", a)
    for k in range(int(w / 9)):
        xx = x - w / 2 + 6 + k * 9
        c.drawLine(xx, y - h / 2 + 2, xx + 2, y - h / 2 - 7 - (k * 7 % 5), stroke(TURF, 2, a))

def old_house(c, cx, base, w=460, h=300, a=1.0, lit=.35, sign_a=1.0, sign_glow=0.0, door=0.0, mattress=0.0):
    """Old two-storey town house with arched windows and the grass-company sign. (cx, base) = bottom centre."""
    if a <= 0: return
    x0 = cx - w / 2
    c.drawRect(skia.Rect.MakeXYWH(x0, base - h, w, h), fill("#3a3326", a))
    c.drawRect(skia.Rect.MakeXYWH(x0 - 10, base - h - 18, w + 20, 22), fill("#4b4231", a))
    c.drawRect(skia.Rect.MakeXYWH(x0, base - h * .52, w, 8), fill("#4b4231", a))
    for row, yy in ((0, base - h * .9), (1, base - h * .42)):
        for k in range(4):
            if row == 1 and k in (1, 2): continue
            wx = x0 + w * (.12 + k * .25); ww = w * .14; wh = h * .3
            P = skia.Path(); P.addRect(skia.Rect.MakeXYWH(wx - ww / 2, yy + ww / 2, ww, wh - ww / 2)); P.addOval(skia.Rect.MakeXYWH(wx - ww / 2, yy, ww, ww))
            win = "#ffcf7a" if lit > 0 else "#0c0e14"
            c.drawPath(P, fill(win, a * (lit if lit > 0 else 1)))
            if mattress > 0:
                c.save(); c.clipPath(P, doAntiAlias=True)
                c.drawRect(skia.Rect.MakeXYWH(wx - ww / 2, yy, ww, wh), fill("#8b8fb0", a * mattress))
                for j in range(4): c.drawLine(wx - ww / 2, yy + j * wh / 4 + 10, wx + ww / 2, yy + j * wh / 4 + 10, stroke("#5e6184", 2, a * mattress))
                c.restore()
            c.drawPath(P, stroke("#1a1510", 5, a))
    dw = w * .2; dh = h * .36
    c.drawRect(skia.Rect.MakeXYWH(cx - dw / 2, base - dh, dw, dh), fill("#ffcf7a", a * .5 * door))
    c.save(); c.translate(cx - dw / 2, base - dh); c.scale(1 - .8 * door, 1)
    c.drawRect(skia.Rect.MakeXYWH(0, 0, dw, dh), fill("#22180f", a)); c.drawRect(skia.Rect.MakeXYWH(0, 0, dw, dh), stroke("#14100b", 3, a))
    c.restore()
    if sign_a > 0: grass_sign(c, cx, base - h * .62, w * .7, a * sign_a, glow=sign_glow, sub=False)

def bank_block(c, cx, base, w=460, h=400, a=1.0, lit=.3, seed=5):
    """Modern concrete bank building (no logo). (cx, base) = bottom centre."""
    if a <= 0: return
    x0 = cx - w / 2; rnd = random.Random(seed)
    c.drawRect(skia.Rect.MakeXYWH(x0, base - h, w, h), fill("#2a2f3c", a))
    c.drawRect(skia.Rect.MakeXYWH(x0, base - h, w, h), stroke("#3d4456", 3, a))
    rows = int((h - 90) / 52)
    for r in range(rows):
        yy = base - h + 30 + r * 52
        c.drawRect(skia.Rect.MakeXYWH(x0 + 22, yy, w - 44, 26), fill("#11141c", a))
        for k in range(8):
            if rnd.random() < lit: c.drawRect(skia.Rect.MakeXYWH(x0 + 26 + k * (w - 52) / 8, yy + 3, (w - 52) / 8 - 6, 20), fill(GOLD, a * .45))
    c.drawRect(skia.Rect.MakeXYWH(cx - w * .18, base - 60, w * .36, 60), fill("#0c0e14", a))
    c.drawRect(skia.Rect.MakeXYWH(cx - w * .18, base - 60, w * .36, 60), stroke("#4a5266", 3, a))

def hole(c, x, y, w, a=1.0, p=1.0):
    """Round hole broken through a floor, seen at an angle. (x, y) = centre, h = w * .36."""
    if a <= 0 or p <= 0: return
    w = w * eo(p); h = w * .36; rnd = random.Random(11)
    P = skia.Path(); n = 28
    for i in range(n + 1):
        an = i / n * 2 * math.pi; rr = 1 + rnd.uniform(-.07, .07)
        px, py = x + math.cos(an) * w / 2 * rr, y + math.sin(an) * h / 2 * rr
        P.moveTo(px, py) if i == 0 else P.lineTo(px, py)
    P.close()
    c.drawPath(P, fill("#9a9488", a * .5, 10))
    c.drawPath(P, fill("#020203", a)); c.drawPath(P, stroke("#a9a296", max(2, w * .02), a * .8))
    c.save(); c.clipPath(P, doAntiAlias=True); c.drawOval(skia.Rect.MakeXYWH(x - w / 2, y - h * .2, w, h), fill("#3a2a1c", .5 * a, w * .05)); c.restore()
    for k in range(9):
        an = rnd.uniform(0, 2 * math.pi); d = rnd.uniform(.55, .9)
        c.drawCircle(x + math.cos(an) * w * d, y + math.sin(an) * h * d * 1.4, rnd.uniform(3, 8) * w / 300, fill("#8e887c", a))

def can(c, x, y, s, rot=0, a=1.0, color="#2f8fd0"):
    """An empty drink can lying on its side; s ~ length/100."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.drawRoundRect(skia.Rect.MakeXYWH(-50, -22, 100, 44), 10, 10, fill("#000000", .4 * a, 6))
    c.drawRoundRect(skia.Rect.MakeXYWH(-50, -24, 100, 44), 10, 10, fill("#c9ccd2", a))
    c.drawRect(skia.Rect.MakeXYWH(-38, -24, 76, 44), fill(color, a))
    c.drawLine(-30, -6, 30, -6, stroke("#ffffff", 5, a * .5)); c.drawLine(-30, 6, 18, 6, stroke("#ffffff", 3, a * .3))
    c.restore()

def carton(c, x, y, s, rot=0, a=1.0, color="#f0a030"):
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.drawRect(skia.Rect.MakeXYWH(-24, -40, 48, 72), fill("#000000", .4 * a, 6))
    c.drawRect(skia.Rect.MakeXYWH(-24, -44, 48, 72), fill("#efe6d2", a)); c.drawRect(skia.Rect.MakeXYWH(-24, -20, 48, 30), fill(color, a))
    P = skia.Path(); P.moveTo(-24, -44); P.lineTo(0, -60); P.lineTo(24, -44); P.close(); c.drawPath(P, fill("#d8cdb4", a))
    c.drawRect(skia.Rect.MakeXYWH(8, -66, 5, 14), fill("#ffffff", a))
    c.restore()

def camera(c, x, y, s, a=1.0, live=1.0, rec_x=0.0, t=0.0, flip=False):
    """Wall CCTV camera on a bracket. Shows LIVE; rec_x crosses out a REC light."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    c.drawRect(skia.Rect.MakeXYWH(-90, -14, 30, 28), fill("#3b4150", a)); c.drawLine(-60, 0, -20, 30, stroke("#3b4150", 10, a))
    c.save(); c.rotate(18)
    c.drawRoundRect(skia.Rect.MakeXYWH(-30, 0, 150, 60), 12, 12, fill("#d7d9de", a))
    c.drawRect(skia.Rect.MakeXYWH(110, 8, 22, 44), fill("#20242c", a)); c.drawCircle(124, 30, 12, fill("#5a8fd0", a * .8))
    c.restore(); c.restore()
    sx = x + (-1 if flip else 1) * s * 40
    if live > 0:
        text(c, "LIVE", sx, y + s * 150, 30 * s, "sansb", GREEN, a * live, spacing=4)
    if rec_x > 0:
        c.drawCircle(sx - 40 * s, y + s * 205, 10 * s, fill(RED, a)); text(c, "REC", sx + 10 * s, y + s * 215, 30 * s, "sansb", RED, a, spacing=4)
        mark(c, sx, y + s * 203, 70 * s, rec_x, False)

def forklift(c, x, y, s, a=1.0, color="#c99a2e"):
    """Side view of a small forklift; (x, y) = ground under the middle."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawRect(skia.Rect.MakeXYWH(-120, -110, 170, 80), fill(color, a))
    c.drawRect(skia.Rect.MakeXYWH(-100, -200, 10, 100), fill("#2a2d35", a)); c.drawRect(skia.Rect.MakeXYWH(30, -200, 10, 100), fill("#2a2d35", a))
    c.drawRect(skia.Rect.MakeXYWH(-100, -205, 140, 10), fill("#2a2d35", a))
    c.drawRect(skia.Rect.MakeXYWH(60, -260, 14, 240), fill("#3b4150", a)); c.drawRect(skia.Rect.MakeXYWH(74, -36, 90, 10), fill("#3b4150", a))
    for k in (-80, 20): c.drawCircle(k, -22, 26, fill("#0c0d10", a)); c.drawCircle(k, -22, 10, fill("#5b5f69", a))
    c.restore()

def container(c, x, y, w, a=1.0, open_=0.0, full=1.0, seed=2):
    """Grey steel cash container seen from the front-top; lid lifts with open_. (x, y) = bottom centre; h = w * .55."""
    if a <= 0: return
    h = w * .55
    c.drawRect(skia.Rect.MakeXYWH(x - w / 2 + 8, y - h + 12, w, h), fill("#000000", .5 * a, 12))
    if open_ > 0 and full > 0:
        rnd = random.Random(seed)
        for i in range(int(8 * full)):
            bundle(c, x - w * .32 + (i % 4) * w * .21, y - h - 4 - (i // 4) * 16 * open_, w * .2, a=a * clamp(open_ * 2), rot=rnd.uniform(-5, 5), depth=4)
    c.drawRect(skia.Rect.MakeXYWH(x - w / 2, y - h, w, h), fill("#4a5160", a))
    c.drawRect(skia.Rect.MakeXYWH(x - w / 2, y - h, w, h), stroke("#2a2e38", 4, a))
    for k in (-1, 1): c.drawRoundRect(skia.Rect.MakeXYWH(x + k * w * .3 - w * .08, y - h * .55, w * .16, h * .14), 6, 6, fill("#22262f", a))
    c.save(); c.translate(x - w / 2, y - h); c.rotate(-60 * eo(open_))
    c.drawRect(skia.Rect.MakeXYWH(0, -14, w, 18), fill("#5b6373", a)); c.drawRect(skia.Rect.MakeXYWH(0, -14, w, 18), stroke("#2a2e38", 3, a))
    c.restore()

def drum(c, x, y, s, a=1.0, full=1.0, rot=0):
    """Blue plastic drum cut in half lengthwise, used as a sled, piled with bundles. (x, y) = bottom centre; w = 220*s."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if full > 0:
        rnd = random.Random(4)
        for i in range(int(7 * full)): bundle(c, -80 + (i % 4) * 52, -70 - (i // 4) * 16, 56, a=a, rot=rnd.uniform(-10, 10), depth=4)
    P = skia.Path(); P.moveTo(-110, -60); P.cubicTo(-110, 10, 110, 10, 110, -60); P.close()
    c.drawPath(P, fill(DRUM, a)); c.drawPath(P, stroke("#1c4a80", 4, a))
    for k in (-50, 50): c.drawLine(k, -60, k * .9, -14, stroke("#245a98", 3, a * .8))
    c.drawLine(-110, -60, 110, -60, stroke("#5b95d8", 6, a))
    c.restore()

def sack(c, x, y, s, a=1.0, rot=0, color=SAND):
    """Tied burlap sack of sand; (x, y) = bottom centre; height ~ 120*s."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    P = skia.Path(); P.moveTo(-50, 0); P.cubicTo(-66, -40, -52, -92, -22, -104); P.lineTo(22, -104); P.cubicTo(52, -92, 66, -40, 50, 0); P.close()
    c.drawPath(P, fill("#000000", .4 * a, 6)); c.drawPath(P, fill(color, a)); c.drawPath(P, stroke("#6b5236", 3, a))
    c.drawLine(-22, -100, 22, -100, stroke("#5a4228", 7, a))
    P2 = skia.Path(); P2.moveTo(-12, -104); P2.lineTo(-20, -124); P2.lineTo(0, -112); P2.lineTo(20, -126); P2.lineTo(12, -104); c.drawPath(P2, fill(color, a))
    for k in range(4): c.drawLine(-38 + k * 6, -20 - k * 18, 38 - k * 6, -20 - k * 18, stroke("#9a7b52", 1.5, a * .6))
    c.restore()

def van(c, x, y, s, a=1.0, logo=True, load=0.0, lights=0.0):
    """White delivery van, side view, facing right; (x, y) = ground under its middle."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    P = skia.Path(); P.moveTo(-230, -30); P.lineTo(-230, -230); P.lineTo(110, -230); P.lineTo(170, -150); P.lineTo(230, -120); P.lineTo(235, -30); P.close()
    c.drawPath(P, fill("#000000", .5 * a, 14)); c.drawPath(P, fill("#d9dbe0", a)); c.drawPath(P, stroke("#7d828e", 3, a))
    W2 = skia.Path(); W2.moveTo(120, -215); W2.lineTo(160, -158); W2.lineTo(120, -158); W2.close(); c.drawPath(W2, fill("#2a3142", a))
    if logo:
        c.drawRect(skia.Rect.MakeXYWH(-215, -150, 300, 50), fill(SIGN, a))
        text(c, "PS GRAMA SINTÉTICA", -65, -116, 26, "sansb", "#f4f7ea", a)
        for k in range(30): c.drawLine(-212 + k * 10, -150, -210 + k * 10, -160 - k * 7 % 6, stroke(TURF, 2, a))
    if load > 0:
        for k in range(int(5 * load)): sack(c, -190 + k * 55, -236, .5, a=a, rot=(k % 2) * 6 - 3)
    for k in (-140, 150): c.drawCircle(k, -28, 36, fill("#08090c", a)); c.drawCircle(k, -28, 14, fill("#6a6f7a", a))
    if lights > 0: c.drawCircle(232, -80, 40, fill("#ffe2a0", .35 * a * lights, 18)); c.drawCircle(232, -80, 9, fill("#fff3d0", a * lights))
    c.restore()

def cap(c, x, y, s, a=1.0, rot=-8):
    """Green baseball cap with PS on the front."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.drawOval(skia.Rect.MakeXYWH(-20, -8, 190, 40), fill("#163a1e", a)); c.drawOval(skia.Rect.MakeXYWH(-20, -8, 190, 40), stroke("#0c2412", 3, a))
    P = skia.Path(); P.moveTo(-110, 10); P.cubicTo(-110, -110, 90, -110, 90, 10); P.close()
    c.drawPath(P, fill("#000000", .4 * a, 10)); c.drawPath(P, fill(SIGN, a)); c.drawPath(P, stroke("#0c2412", 3, a))
    for k in (-60, 0, 50): c.drawLine(k * .3 - 10, -92, k, 8, stroke("#173d20", 2.5, a))
    c.drawCircle(-10, -94, 8, fill("#173d20", a))
    text(c, "PS", -14, -26, 44, "sansb", "#f4f7ea", a)
    c.restore()

def directory(c, x, y, w, a=1.0, hl=0.0, rot=-3):
    """Telephone directory page with the grass company's small advert (illustration). h = w * 1.25."""
    if a <= 0: return
    h = w * 1.25
    card(c, x, y, w, h, rot=rot, a=a, color="#f1e39a")
    text(c, "TELEPHONE DIRECTORY · FORTALEZA", w / 2, h * .06, w * .04, "sansb", "#5a4d20", a, spacing=2)
    c.drawLine(w * .05, h * .08, w * .95, h * .08, stroke("#5a4d20", 2, a))
    rnd = random.Random(8)
    for col_ in range(2):
        for r in range(26):
            yy = h * .12 + r * h * .032
            if col_ == 1 and 8 <= r <= 13: continue
            c.drawRect(skia.Rect.MakeXYWH(w * (.05 + col_ * .47), yy, w * .42 * rnd.uniform(.6, 1), h * .01), fill("#6a5e30", a * .5))
    bx, by, bw, bh = w * .53, h * .12 + 8 * h * .032, w * .42, h * .19
    c.drawRect(skia.Rect.MakeXYWH(bx, by, bw, bh), fill(SIGN, a))
    text(c, "PS GRAMA", bx + bw / 2, by + bh * .32, bw * .13, "sansb", "#f4f7ea", a)
    text(c, "SINTÉTICA", bx + bw / 2, by + bh * .56, bw * .13, "sansb", "#f4f7ea", a)
    text(c, "artificial lawns", bx + bw / 2, by + bh * .82, bw * .08, "serif", "#cfe3b8", a)
    if hl > 0:
        P = skia.Path(); P.addOval(skia.Rect.MakeXYWH(bx - bw * .12, by - bh * .2, bw * 1.24, bh * 1.4))
        pm = skia.PathMeasure(P, False); sg = skia.Path(); pm.getSegment(0, pm.getLength() * eo(hl), sg, True)
        c.drawPath(sg, stroke(RED, max(3, w * .012), a))
    text(c, "ILLUSTRATION", w * .05, h * .97, max(10, w * .025), "sansb", "#8c7d40", a, align="l", spacing=2)
    c.restore()

def slab(c, x0, x1, y0, y1, a=1.0, cut=0.0, cx=None, cw=60, sparks=0.0, t=0.0):
    """Steel-reinforced concrete slab (cross-section). cut 0..1 opens a gap upward from the bottom at cx."""
    if a <= 0: return
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), fill(CONC, a))
    rnd = random.Random(9)
    for i in range(int((x1 - x0) * (y1 - y0) / 500)):
        c.drawCircle(rnd.uniform(x0, x1), rnd.uniform(y0, y1), rnd.uniform(1, 3), fill("#4f5156", a * .8))
    for r in (.25, .75):
        yy = lerp(y0, y1, r); xx = x0 + 18
        while xx < x1: c.drawCircle(xx, yy, max(3, (y1 - y0) * .05), fill("#3a2a22", a)); c.drawCircle(xx, yy, max(3, (y1 - y0) * .05), stroke("#8a5a3a", 2, a)); xx += 36
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), stroke("#8a8c92", 3, a))
    if cut > 0 and cx is not None:
        top = lerp(y1, y0 - 2, eo(cut))
        c.drawRect(skia.Rect.MakeLTRB(cx - cw / 2, top, cx + cw / 2, y1 + 2), fill("#08080a", a))
        if sparks > 0 and cut < 1:
            rnd = random.Random(int(t * 12))
            for k in range(14):
                an = rnd.uniform(-math.pi, 0); L = rnd.uniform(10, 50)
                c.drawLine(cx + rnd.uniform(-cw / 2, cw / 2), top, cx + math.cos(an) * L, top + abs(math.sin(an)) * L, stroke("#ffcf5a", 2.5, a * sparks))

def clock(c, x, y, r, a=1.0, hours=0.0, label_=None):
    """Simple wall clock; hours 0..24 sets the hands."""
    if a <= 0: return
    c.drawCircle(x, y, r, fill("#e9e2d0", a)); c.drawCircle(x, y, r, stroke("#2a2d35", r * .08, a))
    for k in range(12):
        an = k / 12 * 2 * math.pi; c.drawLine(x + math.sin(an) * r * .78, y - math.cos(an) * r * .78, x + math.sin(an) * r * .9, y - math.cos(an) * r * .9, stroke("#2a2d35", r * .04, a))
    hm = (hours % 12) / 12 * 2 * math.pi; mm = (hours % 1) * 2 * math.pi
    c.drawLine(x, y, x + math.sin(hm) * r * .5, y - math.cos(hm) * r * .5, stroke("#1a1c22", r * .08, a))
    c.drawLine(x, y, x + math.sin(mm) * r * .75, y - math.cos(mm) * r * .75, stroke("#1a1c22", r * .05, a))
    c.drawCircle(x, y, r * .07, fill(RED, a))
    if label_: text(c, label_, x, y + r + 50, r * .32, "sansb", WHITE, a)

def crawler(c, x, y, s, a=1.0, t=0.0, rim=GANG, lamp=0.0, facing=1):
    """A figure crawling on hands and knees, side view; (x, y) = ground under the hips."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s * facing, s)
    ph = math.sin(t * 5)
    for colr, al, bl, k in ((rim, a * .45, 8, 5), ("#07080b", a, 0, 0)):
        st = stroke(colr, 22 + k, al, blur=bl)
        c.drawLine(-60, -60, -40 + ph * 8, 0, st); c.drawLine(-40 + ph * 8, 0, -90 + ph * 8, 0, st)
        c.drawLine(40, -66, 54 - ph * 10, 0, stroke(colr, 18 + k, al, blur=bl))
        c.drawLine(-62, -62, 42, -68, stroke(colr, 46 + k, al, blur=bl))
        c.drawCircle(78, -86, 26 + k / 2, fill(colr, al, bl))
    if lamp > 0:
        P = skia.Path(); P.moveTo(96, -94); P.lineTo(300, -150); P.lineTo(300, -20); P.close()
        c.drawPath(P, fill("#fff0b0", .18 * a * lamp, 8)); c.drawCircle(98, -96, 6, fill("#fff3d0", a * lamp))
    c.restore()

def tool(c, kind, x, y, s, rot=0, a=1.0):
    """Digging tools lying down: shovel, pick, saw, drill."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    wood = stroke(WOODC, 10, a); steel = fill("#9aa3b5", a)
    if kind == "shovel":
        c.drawLine(-120, 0, 60, 0, wood); P = skia.Path(); P.moveTo(60, -24); P.lineTo(130, -30); P.quadTo(160, 0, 130, 30); P.lineTo(60, 24); P.close(); c.drawPath(P, steel)
    elif kind == "pick":
        c.drawLine(-100, 0, 90, 0, wood); P = skia.Path(); P.moveTo(70, -110); P.quadTo(110, 0, 70, 110); P.lineTo(90, 110); P.quadTo(130, 0, 90, -110); P.close(); c.drawPath(P, steel)
    elif kind == "saw":
        c.drawRoundRect(skia.Rect.MakeXYWH(-120, -24, 50, 48), 10, 10, fill(WOODC, a))
        P = skia.Path(); P.moveTo(-70, -20); P.lineTo(120, -8); P.lineTo(120, 14); P.lineTo(-70, 22); P.close(); c.drawPath(P, steel)
        for k in range(16): c.drawLine(-66 + k * 12, 22 - k * .5, -60 + k * 12, 30 - k * .5, stroke("#9aa3b5", 2, a))
    elif kind == "drill":
        c.drawRoundRect(skia.Rect.MakeXYWH(-80, -34, 120, 52), 14, 14, fill("#c0392b", a)); c.drawRect(skia.Rect.MakeXYWH(-60, 10, 36, 70), fill("#2a2d35", a))
        c.drawRect(skia.Rect.MakeXYWH(40, -16, 30, 18), fill("#2a2d35", a)); c.drawLine(70, -7, 150, -7, stroke("#9aa3b5", 7, a))
    c.restore()

def fan(c, x, y, r, a=1.0, t=0.0):
    if a <= 0: return
    c.drawCircle(x, y, r, stroke("#7d8494", r * .08, a))
    for k in range(4):
        an = t * 9 + k * math.pi / 2
        P = skia.Path(); P.moveTo(x, y); P.quadTo(x + math.cos(an) * r * .9, y + math.sin(an) * r * .9, x + math.cos(an + .5) * r * .85, y + math.sin(an + .5) * r * .85); P.close()
        c.drawPath(P, fill("#9aa3b5", a * .9))
    c.drawCircle(x, y, r * .14, fill("#2a2d35", a))

def carrier(c, x, y, s, a=1.0, n=11, lights=0.0, glow=0.0, colors=None):
    """Car-carrier truck with two decks of cars, facing right; (x, y) = ground under its middle."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawRect(skia.Rect.MakeXYWH(-560, -70, 900, 24), fill("#2a2d35", a))
    c.drawRect(skia.Rect.MakeXYWH(-560, -230, 900, 14), fill("#3b4150", a))
    for k in range(7): c.drawLine(-540 + k * 145, -230, -540 + k * 145, -70, stroke("#3b4150", 8, a))
    rnd = random.Random(3); pal = colors or ["#d9dbe0", "#8a1f1a", "#20242c", "#5a6680", "#c9b37a", "#3c5a40"]
    top = (n + 1) // 2; bot = n - top
    for k in range(top):
        if glow > 0: c.drawCircle(-500 + k * 140 + 60, -270, 70, fill("#ffcf7a", .12 * glow * a, 30))
        car(c, -500 + k * (840 / max(1, top)) + 60, -232, .3, a=a, lights=0, color=pal[k % len(pal)])
    for k in range(bot):
        car(c, -470 + k * (800 / max(1, bot)) + 60, -72, .3, a=a, lights=0, color=pal[(k + 3) % len(pal)])
    P = skia.Path(); P.moveTo(350, -40); P.lineTo(350, -290); P.lineTo(500, -290); P.lineTo(560, -200); P.lineTo(560, -40); P.close()
    c.drawPath(P, fill("#c9ccd2", a)); c.drawPath(P, stroke("#5a5f6a", 3, a))
    c.drawRect(skia.Rect.MakeXYWH(450, -275, 70, 70), fill("#2a3142", a))
    for k in (-480, -330, 230, 470): c.drawCircle(k, -30, 36, fill("#08090c", a)); c.drawCircle(k, -30, 13, fill("#6a6f7a", a))
    if lights > 0: c.drawCircle(560, -90, 60, fill("#ffe2a0", .3 * a * lights, 24)); c.drawCircle(560, -90, 10, fill("#fff3d0", a * lights))
    c.restore()

def police_lights(c, x, y, s, a=1.0, t=0.0):
    if a <= 0: return
    k = math.sin(t * 9) > 0
    c.drawCircle(x - 30 * s, y, 70 * s, fill("#3060ff" if k else "#ff3030", .3 * a, 30 * s))
    c.drawRoundRect(skia.Rect.MakeXYWH(x - 50 * s, y - 12 * s, 100 * s, 24 * s), 8, 8, fill("#20242c", a))
    c.drawCircle(x - 24 * s, y, 11 * s, fill("#4a7bff" if k else "#2a3a80", a)); c.drawCircle(x + 24 * s, y, 11 * s, fill("#ff4a4a" if not k else "#802a2a", a))

def plane_small(c, x, y, s, a=1.0, rot=0):
    """Small twin-prop charter plane, side view, facing right."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    P = skia.Path(); P.moveTo(-200, -10); P.cubicTo(-150, -40, 120, -44, 170, -20); P.quadTo(205, 0, 170, 14); P.cubicTo(100, 26, -150, 22, -200, 10); P.close()
    c.drawPath(P, fill("#d9dbe0", a))
    T = skia.Path(); T.moveTo(-170, -14); T.lineTo(-210, -90); T.lineTo(-180, -90); T.lineTo(-130, -20); T.close(); c.drawPath(T, fill("#c0c3ca", a))
    c.drawRect(skia.Rect.MakeXYWH(-40, -4, 110, 16), fill("#9aa3b5", a))
    for k in range(5): c.drawCircle(60 - k * 34, -14, 7, fill("#2a3142", a))
    c.drawLine(195, -30, 195, 30, stroke("#5a5f6a", 4, a))
    c.restore()

BR = [(-51.6, 4.2), (-50.0, 1.8), (-48.5, -1.2), (-44.3, -2.5), (-41.8, -2.9), (-38.5, -3.7), (-35.2, -5.4), (-34.8, -7.1), (-35.1, -9.0), (-37.0, -11.0),
      (-38.5, -13.0), (-39.0, -17.5), (-40.3, -20.3), (-41.9, -22.9), (-44.5, -23.3), (-46.3, -24.0), (-48.5, -26.2), (-48.6, -28.5), (-50.5, -30.8),
      (-52.1, -32.2), (-53.4, -33.7), (-55.5, -30.9), (-57.6, -30.2), (-53.8, -27.1), (-54.6, -25.6), (-54.3, -24.0), (-55.8, -22.3), (-57.9, -22.1),
      (-57.7, -19.0), (-58.2, -16.3), (-60.4, -13.5), (-65.4, -10.5), (-69.5, -11.0), (-73.4, -9.4), (-73.9, -7.4), (-70.0, -4.3), (-69.9, -1.1),
      (-67.0, 1.2), (-64.0, 2.5), (-63.4, 3.9), (-60.7, 5.2), (-59.8, 1.3), (-56.5, 1.9), (-54.1, 2.2)]
def B(lon, lat, k=20, ox=960, oy=540, lon0=-54, lat0=-14):
    return ox + (lon - lon0) * k, oy - (lat - lat0) * k
def brazil(c, a=1.0, **kw):
    """Simplified outline of Brazil (not to survey accuracy). B(lon, lat, **kw) projects onto it."""
    P = skia.Path()
    for i, (lo, la) in enumerate(BR):
        x, y = B(lo, la, **kw); P.moveTo(x, y) if i == 0 else P.lineTo(x, y)
    P.close()
    c.drawPath(P, fill("#000000", .5 * a, 20)); c.drawPath(P, fill("#1c2230", a)); c.drawPath(P, stroke("#4a5570", 3, a))
    text(c, "BRAZIL", *B(-52, -9, **kw), 40 * kw.get("k", 20) / 20, "sansb", "#4a5570", a, spacing=10)

def festival(c, x0, x1, base, a=1.0, t=0.0):
    """Night street festival: strings of lights and a crowd of heads."""
    if a <= 0: return
    for row in range(2):
        y0 = base - 420 + row * 70
        for k in range(30):
            f = k / 29; x = lerp(x0, x1, f); y = y0 + math.sin(f * math.pi * 3) * 40
            on = .5 + .5 * math.sin(t * 3 + k * 1.3 + row)
            colr = ["#ffcf5a", "#ff6a5a", "#6ad0ff", "#9aff8a"][(k + row) % 4]
            c.drawCircle(x, y, 22, fill(colr, .25 * a * on, 10)); c.drawCircle(x, y, 7, fill(colr, a * (.5 + .5 * on)))
    rnd = random.Random(6)
    for i in range(46):
        x = lerp(x0, x1, rnd.random()); hh = rnd.uniform(.5, .75)
        figure(c, x, base + rnd.uniform(0, 40) + math.sin(t * 4 + i) * 6, hh, hat=False, a=a, rim="#2b3044")

def interior(c, x0, y0, x1, y1, a=1.0):
    """A bare room: back wall and floor."""
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), fill("#2a2520", a))
    fy = y1 - (y1 - y0) * .22
    c.drawRect(skia.Rect.MakeLTRB(x0, fy, x1, y1), fill("#1a1612", a))
    c.drawLine(x0, fy, x1, fy, stroke("#4b4231", 4, a))
    return fy

# ---- the cross-section: house, avenue, bank, and the tunnel under them
GY = 470                       # ground line
TY0, TY1 = 760, 800            # tunnel top / bottom
SHX = 330                      # shaft x
VX0, VX1, VY0, VY1 = 1370, 1750, 545, 650   # vault room
SLY0, SLY1 = 650, 700          # vault floor slab
TEND = 1560                    # where the tunnel ends, under the vault
def tun_x(p): return lerp(SHX + 30, TEND, clamp(p))
def section(ctx, t, p=1.0, a=1.0, shaft=1.0, wood=0.0, lights=0.0, air=0.0, crawl=0.0, breach=0.0, labels=1.0,
            pipes=0.0, water=0.0, cars=1.0, glow=0.0, fill_=0.0, haul=0.0, sparks=0.0, target=0.0):
    c, W, H = ctx.c, ctx.W, ctx.H
    if a <= 0: return
    # sky band + ground
    c.drawRect(skia.Rect.MakeLTRB(-50, GY, W + 50, H + 50), fill(EARTH, a))
    rnd = random.Random(21)
    for i in range(500): c.drawCircle(rnd.uniform(0, W), rnd.uniform(GY + 10, H), rnd.uniform(1, 3.5), fill("#3d2d1f" if i % 3 else "#14100b", a * .9))
    c.drawRect(skia.Rect.MakeLTRB(-50, GY - 6, W + 50, GY + 6), fill("#4a4a50", a))
    if pipes > 0:
        y = 640; c.drawLine(-50, y, W + 50, y, stroke(PIPE, 16, a * pipes)); c.drawLine(-50, y - 4, W + 50, y - 4, stroke("#8a9ab0", 3, a * pipes * .6))
        text(c, "WATER PIPES", 820, y - 18, 22, "sansb", "#a8b8cc", a * pipes, spacing=3)
    if water > 0:
        P = skia.Path(); P.moveTo(-50, 900)
        for k in range(41): P.lineTo(-50 + k * 52, 900 + math.sin(k * .8 + t * 1.5) * 6)
        P.lineTo(W + 50, H + 50); P.lineTo(-50, H + 50); P.close()
        c.drawPath(P, fill(WATER, .35 * a * water)); text(c, "WATER TABLE", 820, 960, 22, "sansb", "#9cc8ee", a * water, spacing=3)
    # above ground
    old_house(c, SHX, GY - 6, 400, 260, a=a, lit=.3)
    c.drawRect(skia.Rect.MakeLTRB(560, GY - 30, 1260, GY - 6), fill("#16181e", a))
    for k in range(8): c.drawRect(skia.Rect.MakeXYWH(580 + k * 88, GY - 20, 44, 5), fill("#d8cdb4", .5 * a))
    if cars > 0:
        for k in range(2):
            xx = 560 + ((t * 160 + k * 360) % 700)
            car(c, xx, GY - 10, .22, a=a * cars, lights=.8)
    bank_block(c, 1560, GY - 6, 440, 380, a=a, lit=.25)
    # vault room under the bank
    c.drawRect(skia.Rect.MakeLTRB(VX0, VY0, VX1, VY1), fill("#1b1712", a)); c.drawRect(skia.Rect.MakeLTRB(VX0, VY0, VX1, VY1), stroke("#4a3d2c", 3, a))
    if glow > 0:
        c.drawRect(skia.Rect.MakeLTRB(VX0, VY0, VX1, VY1), fill(GOLD, .25 * a * glow)); c.drawRect(skia.Rect.MakeLTRB(VX0, VY0, VX1, VY1), stroke(GOLD, 4, a * glow))
        c.drawCircle((VX0 + VX1) / 2, (VY0 + VY1) / 2, 200, fill(GOLD, .1 * a * glow, 60))
    for k in range(5): container(c, VX0 + 50 + k * 70, VY1 - 6, 56, a=a, open_=0)
    text(c, "THE VAULT", (VX0 + VX1) / 2, VY0 + 32, 22, "sansb", GOLD, a * .9, spacing=4)
    slab(c, VX0 - 30, VX1 + 30, SLY0, SLY1, a=a, cut=breach, cx=TEND, cw=44, sparks=sparks, t=t)
    # shaft + tunnel
    if shaft > 0:
        sy = lerp(GY + 6, TY1, eo(shaft))
        c.drawRect(skia.Rect.MakeLTRB(SHX - 30, GY + 6, SHX + 30, sy), fill("#08070a", a))
    if p > 0 and shaft >= 1:
        xe = tun_x(p)
        c.drawRect(skia.Rect.MakeLTRB(SHX - 30, TY0, xe, TY1), fill("#08070a", a))
        if fill_ > 0: c.drawRect(skia.Rect.MakeLTRB(SHX - 30, TY0, lerp(SHX - 30, xe, fill_), TY1), fill("#8a8c92", a))
        if wood > 0:
            for k in range(int((xe - SHX) / 26)):
                xx = SHX + 10 + k * 26; c.drawLine(xx, TY0, xx, TY1, stroke(WOODC, 5, a * wood))
            c.drawLine(SHX - 30, TY0 + 2, xe, TY0 + 2, stroke("#9ab0c8", 3, a * wood * .7)); c.drawLine(SHX - 30, TY1 - 2, xe, TY1 - 2, stroke("#9ab0c8", 3, a * wood * .7))
        if lights > 0:
            for k in range(int((xe - SHX) / 70)):
                xx = SHX + 40 + k * 70; c.drawCircle(xx, TY0 + 6, 16, fill("#ffe2a0", .3 * a * lights, 8)); c.drawCircle(xx, TY0 + 6, 4, fill("#fff3d0", a * lights))
        if air > 0:
            c.drawLine(SHX - 20, TY1 - 9, xe - 10, TY1 - 9, stroke("#6ad0ff", 5, a * air))
            c.drawLine(SHX - 20, GY + 6, SHX - 20, TY1 - 9, stroke("#6ad0ff", 5, a * air))
        if crawl > 0 and p < 1: crawler(c, xe - 40, TY1 - 2, .17, a=a * crawl, t=t, lamp=lights)
        if haul > 0:
            for k in range(4):
                f = ((t * .18 + k / 4) % 1); xx = lerp(TEND - 40, SHX + 40, f)
                drum(c, xx, TY1 - 2, .17, a=a * haul)
    if target > 0:
        for r in (40, 26, 12): c.drawCircle(TEND, SLY1 + 4, r * eo(target), stroke(RED, 4, a * target))
    if breach > 0:
        c.drawRect(skia.Rect.MakeLTRB(TEND - 22, SLY1, TEND + 22, TY0 + 2), fill("#08070a", a))
        if breach >= 1: c.drawCircle(TEND, SLY0, 40, fill("#ffcf7a", .3 * a, 18))
    if labels > 0:
        label(c, "THE HOUSE", SHX, GY - 300, 22, labels, GOLD, a)
        label(c, "THE AVENUE", 910, GY - 60, 22, labels, WHITE, a)
        label(c, "CENTRAL BANK", 1560, GY - 410, 22, labels, BANKC, a)

# ================================================================== scenes
def vault_floor(c, W, H, a=1.0, hole_p=1.0, litter=1.0, empty=0.0, t=0.0):
    """Inside the vault, seen from the doorway: back wall, containers, the hole in the floor."""
    c.drawRect(skia.Rect.MakeLTRB(-50, -50, W + 50, H * .5), fill("#1e2129", a))
    for k in range(9): c.drawLine(k * 240, 0, k * 240, H * .5, stroke("#262a34", 3, a))
    P = skia.Path(); P.moveTo(-50, H * .5); P.lineTo(W + 50, H * .5); P.lineTo(W + 50, H + 50); P.lineTo(-50, H + 50); P.close()
    sh = skia.GradientShader.MakeLinear(points=[(0, H * .5), (0, H)], colors=[col("#3a3c42", a), col("#55575e", a)])
    c.drawPath(P, skia.Paint(Shader=sh, AntiAlias=True))
    for k in range(-6, 7): c.drawLine(W / 2 + k * 90, H * .5, W / 2 + k * 260, H + 50, stroke("#45474d", 2, a))
    for k in range(6): container(c, 260 + k * 280, H * .52, 200, a=a, open_=empty, full=1 - empty)
    c.drawCircle(W / 2, H * .72, 330, fill("#ffcf7a", .05 * a, 100))
    hole(c, W / 2, H * .76, 330, a=a, p=hole_p)
    if litter > 0:
        q = a * litter
        can(c, W / 2 - 260, H * .8, .7, rot=20, a=q, color="#2f8fd0"); can(c, W / 2 + 240, H * .86, .65, rot=-35, a=q, color="#d0302f")
        can(c, W / 2 + 330, H * .72, .6, rot=80, a=q, color="#2fd07a"); carton(c, W / 2 - 360, H * .9, .9, rot=-15, a=q)
        carton(c, W / 2 + 120, H * .95, .8, rot=25, a=q, color="#e05050"); can(c, W / 2 - 120, H * .93, .6, rot=-70, a=q, color="#2f8fd0")

def sc_cold(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        k = seg(t, d * .45, d * .55)
        def A():
            c.drawCircle(cx, cy + 300, 700, fill("#ffcf7a", .05, 160))
            bank_block(c, cx, H - 120, 620, 640, lit=.15 + .3 * seg(t, 1, 4))
            c.drawRect(skia.Rect.MakeLTRB(-50, H - 120, W + 50, H + 50), fill("#14161c"))
            label(c, "MONDAY 8 AUGUST 2005 · FORTALEZA, BRAZIL", cx, 70, 26, seg(t, .2, 1.6))
            chip(c, "CENTRAL BANK OF BRAZIL · REGIONAL BRANCH", cx, H - 50, a=ap(t, .8), size=28, color=BANKC)
        def B():
            vault_door(c, cx, cy + 30, 330, open=seg(t, d * .6, d * .98))
            clock(c, cx + 640, cy - 120, 90, hours=7.9, label_="7:55 AM")
            label(c, "THE VAULT IS OPENED", cx, 70, 26, seg(t, d * .5, d * .5 + 1.2))
        xfade(c, k, A, B)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        vault_floor(c, W, H, hole_p=seg(t, .1, 1.0), litter=ap(t, d * .55))
        chip(c, "A ROUND HOLE IN THE FLOOR", cx, 120, a=ap(t, d * .2), size=34, color=RED)
        chip(c, "ENERGY DRINK CANS · JUICE CARTONS", cx, H - 40, a=ap(t, d * .68), size=28, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        vault_floor(c, W, H, empty=seg(t, d * .6, d * .9), a=.35, litter=0)
        panel(c, cx - 500, 290, 520, 380)
        camera(c, cx - 560, 150, .9, live=0, rec_x=seg(t, .3, 1.0))
        text(c, "RECORDED NOTHING", cx - 500, 455, 34, "sansb", WHITE, ap(t, .5))
        layer_tile(c, cx + 500, 300, 280, "radar", "MOTION SENSORS", beaten=seg(t, d * .3, d * .3 + .6), color=GOLD)
        text(c, "3.5 TONNES", cx, 700, 150, "disp", GOLD, ap(t, d * .7))
        stamp(c, "GONE", cx, 860, 90, seg(t, d * .78, d * .78 + .35), rot=-6)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        k = seg(t, d * .58, d * .68)
        def A():
            vault_floor(c, W, H, a=.4)
            text(c, "WHO?", cx - 330, 300, 170, "disp", WHITE, ap(t, .2))
            text(c, "HOW?", cx + 330, 300, 170, "disp", GOLD, ap(t, d * .2))
            chip(c, "3.5 TONNES OF CASH · NOBODY SAW", cx, 470, a=ap(t, d * .3), size=32, color=WHITE)
        def B():
            c.drawRect(skia.Rect.MakeLTRB(-50, H - 170, W + 50, H + 50), fill("#14161c"))
            old_house(c, cx - 280, H - 170, 560, 400, lit=.35, sign_glow=.6 + .4 * math.sin(t * 2))
            turf(c, cx - 580, cx + 20, H - 172, h=20, t=t)
            bank_block(c, cx + 560, H - 170, 420, 640, a=.7)
            text(c, "ACROSS THE STREET:", cx - 280, 120, 54, "serifb", WHITE, ap(t, d * .66))
            text(c, "A SHOP THAT SOLD FAKE GRASS", cx - 280, 200, 60, "disp", GOLD, ap(t, d * .74))
        xfade(c, k, A, B)
        c.restore()

def sc_title(ctx):
    c, cx, cy, t = ctx.c, ctx.cx, ctx.cy, ctx.t
    c.drawCircle(cx, cy - 20, 420, fill("#ffcf7a", .05, 120))
    turf(c, cx - 170, cx + 170, cy - 210, a=ap(t, .1, .6), h=30, t=t)
    tool(c, "shovel", cx, cy - 270, .7, rot=-20, a=ap(t, .2, .6))
    label(c, "CASE CLOSED FILES  ·  NO. 009", cx, cy - 90, 26, seg(t, .1, .7))
    text(c, "THE FAKE GRASS", cx, cy + 40 + (1 - ap(t, .2, .6)) * 30, 120, "disp", WHITE, ap(t, .2, .6), spacing=4)
    text(c, "HEIST", cx, cy + 180 + (1 - ap(t, .5, .6)) * 30, 150, "disp", GOLD, ap(t, .5, .6), spacing=8)
    text(c, "A true story · Fortaleza, Brazil, 2005", cx, cy + 270, 34, "serif", WHITE, ap(t, 1.0) * .8)

# ------------------------------------------------------------------ the shop
def street(ctx, t, a=1.0, sign_glow=0.0, cars=1.0, van_x=None, load=0.0):
    c, W, H = ctx.c, ctx.W, ctx.H
    base = H - 160
    c.drawRect(skia.Rect.MakeLTRB(-50, base, W + 50, H + 50), fill("#14161c", a))
    c.drawRect(skia.Rect.MakeLTRB(700, base + 10, 1300, base + 90), fill("#1c1f27", a))
    for k in range(7): c.drawRect(skia.Rect.MakeXYWH(720 + k * 86, base + 46, 44, 6), fill("#d8cdb4", .5 * a))
    old_house(c, 380, base, 560, 400, a=a, lit=.35, sign_glow=sign_glow)
    turf(c, 100, 660, base - 2, a=a, h=18, t=t)
    bank_block(c, 1560, base, 520, 760, a=a, lit=.2)
    if cars > 0:
        for k in range(2):
            xx = 640 + ((t * 140 + k * 330) % 720)
            car(c, xx, base + 80, .45, a=a * cars, lights=.8)
    if van_x is not None: van(c, van_x, base + 70, .7, a=a, load=load, lights=.6)

def sc_shop(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        label(c, "FOUR MONTHS EARLIER", cx, cy - 170, 34, seg(t, .1, 1.0))
        text(c, "APRIL 2005", cx, cy + 60, 200, "disp", GOLD, ap(t, .3, .7))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        street(ctx, t, sign_glow=0)
        label(c, "AN OLD HOUSE · CENTRAL FORTALEZA", cx, 60, 26, seg(t, .1, 1.2))
        chip(c, "12 ROOMS", 380, 260, a=ap(t, d * .45), size=32)
        chip(c, "RENTED APRIL 2005", 380, 180, a=ap(t, d * .25), size=28, color=WHITE)
        chip(c, "CENTRAL BANK", 1560, 140, a=ap(t, d * .7), size=30, color=BANKC)
        arrow(c, 700, cy + 40, 1270, cy + 40, seg(t, d * .72, d * .95), color=GOLD)
        text(c, "across the avenue", 985, cy + 10, 36, "serifb", WHITE, ap(t, d * .8))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        c.drawCircle(cx - 300, cy + 200, 460, fill("#ffcf7a", .05, 120))
        figure(c, cx - 300, H + 30, 1.7, hat=False, rim=GANG)
        chip(c, "“PAULO SÉRGIO”", cx - 300, 200, a=ap(t, .3), size=40, color=GANG)
        chip(c, "FRIENDLY", cx + 300, 240, a=ap(t, d * .2), size=32, color=WHITE)
        chip(c, "A REGULAR AT THE SNACK BAR", cx + 380, 340, a=ap(t, d * .38), size=28, color=WHITE)
        q = ap(t, d * .62, .6)
        for k in range(3): cap(c, cx + 220 + k * 210, 640 + (1 - q) * 80 + k * 20, .9, a=q * (1 if k == 0 else seg(t, d * .7 + k * .2, d * .8 + k * .2)), rot=-12 + k * 10)
        text(c, "free caps, with the company's name", cx + 420, 860, 36, "serifb", GOLD, ap(t, d * .75))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(-50, H - 140, W + 50, H + 50), fill("#14161c"))
        old_house(c, cx, H - 140, 900, 700, lit=.3, sign_a=0)
        turf(c, cx - 520, cx + 520, H - 142, h=26, t=t)
        q = ap(t, .2, .6)
        grass_sign(c, cx, H - 140 - 700 * .62, 820 * (.9 + .1 * q), a=q, glow=seg(t, d * .4, d * .6))
        text(c, "Synthetic grass. Artificial lawns.", cx, 110, 50, "serifb", WHITE, ap(t, d * .55))
        text(c, "ILLUSTRATION", cx + 440, H - 160, 16, "sansb", "#8c7d60", ap(t, .5), spacing=3)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        directory(c, cx - 420, cy + 20, 560, hl=seg(t, d * .3, d * .55))
        stamp(c, "REGISTERED BUSINESS", cx - 420, 95, 44, seg(t, .2, .55), rot=-4, color=GREEN)
        for k in range(10):
            q = seg(t, d * .55 + k * .1, d * .55 + k * .1 + .4)
            person(c, cx + 200 + (k % 5) * 130, 560 + (k // 5) * 330, 240, a=eo(q) * (1 if k < 6 else .55), rim=GANG)
        chip(c, "6 TO 10 MEN AT WORK", cx + 460, 140, a=ap(t, d * .6), size=32, color=GANG)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        street(ctx, t, sign_glow=.4, cars=1)
        panel(c, cx, 230, 760, 220)
        text(c, "CUSTOMERS", cx, 190, 40, "sansb", WHITE, ap(t, .2), spacing=6)
        text(c, "0", cx, 300, 110, "disp", RED, ap(t, d * .3))
        c.restore()

# ------------------------------------------------------------------ the crew
def prison_escape(c, cx, base, a=1.0, p=1.0, t=0.0):
    """Prison wall with watch tower; a small tunnel runs under it."""
    c.drawRect(skia.Rect.MakeLTRB(cx - 420, base, cx + 420, base + 300), fill(EARTH, a))
    c.drawRect(skia.Rect.MakeXYWH(cx - 120, base - 260, 80, 260), fill("#3b3f4a", a))
    c.drawRect(skia.Rect.MakeXYWH(cx - 150, base - 300, 140, 50), fill("#4a4f5c", a))
    c.drawRect(skia.Rect.MakeXYWH(cx - 420, base - 160, 840, 160), fill("#2f333d", a))
    for k in range(20): c.drawLine(cx - 410 + k * 43, base - 175, cx - 395 + k * 43, base - 195, stroke("#6a6f7a", 3, a))
    pts = [(cx - 300, base), (cx - 300, base + 120), (cx + 300, base + 120), (cx + 300, base)]
    dashed(c, pts, p, color=GOLD, w=8, a=a)

def sc_crew(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        id_card(c, cx - 450, cy - 40, 600, rot=-4, title="ID", name="PAULO SÉRGIO", sub="")
        stamp(c, "ALIAS", cx - 450, cy + 120, 70, seg(t, d * .12, d * .12 + .35), rot=-12)
        chip(c, "POLICE: JORGE LUIZ DA SILVA", cx - 450, cy + 300, a=ap(t, d * .25), size=30, color=WHITE)
        prison_escape(c, cx + 470, cy + 140, p=seg(t, d * .6, d * .95), a=ap(t, d * .5))
        chip(c, "ESCAPED A SÃO PAULO PRISON", cx + 470, cy - 230, a=ap(t, d * .55), size=28, color=GANG)
        text(c, "through a tunnel (police account)", cx + 470, cy + 380, 32, "serifb", WHITE, ap(t, d * .8))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        for k in range(5):
            q = ap(t, .1 + k * .2)
            person(c, cx - 560 + k * 280, H - 80, 380, a=q, rim=GANG)
            tool(c, "shovel" if k % 2 == 0 else "pick", cx - 520 + k * 280, H - 300, .55, rot=-70, a=q)
        for k, s in enumerate(("MONEY", "A PLAN", "PRISON DIGGERS")):
            chip(c, s, cx - 480 + k * 480, 200, a=ap(t, d * (.3 + k * .18)), size=36, color=GANG if k == 2 else GOLD)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        label(c, "A FEDERAL POLICE ESTIMATE", cx, 90, 26, seg(t, .1, 1.2))
        panel(c, cx, 250, 880, 180)
        counter(c, 800000 * eo(seg(t, .3, d * .5)), cx, 290, 100)
        text(c, "the cost of the tunnel", cx, 400, 40, "serifb", WHITE, ap(t, d * .3))
        heap(c, cx, H - 60, 900, 360, n=int(70 * clamp(seg(t, .3, d * .6))) + 1, bw=80)
        stamp(c, "AN INVESTMENT", cx + 520, 560, 50, seg(t, d * .72, d * .72 + .35), rot=-8)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        section(ctx, t, p=0, shaft=0, glow=ap(t, .3), labels=1)
        for k in range(5): container(c, VX0 + 50 + k * 70, VY1 - 6, 56, open_=seg(t, d * .3, d * .5), full=1)
        chip(c, "USED R$50 NOTES", 960, 880, a=ap(t, d * .3), size=32)
        chip(c, "MANY DUE TO BE WITHDRAWN", 960, 960, a=ap(t, d * .5), size=28, color=WHITE)
        chip(c, "ALMOST IMPOSSIBLE TO TRACE", 960, 1040, a=ap(t, d * .72), size=28, color=RED)
        c.restore()

# ------------------------------------------------------------------ how the tunnel worked
def step_tag(c, n, s, a, x=960, y=1010):
    chip(c, f"STEP {n} · {s}", x, y, a=a, size=34)

def sc_dig(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    cues = ctx.cues; T = ctx.t
    # tunnel progress across the whole scene: none until line 2, half by line 5, full at line 6
    def prog():
        if T < cues[2]: return 0
        if T < cues[6]: return .55 * seg(T, cues[2], cues[6])
        return .55 + .45 * seg(T, cues[6], cues[6] + (ctx.dur - cues[6]) * .6)
    t, a, d = beat(ctx, 0)
    if a > 0:
        section(ctx, t, p=0, shaft=0, labels=seg(t, .2, 1.4))
        text(c, "HOW THE TUNNEL WORKED", cx, 1000, 64, "disp", GOLD, ap(t, .2))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        section(ctx, t, p=0, shaft=seg(t, d * .15, d * .5), pipes=ap(t, d * .55), water=ap(t, d * .75))
        chip(c, "ABOUT 4 M DEEP", SHX + 230, 700, a=ap(t, d * .45), size=28)
        step_tag(c, 1, "GO DOWN", ap(t, .1), y=1030)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        section(ctx, t, p=prog(), pipes=.5, water=.5, crawl=1)
        panel(c, 1560, 860, 420, 300)
        r = 110; c.drawCircle(1560, 860, r, fill("#08070a")); c.drawCircle(1560, 860, r, stroke(GOLD, 4))
        crawler(c, 1545, 860 + r * .8, .62, t=t, facing=1)
        text(c, "ABOUT 70 CM", 1560, 1000, 30, "sansb", GOLD, ap(t, d * .3), spacing=3)
        step_tag(c, 2, "GO ACROSS", ap(t, .1), x=700, y=1030)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        section(ctx, t, p=prog(), pipes=.5, water=.5, wood=ap(t, d * .3), crawl=1)
        panel(c, 1560, 860, 420, 300)
        c.drawRect(skia.Rect.MakeXYWH(1450, 760, 220, 200), fill("#08070a"))
        for k in range(5): c.drawLine(1460 + k * 50, 760, 1460 + k * 50, 960, stroke(WOODC, 12, ap(t, d * .3 + k * .1)))
        c.drawRect(skia.Rect.MakeXYWH(1450, 760, 220, 200), stroke("#9ab0c8", 6, ap(t, d * .6)))
        text(c, "WOOD + PLASTIC", 1560, 1000, 28, "sansb", GOLD, ap(t, d * .4), spacing=3)
        chip(c, "SANDY, WET SOIL", 760, 560, a=ap(t, .3), size=28, color=WHITE)
        stamp(c, "NO COLLAPSE", 760, 680, 44, seg(t, d * .75, d * .75 + .35), rot=-6, color=GREEN)
        step_tag(c, 3, "HOLD IT UP", ap(t, .1), x=700, y=1030)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        section(ctx, t, p=prog(), pipes=.5, water=.5, wood=1, lights=ap(t, .2), air=ap(t, d * .45), crawl=1)
        chip(c, "ELECTRIC LIGHTS", 760, 560, a=ap(t, .3), size=28)
        chip(c, "AIR CONDITIONER + TUBE", 760, 650, a=ap(t, d * .5), size=28, color="#6ad0ff")
        step_tag(c, 4, "KEEP BREATHING", ap(t, .1), x=700, y=1030)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        section(ctx, t, p=prog(), pipes=.5, water=.5, wood=1, lights=1, air=1, crawl=1)
        panel(c, 1400, 860, 900, 300)
        clock(c, 1080, 850, 80, hours=(t * 2) % 24)
        text(c, "8-10 HOUR SHIFTS", 1080, 990, 24, "sansb", WHITE, ap(t, .4), spacing=2)
        for k in range(3): c.drawRoundRect(skia.Rect.MakeXYWH(1260, 780 + k * 40, 180, 30), 10, 10, fill(["#c9b37a", "#7a6ab0", "#b06a6a"][k], ap(t, d * .3)))
        text(c, "FOAM + BLANKETS", 1350, 990, 24, "sansb", WHITE, ap(t, d * .3), spacing=2)
        c.drawCircle(1620, 840, 50, stroke(GOLD, 8, ap(t, d * .55))); c.drawLine(1620, 890, 1620, 960, stroke(GOLD, 8, ap(t, d * .55)))
        c.drawCircle(1620, 840, 80 + 20 * math.sin(t * 6), stroke(GOLD, 2, ap(t, d * .55) * .5))
        text(c, "METAL DETECTOR", 1620, 990, 24, "sansb", WHITE, ap(t, d * .55), spacing=2)
        chip(c, "BY ONE ACCOUNT", 1400, 745, a=ap(t, d * .35), size=22, color=WHITE)
        step_tag(c, 5, "KEEP QUIET", ap(t, .1), x=520, y=1030)
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        p = prog()
        section(ctx, t, p=p, pipes=.5, water=.5, wood=1, lights=1, air=1, crawl=1, target=seg(t, d * .7, d * .85))
        panel(c, 760, 1000, 560, 110)
        text(c, f"{78 * p:.0f} METRES", 760, 1030, 70, "disp", GOLD, ap(t, .2))
        chip(c, "BY MOST COUNTS", 760, 920, a=ap(t, d * .3), size=22, color=WHITE)
        chip(c, "CENTIMETRES FROM ITS TARGET", 1560, 1010, a=ap(t, d * .8), size=28, color=RED)
        c.restore()

# ------------------------------------------------------------------ the grass (the payoff)
def sc_grass(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        base = 520
        c.drawRect(skia.Rect.MakeLTRB(-50, base, W + 50, H + 50), fill(EARTH))
        rnd = random.Random(3)
        for i in range(300): c.drawCircle(rnd.uniform(0, W), rnd.uniform(base + 10, H), rnd.uniform(1, 3.5), fill("#3d2d1f"))
        old_house(c, cx - 200, base, 560, 380, lit=.3)
        turf(c, cx - 480, cx + 80, base - 2, h=20, t=t)
        c.drawRect(skia.Rect.MakeLTRB(cx - 240, base + 6, cx - 160, 900), fill("#08070a"))
        c.drawRect(skia.Rect.MakeLTRB(cx - 240, 860, cx + 700, 940), fill("#08070a"))
        arrow(c, cx + 200, 900, cx + 620, 900, seg(t, .2, 1.2), color=GOLD)
        text(c, "to the bank", cx + 410, 990, 34, "serifb", GOLD, ap(t, .8))
        n = int(14 * seg(t, d * .25, d * .85))
        for k in range(n): sack(c, cx + 140 + (k % 5) * 90, base - (k // 5) * 90, .75, rot=(k % 3 - 1) * 5)
        text(c, "TONNES OF SAND", cx + 320, 110, 80, "disp", SAND, ap(t, d * .3))
        text(c, "where does it go?", cx + 320, 185, 44, "serifb", WHITE, ap(t, d * .6))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        street(ctx, t, sign_glow=.3, cars=0, van_x=lerp(380, 1150, seg(t, d * .35, d * .95)), load=1)
        for k in range(5): sack(c, 200 + k * 70, H - 160, .55, a=1 - seg(t, d * .25, d * .4))
        chip(c, "A LAWN COMPANY MOVES EARTH", cx, 120, a=ap(t, .3), size=34)
        chip(c, "A LOADED VAN · DAY AFTER DAY", cx, 210, a=ap(t, d * .35), size=28, color=WHITE)
        figure(c, 1520, H + 20, .9, hat=True, rim="#2b3044", a=ap(t, d * .6))
        figure(c, 1700, H + 30, .85, hat=False, rim="#2b3044", a=ap(t, d * .62))
        chip(c, "“JUST BUSINESS”", 1610, 560, a=ap(t, d * .72), size=28, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        fy = interior(c, -50, -50, W + 50, H + 50)
        for k in range(18): sack(c, 300 + (k % 6) * 110, fy + 10 - (k // 6) * 95, .85, rot=(k % 3 - 1) * 4)
        wq = seg(t, d * .22, d * .45)
        c.drawRect(skia.Rect.MakeLTRB(230, lerp(fy, 240, eo(wq)), 640, fy + 20), fill("#d9d2c2", a * eo(wq)))
        c.drawRect(skia.Rect.MakeLTRB(230, lerp(fy, 240, eo(wq)), 640, fy + 20), stroke("#a8a090", 4, a * eo(wq)))
        text(c, "FAKE PLASTER WALL", 435, 520, 34, "sansb", "#5a5246", ap(t, d * .4), spacing=3)
        mq = seg(t, d * .5, d * .7)
        P = skia.Path(); P.addRect(skia.Rect.MakeXYWH(1260, 220, 320, 380))
        c.drawPath(P, fill("#ffcf7a", .5)); c.drawPath(P, stroke("#1a1510", 10))
        c.drawRect(skia.Rect.MakeXYWH(1250, lerp(-400, 210, eo(mq)), 340, 400), fill("#8b8fb0"))
        for j in range(5): c.drawLine(1250, lerp(-400, 210, eo(mq)) + 40 + j * 80, 1590, lerp(-400, 210, eo(mq)) + 40 + j * 80, stroke("#5e6184", 3))
        chip(c, "MATTRESSES ON THE WINDOWS", 1420, 680, a=ap(t, d * .6), size=26, color=WHITE)
        lq = seg(t, d * .75, d * .95)
        rnd = random.Random(2)
        for i in range(int(160 * lq)): c.drawCircle(rnd.uniform(0, W), rnd.uniform(fy + 30, H), rnd.uniform(2, 6), fill("#f2f0ea", .6))
        chip(c, "LIME ON THE FLOORS", 1420, 960, a=ap(t, d * .8), size=26)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        base = 560
        c.drawRect(skia.Rect.MakeLTRB(-50, base, W + 50, H + 50), fill(EARTH))
        old_house(c, cx, base, 760, 420, lit=.3, door=seg(t, .2, .8))
        turf(c, cx - 440, cx + 440, base - 2, h=22, t=t)
        whos = (("MILITARY POLICE", POL), ("POWER COMPANY", GOLD), ("HEALTH INSPECTORS", WHITE))
        for k, (s, colr) in enumerate(whos):
            q = ap(t, .3 + k * d * .14)
            px = (cx - 560, cx - 400, cx + 500)[k]
            person(c, px, base, 300, a=q, rim=colr)
            chip(c, s, px, (150, 215, 150)[k], a=q, size=24, color=colr)
        c.drawRect(skia.Rect.MakeLTRB(cx - 30, base + 6, cx + 30, 900), fill("#08070a"))
        c.drawRect(skia.Rect.MakeLTRB(cx - 30, 860, W + 50, 930), fill("#08070a"))
        for k in range(14): c.drawCircle(cx + 40 + k * 70, 866, 4, fill("#fff3d0"))
        text(c, "Nobody looked under the floor.", cx, 1020, 52, "serifb", GOLD, ap(t, d * .72))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        c.drawCircle(cx, cy, 520, fill(TURF, .06, 140))
        turf(c, cx - 560, cx + 560, cy + 150, h=40, t=t)
        grass_sign(c, cx, cy - 60, 900, glow=.5 + .5 * math.sin(t * 2))
        stamp(c, "THE WHOLE TRICK", cx, cy + 330, 80, seg(t, d * .35, d * .35 + .35), rot=-5)
        text(c, "it explained everything the neighbours could see", cx, 140, 40, "serifb", WHITE, ap(t, d * .6))
        c.restore()

# ------------------------------------------------------------------ the problem
def cal_page(c, x, y, w, month, day, a=1.0, circle=0.0, sub=""):
    if a <= 0: return
    h = w * 1.15
    card(c, x, y, w, h, a=a, color="#efe8d8")
    c.drawRect(skia.Rect.MakeXYWH(0, 0, w, h * .24), fill(RED, a))
    text(c, month, w / 2, h * .16, w * .12, "sansb", WHITE, a, spacing=4)
    text(c, day, w / 2, h * .7, w * .42, "disp", INK, a)
    if sub: text(c, sub, w / 2, h * .9, w * .07, "sansb", "#5a4d38", a, spacing=2)
    if circle > 0:
        P = skia.Path(); P.addOval(skia.Rect.MakeXYWH(w * .12, h * .32, w * .76, h * .52))
        pm = skia.PathMeasure(P, False); sg = skia.Path(); pm.getSegment(0, pm.getLength() * eo(circle), sg, True)
        c.drawPath(sg, stroke(RED, max(3, w * .02), a))
    c.restore()

def sc_problem(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        text(c, "BUT THERE WAS A PROBLEM", cx, cy - 40, 90, "disp", WHITE, ap(t, .1))
        chip(c, "THE TIMING", cx, cy + 110, a=ap(t, d * .5), size=44, color=RED)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        festival(c, 40, 1100, H - 60, a=ap(t, .1), t=t)
        label(c, "THE PLAN · BY ONE ACCOUNT", cx, 60, 26, seg(t, .1, 1.2))
        chip(c, "LATE JULY · A HUGE STREET FESTIVAL", 560, 160, a=ap(t, .4), size=28)
        q = seg(t, d * .45, d * .6)
        cal_page(c, 1330, 380, 300, "JULY 2005", "LATE", a=1 - q * .5, circle=ap(t, d * .2))
        if q > 0:
            c.drawCircle(1500, 760, 60, fill("#ffcf5a", .3 * (1 - abs(math.sin(t * 20))), 20))
            P = skia.Path(); P.moveTo(1510, 700); P.lineTo(1480, 765); P.lineTo(1505, 765); P.lineTo(1488, 820); P.lineTo(1530, 745); P.lineTo(1505, 745); P.close()
            c.drawPath(P, fill("#ffcf5a", eo(q)))
            chip(c, "TUNNEL ELECTRICS FAIL", 1500, 880, a=eo(q), size=26, color=RED)
        q2 = seg(t, d * .75, d * .9)
        cal_page(c, 1700 + (1 - eo(q2)) * 200, 380, 300, "AUGUST 2005", "+1", sub="WEEK LATER", a=eo(q2))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(-50, 140, W + 50, H + 50), fill(EARTH))
        c.drawRect(skia.Rect.MakeLTRB(200, 140, 1720, 420), fill("#1b1712")); text(c, "THE VAULT", cx, 300, 40, "sansb", GOLD, .8, spacing=6)
        slab(c, 140, 1780, 420, 640, cut=0)
        c.drawRect(skia.Rect.MakeLTRB(-50, 760, 1180, 900), fill("#08070a"))
        for k in range(14): c.drawLine(k * 85, 760, k * 85, 900, stroke(WOODC, 6))
        crawler(c, 1080, 896, .5, t=t, lamp=1)
        arrow(c, 1880, 430, 1880, 630, ap(t, d * .3), color=WHITE, w=4); arrow(c, 1880, 630, 1880, 430, ap(t, d * .3), color=WHITE, w=4)
        text(c, "1.1 METRES", cx, 560, 110, "disp", WHITE, ap(t, d * .3))
        chip(c, "STEEL-REINFORCED CONCRETE", cx, 700, a=ap(t, d * .55), size=32)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        cut = seg(t, .3, d * .8)
        c.drawRect(skia.Rect.MakeLTRB(-50, 140, W + 50, H + 50), fill(EARTH))
        c.drawRect(skia.Rect.MakeLTRB(200, 140, 1720, 420), fill("#1b1712"))
        if cut >= 1: c.drawCircle(cx, 420, 160, fill("#ffcf7a", .25, 40))
        slab(c, 140, 1780, 420, 640, cut=cut, cx=cx, cw=150, sparks=1, t=t)
        c.drawRect(skia.Rect.MakeLTRB(-50, 760, cx + 120, 900), fill("#08070a"))
        c.drawRect(skia.Rect.MakeLTRB(cx - 75, 630, cx + 75, 780), fill("#08070a"))
        person(c, cx - 230, 896, 130, crouch=1, rim=GANG, arms=1)
        cal_page(c, 360, 260, 240, "AUGUST 2005", "5", sub="FRIDAY", a=ap(t, .2))
        stamp(c, "BANK CLOSED", 1560, 280, 50, seg(t, d * .45, d * .45 + .35), rot=-6)
        text(c, "THROUGH", cx, 1010, 80, "disp", GOLD, ap(t, d * .85))
        c.restore()

# ------------------------------------------------------------------ the night
def sc_night(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        vault_floor(c, W, H, litter=0)
        c.drawCircle(cx, H * .76, 160, fill("#ffcf7a", .2, 40))
        for k in range(4):
            q = seg(t, .4 + k * d * .18, .9 + k * d * .18)
            person(c, cx - 330 + k * 220, H * .76 + 120 - 160 * eo(q), 330, a=eo(q), rim=GANG, crouch=.3 * (1 - q))
        label(c, "FRIDAY NIGHT · INSIDE THE VAULT", cx, 70, 26, seg(t, .1, 1.2))
        chip(c, "4 MEN, BY ONE ACCOUNT", cx, 170, a=ap(t, d * .5), size=32, color=GANG)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        vault_floor(c, W, H, a=.35, litter=0)
        camera(c, cx - 280, 260, 1.1, live=ap(t, .3), rec_x=seg(t, d * .15, d * .35))
        text(c, "LIVE, NOT RECORDING", cx - 220, 620, 36, "sansb", WHITE, ap(t, d * .2))
        layer_tile(c, cx + 360, 330, 250, "radar", "MOTION SENSORS", beaten=seg(t, d * .35, d * .5))
        q = seg(t, d * .62, d * .85)
        forklift(c, cx - 200 + (1 - eo(q)) * -900, 980, 1.3, a=eo(q))
        chip(c, "A FORKLIFT IN FRONT OF A CAMERA? (ONE ACCOUNT)", cx, 760, a=ap(t, d * .7), size=26, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(-50, -50, W + 50, H + 50), fill("#1e2129"))
        c.drawRect(skia.Rect.MakeLTRB(-50, 760, W + 50, H + 50), fill("#3a3c42"))
        for k in range(4): container(c, cx - 540 + k * 360, 820, 300, open_=seg(t, .3 + k * .35, 1.0 + k * .35))
        chip(c, "USED R$50 NOTES", cx, 180, a=ap(t, d * .4), size=40)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(-50, -50, W + 50, H + 50), fill("#1e2129"))
        c.drawRect(skia.Rect.MakeLTRB(-50, 560, W + 50, 620), fill(CONC))
        c.drawRect(skia.Rect.MakeLTRB(-50, 620, W + 50, H + 50), fill(EARTH))
        c.drawRect(skia.Rect.MakeLTRB(cx - 70, 560, cx + 70, 820), fill("#08070a"))
        c.drawRect(skia.Rect.MakeLTRB(-50, 760, cx + 70, 900), fill("#08070a"))
        for k in range(14): c.drawCircle(k * 70 + 20, 768, 4, fill("#fff3d0"))
        drum(c, cx + 330, 540, 1.3, full=1)
        for k in range(4):
            f = ((t * .22 + k / 4) % 1)
            drum(c, lerp(cx - 30, -200, f), 896, .55)
        c.drawLine(cx, 540, cx, 560 + 200 * ((t * .5) % 1), stroke("#c9b37a", 4))
        chip(c, "DRUMS CUT IN HALF", cx + 330, 200, a=ap(t, .3), size=32)
        chip(c, "HAULED THROUGH THE TUNNEL", 520, 700, a=ap(t, d * .45), size=28, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        hrs = 22 + 8 * eio(seg(t, .3, d * .9))
        clock(c, cx - 230, cy, 200, hours=hrs)
        hh = int(hrs) % 24; mm = int((hrs % 1) * 60)
        text(c, f"{hh:02d}:{mm:02d}", cx + 290, cy - 20, 170, "disp", GOLD, ap(t, .2))
        text(c, "Friday night to Saturday morning", cx + 290, cy + 80, 36, "serifb", WHITE, ap(t, .5))
        chip(c, "ABOUT 9 HOURS", cx + 290, cy + 200, a=ap(t, d * .6), size=40)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        heap(c, cx, H - 40, 760, 380, n=80, bw=86, glow=1)
        panel(c, cx, 220, 960, 190)
        counter(c, 164755150 * eo(seg(t, .3, d * .45)), cx, 258, 96, exact=True)
        chip(c, "ABOUT US$70 MILLION", cx - 260, 390, a=ap(t, d * .55), size=32, color=WHITE)
        chip(c, "BRAZIL'S BIGGEST BANK THEFT", cx + 290, 390, a=ap(t, d * .72), size=32, color=RED)
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(-50, -50, W + 50, H + 50), fill("#2a2230", .4))
        street(ctx, t, sign_glow=0, cars=.4)
        stamp(c, "CLOSED UNTIL MONDAY", cx + 260, 560, 46, seg(t, d * .3, d * .3 + .35), rot=-6)
        panel(c, cx - 120, 200, 760, 170)
        text(c, "HEAD START", cx - 120, 180, 32, "sansb", WHITE, ap(t, .2), spacing=5)
        bar(c, cx - 440, 220, 640, 30, seg(t, d * .4, d * .9), GOLD)
        text(c, "almost 2 days", cx - 120, 300, 36, "serifb", GOLD, ap(t, d * .85))
        c.restore()

# ------------------------------------------------------------------ Monday
def sc_monday(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        vault_floor(c, W, H, empty=1, litter=1)
        label(c, "MONDAY 8 AUGUST · 7:55 AM", cx, 70, 26, seg(t, .1, 1.2))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(-50, -50, W + 50, H + 50), fill(EARTH))
        c.drawRect(skia.Rect.MakeLTRB(-50, 380, W + 50, 760), fill("#08070a"))
        for k in range(24): c.drawLine(k * 84, 380, k * 84, 760, stroke(WOODC, 8))
        for k in range(24): c.drawCircle(k * 84 + 42, 392, 6, fill("#fff3d0"))
        for k, kind in enumerate(("shovel", "pick", "saw", "drill")):
            tool(c, kind, 330 + k * 420, 700, 1.0, rot=(-8, 10, -5, 4)[k], a=ap(t, .3 + k * .35))
        chip(c, "SHOVELS · PICKAXES · SAWS · DRILLS", cx, 200, a=ap(t, d * .3), size=32)
        text(c, "left where the gang dropped them", cx, 900, 40, "serifb", WHITE, ap(t, d * .6))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(-50, -50, W + 50, H + 50), fill(EARTH))
        c.drawRect(skia.Rect.MakeLTRB(-50, 420, W + 50, 700), fill("#08070a"))
        for k in range(24): c.drawLine(k * 84, 420, k * 84, 700, stroke(WOODC, 8))
        xx = lerp(-200, 1300, seg(t, 0, d))
        crawler(c, xx, 696, .95, t=t, rim=POL, lamp=1)
        fan(c, 1700, 560, 90, t=t)
        text(c, "STILL RUNNING", 1700, 690, 26, "sansb", GOLD, ap(t, d * .75), spacing=3)
        panel(c, 520, 200, 560, 170)
        text(c, "ABOUT 50 MIN", 520, 225, 70, "disp", GOLD, ap(t, .3))
        chip(c, "FIRST FEDERAL OFFICER", 520, 330, a=ap(t, .5), size=26, color=POL)
        chip(c, "RADIO: NO SIGNAL", 1250, 200, a=ap(t, d * .45), size=28, color=RED)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        fy = interior(c, -50, -50, W + 50, H + 50)
        c.drawRect(skia.Rect.MakeXYWH(260, fy - 20, 180, 60), fill("#08070a"))
        person(c, 350, fy + 30 - 120 * eo(seg(t, .1, 1.0)), 330, rim=POL)
        label(c, "THE GRASS COMPANY · EMPTY", cx + 200, 90, 30, seg(t, .3, 1.4))
        grass_sign(c, cx + 200, 230, 520, a=ap(t, .5) * .7, sub=False)
        q = ap(t, d * .5)
        c.drawRoundRect(skia.Rect.MakeXYWH(1200, 760, 130, 160), 50, 50, fill("#3b4150", q)); c.drawRoundRect(skia.Rect.MakeXYWH(1350, 770, 130, 160), 50, 50, fill("#3b4150", q))
        for k in range(2): c.drawRoundRect(skia.Rect.MakeXYWH(1560 + k * 150, 790, 110, 140), 30, 30, fill("#d9c7a0", q))
        chip(c, "KNEEPADS + GLOVES, IN THE GARDEN", 1450, 700, a=q, size=26, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        panel(c, cx, cy, 1300, 600)
        label(c, "CENTRAL BANK INTERNAL INQUIRY", cx, cy - 220, 30, seg(t, .1, 1.2), BANKC)
        camera(c, cx - 420, cy - 120, .9, live=0)
        layer_tile(c, cx, cy - 20, 220, "radar", "SENSORS")
        text(c, "?", cx + 420, cy + 60, 240, "disp", RED, ap(t, d * .35))
        chip(c, "WHY DID THEY FAIL?", cx - 260, cy + 220, a=ap(t, d * .25), size=30, color=WHITE)
        chip(c, "INSIDE HELP?", cx + 300, cy + 220, a=ap(t, d * .6), size=34, color=RED)
        c.restore()

# ------------------------------------------------------------------ the money
def sc_money(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        heap(c, cx, H - 40, 1300, 520, n=120, bw=90, glow=.6)
        text(c, "NEW PROBLEM", cx, 150, 100, "disp", WHITE, ap(t, d * .3))
        chip(c, "3.5 TONNES OF R$50 NOTES", cx, 270, a=ap(t, d * .55), size=36)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        bank_block(c, 420, 760, 400, 460, a=.8)
        mark(c, 420, 460, 220, seg(t, .3, .9), False)
        text(c, "can't bank it", 420, 860, 44, "serifb", WHITE, ap(t, .5))
        plane_small(c, 1380 + math.sin(t) * 10, 460, 1.6, a=ap(t, d * .3))
        chip(c, "CHARTER A SMALL PLANE?", 1380, 230, a=ap(t, d * .35), size=32)
        text(c, "prosecutors said they tried, before the job", 1380, 700, 34, "serifb", WHITE, ap(t, d * .5))
        stamp(c, "NO FLIGHT", 1380, 830, 56, seg(t, d * .8, d * .8 + .35), rot=-8)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        kw = dict(k=21, ox=1180, oy=560, lon0=-52, lat0=-14)
        brazil(c, **kw)
        fx, fy = B(-38.5, -3.7, **kw)
        pin(c, fx, fy, 1.4, "FORTALEZA", ap(t, .2), color=GOLD, below=False)
        dests = [(-46.6, -23.5), (-43.9, -19.9), (-40.0, -5.5), (-47.9, -15.8), (-35.2, -8.0)]
        for k, (lo, la) in enumerate(dests):
            tx, ty = B(lo, la, **kw)
            dashed(c, arc_pts((fx, fy), (tx, ty), 60), seg(t, .5 + k * .3, 1.6 + k * .3), color=GOLD, w=4)
        sx, sy = B(-46.6, -23.5, **kw)
        pin(c, sx, sy, 1.2, "SÃO PAULO", ap(t, d * .3), color=WHITE)
        for k in range(3): sack(c, 280 + k * 120, 560, .9, color="#d8c48a", a=ap(t, d * .3))
        chip(c, "HIDDEN IN GRAIN SACKS", 400, 680, a=ap(t, d * .35), size=28)
        chip(c, "SPENT FAST, IN CASH", 400, 800, a=ap(t, d * .65), size=28, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(-50, H - 120, W + 50, H + 50), fill("#14161c"))
        storefront(c, cx, H - 120, w=1100, h=600, sign="CAR DEALERSHIP", sub="FORTALEZA", lit=.5)
        for k in range(3): car(c, cx - 520 + k * 520, H - 110, .75, lights=0, color=["#d9dbe0", "#8a1f1a", "#20242c"][k], a=ap(t, .2 + k * .2))
        rnd = random.Random(5)
        for i in range(int(24 * seg(t, d * .4, d * .9))):
            note50(c, rnd.choice((rnd.uniform(120, 360), rnd.uniform(1560, 1800))), rnd.uniform(260, 860) + math.sin(t * 2 + i) * 12, 110, rot=rnd.uniform(-30, 30))
        chip(c, "SEVERAL VEHICLES · PAID IN CASH", cx, 120, a=ap(t, d * .3), size=32)
        c.restore()

# ------------------------------------------------------------------ the truck
def highway(c, W, H, t, a=1.0):
    c.drawRect(skia.Rect.MakeLTRB(-50, -50, W + 50, H + 50), fill("#0e1018", a))
    for i in range(16): tree(c, -60 + i * 135, H * .62, .9, a, "#141821", t, seed=i + 20)
    c.drawRect(skia.Rect.MakeLTRB(-50, H * .62, W + 50, H + 50), fill("#16181e", a))
    for i in range(10): c.drawRect(skia.Rect.MakeXYWH(i * 220 - 40, H * .86, 110, 8), fill("#d8cdb4", .5 * a))

def sc_truck(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        highway(c, W, H, t)
        q = seg(t, 0, d * .5)
        carrier(c, lerp(-700, cx - 140, eo(q)), H * .82, .85, lights=1)
        police_lights(c, cx + 420, H * .66, 1.3, a=ap(t, d * .45), t=t)
        car(c, cx + 450, H * .82, .6, color="#20242c", a=ap(t, d * .45))
        label(c, "4 DAYS LATER · MINAS GERAIS", cx, 70, 26, seg(t, .1, 1.2))
        chip(c, "NEARLY 2,000 KM SOUTH", cx - 300, 180, a=ap(t, d * .3), size=28, color=WHITE)
        chip(c, "POLICE WERE TIPPED OFF", cx + 300, 250, a=ap(t, d * .75), size=28, color=POL)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        highway(c, W, H, t)
        carrier(c, cx - 140, H * .82, .85, glow=1, lights=.4)
        police_lights(c, cx + 420, H * .66, 1.3, t=t)
        car(c, cx + 450, H * .82, .6, color="#20242c")
        text(c, "11 VEHICLES", cx, 180, 110, "disp", GOLD, ap(t, .2))
        chip(c, "FROM THE FORTALEZA DEALERSHIP", cx, 300, a=ap(t, d * .45), size=30, color=WHITE)
        c.drawCircle(cx, cy + 100, 100, fill("#000000", 0))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(-50, -50, W + 50, H + 50), fill("#14161c"))
        items = (("SEATS", cx - 400), ("BODYWORK", cx), ("SPARE TYRES", cx + 400))
        for k, (s, x) in enumerate(items):
            q = ap(t, .3 + k * d * .18)
            panel(c, x, 430, 370, 380, a=q)
            if k == 0:
                c.drawRoundRect(skia.Rect.MakeXYWH(x - 120, 300, 240, 260), 40, 40, fill("#5a2a20", q))
            elif k == 1:
                c.drawRect(skia.Rect.MakeXYWH(x - 170, 320, 340, 220), fill("#c9ccd2", q)); c.drawRect(skia.Rect.MakeXYWH(x - 150, 340, 300, 180), fill("#20242c", q))
            else:
                c.drawCircle(x, 430, 140, fill("#0b0c10", q)); c.drawCircle(x, 430, 70, fill("#2a2d35", q))
            for j in range(4): bundle(c, x - 60 + (j % 2) * 120, 390 + (j // 2) * 80, 110, a=q * seg(t, .6 + k * d * .18, 1.2 + k * d * .18))
            chip(c, s, x, 670, a=q, size=28, color=WHITE)
        chip(c, "STILL IN CENTRAL BANK WRAPPERS", cx, 980, a=ap(t, d * .78), size=32, color=RED)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        heap(c, cx, H - 60, 900, 300, n=45, bw=80, glow=.5)
        panel(c, cx, 300, 900, 200)
        counter(c, 2500000 * eo(seg(t, .2, d * .6)), cx, 340, 110)
        chip(c, "BY ONE COUNT", cx, 470, a=ap(t, d * .4), size=26, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        for k, (lab, x) in enumerate((("DEALER", cx - 500), ("DEALER", cx - 240), ("TRUCK OWNER", cx + 60))):
            q = ap(t, .2 + k * d * .15)
            mugshot(c, x, 380, 230, rot=(-3, 2, -2)[k], a=q, plate=lab)
        chip(c, "2 BROTHERS · ARRESTED", cx - 370, 620, a=ap(t, d * .3), size=26, color=WHITE)
        q = ap(t, d * .55)
        for k, (rel, x) in enumerate((("BROTHER", cx + 360), ("COUSIN", cx + 560))):
            person(c, x, 940, 300, rim=GANG, a=q)
            dashed(c, [(cx + 60, 540), (cx + 60, 660), (x, 660), (x, 700)], seg(t, d * .55, d * .8), color=GANG, w=4)
            chip(c, rel, x, 610, a=ap(t, d * .7 + k * .2), size=24, color=GANG)
        stamp(c, "FAMILY", cx + 460, 220, 60, seg(t, d * .82, d * .82 + .35), rot=-8)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        grass_sign(c, cx - 450, cy - 40, 600, sub=False)
        mark(c, cx - 450, cy + 160, 120, seg(t, .3, .9), True)
        text(c, "THE COVER: PERFECT", cx - 450, cy + 330, 40, "sansb", GOLD, ap(t, .4), spacing=3)
        heap(c, cx + 450, cy + 60, 500, 220, n=30, bw=80)
        mark(c, cx + 450, cy + 160, 120, seg(t, d * .45, d * .85), False)
        text(c, "THE MONEY: NOT", cx + 450, cy + 330, 40, "sansb", RED, ap(t, d * .45), spacing=3)
        c.restore()

# ------------------------------------------------------------------ the hunt
def farm(c, W, H, t, a=1.0):
    c.drawRect(skia.Rect.MakeLTRB(-50, -50, W + 50, H + 50), fill("#1d1a24", a))
    c.drawCircle(W * .78, H * .4, 200, fill("#ff9f5e", .14 * a, 80))
    c.drawRect(skia.Rect.MakeLTRB(-50, H * .7, W + 50, H + 50), fill("#141a12", a))
    for k in range(12): c.drawLine(k * 170, H * .7, k * 170 - 300, H + 50, stroke("#1f2a1a", 6, a))
    for k in range(14): c.drawLine(80 + k * 130, H * .7 - 60, 80 + k * 130, H * .7 + 10, stroke("#5a4a36", 8, a))
    c.drawLine(40, H * .7 - 46, W - 40, H * .7 - 46, stroke("#5a4a36", 5, a)); c.drawLine(40, H * .7 - 20, W - 40, H * .7 - 20, stroke("#5a4a36", 5, a))

def sc_hunt(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(-50, 640, W + 50, H + 50), fill(EARTH))
        for k in range(5): c.drawCircle(cx - 400 + k * 200, 640, 60, fill("#3d2d1f"))
        label(c, "FEDERAL POLICE", cx, 230, 30, seg(t, .1, .9), POL)
        text(c, "OPERATION MOLE", cx, 420, 130, "disp", WHITE, ap(t, .4))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        k = seg(t, d * .45, d * .55)
        def A():
            heap(c, cx, H - 60, 1000, 380, n=80, bw=86, glow=.6)
            panel(c, cx, 220, 1000, 190)
            counter(c, 12500000 * eo(seg(t, .3, d * .35)), cx, 262, 100)
            chip(c, "SEPTEMBER 2005 · A GANG LEADER ARRESTED", cx, 380, a=ap(t, .5), size=28, color=POL)
        def B():
            fy = interior(c, -50, -50, W + 50, H + 50)
            c.drawOval(skia.Rect.MakeXYWH(cx - 320, fy + 20, 640, 170), fill("#050507"))
            for j in range(9): bundle(c, cx - 200 + (j % 3) * 200, fy + 70 + (j // 3) * 30, 120, rot=(j % 3 - 1) * 8)
            chip(c, "MORE CASH · HIDDEN IN A HOLE IN THE FLOOR", cx, 200, a=ap(t, d * .6), size=30, color=GOLD)
        xfade(c, k, A, B)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        figure(c, cx - 420, H + 40, 1.5, hat=False, rim="#5a5f6a", a=.8)
        chip(c, "LUÍS FERNANDO RIBEIRO", cx - 420, 180, a=ap(t, .3), size=30, color=WHITE)
        chip(c, "SUSPECTED OF FINANCING THE DIG", cx - 420, 260, a=ap(t, .6), size=22, color=GOLD)
        for k, (s, colr) in enumerate((("OCTOBER 2005 · KIDNAPPED", WHITE), ("A RANSOM WAS PAID", GOLD), ("FOUND DEAD TWO DAYS LATER", RED), ("POLICE OFFICERS SUSPECTED", POL))):
            item(c, s, cx + 60, 380 + k * 130, 40, t, d * (.1 + k * .2), color=colr)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        farm(c, W, H, t)
        figure(c, cx - 300, H * .7 + 10, 1.4, hat=True, rim=GANG)
        chip(c, "“ALEMÃO”", cx - 300, 200, a=ap(t, .3), size=40, color=GANG)
        chip(c, "LEADER ON THE GROUND (POLICE)", cx - 300, 290, a=ap(t, .6), size=24, color=WHITE)
        id_card(c, cx + 450, 400, 480, rot=4, title="FARMER", name="FALSE NAME", sub="", a=ap(t, d * .45))
        stamp(c, "ARRESTED 2008", cx + 450, 700, 60, seg(t, d * .25, d * .25 + .35), rot=-6)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        mugshot(c, cx - 380, cy + 20, 420, rot=-3, plate="2009")
        chip(c, "MOISÉS TEIXEIRA DA SILVA", cx + 380, 300, a=ap(t, .3), size=32, color=WHITE)
        chip(c, "THE TUNNEL'S MAIN DESIGNER (POLICE)", cx + 380, 400, a=ap(t, d * .3), size=24)
        text(c, "nickname:", cx + 380, 620, 44, "serifb", WHITE, ap(t, d * .6))
        text(c, "THE MOLE", cx + 380, 760, 120, "disp", GOLD, ap(t, d * .7))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        prison_escape(c, cx - 420, cy + 60, p=seg(t, .3, d * .4))
        chip(c, "ESCAPED · 2011", cx - 420, 200, a=ap(t, .3), size=32, color=RED)
        c.drawLine(cx + 80, cy + 60, cx + 760, cy + 60, stroke(DIM, 6))
        for k, (yr, s) in enumerate((("2011", "ON THE RUN"), ("DEC 2023", "CAUGHT"))):
            x = cx + 80 + k * 680; q = ap(t, d * (.3 + k * .4))
            c.drawCircle(x, cy + 60, 18, fill(GOLD if k else RED, q))
            text(c, yr, x, cy + 10, 44, "disp", WHITE, q); chip(c, s, x, cy + 150, a=q, size=28, color=GOLD if k else RED)
        text(c, "12 years", cx + 420, cy + 40, 36, "serifb", GOLD, ap(t, d * .6))
        c.restore()

# ------------------------------------------------------------------ the end
def sc_end(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        n, cols, gap = 133, 19, 52; x0 = cx - (cols - 1) * gap / 2
        pr = seg(t, d * .3, d * .7)
        for i in range(n):
            xx = x0 + (i % cols) * gap; yy = 300 + (i // cols) * gap
            q = seg(pr, i / n * .8, i / n * .8 + .2) if i < 119 else 0
            c.drawCircle(xx, yy, 17, fill(RED if q > 0 else WHITE, ap(t, i / n * .8) * (1 - .3 * q)))
        chip(c, "133 CHARGED", cx - 330, 150, a=ap(t, .2), size=34, color=WHITE)
        chip(c, "119 CONVICTED", cx + 330, 150, a=ap(t, d * .4), size=34, color=RED)
        text(c, "for the leaders: sentences of decades", cx, 1000, 40, "serifb", GOLD, ap(t, d * .75))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        label(c, "THE MONEY", cx, 140, 30, seg(t, .1, 1.0))
        bar(c, cx - 700, 330, 1400, 80, 1, DIM)
        bar(c, cx - 700, 330, 1400, 80, .365 * eo(seg(t, d * .3, d * .6)), GOLD)
        text(c, "R$ 164.7 MILLION STOLEN", cx - 700, 300, 34, "sansb", WHITE, ap(t, .3), align="l")
        text(c, "ABOUT R$ 60 MILLION BACK", cx - 700, 480, 34, "sansb", GOLD, ap(t, d * .45), align="l")
        chip(c, "BY ONE COUNT", cx - 450, 560, a=ap(t, d * .5), size=24, color=WHITE)
        text(c, "NEVER FOUND", cx + 420, 640, 110, "disp", RED, ap(t, d * .78))
        heap(c, cx + 420, H - 40, 700, 220, n=40, bw=80, a=.5 * ap(t, d * .6))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        section(ctx, t, p=1, labels=0, fill_=eo(seg(t, .3, d * .7)), cars=1)
        chip(c, "FILLED WITH CONCRETE", 960, 1000, a=ap(t, d * .3), size=32)
        chip(c, "THE HOUSE STILL STANDS", SHX, 120, a=ap(t, d * .65), size=28, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        for k, s in enumerate(("3 MONTHS", "78 METRES", "3.5 TONNES")):
            chip(c, s, cx - 560 + k * 560, 130, a=ap(t, k * d * .1), size=40, color=WHITE)
        turf(c, cx - 520, cx + 520, cy + 210, h=36, t=t)
        grass_sign(c, cx, cy + 30, 800, a=ap(t, d * .35), glow=ap(t, d * .5))
        panel(c, cx, cy + 400, 600, 130, a=ap(t, d * .65))
        text(c, "CUSTOMERS: 0", cx, cy + 425, 60, "disp", RED, ap(t, d * .7))
        text(c, "It never needed one.", cx, 300, 50, "serifb", GOLD, ap(t, d * .88))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        rnd = random.Random(14)
        for i in range(40):
            f = (t * .08 + rnd.random()) % 1
            note50(c, rnd.uniform(0, W), lerp(H + 60, -80, f), rnd.uniform(70, 130), rot=rnd.uniform(-40, 40) + t * 10, a=.5 * (1 - f))
        text(c, "MORE THAN R$100 MILLION", cx, cy - 20, 100, "disp", GOLD, ap(t, .2))
        text(c, "still missing", cx, cy + 90, 60, "serifb", WHITE, ap(t, .8))
        c.restore()

def sc_outro(ctx):
    c, cx, cy, t = ctx.c, ctx.cx, ctx.cy, ctx.t
    stamp(c, "CASE CLOSED", cx, cy - 110, 150, seg(t, .15, .45), rot=-5)
    label(c, "CASE CLOSED FILES", cx, cy + 110, 30, seg(t, .6, 1.4), GOLD)
    text(c, "New case every week. Subscribe so you don't miss it.", cx, cy + 210, 40, "serif", WHITE, ap(t, 1.1))

SCENES = {k[3:]: v for k, v in list(globals().items()) if k.startswith("sc_") and callable(v)}
HITS = [("cold", 2, 0, .82), ("cold", 3, 0, .74), ("shop", 4, 0, .1), ("crew", 0, 0, .14), ("crew", 2, 0, .74), ("dig", 3, 0, .77),
        ("grass", 4, 0, .37), ("problem", 3, 0, .47), ("night", 1, 0, .2), ("night", 6, 0, .32), ("money", 1, 0, .82),
        ("truck", 4, 0, .84), ("hunt", 3, 0, .27), ("outro", -1, .15, 0)]
SHORT_HITS = []
WARM = {}

THUMB_WORDS = [(["UNDER", "THE BANK."], 150), (["3.5 TONNES", "OF CASH"], 120), (["NOBODY", "LOOKED DOWN"], 120)]
def thumbnail(c, W, H, word):
    word, size = word
    c.drawPaint(fill("#0b0c10"))
    gy = H * .34
    sky = skia.GradientShader.MakeLinear(points=[(0, 0), (0, gy)], colors=[col("#1a2030"), col("#2a2a36")])
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W, gy), skia.Paint(Shader=sky))
    bank_block(c, W * .82, gy, 340, 260, lit=.35)
    c.drawRect(skia.Rect.MakeLTRB(0, gy, W, H), fill(EARTH))
    rnd = random.Random(3)
    for i in range(300): c.drawCircle(rnd.uniform(0, W), rnd.uniform(gy + 10, H), rnd.uniform(1, 3), fill("#3d2d1f"))
    turf(c, 0, W * .6, gy - 4, h=26)
    ty0, ty1 = H * .7, H * .86
    c.drawRect(skia.Rect.MakeLTRB(W * .1, ty0, W * .78, ty1), fill("#050407"))
    for k in range(int(W * .68 / 40)): c.drawLine(W * .1 + k * 40, ty0, W * .1 + k * 40, ty1, stroke(WOODC, 5))
    for k in range(int(W * .68 / 90)): c.drawCircle(W * .1 + 40 + k * 90, ty0 + 8, 18, fill("#ffe2a0", .35, 8)); c.drawCircle(W * .1 + 40 + k * 90, ty0 + 8, 4, fill("#fff3d0"))
    vr = skia.Rect.MakeLTRB(W * .66, gy + 50, W * 1.02, H * .6)
    c.drawRect(vr, fill("#2a2012")); c.drawCircle(W * .84, H * .5, 220, fill("#ffcf7a", .35, 70)); c.drawRect(vr, stroke(GOLD, 6))
    slab(c, W * .64, W * 1.04, H * .6, H * .68)
    c.drawRect(skia.Rect.MakeLTRB(W * .72, H * .6, W * .78, ty1), fill("#050407"))
    c.drawCircle(W * .75, H * .6, 40, fill("#ffcf7a", .5, 16))
    heap(c, W * .85, H * .59, 300, 150, n=40, bw=72, seed=5)
    crawler(c, W * .48, ty1 - 2, .62, rim="#ffb070", lamp=1)
    for i, ln in enumerate(word):
        sz = size
        while tw(ln, "sansb", sz) > 560: sz -= 6
        big_word(c, ln, W * .27, H * .14 + i * size * .95 + sz * .5, sz, "#ffd36b" if i == len(word) - 1 else "#ffffff")


# ---------------- the Short (60-100 s, 9:16) ----------------
from shorts import hook_card, cta_card
def _art(c, cx, cy, t, d):
    q = .9 * eo(seg(t, 0, .8))
    turf(c, cx - 300, cx + 300, cy + 330, a=q, h=30, t=t)
    heap(c, cx, cy + 300, 420, 160, n=30, bw=70, a=q, glow=.4)
SCENES["hook_a"] = hook_card(["3.5 TONNES OF CASH.", "ONE TUNNEL.", "A FAKE GRASS SHOP."], stamp_text="FORTALEZA 2005", prop=_art, rim=GANG)
SCENES["cta_a"] = cta_card("CASE 009 · FORTALEZA", "FULL CASE")
SHORT_HITS += [("hook_a", -1, .15, .62)]
SHORT_VIEW = {}

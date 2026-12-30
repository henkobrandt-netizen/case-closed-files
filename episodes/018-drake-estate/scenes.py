from lib import *

HZ = GOLD             # Oscar Hartzell
INS = "#7fa7d9"       # postal inspector / the law (blue)
BRIT = "#9aa3b5"      # British officials (grey)
FOL = "#c9b38a"       # the followers (wheat)
COIN = "#e8c25a"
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

def man(c, x, y, s, a=1.0, rim=BRIT, tie=True, glasses=False, beard=False):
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

def hatman(c, x, y, s, a=1.0, rim=BRIT, color="#07080b", wide_brim=False):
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

def general(c, x, y, s, a=1.0, rim=BRIT, color="#07080b"):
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

def mix(h1, h2, f):
    f = clamp(f); a_ = [int(h1[i:i + 2], 16) for i in (1, 3, 5)]; b_ = [int(h2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(int(lerp(x, y, f)) for x, y in zip(a_, b_))

def telegram(c, x, y, w, rot=0, a=1.0, lines=(), p=1.0, head="TELEGRAM"):
    h = w * .62; card(c, x, y, w, h, rot=rot, a=a, color="#e9dcb4", r=3)
    text(c, head, w / 2, h * .16, w * .06, "serifb", "#2a2216", a, spacing=w * .01)
    c.drawLine(w * .08, h * .22, w * .92, h * .22, stroke("#5a4320", 2, a))
    for i, l in enumerate(lines):
        typed(c, l, w * .08, h * (.38 + i * .14), w * .042, clamp(p * len(lines) - i), "type", "#1d1a14", a)
    text(c, "RECONSTRUCTION", w * .06, h - w * .025, max(10, w * .022), "sansb", "#8c7d60", a, align="l", spacing=2)
    c.restore()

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

def signpost(c, x, base, w, a=1.0, lines=("NOTICE",), p=1.0):
    c.drawRect(skia.Rect.MakeXYWH(x - 12, base - 420, 24, 420), fill("#5a3a22", a))
    card(c, x, base - 470, w, w * .6, rot=-3, a=a, color="#cdb88a", r=2)
    for i, l in enumerate(lines): typed(c, l, w * .08, w * (.14 + i * .1), w * .055, clamp(p * len(lines) - i), "type", "#1d1a14", a)
    text(c, "RECONSTRUCTION", w * .06, w * .6 - w * .025, max(10, w * .025), "sansb", "#6c5d40", a, align="l", spacing=2)
    c.restore()

def bars(c, x0, y0, w, h, a=1.0, n=7, color="#2a2e3a"):
    for i in range(n): c.drawRect(skia.Rect.MakeXYWH(x0 + (i + .5) * w / n - 12, y0, 24, h), fill(color, a))
    c.drawRect(skia.Rect.MakeXYWH(x0, y0 + h * .2, w, 18), fill(color, a)); c.drawRect(skia.Rect.MakeXYWH(x0, y0 + h * .8, w, 18), fill(color, a))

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


# ------------------------------------------------------------------ new for 018 (reusable)
def R(x, y, w, h): return skia.Rect.MakeXYWH(x, y, w, h)

def coin(c, x, y, r, a=1.0, sym=""):
    if a <= 0: return
    c.drawCircle(x, y + r * .12, r, fill("#8a6a24", a)); c.drawCircle(x, y, r, fill(COIN, a))
    c.drawCircle(x, y, r * .78, stroke("#a8842e", max(1, r * .08), a))
    if sym: text(c, sym, x, y + r * .36, r, "disp", "#7a5a1a", a)

def coins_heap(c, cx, base, w, n, a=1.0, seed=2, p=1.0):
    rnd = random.Random(seed)
    for i in range(n):
        if i / n > p: break
        f = rnd.random(); x = cx + (f - .5) * w * (1 - .6 * (i / n)); y = base - (i / n) * w * .32 - rnd.uniform(0, 14)
        coin(c, x, y, w * .045 * rnd.uniform(.8, 1.15), a)

def chest(c, x, base, w, a=1.0, open_=0.0, glow=0.0, empty=False, t=0.0, label_=None):
    """Iron-banded treasure chest; (x, base) = bottom centre. open_ lifts the lid; empty shows dust, not gold."""
    if a <= 0: return
    h = w * .5; top = base - h
    if glow > 0: c.drawCircle(x, top, w * .75, fill("#ffcf7a", .28 * glow * a, w * .3))
    if open_ > 0:
        o2 = eo(open_); ph = h * .62 * o2
        c.drawRoundRect(R(x - w / 2 + 6, top - ph, w - 12, ph + 10), 10, 10, fill("#2e1c10", a))
        c.drawRoundRect(R(x - w / 2 + 6, top - ph, w - 12, ph + 10), 10, 10, stroke("#8a7a5a", 5, a * o2))
        for bx in (x - w * .38, x + w * .33): c.drawRect(R(bx, top - ph, w * .05, ph), fill("#6a5a3a", a * o2))
        c.drawRect(R(x - w / 2 + 10, top - 6, w - 20, 30), fill("#1a0f08", a))
        if not empty:
            coins_heap(c, x, top + 20, w * .9, 34, a=a * clamp(open_ * 2), seed=4)
            for k in range(4): sparkle(c, x - w * .3 + k * w * .2, top - 30 - (k % 2) * 30, 18 * (.6 + .4 * math.sin(t * 3 + k)), a * open_)
        else:
            rnd = random.Random(5)
            for k in range(14): c.drawCircle(x + rnd.uniform(-w * .35, w * .35), top - rnd.uniform(0, 80) - open_ * 40, rnd.uniform(3, 8), fill("#b9ad96", .25 * a * open_))
    c.drawRoundRect(R(x - w / 2, top, w, h), 10, 10, fill("#4a2e1a", a))
    for k in range(5): c.drawLine(x - w / 2 + 14, top + 26 + k * h * .18, x + w / 2 - 14, top + 26 + k * h * .18, stroke("#3a2214", 4, a))
    for bx in (x - w * .38, x + w * .33): c.drawRect(R(bx, top, w * .05, h), fill("#8a7a5a", a))
    c.drawRect(R(x - w / 2, top, w, w * .03), fill("#8a7a5a", a))
    c.drawRoundRect(R(x - w * .05, top + h * .12, w * .1, h * .22), 6, 6, fill(GOLD, a)); c.drawCircle(x, top + h * .2, w * .012, fill("#1a0f08", a))
    if label_: text(c, label_, x, top + h * .62, w * .055, "sansb", "#e8d8b0", a * .9, spacing=3)
    lh = h * .38; o = eo(open_)
    if o < 1:
        P = skia.Path(); yy = top - o * lh * .6
        P.moveTo(x - w / 2, yy); P.lineTo(x - w / 2, yy - lh * .5); P.quadTo(x, yy - lh * 1.5, x + w / 2, yy - lh * .5); P.lineTo(x + w / 2, yy); P.close()
        c.drawPath(P, fill("#5a3820", a * (1 - o))); c.drawPath(P, stroke("#2a180c", 4, a * (1 - o)))
        for bx in (x - w * .38, x + w * .33): c.drawRect(R(bx, yy - lh * 1.05, w * .05, lh * 1.05), fill("#8a7a5a", a * (1 - o)))

def crown(c, x, y, s, a=1.0, color=GOLD):
    if a <= 0: return
    P = skia.Path(); P.moveTo(x - s, y); P.lineTo(x - s * 1.05, y - s * .9); P.lineTo(x - s * .5, y - s * .45); P.lineTo(x, y - s * 1.1)
    P.lineTo(x + s * .5, y - s * .45); P.lineTo(x + s * 1.05, y - s * .9); P.lineTo(x + s, y); P.close()
    c.drawPath(P, fill(color, .3 * a, s * .2)); c.drawPath(P, fill(color, a)); c.drawRect(R(x - s, y - s * .05, s * 2, s * .22), fill(color, a))
    for k, kx in enumerate((-1.05, 0, 1.05)): c.drawCircle(x + s * kx, y - s * (1.1 if k == 1 else .9), s * .12, fill(RED if k == 1 else WHITE, a))

def curve(c, x0, y0, w, h, p, a=1.0, lab0="1596", lab1="1930", color=GOLD, k=5.0, head=True, axes=True):
    """Compound-interest curve: flat for centuries, then straight up. (x0, y0) = bottom left."""
    if a <= 0: return
    if axes:
        c.drawLine(x0, y0, x0 + w, y0, stroke("#5a6278", 3, a)); c.drawLine(x0, y0, x0, y0 - h, stroke("#5a6278", 3, a))
        text(c, lab0, x0, y0 + 46, 30, "sansb", DIM, a); text(c, lab1, x0 + w, y0 + 46, 30, "sansb", DIM, a)
    P = skia.Path(); n = 80; last = (x0, y0)
    for i in range(n + 1):
        f = i / n * clamp(p); yv = (math.exp(k * f) - 1) / (math.exp(k) - 1)
        last = (x0 + f * w, y0 - yv * h)
        P.moveTo(*last) if i == 0 else P.lineTo(*last)
    c.drawPath(P, stroke(color, 9, a * .3, blur=10)); c.drawPath(P, stroke(color, 6, a))
    if head and p > 0: c.drawCircle(last[0], last[1], 12, fill(color, a)); c.drawCircle(last[0], last[1], 30, fill(color, .25 * a, 10))
    return last

def mailbag(c, x, base, s, a=1.0, lab="U.S. MAIL", bulge=0.0):
    if a <= 0: return
    w = 260 * s * (1 + .08 * bulge); h = 320 * s
    P = skia.Path(); P.moveTo(x - w * .32, base - h * .82); P.cubicTo(x - w * .7, base - h * .5, x - w * .6, base, x, base)
    P.cubicTo(x + w * .6, base, x + w * .7, base - h * .5, x + w * .32, base - h * .82); P.close()
    c.drawPath(P, fill("#7a6a4a", a)); c.drawPath(P, stroke("#4a3e2a", 4, a))
    c.drawRect(R(x - w * .2, base - h * .92, w * .4, h * .1), fill("#4a3e2a", a))
    T = skia.Path(); T.moveTo(x - w * .15, base - h * .92); T.lineTo(x - w * .05, base - h * 1.02); T.lineTo(x + w * .05, base - h * .92); c.drawPath(T, stroke("#4a3e2a", 6 * s, a))
    if lab: text(c, lab, x, base - h * .38, 40 * s, "sansb", "#efe2c0", a, spacing=4 * s)

def fly_envs(c, t, A, B, n=6, a=1.0, lift=200, w=110, speed=.5, seed=1):
    """Envelopes flying in a loop along an arc from A to B."""
    pts = arc_pts(A, B, lift)
    for k in range(n):
        f = (t * speed + k / n) % 1; q = f * (len(pts) - 1); i = int(q); fr = q - i
        p0 = pts[i]; p1 = pts[min(i + 1, len(pts) - 1)]
        x = lerp(p0[0], p1[0], fr); y = lerp(p0[1], p1[1], fr)
        envelope(c, x, y, w, rot=math.sin(f * 7 + k) * 10, a=a * min(1, f * 6, (1 - f) * 6))

def town_map(c, cx, cy, w, p, a=1.0, hi=None, t=0.0, seed=3):
    """Abstract Midwest: a field of towns lighting up one by one, linked back to a home pin."""
    h = w * .52; panel(c, cx, cy, w, h, a)
    for k in range(7): c.drawLine(cx - w / 2 + 30, cy - h / 2 + 40 + k * (h - 80) / 6, cx + w / 2 - 30, cy - h / 2 + 40 + k * (h - 80) / 6, stroke("#1c2130", 2, a))
    for k in range(11): c.drawLine(cx - w / 2 + 40 + k * (w - 80) / 10, cy - h / 2 + 30, cx - w / 2 + 40 + k * (w - 80) / 10, cy + h / 2 - 30, stroke("#1c2130", 2, a))
    rnd = random.Random(seed); home = (cx - w * .12, cy + h * .02)
    pts = [(cx + rnd.uniform(-.44, .44) * w, cy + rnd.uniform(-.4, .4) * h) for _ in range(34)]
    pts.sort(key=lambda q: math.dist(q, home))
    for i, q in enumerate(pts):
        e = seg(p, i / len(pts) * .85, i / len(pts) * .85 + .15)
        if e <= 0: continue
        dashed(c, [home, q], e, color=GOLD, w=2, dash=12, a=a * .45)
        c.drawCircle(q[0], q[1], 9 * e, fill(FOL, a)); c.drawCircle(q[0], q[1], 22 * e, fill(FOL, .18 * a))
    c.drawCircle(home[0], home[1], 14, fill(GOLD, a)); label(c, "IOWA", home[0], home[1] + 50, 22, 1, GOLD, a, rule=False)
    if hi:
        q = min(pts, key=lambda z: math.dist(z, (cx + w * .2, cy + h * .18))); e = hi
        c.drawCircle(q[0], q[1], 40 + 6 * math.sin(t * 4), stroke(RED, 5, a * e))
        label(c, "QUINCY, ILL.", q[0], q[1] + 80, 24, e, WHITE, a, rule=False)

def glass(c, x, y, s, a=1.0, t=0.0):
    P = skia.Path(); P.moveTo(x - 40 * s, y - 120 * s); P.lineTo(x + 40 * s, y - 120 * s); P.lineTo(x + 6 * s, y - 60 * s); P.lineTo(x - 6 * s, y - 60 * s); P.close()
    c.drawPath(P, fill("#e8d28a", .55 * a)); c.drawPath(P, stroke("#f4efe4", 3 * s, a * .8))
    c.drawLine(x, y - 60 * s, x, y - 8 * s, stroke("#f4efe4", 4 * s, a * .8)); c.drawLine(x - 26 * s, y, x + 26 * s, y, stroke("#f4efe4", 4 * s, a * .8))
    for k in range(4):
        f = (t * .6 + k / 4) % 1; c.drawCircle(x - 14 * s + k * 9 * s, y - 70 * s - f * 44 * s, 3 * s, fill(WHITE, a * (1 - f)))

def string_lights(c, W, y, a=1.0, t=0.0):
    for row in range(2):
        P = skia.Path(); yy = y + row * 70; P.moveTo(-20, yy); P.quadTo(W / 4, yy + 90, W / 2, yy); P.quadTo(W * .75, yy + 90, W + 20, yy)
        c.drawPath(P, stroke("#2a2e3a", 3, a))
        for k in range(24):
            f = k / 23; xx = f * W; yb = yy + math.sin((f * 2 % 1) * math.pi) * 45 + 10
            on = .6 + .4 * math.sin(t * 2 + k * 1.3)
            c.drawCircle(xx, yb, 9, fill("#ffcf7a", a * on)); c.drawCircle(xx, yb, 26, fill("#ffcf7a", .15 * a * on, 10))

def capitol(c, cx, base, w=1000, a=1.0, lit=.4, name="STATEHOUSE"):
    """Domed statehouse (generic)."""
    h = w * .3
    c.drawRect(R(cx - w / 2, base - h, w, h), fill("#232838", a))
    for k in range(10): c.drawRect(R(cx - w / 2 + 40 + k * (w - 80) / 10, base - h + 40, 22, h - 70), fill("#323848", a))
    c.drawRect(R(cx - w * .18, base - h - w * .12, w * .36, w * .12), fill("#2a3040", a))
    c.drawArc(skia.Rect.MakeLTRB(cx - w * .16, base - h - w * .32, cx + w * .16, base - h - w * .04), 180, 180, True, fill("#2e3445", a))
    c.drawArc(skia.Rect.MakeLTRB(cx - w * .16, base - h - w * .32, cx + w * .16, base - h - w * .04), 180, 180, False, stroke(GOLD, 3, a * .6))
    c.drawRect(R(cx - 8, base - h - w * .36, 16, w * .06), fill("#2e3445", a))
    text(c, name, cx, base - h + 28, w * .028, "serifb", GOLD, a, spacing=3)
    c.drawRect(R(cx - w * .06, base - h * .5, w * .12, h * .5), fill("#ffcf7a", a * lit))

def protest(c, cx, base, n=9, a=1.0, t=0.0, signs=("OUR MONEY", "HANDS OFF", "OUR CHOICE")):
    rnd = random.Random(9)
    for i in range(n):
        x = cx + (i - (n - 1) / 2) * 150 + rnd.uniform(-20, 20)
        person(c, x, base + rnd.uniform(0, 20), 300 * rnd.uniform(.9, 1.05), a=a, rim=FOL, arms=.9 if i % 3 == 0 else 0)
        if i % 3 == 0:
            sy = base - 400 + math.sin(t * 3 + i) * 8
            c.drawLine(x + 40, sy + 60, x + 40, base - 190, stroke("#6b4a2b", 6, a))
            c.drawRect(R(x - 70, sy - 30, 220, 90), fill(PAPER, a)); text(c, signs[(i // 3) % len(signs)], x + 40, sy + 26, 26, "sansb", INK, a)

def calendar_q(c, x, y, w, a=1.0, t=0.0, head="PAYOUT DAY"):
    h = w * 1.05
    c.drawRoundRect(R(x - w / 2, y - h / 2, w, h), 14, 14, fill(PAPER, a))
    c.drawRoundRect(R(x - w / 2, y - h / 2, w, h * .22), 14, 14, fill(RED, a)); c.drawRect(R(x - w / 2, y - h / 2 + h * .12, w, h * .1), fill(RED, a))
    text(c, head, x, y - h / 2 + h * .15, w * .1, "sansb", WHITE, a, spacing=3)
    text(c, "?", x, y + h * .3, w * .6, "disp", INK, a * (.8 + .2 * math.sin(t * 3)))
    for k in (-1, 1): c.drawCircle(x + k * w * .3, y - h / 2, w * .04, fill("#5a6278", a))

def ruff_man(c, x, y, s, a=1.0, rim=GOLD):
    """Elizabethan bust: pointed beard and a ruff collar (silhouette)."""
    if a <= 0: return
    figure(c, x, y, s, a=a, hat=False, rim=rim)
    c.save(); c.translate(x, y); c.scale(s, s)
    for k in range(14):
        an = k / 14 * 2 * math.pi; c.drawCircle(math.cos(an) * 70, -170 + math.sin(an) * 18, 22, fill("#e9e1cc", a * .9))
    c.drawOval(skia.Rect.MakeLTRB(-60, -190, 60, -150), fill("#d8cfb8", a))
    B = skia.Path(); B.moveTo(-30, -200); B.lineTo(0, -160); B.lineTo(30, -200); B.close(); c.drawPath(B, fill("#07080b", a))
    c.restore()

def laptop(c, cx, cy, w, a=1.0, lines=(), p=1.0, head="INBOX"):
    h = w * .6
    c.drawRoundRect(R(cx - w / 2, cy - h / 2, w, h), 18, 18, fill("#1a1d26", a)); c.drawRoundRect(R(cx - w / 2 + 22, cy - h / 2 + 22, w - 44, h - 44), 8, 8, fill("#eef0f4", a))
    P = skia.Path(); P.moveTo(cx - w * .58, cy + h / 2 + 40); P.lineTo(cx + w * .58, cy + h / 2 + 40); P.lineTo(cx + w / 2, cy + h / 2); P.lineTo(cx - w / 2, cy + h / 2); P.close()
    c.drawPath(P, fill("#2a2e3a", a))
    text(c, head, cx - w / 2 + 50, cy - h / 2 + 70, w * .03, "sansb", "#5a6278", a, align="l", spacing=3)
    c.drawLine(cx - w / 2 + 40, cy - h / 2 + 92, cx + w / 2 - 40, cy - h / 2 + 92, stroke("#c9ced8", 2, a))
    for i, l in enumerate(lines):
        q = clamp(p * len(lines) - i)
        if q <= 0: continue
        yy = cy - h / 2 + 150 + i * h * .16
        if i == 0: c.drawRect(R(cx - w / 2 + 40, yy - w * .035, w - 80, w * .05), fill("#ffe6a0", a * q))
        typed(c, l, cx - w / 2 + 60, yy, w * (.034 if i == 0 else .03), q, "sansb" if i == 0 else "sans", "#1d1a14", a)
    text(c, "ILLUSTRATION", cx + w / 2 - 50, cy + h / 2 - 34, 14, "sansb", "#8c95a8", a, align="r", spacing=3)

def express_crate(c, x, base, w, a=1.0, open_=0.0):
    h = w * .62
    if open_ > 0:
        for k in range(6): banknote(c, x - w * .3 + k * w * .12, base - h - 10 - (k % 2) * 16, w * .28, rot=(k - 3) * 7, a=a * open_, txt="$")
    c.drawRect(R(x - w / 2, base - h, w, h), fill("#6b4a2b", a))
    for k in range(4): c.drawLine(x - w / 2, base - h + (k + .5) * h / 4, x + w / 2, base - h + (k + .5) * h / 4, stroke("#4a3220", 4, a))
    c.drawLine(x - w / 2, base - h, x + w / 2, base, stroke("#4a3220", 8, a))
    c.drawRect(R(x - w * .3, base - h * .64, w * .6, h * .26), fill(PAPER, a)); text(c, "EXPRESS", x, base - h * .45, w * .075, "sansb", INK, a, spacing=4)

def newsletter(c, x, y, w, rot=0, a=1.0, lines=(), p=1.0, issue="BULLETIN"):
    doc(c, x, y, w, rot=rot, a=a, head="DRAKE ESTATE " + issue, lines=lines, p=p, sig=0, hsize=.062, lsize=.045)

def globe(c, cx, cy, r, a=1.0, t=0.0, p=1.0):
    c.drawCircle(cx, cy, r, fill("#14203a", a)); c.drawCircle(cx, cy, r, stroke("#3a4a6a", 4, a))
    for k in range(1, 6): c.drawOval(skia.Rect.MakeLTRB(cx - r * k / 6, cy - r, cx + r * k / 6, cy + r), stroke("#26344f", 2, a))
    for k in range(1, 4):
        yy = r * k / 4; ww = math.sqrt(max(0, r * r - yy * yy))
        for sg in (-1, 1): c.drawLine(cx - ww, cy + sg * yy, cx + ww, cy + sg * yy, stroke("#26344f", 2, a))
    rnd = random.Random(4)
    for _ in range(7):
        bx = cx + rnd.uniform(-.6, .6) * r; by = cy + rnd.uniform(-.6, .6) * r
        c.drawOval(skia.Rect.MakeXYWH(bx - r * .12, by - r * .08, r * rnd.uniform(.18, .34), r * rnd.uniform(.12, .22)), fill("#2b3a55", a))
    pts = [(cx + math.cos(f * 2 * math.pi - math.pi / 2) * r * 1.22, cy + math.sin(f * 2 * math.pi - math.pi / 2) * r * .55) for f in [i / 60 for i in range(61)]]
    return dashed(c, pts, p, color=GOLD, w=5, a=a)

def stock_line(c, x0, y0, w, h, p, a=1.0, color=RED):
    rnd = random.Random(6); P = skia.Path(); n = 40; last = (x0, y0 - h)
    for i in range(n + 1):
        f = i / n * clamp(p); v = (1 - f ** 1.6) * (.9 + .1 * math.sin(i * 1.7)) + rnd.uniform(-.03, .03)
        last = (x0 + f * w, y0 - h * max(0.04, v)); P.moveTo(*last) if i == 0 else P.lineTo(*last)
    c.drawLine(x0, y0, x0 + w, y0, stroke("#5a6278", 3, a)); c.drawPath(P, stroke(color, 6, a))
    return last

def courtroom(c, W, H, a=1.0, lab="UNITED STATES DISTRICT COURT", base=640):
    c.drawRect(R(0, 0, W, H), fill("#120d0a", a))
    for k in range(9): c.drawRect(R(k * W / 8 - 30, 0, 60, base), fill("#1c140e", a))
    bench(c, W / 2, base, w=1500, a=a, lab=lab)
    c.drawRect(R(0, base, W, H - base), fill("#1a120c", a))
    for k in range(3): c.drawRect(R(0, base + 120 + k * 120, W, 26), fill("#2a1c12", a))

# ------------------------------------------------------------------ scenes
def sc_cold(ctx):
    c, W, H, cx, cy, T = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy, ctx.t
    t, a, d = beat(ctx, 0)
    if a > 0:
        courtroom(c, W, H)
        label(c, "FEBRUARY 1936 · CHICAGO", cx, 110, 34, seg(t, .1, 1.0))
        text(c, "A federal courtroom.", cx, 200, 54, "serifb", WHITE, ap(t, d * .25))
        for i in range(41):
            x = cx - 800 + i * 40; gone = i >= 8 and seg(t, d * .45 + (i - 8) * .03, d * .55 + (i - 8) * .03) > 0
            q = seg(t, d * .45 + (i - 8) * .03, d * .55 + (i - 8) * .03) if i >= 8 else 0
            c.drawCircle(x, 860, 14, fill(GOLD if i < 8 else WHITE, ap(t, d * .3) * (1 - .85 * q)))
        counter_text(c, lerp(41, 8, eo(seg(t, d * .45, d * .9))), cx, 980, 70, ap(t, d * .3), fmt="{} DEFENDANTS", color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        courtroom(c, W, H)
        for i in range(8):
            x = cx - 700 + i * 200
            man(c, x, H + 60, 1.0, rim=(HZ if i == 3 else "#2b3044"), glasses=(i == 3), tie=False)
        label(c, "FOR WEEKS, HE HAS SAID NOTHING", cx, 110, 30, seg(t, .1, 1.0))
        chip(c, "AN ELDERLY FARMER FROM IOWA", cx, 230, a=ap(t, d * .3), size=40)
        chip(c, "BROUGHT FROM LEAVENWORTH PRISON", cx, 340, a=ap(t, d * .6), size=34, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        courtroom(c, W, H)
        rise = eo(seg(t, 0, d * .35))
        for i in range(8):
            if i == 3: continue
            man(c, cx - 700 + i * 200, H + 60, 1.0, rim="#2b3044", tie=False, a=.6)
        c.drawCircle(cx - 100, H - 300, 380, fill(GOLD, .12 * rise, 120))
        man(c, cx - 100, H + 60 - 220 * rise, 1.25, rim=HZ, glasses=True, tie=False)
        text(c, "\u201cI am responsible", cx, 170, 76, "serifb", WHITE, ap(t, d * .35))
        text(c, "for the whole deal.\u201d", cx, 270, 76, "serifb", GOLD, ap(t, d * .5))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        c.drawCircle(cx, cy + 160, 520, fill(GOLD, .08, 140))
        coins_heap(c, cx, H - 60, 900, 60, p=seg(t, .2, d))
        text(c, "A PROMISE.", cx, 150, 84, "disp", WHITE, ap(t, .1))
        for k, (s, col_) in enumerate((("PAID BACK", WHITE), ("+ COMPOUND INTEREST", GOLD), ("+ A BONUS", GOLD))):
            chip(c, s, cx, 280 + k * 110, a=ap(t, d * (.2 + k * .22)), size=44, color=col_)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        dots(c, cx - 690, 560, 24 * 12, 24, 0, 0, a=ap(t, .2) * .9, r=9, gap=60)
        c.drawRect(R(0, 0, W, H), fill("#05060a", .45))
        text(c, "He is confessing.", cx, 170, 70, "serifb", WHITE, ap(t, .1))
        text(c, "And still selling.", cx, 270, 70, "serifb", GOLD, ap(t, d * .2))
        panel(c, cx, 650, 760, 300, ap(t, d * .4))
        counter_text(c, lerp(0, 70000, eo(seg(t, d * .45, d * .7))), cx, 640, 170, ap(t, d * .45), fmt="{:,}", color=WHITE)
        label(c, "PEOPLE BELIEVED HIM", cx, 740, 34, seg(t, d * .4, d * .7))
        text(c, "?", cx, 950, 180, "disp", GOLD, ap(t, d * .7) * (.75 + .25 * math.sin(T * 3)))
        c.restore()

def sc_title(ctx):
    c, cx, cy, t = ctx.c, ctx.cx, ctx.cy, ctx.t
    c.drawCircle(cx, cy - 20, 420, fill(GOLD, .05, 120))
    chest(c, cx, cy + 470, 300, a=ap(t, .6) * .8, open_=.7, glow=.8, t=t)
    label(c, "CASE CLOSED FILES  ·  NO. 018", cx, cy - 250, 26, seg(t, .1, .7))
    text(c, "THE FORTUNE", cx, cy - 100 + (1 - ap(t, .2, .6)) * 30, 120, "disp", WHITE, ap(t, .2, .6), spacing=4)
    text(c, "THAT NEVER WAS", cx, cy + 50 + (1 - ap(t, .5, .6)) * 30, 120, "disp", GOLD, ap(t, .5, .6), spacing=4)
    text(c, "Iowa, London and Chicago, 1915 to 1936 · a true story", cx, cy + 150, 34, "serif", WHITE, ap(t, 1.0) * .8)

def plains(c, W, H, hz=760, a=1.0, dusk=.5):
    sh = skia.GradientShader.MakeLinear(points=[(0, 0), (0, hz)], colors=[col("#0d1222", a), col(mix("#1c2338", "#5a3a2a", dusk), a)])
    c.drawRect(R(0, 0, W, hz), skia.Paint(Shader=sh))
    c.drawRect(R(0, hz, W, H - hz), fill("#1a1810", a))
    for k in range(9): c.drawLine(0, hz + 20 + k * k * 6, W, hz + 20 + k * k * 6, stroke("#2a2618", 3, a))

def sc_who(ctx):
    c, W, H, cx, cy, T = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy, ctx.t
    t, a, d = beat(ctx, 0)
    if a > 0:
        plains(c, W, H, hz=780, dusk=.6)
        farm(c, cx + 300, 800, w=700, lit=.7)
        label(c, "ABOUT TWENTY YEARS EARLIER", cx, 120, 34, seg(t, .1, 1.0))
        text(c, "The farm country of Iowa.", cx, 230, 60, "serifb", WHITE, ap(t, d * .3))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        plains(c, W, H, hz=820, dusk=.5); farm(c, cx, 830, w=420, lit=.8, a=.8)
        hatman(c, cx - 420, H + 20, 1.35, rim="#b07a5a"); hatman(c, cx + 420, H + 20, 1.35, rim="#b07a5a")
        label(c, "1915 · BY HIS OWN LATER ACCOUNT", cx, 110, 30, seg(t, .1, 1.0))
        text(c, "Two strangers came to see a widow.", cx, 200, 52, "serifb", WHITE, ap(t, d * .2))
        typed(c, "SUDIE WHITEAKER", cx - 420, 380, 48, seg(t, d * .35, d * .5), "disp", "#e0a882", align="c")
        typed(c, "MILO LEWIS", cx + 420, 380, 48, seg(t, d * .5, d * .65), "disp", "#e0a882", align="c")
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        text(c, "A WONDERFUL OFFER.", cx, 150, 74, "disp", WHITE, ap(t, .1))
        label(c, "GIVE US", cx - 430, 380, 32, seg(t, d * .15, d * .4)); label(c, "GET BACK", cx + 400, 380, 32, seg(t, d * .5, d * .7))
        text(c, "$6,000", cx - 430, 560, 130, "disp", WHITE, ap(t, d * .2))
        counter_text(c, lerp(6000, 6000000, eo(seg(t, d * .45, d * .7))), cx + 400, 560, 130, ap(t, d * .5), fmt="${:,}", color=GOLD)
        dashed(c, [(cx - 180, 520), (cx + 40, 520)], seg(t, d * .35, d * .5), color=GOLD, w=6)
        coins_heap(c, cx + 400, H - 120, 600, 40, p=seg(t, d * .55, d))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        sea(ctx, T, 800); c.drawCircle(W * .82, 230, 60, fill("#f1e6c8", .9)); c.drawCircle(W * .82, 230, 180, fill("#f1e6c8", .08, 60))
        sailship(c, cx, 820, 1.1, t=T)
        label(c, "LOST FOR THREE HUNDRED YEARS: THE FORTUNE OF", cx, 110, 28, seg(t, .1, d * .5))
        typed(c, "SIR FRANCIS DRAKE", cx, 220, 86, seg(t, d * .3, d * .6), "disp", GOLD, align="c")
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        envelope(c, cx, H - 320, 520, rot=-3, seal=True)
        notes_pile(ctx, seg(t, .2, d * .7), cx, H - 360, n=12, w=240)
        text(c, "The widow paid.", cx, 160, 66, "serifb", WHITE, ap(t, .1))
        chip(c, "ABOUT $6,000", cx, 290, a=ap(t, d * .4), size=50)
        label(c, "ACCOUNTS DIFFER ON THE EXACT SUM", cx, 400, 26, seg(t, d * .4, d * .7), WHITE)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        hatman(c, cx + 430, H + 40, 1.7, rim=HZ)
        chip(c, "HER SON · AGE 40 · BROKE", cx - 330, 170, a=ap(t, .1), size=40)
        for k, s in enumerate(("FARMING", "RANCHING", "SELLING LAND", "RAN FOR SHERIFF")):
            item(c, s, cx - 640, 340 + k * 120, 58, t, d * (.2 + k * .17), ok=False)
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        c.drawCircle(cx, cy + 160, 520, fill(GOLD, .12, 140))
        hatman(c, cx, H + 40, 1.8, rim=HZ)
        label(c, "HE WENT LOOKING FOR THE STRANGERS", cx, 110, 30, seg(t, .1, 1.0))
        typed(c, "OSCAR HARTZELL", cx, 250, 110, seg(t, d * .45, d * .8), "disp", GOLD, align="c")
        c.restore()

def sc_drake(ctx):
    c, W, H, cx, cy, T = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy, ctx.t
    t, a, d = beat(ctx, 0)
    if a > 0:
        ruff_man(c, cx, H + 30, 1.7, rim=GOLD)
        label(c, "THE NAME ON THE BAIT", cx, 110, 32, seg(t, .1, 1.0))
        typed(c, "SIR FRANCIS DRAKE", cx, 220, 90, seg(t, .3, d * .45), "disp", GOLD, align="c")
        chip(c, "ELIZABETHAN SEA CAPTAIN", cx, 330, a=ap(t, d * .5), size=36, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        hx, hy = globe(c, cx, cy + 140, 300, t=T, p=seg(t, d * .2, d * .95))
        sailship(c, hx, hy + 20, .22, t=T)
        label(c, "1577 TO 1580", cx, 110, 34, seg(t, .1, 1.0))
        text(c, "All the way around the world.", cx, 210, 58, "serifb", WHITE, ap(t, d * .3))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        chest(c, cx - 260, H - 80, 560, open_=seg(t, .2, d * .4), glow=seg(t, .3, d * .5), t=T)
        scatter_gems(c, cx - 520, H - 140, 520, 60, 6, t=T)
        crown(c, cx + 480, H - 380, 110, a=ap(t, d * .55))
        text(c, "SPANISH TREASURE.", cx, 150, 80, "disp", GOLD, ap(t, .1))
        label(c, "SILVER · GOLD · JEWELS", cx, 250, 30, seg(t, d * .2, d * .5), WHITE)
        chip(c, "THE QUEEN TOOK A LARGE SHARE", cx + 480, H - 220, a=ap(t, d * .6), size=30)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        sea(ctx, T, 780, n=5); sailship(c, cx + 300, 800, .6, t=T, sails=.5, sail="#8a8270")
        label(c, "1596", cx, 110, 40, seg(t, .1, 1.0))
        text(c, "He died at sea.", cx, 220, 66, "serifb", WHITE, ap(t, .2))
        chip(c, "A RUMOUR: THE FORTUNE NEVER REACHED HIS HEIRS", cx, 360, a=ap(t, d * .45), size=34, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        crown(c, cx - 640, 830, 70)
        curve(c, cx - 640, 900, 1300, 560, seg(t, .2, d * .9), lab0="1596", lab1="1900s", k=6)
        text(c, "THE CROWN IS SITTING ON IT.", cx + 60, 160, 64, "disp", WHITE, ap(t, .1))
        label(c, "THE STORY WENT · THREE HUNDRED YEARS OF INTEREST", cx + 60, 250, 26, seg(t, d * .3, d * .6))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        parliament(c, cx, H - 60, w=1800, a=.5, lit=.3)
        man(c, cx - 520, H + 30, 1.45, rim=BRIT, beard=True)
        doc(c, cx + 400, cy + 120, 440, rot=4, head="DRAKE SHARES", lines=("Estate of", "Sir Francis Drake", "One share"), p=1, sig=.6)
        stamp(c, "WORTHLESS", cx + 400, cy + 160, 72, seg(t, d * .65, d * .85), rot=-12)
        label(c, "1880s · AMERICA'S MINISTER IN LONDON", cx, 110, 28, seg(t, .1, 1.0))
        typed(c, "ROBERT TODD LINCOLN", cx, 210, 66, seg(t, d * .2, d * .45), "disp", WHITE, align="c")
        label(c, "THE SON OF ABRAHAM", cx, 290, 26, seg(t, d * .4, d * .6), WHITE)
        c.restore()

def sc_turn(ctx):
    c, W, H, cx, cy, T = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy, ctx.t
    t, a, d = beat(ctx, 0)
    if a > 0:
        hatman(c, cx - 460, H + 40, 1.3, rim="#b07a5a", a=.7); hatman(c, cx + 460, H + 40, 1.3, rim="#b07a5a", a=.7)
        hatman(c, cx, H + 40, 1.6, rim=HZ)
        text(c, "He worked it out quickly.", cx, 160, 62, "serifb", WHITE, ap(t, .1))
        stamp(c, "A CON", cx, 320, 90, seg(t, d * .5, d * .75), rot=-8)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        for k, x in enumerate((cx - 460, cx, cx + 460)): hatman(c, x, H + 40, 1.3, rim=(HZ if k == 1 else "#b07a5a"))
        text(c, "He joined them.", cx, 150, 72, "serifb", GOLD, ap(t, .1))
        panel(c, cx, 330, 1300, 140, ap(t, d * .4))
        text(c, "SIR FRANCIS DRAKE ASSOCIATION", cx, 350, 54, "serifb", WHITE, ap(t, d * .45), spacing=3)
        label(c, "BY ONE ACCOUNT", cx, 450, 22, seg(t, d * .45, d * .7), WHITE)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        hatman(c, cx - 380, H + 40, 1.45, rim=INS); hatman(c, cx + 380, H + 40, 1.45, rim=INS)
        magnifier(c, cx, cy + 120, 130 + 6 * math.sin(T * 2))
        label(c, "1919", cx, 120, 40, seg(t, .1, 1.0), INS)
        text(c, "Federal agents ask questions.", cx, 230, 60, "serifb", WHITE, ap(t, d * .3))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        fade = 1 - eo(seg(t, d * .4, d * .7))
        hatman(c, cx - 460, H + 40, 1.3, rim="#b07a5a", a=.7 * fade); hatman(c, cx + 460, H + 40, 1.3, rim="#b07a5a", a=.7 * fade)
        hatman(c, cx, H + 40, 1.6, rim=HZ)
        label(c, "BY ONE ACCOUNT", cx, 110, 28, seg(t, .1, 1.0))
        text(c, "He told on his partners.", cx, 210, 60, "serifb", WHITE, ap(t, .2))
        chip(c, "\u201cJUST ANOTHER VICTIM\u201d", cx, 330, a=ap(t, d * .3), size=40)
        label(c, "THE OTHER TWO VANISH", cx, 450, 26, seg(t, d * .45, d * .7), WHITE)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        chest(c, cx - 380, H - 90, 520, open_=.6, glow=.7, t=T, label_="DRAKE ESTATE")
        hatman(c, cx + 80, H + 40, 1.25, rim=HZ)
        man(c, cx + 560, H + 40, 1.25, rim=BRIT, glasses=True, a=ap(t, d * .5) * .7)
        text(c, "?", cx + 560, 520, 150, "disp", GOLD, ap(t, d * .6) * (.75 + .25 * math.sin(T * 3)))
        text(c, "Now it was his.", cx, 150, 70, "serifb", GOLD, ap(t, .1))
        label(c, "AND A FAMOUS ECONOMIST WOULD HELP HIM SELL IT", cx, 250, 28, seg(t, d * .45, d * .8), WHITE)
        c.restore()

def sc_trick(ctx):
    c, W, H, cx, cy, T = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy, ctx.t
    t, a, d = beat(ctx, 0)
    if a > 0:
        text(c, "HOW THE TRICK WORKED", cx, 200, 96, "disp", WHITE, ap(t, .1))
        label(c, "STEP BY STEP", cx, 300, 32, seg(t, .3, 1.2))
        for k, s in enumerate(("LETTER", "NUMBER", "PRICE", "SPREAD", "WAIT", "NO DATE")):
            x = cx - 750 + k * 300; q = ap(t, .4 + k * .15)
            c.drawCircle(x, 600, 90, fill("#1a1e2a", q)); c.drawCircle(x, 600, 90, stroke(GOLD, 4, q))
            text(c, str(k + 1), x, 630, 90, "disp", GOLD, q); text(c, s, x, 760, 30, "sansb", WHITE, q, spacing=3)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        step_head(c, cx, 1, "THE LETTER", t)
        doc(c, cx - 260, cy + 200, 470, rot=-3, head="THE DRAKE ESTATE", p=seg(t, d * .15, d * .8), sig=seg(t, d * .8, d),
            lines=("Dear Mr. Drake,", "As your distant", "relative, I write", "with news of the", "estate of Sir", "Francis Drake."))
        fly_envs(c, T, (cx + 120, cy + 200), (cx + 820, cy + 60), n=5, w=120, lift=160)
        label(c, "TO FAMILIES NAMED DRAKE", cx + 480, 430, 26, seg(t, d * .4, d * .7), WHITE)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        step_head(c, cx, 2, "THE NUMBER", t)
        counter_text(c, lerp(1, 100e9, seg(t, d * .1, d * .45) ** 4), cx, 470, 120, ap(t, d * .1), fmt="${:,}", color=GOLD)
        for k, s in enumerate(("$27 BILLION", "$100 BILLION", "OR MORE")):
            chip(c, s, cx - 480 + k * 480, 640, a=ap(t, d * (.35 + k * .1)), size=44, color=(WHITE if k < 2 else GOLD))
        skyline(c, W, 1000, 31, "#1a2030", a=ap(t, d * .7), hmin=60, hmax=170, lit=.2)
        label(c, "PLUS, BY ONE ACCOUNT, THE CITY OF PLYMOUTH", cx, 800, 30, seg(t, d * .5, d * .75), WHITE)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        step_head(c, cx, 3, "THE PRICE", t)
        text(c, "A SALE", cx - 420, 520, 96, "disp", WHITE, ap(t, d * .15) * (1 - .6 * seg(t, d * .35, d * .5)))
        sw = tw("A SALE", "disp", 96); c.drawLine(cx - 420 - sw / 2 - 20, 488, cx - 420 - sw / 2 - 20 + (sw + 40) * eo(seg(t, d * .3, d * .45)), 488, stroke(RED, 14))
        text(c, "A CONTRIBUTION", cx + 330, 520, 96, "disp", GOLD, ap(t, d * .45))
        label(c, "FOR THE FIGHT AGAINST THE BRITISH GOVERNMENT", cx, 720, 30, seg(t, d * .45, d * .75), WHITE)
        crown(c, cx, 900, 70, a=ap(t, d * .65))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        text(c, "THE RETURN", cx, 150, 70, "disp", WHITE, ap(t, .1))
        coin(c, cx - 500, cy + 60, 120, sym="$1", a=ap(t, .2))
        dashed(c, [(cx - 330, cy + 60), (cx + 120, cy + 60)], seg(t, d * .25, d * .5), color=GOLD, w=6)
        counter_text(c, lerp(1, 500, eo(seg(t, d * .4, d * .8))), cx + 450, cy + 110, 170, ap(t, d * .4), fmt="${}", color=GOLD)
        coins_heap(c, cx + 450, H - 60, 700, 70, p=seg(t, d * .45, d))
        label(c, "FOR EVERY DOLLAR GIVEN", cx, 280, 32, seg(t, d * .5, d * .8))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        step_head(c, cx, 4, "LET IT SPREAD", t)
        town_map(c, cx, cy + 230, 1250, seg(t, d * .1, d * .7), hi=seg(t, d * .65, d * .8), t=T)
        chip(c, "ABOUT 2,000 BELIEVERS IN QUINCY ALONE", cx, 280, a=ap(t, d * .75), size=34)
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        step_head(c, cx, 5, "KEEP THEM WAITING", t)
        newsletter(c, cx - 380, cy + 200, 460, rot=-2, p=seg(t, d * .1, d * .7),
                   lines=("Talks going well.", "Settlement is", "very close.", "One more delay.", "Funds needed."))
        v = .9 * eo(seg(t, d * .15, d * .5)) + .02 * math.sin(T * 6)
        label(c, "MONEY ARRIVING", cx + 440, 520, 28, seg(t, d * .1, d * .4), WHITE)
        bar(c, cx + 140, 560, 600, 50, v, GOLD)
        text(c, "{}%".format(int(v * 100)), cx + 440, 690, 70, "disp", GOLD, ap(t, d * .2))
        chip(c, "EVERY DELAY COST MONEY", cx + 440, 830, a=ap(t, d * .75), size=36, color=RED)
        c.restore()
    t, a, d = beat(ctx, 7)
    if a > 0:
        step_head(c, cx, 6, "NEVER SET A DATE", t)
        calendar_q(c, cx, cy + 170, 400, t=T)
        label(c, "ALWAYS ABOUT TO ARRIVE · NEVER LATE", cx, 1020, 28, seg(t, d * .45, d * .8))
        c.restore()

def sc_london(ctx):
    c, W, H, cx, cy, T = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy, ctx.t
    t, a, d = beat(ctx, 0)
    if a > 0:
        c.drawCircle(W * .2, 220, 60, fill("#f1e6c8", .9)); c.drawCircle(W * .2, 220, 180, fill("#f1e6c8", .08, 60))
        parliament(c, cx, H - 80, w=1800, lit=.5)
        hatman(c, cx - 560, H + 40, 1.2, rim=HZ)
        label(c, "LONDON · THE EARLY 1920s", cx, 110, 34, seg(t, .1, 1.0))
        text(c, "To press the claim, he said.", cx, 210, 56, "serifb", WHITE, ap(t, d * .25))
        chip(c, "ACCOUNTS DIFFER ON THE YEAR", cx, 320, a=ap(t, d * .55), size=32, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        c.drawRect(R(0, 0, W, H), fill("#120c14"))
        string_lights(c, W, 40, t=T)
        for k in range(5): glass(c, cx - 760 + k * 120 + (k > 2) * 1060, H - 120, 1.2, t=T + k)
        hatman(c, cx, H + 40, 1.7, rim=HZ)
        text(c, "THE BARON", cx, 340, 130, "disp", GOLD, ap(t, d * .35))
        label(c, "LONDON NIGHT CLUBS · BY ONE REPORT", cx, 440, 26, seg(t, d * .5, d * .8), WHITE)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        notes_pile(ctx, seg(t, .1, d * .8), cx, H - 160, n=16, w=260)
        label(c, "BY ONE ESTIMATE", cx, 110, 28, seg(t, .1, 1.0))
        counter_text(c, lerp(0, 2500, eo(seg(t, .2, d * .45))), cx, 330, 170, ap(t, .2), fmt="${:,}", color=GOLD)
        text(c, "A WEEK", cx, 440, 64, "disp", WHITE, ap(t, d * .35))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        A = (cx - 700, cy + 220); B = (cx + 700, cy + 220)
        sea(ctx, T, cy + 300, n=4)
        pin(c, A[0], A[1], 1.4, "THE MIDWEST", 1, color=FOL); pin(c, B[0], B[1], 1.4, "LONDON", 1)
        fly_envs(c, T, A, B, n=7, lift=380, w=110, speed=.35)
        text(c, "And the money kept coming.", cx, 170, 62, "serifb", WHITE, ap(t, .1))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        parliament(c, cx, H - 60, w=1800, a=.45, lit=.2)
        text(c, "But there was a problem.", cx, 140, 60, "serifb", WHITE, ap(t, .1))
        doc(c, cx, cy + 210, 500, rot=-2, head="HOME OFFICE", p=seg(t, d * .3, d * .8), sig=seg(t, d * .8, d),
            lines=("August 1922.", "To the American", "Embassy:", "There is no", "unclaimed", "Drake estate."), hl=(5, seg(t, d * .8, d * .95)))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        for k in range(7):
            q = ap(t, .2 + k * d * .08)
            doc(c, cx - 540 + k * 180, cy + 180 - (k % 2) * 30, 340, rot=(k - 3) * 3, a=q, head="AMERICAN EMBASSY", lines=("Re: the Drake", "estate. There is", "no such estate."), p=1, sig=.7, hsize=.07)
        text(c, "Printed letters, kept ready.", cx, 150, 62, "serifb", WHITE, ap(t, .1))
        c.restore()

def sc_doubt(ctx):
    c, W, H, cx, cy, T = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy, ctx.t
    t, a, d = beat(ctx, 0)
    if a > 0:
        hatman(c, cx, H + 40, 1.8, rim=HZ)
        text(c, "For most con men, the end.", cx, 160, 62, "serifb", WHITE, ap(t, .1))
        text(c, "HE CHANGED THE STORY.", cx, 290, 84, "disp", GOLD, ap(t, d * .5))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        c.drawCircle(cx, H - 300, 420, fill("#ffffff", .04, 100))
        general(c, cx, H + 40, 1.6, rim="#c9cfdb", a=.35 + .1 * math.sin(T * 2))
        label(c, "THE SECRET HEIR", cx, 110, 32, seg(t, .1, 1.0))
        typed(c, "COLONEL DREXEL DRAKE", cx, 230, 86, seg(t, d * .25, d * .55), "disp", WHITE, align="c")
        label(c, "BY ONE VERSION · FROM A HIDDEN THIRD MARRIAGE", cx, 330, 26, seg(t, d * .45, d * .7), WHITE)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        general(c, cx - 420, H + 40, 1.3, rim="#c9cfdb", a=.3)
        stamp(c, "DID NOT EXIST", cx - 420, 520, 64, seg(t, .15, .5), rot=-8)
        hatman(c, cx + 460, H + 40, 1.4, rim=HZ)
        dashed(c, [(cx - 200, 700), (cx + 260, 700)], seg(t, d * .4, d * .7), color=GOLD, w=6)
        label(c, "HIS CLAIM NOW BELONGED TO HARTZELL", cx, 170, 34, seg(t, d * .45, d * .9))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        q = seg(t, d * .5, d * .6)
        if q < 1:
            c.saveLayerAlpha(None, int(255 * (1 - q)))
            doc(c, cx, cy + 160, 520, rot=2, head="KING'S AND LORDS'", lines=("COMMISSION", "", "In secret session.", "The Drake case is", "under review."), p=seg(t, .2, d * .45), sig=0, seal=True, tag_="INVENTED BY HARTZELL")
            c.restore()
        if q > 0:
            c.saveLayerAlpha(None, int(255 * q))
            parliament(c, cx, H - 80, w=1800, lit=.4)
            stamp(c, "BLOCKED?", cx, 330, 110, seg(t, d * .6, d * .8), rot=-6)
            label(c, "HE BLAMED THE BRITISH GOVERNMENT", cx, 140, 32, seg(t, d * .45, d * .7), WHITE)
            c.restore()
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        crown(c, cx + 520, 560, 140, a=.8)
        hatman(c, cx - 320, H + 40, 1.6, rim=HZ)
        crowd(c, cx - 320, H + 140, n=7, s=.55, spread=170, rim=FOL, t=T)
        text(c, "ONE IOWA FARMER", cx - 320, 180, 70, "disp", GOLD, ap(t, .2))
        text(c, "VS. AN EMPIRE", cx + 520, 180, 70, "disp", WHITE, ap(t, d * .3))
        fly_envs(c, T, (cx - 900, 400), (cx - 320, 500), n=5, lift=120, w=90, speed=.6)
        label(c, "SO THEY SENT MORE", cx, 300, 28, seg(t, d * .45, d * .7))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        capitol(c, cx, 880, w=900, name="IOWA STATEHOUSE")
        c.drawRect(R(0, 880, W, H), fill("#0d0f14"))
        protest(c, cx, H - 10, n=10, t=T, a=ap(t, d * .3))
        label(c, "IOWA SECRETARY OF STATE · ED SMITH", cx, 100, 28, seg(t, .1, 1.0))
        text(c, "\u201cOur money. Our choice.\u201d", cx, 190, 54, "serifb", WHITE, ap(t, d * .45))
        stamp(c, "NOTHING WAS DONE", cx, 300, 60, seg(t, d * .8, d * .95), rot=-5, color=GOLD)
        c.restore()

def sc_keynes(ctx):
    c, W, H, cx, cy, T = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy, ctx.t
    t, a, d = beat(ctx, 0)
    if a > 0:
        hx, hy = stock_line(c, cx - 700, H - 120, 1400, 600, seg(t, .2, d * .7))
        label(c, "1929", cx, 110, 40, seg(t, .1, 1.0), RED)
        text(c, "THE CRASH.", cx, 230, 90, "disp", WHITE, ap(t, .2))
        chip(c, "BANKS FAIL · FARMS LOST", cx, 340, a=ap(t, d * .5), size=36, color=RED)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        stock_line(c, cx - 700, H - 120, 1400, 560, 1, a=.4)
        curve(c, cx - 700, H - 120, 1400, 560, seg(t, d * .25, d * .75), lab0="1929", lab1="1932", k=2.5, axes=False)
        label(c, "MONEY SENT TO THE DRAKE ESTATE", cx + 330, 380, 24, seg(t, d * .35, d * .6))
        text(c, "It did the opposite.", cx, 150, 62, "serifb", WHITE, ap(t, .1))
        chip(c, "THE LAST HOPE", cx, 265, a=ap(t, d * .7), size=44)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        c.drawCircle(cx, cy + 80, 360, fill(GOLD, .15 * ap(t, .3), 120))
        doc(c, cx, cy + 120 + (1 - ap(t, .2, .8)) * 200, 420, rot=-3, head="AN ESSAY", lines=("1930",), p=1, sig=0, tag_="ILLUSTRATION")
        label(c, "OCTOBER 1930", cx, 120, 36, seg(t, .1, 1.0))
        text(c, "A gift.", cx, 230, 70, "serifb", GOLD, ap(t, d * .3))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        man(c, cx - 520, H + 30, 1.5, rim=BRIT, glasses=True)
        doc(c, cx + 380, cy + 150, 480, rot=3, head="ECONOMIC POSSIBILITIES", hsize=.06, lines=("for our Grandchildren", "", "...Drake...", "...Queen Elizabeth...", "...invested..."), p=seg(t, d * .4, d * .9), sig=0, tag_="ILLUSTRATION")
        label(c, "BRITISH ECONOMIST", cx, 110, 30, seg(t, .1, 1.0))
        typed(c, "JOHN MAYNARD KEYNES", cx, 210, 70, seg(t, .2, d * .3), "disp", WHITE, align="c")
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        sailship(c, cx - 640, 540, .35, t=T); label(c, "1580", cx - 640, 640, 28, 1)
        text(c, "\u00a31", cx - 640, 830, 120, "disp", WHITE, ap(t, .2))
        dashed(c, [(cx - 450, 790), (cx + 60, 790)], seg(t, d * .2, d * .45), color=GOLD, w=6)
        counter_text(c, lerp(1, 100000, eo(seg(t, d * .35, d * .75))), cx + 420, 830, 150, ap(t, d * .3), fmt="\u00a3{:,}", color=GOLD)
        quote_card(c, cx, 230, 1500, "Every \u00a31 which Drake brought home in 1580 has now become \u00a3100,000.", "JOHN MAYNARD KEYNES · 1930", a=ap(t, .1), p=seg(t, .1, d * .5), size=50)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        hatman(c, cx - 560, H + 40, 1.4, rim=HZ)
        for k in range(9):
            q = ap(t, d * (.25 + k * .05)); ang = (k - 4) * 9
            doc(c, cx + 200 + (k - 4) * 90, cy + 220 - abs(k - 4) * 14, 300, rot=ang, a=q, head="ECONOMIC POSSIBILITIES", hsize=.06, lines=("\u00a31 to \u00a3100,000",), p=1, sig=0, tag_="COPY")
        label(c, "BY ONE ACCOUNT", cx, 110, 28, seg(t, .1, 1.0))
        text(c, "Held up as proof.", cx, 210, 62, "serifb", WHITE, ap(t, .2))
        chip(c, "AGENTS HANDED OUT COPIES", cx + 200, 320, a=ap(t, d * .5), size=36)
        c.restore()

def sc_fall(ctx):
    c, W, H, cx, cy, T = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy, ctx.t
    t, a, d = beat(ctx, 0)
    if a > 0:
        c.drawCircle(cx, H - 260, 460, fill(INS, .1, 120))
        hatman(c, cx, H + 40, 1.8, rim=INS)
        label(c, "U.S. POSTAL INSPECTOR", cx, 110, 32, seg(t, .1, 1.0), INS)
        typed(c, "JOHN SPARKS", cx, 230, 100, seg(t, d * .4, d * .75), "disp", WHITE, align="c")
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        mailbag(c, cx, H - 80, 1.6, bulge=.5 + .5 * math.sin(T * 2))
        fly_envs(c, T, (cx - 900, 300), (cx, H - 480), n=6, lift=150, w=110, speed=.5)
        fly_envs(c, T + .3, (cx + 900, 300), (cx, H - 480), n=6, lift=150, w=110, speed=.5, seed=2)
        text(c, "Every contribution came by mail.", cx, 150, 58, "serifb", WHITE, ap(t, .1))
        chip(c, "MAIL FRAUD: A FEDERAL CRIME", cx, 280, a=ap(t, d * .5), size=42, color=RED)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        for k in range(3): hatman(c, cx - 680 + k * 240, H + 40, 1.0, rim=FOL)
        chip(c, "AGENTS TALKED", cx - 440, 420, a=ap(t, d * .3), size=40)
        bank(c, cx + 460, H - 80, w=760, name="SCOTLAND YARD", lit=.5)
        stamp(c, "ARRESTS", cx + 460, 320, 70, seg(t, d * .7, d * .9), rot=-6)
        label(c, "WITH HELP FROM BRITISH POLICE", cx, 120, 30, seg(t, .1, 1.0), INS)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        liner(ctx, t, d, lab="EARLY 1933 · SENT HOME")
        text(c, "No British law broken.", cx, 250, 56, "serifb", WHITE, ap(t, .2))
        chip(c, "SEIZED ON ARRIVAL", cx, 360, a=ap(t, d * .65), size=40, color=RED)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        courtroom(c, W, H, lab="SIOUX CITY, IOWA", base=860)
        fly_envs(c, T, (cx - 900, 600), (cx, 700), n=6, lift=160, w=90)
        counter_text(c, lerp(0, 68000, eo(seg(t, d * .25, d * .7))), cx, 300, 150, ap(t, d * .2), fmt="${:,}", color=GOLD)
        label(c, "FROM HIS BELIEVERS, FOR HIS DEFENCE", cx, 400, 30, seg(t, d * .45, d * .8), WHITE)
        label(c, "THE TRIAL", cx, 110, 34, seg(t, .1, 1.0))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        hatman(c, cx, H + 40, 1.7, rim=HZ)
        bars(c, cx - 520, 340, 1040, 740, a=ap(t, d * .45))
        stamp(c, "GUILTY", cx, 200, 120, seg(t, .1, .45), rot=-7)
        chip(c, "TEN YEARS · LEAVENWORTH", cx, 380, a=ap(t, d * .5), size=44, color=WHITE)
        c.restore()

def sc_still(ctx):
    c, W, H, cx, cy, T = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy, ctx.t
    t, a, d = beat(ctx, 0)
    if a > 0:
        mailbag(c, cx, H - 60, 1.4, bulge=.5)
        for k in range(10):
            f = (T * .4 + k / 10) % 1
            envelope(c, cx - 700 + (k * 151) % 1400, lerp(320, H - 300, f), 100, rot=math.sin(k + T) * 20, a=min(1, (1 - f) * 4))
        text(c, "AND STILL, THE MONEY CAME.", cx, 200, 80, "disp", WHITE, ap(t, .1))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        bank(c, cx + 480, H - 80, w=700, name="MALLARD, IOWA", lit=.4)
        man(c, cx - 460, H + 40, 1.4, rim=FOL, glasses=True)
        label(c, "BANK CASHIER", cx, 100, 28, seg(t, .1, 1.0))
        typed(c, "OTTO YANT", cx, 200, 80, seg(t, .2, d * .3), "disp", WHITE, align="c")
        counter_text(c, lerp(0, 6000, eo(seg(t, d * .5, d * .8))), cx, 380, 110, ap(t, d * .5), fmt="${:,} A MONTH", color=GOLD)
        label(c, "FROM IOWA ALONE · REPORTEDLY", cx, 460, 26, seg(t, d * .45, d * .7), WHITE)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        express_crate(c, cx, H - 90, 620, open_=seg(t, d * .2, d * .5))
        label(c, "APRIL 1935", cx, 100, 34, seg(t, .1, 1.0))
        counter_text(c, lerp(0, 60000, eo(seg(t, .2, d * .5))), cx, 250, 130, ap(t, .2), fmt="${:,}", color=GOLD)
        label(c, "$40,000 OF IT ABOUT TO GO BY EXPRESS", cx, 340, 28, seg(t, d * .4, d * .8), WHITE)
        stamp(c, "SEIZED", cx + 470, 560, 90, seg(t, d * .6, d * .8), rot=-10)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        skyline(c, W, 700, 41, "#141826", lit=.25, hmin=120, hmax=380)
        c.drawRect(R(0, 700, W, H), fill("#0b0c10"))
        for i in range(41):
            x = cx - 800 + i * 40; c.drawCircle(x, 790, 13, fill(WHITE, ap(t, .2 + i * .02)))
        label(c, "NOVEMBER 1935 · CHICAGO", cx, 110, 32, seg(t, .1, 1.0))
        text(c, "41 ON TRIAL", cx, 230, 90, "disp", WHITE, ap(t, .3))
        chip(c, "ABOUT 70,000 PEOPLE", cx - 380, 920, a=ap(t, d * .45), size=40)
        chip(c, "$1.35 MILLION", cx + 400, 920, a=ap(t, d * .65), size=40, color=RED)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        courtroom(c, W, H, a=.4, base=940); gavel(c, cx + 600, 1000, 1.2)
        quote_card(c, cx, cy - 80, 1500, "Every representation of the defendants was false, and they knew it.", "AUSTIN C. HALL · PROSECUTOR · 1935", p=seg(t, .1, d * .7), size=52)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        courtroom(c, W, H, a=.4, base=940); crowd(c, cx, H + 40, n=9, s=.7, rim=FOL, t=T)
        quote_card(c, cx, cy - 80, 1500, "These people not only believed in it, almost as in a holy cause, but they put their own money in it.", "EDWARD J. HESS · DEFENCE · 1935", p=seg(t, .1, d * .7), size=50)
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        plains(c, W, H, hz=820, dusk=.3)
        train(c, lerp(W * .2, W * .82, eo(seg(t, 0, d * .8))), 900, 1.0, t=T)
        label(c, "LEAVENWORTH TO CHICAGO", cx, 110, 32, seg(t, .1, 1.0))
        text(c, "And this is where we came in.", cx, 230, 62, "serifb", GOLD, ap(t, d * .5))
        c.restore()

def sc_end(ctx):
    c, W, H, cx, cy, T = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy, ctx.t
    t, a, d = beat(ctx, 0)
    if a > 0:
        doc(c, cx + 300, cy + 140, 480, rot=-3, head="PSYCHIATRIC", lines=("EXAMINATION", "", "Ordered by the", "court, 1936."), p=seg(t, .2, d * .5), sig=.8)
        man(c, cx - 520, H + 30, 1.4, rim=HZ, glasses=True, tie=False)
        stamp(c, "JUDGED INSANE", cx + 300, cy + 260, 60, seg(t, d * .65, d * .85), rot=-10)
        text(c, "After the promise, an examination.", cx, 150, 56, "serifb", WHITE, ap(t, .1))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        ruff_man(c, cx + 300, H + 40, 1.6, rim=GOLD, a=.35 * ap(t, d * .4))
        man(c, cx - 260, H + 40, 1.6, rim=HZ, glasses=True, tie=False)
        chip(c, "PARANOID SCHIZOPHRENIA", cx, 150, a=ap(t, .1), size=44, color=WHITE)
        label(c, "IN PRISON, BY ONE ACCOUNT, HE SAID HE WAS", cx, 280, 26, seg(t, d * .4, d * .7))
        text(c, "SIR FRANCIS DRAKE.", cx, 380, 80, "disp", GOLD, ap(t, d * .6))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        bars(c, cx - 600, 300, 1200, 780, a=.8)
        label(c, "AUGUST 1943", cx, 130, 40, seg(t, .1, 1.0))
        text(c, "Springfield, Missouri.", cx, 240, 62, "serifb", WHITE, ap(t, .3))
        chip(c, "A FEDERAL PRISON HOSPITAL · AGED 67", cx, 360, a=ap(t, d * .5), size=34)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        text(c, "HOW MUCH?", cx, 150, 80, "disp", WHITE, ap(t, .1))
        for k, (v, lb, sub) in enumerate(((1.35, "$1.35 MILLION", "PROSECUTORS, 1935"), (2.0, "$2 MILLION+", "LATER WRITERS"))):
            q = eo(seg(t, d * (.2 + k * .3), d * (.45 + k * .3))); x = cx - 300 + k * 600; hh = v * 280 * q
            c.drawRect(R(x - 120, H - 120 - hh, 240, hh), fill("#5a6278" if k == 0 else GOLD, 1))
            text(c, lb, x, H - 150 - hh, 52, "disp", WHITE, q); label(c, sub, x, H - 60, 24, q, WHITE, rule=False)
        label(c, "FROM ABOUT 70,000 PEOPLE, OR MORE", cx, 250, 26, seg(t, d * .5, d * .75))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        doc(c, cx + 320, cy + 140, 480, rot=3, head="ESTATE OF SIR", lines=("FRANCIS DRAKE", "", "Inherited by his", "widow, Elizabeth.", "1590s."), p=seg(t, d * .2, d * .6), sig=.8, seal=False)
        ruff_man(c, cx - 520, H + 40, 1.4, rim=GOLD)
        stamp(c, "SETTLED", cx + 320, cy + 280, 80, seg(t, d * .65, d * .85), rot=-8, color=GOLD)
        text(c, "The real Drake fortune?", cx, 150, 62, "serifb", WHITE, ap(t, .1))
        label(c, "BY MOST ACCOUNTS", cx, 250, 26, seg(t, d * .3, d * .6), WHITE)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        chest(c, cx, H - 100, 620, open_=seg(t, .2, d * .4), empty=True, t=T)
        for k, s in enumerate(("NO LOST FORTUNE.", "NO COLONEL.")):
            text(c, s, cx, 160 + k * 100, 74, "disp", WHITE, ap(t, d * (.1 + k * .25)))
        text(c, "ONLY THE INTEREST.", cx, 380, 80, "disp", GOLD, ap(t, d * .7))
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        hx, hy = curve(c, cx - 700, H - 140, 1400, 640, seg(t, .1, d * .7), lab0="1596", lab1="1936", k=6)
        text(c, "300 YEARS OF COMPOUND INTEREST", cx, 140, 60, "disp", GOLD, ap(t, .1))
        label(c, "ON MONEY THAT DID NOT EXIST", cx, 230, 30, seg(t, d * .25, d * .55), WHITE)
        chip(c, "AND AT THE END, A LITTLE MORE", cx - 200, 420, a=ap(t, d * .75), size=36)
        c.restore()
    t, a, d = beat(ctx, 7)
    if a > 0:
        laptop(c, cx, cy + 120, 1100, p=seg(t, .2, d * .8),
               lines=("URGENT: UNCLAIMED INHERITANCE", "A lost fortune.", "A secret heir.", "A small fee, to set it free."))
        label(c, "TODAY", cx, 110, 36, seg(t, .1, 1.0))
        c.restore()

def sc_outro(ctx):
    c, cx, cy, t = ctx.c, ctx.cx, ctx.cy, ctx.t
    stamp(c, "CASE CLOSED", cx, cy - 110, 150, seg(t, .15, .45), rot=-5)
    label(c, "CASE CLOSED FILES", cx, cy + 110, 30, seg(t, .6, 1.4), GOLD)
    text(c, "New case every week. Subscribe so you don't miss it.", cx, cy + 210, 40, "serif", WHITE, ap(t, 1.1))

SCENES = {k[3:]: v for k, v in list(globals().items()) if k.startswith("sc_") and callable(v)}
HITS = [("cold", 2, 0, .4), ("who", 5, 0, .6), ("turn", 0, 0, .55), ("drake", 5, 0, .7), ("trick", 3, 0, .4), ("london", 4, 0, .85),
        ("doubt", 2, 0, .2), ("doubt", 3, 0, .65), ("doubt", 5, 0, .82), ("fall", 2, 0, .75), ("fall", 5, 0, .15), ("still", 2, 0, .65),
        ("end", 0, 0, .7), ("end", 4, 0, .7), ("outro", -1, .15, 0)]
SHORT_HITS = [("trick", 3, 0, .4), ("doubt", 2, 0, .2), ("doubt", 3, 0, .65), ("doubt", 5, 0, .82), ("fall", 5, 0, .15)]
WARM = {}

THUMB_WORDS = [(["500 TO 1."], 150, False), (["IT WAS", "EMPTY."], 140, True), (["70,000", "PAID."], 140, False)]
def thumbnail(c, W, H, word):
    words, size, empty = word
    sh = skia.GradientShader.MakeRadial(center=(W * .34, H * .6), radius=900, colors=[col("#3a2a18"), col("#16121a"), col("#07080b")], positions=[0, .5, 1])
    c.drawPaint(skia.Paint(Shader=sh))
    c.drawRect(R(0, H * .88, W, H * .12), fill("#1a120c"))
    chest(c, W * .34, H * .9, 600, open_=1, glow=(0 if empty else 1.4), empty=empty, t=.6)
    if empty:
        c.drawCircle(W * .34, H * .5, 230, fill("#ffffff", .05, 80))
    hatman(c, W * .66, H + 70, 1.1, rim=GOLD)
    for i, ln in enumerate(words):
        sz = size
        while tw(ln, "sansb", sz) > 520: sz -= 6
        y = H * (.3 if len(words) > 1 else .36) + i * size * 1.02
        big_word(c, ln, W * .74, y, sz, "#ffd36b" if i == len(words) - 1 else "#ffffff")

# ---------------- the Short (60-100 s, 9:16) ----------------
from shorts import hook_card, cta_card
def _art(c, cx, cy, t, d):
    q = .45 * eo(seg(t, 0, .8)); c.saveLayerAlpha(None, int(255 * q))
    chest(c, cx, cy + 640, 640, open_=.8, glow=1, t=t); c.restore()
SCENES["hook_a"] = hook_card(["70,000 PEOPLE PAID", "FOR A LOST FORTUNE.", "IT DID NOT", "EXIST."], stamp_text="CASE 018", prop=_art, rim=GOLD)
SCENES["cta_a"] = cta_card("CASE 018 · DRAKE ESTATE", "FULL CASE")
SHORT_HITS += [("hook_a", -1, .15, .62)]
SHORT_VIEW = {}

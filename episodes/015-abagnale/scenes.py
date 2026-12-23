from lib import *

FRANK = GOLD          # Abagnale (gold rim)
PRESS = "#8fb3e0"     # reporters / researchers (pale blue)
OFF = "#9aa3b5"       # officials (grey)
CELL = "#c0392b"
NAVY2 = "#121624"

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
def tag(c, s, x, y, a=1.0, size=16, align="l"):
    text(c, s, x, y, size, "sansb", "#8c7d60", a, align=align, spacing=3)
def wrapped(c, s, x, y, size, maxw, kind="serif", color=WHITE, a=1.0, lh=1.3):
    for i, ln in enumerate(wrap(s, kind, size, maxw)): text(c, ln, x, y + i * size * lh, size, kind, color, a)

def quote_card(c, cx, cy, w, quote, who, a=1.0, p=1.0, size=46):
    lines = wrap(quote, "serifb", size, w - 140); h = 130 + len(lines) * size * 1.3 + 90
    panel(c, cx, cy, w, h, a)
    text(c, "\u201c", cx - w / 2 + 70, cy - h / 2 + 130, 160, "serifb", GOLD, a * .8)
    y0 = cy - h / 2 + 110
    for i, ln in enumerate(lines): text(c, ln, cx, y0 + i * size * 1.3, size, "serifb", WHITE, a * clamp(p * len(lines) * 1.2 - i))
    label(c, who, cx, cy + h / 2 - 50, 22, seg(p, .5, 1), GOLD, a)

# ------------------------------------------------------------------ copied from 014 / 013 (reusable)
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

def man(c, x, y, s, a=1.0, rim=FRANK, tie=True, glasses=False):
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

# ------------------------------------------------------------------ new for 015
def pilot(c, x, y, s, a=1.0, rim=FRANK, color="#07080b"):
    """Bust in an airline captain's cap with generic gold wings (no airline logo)."""
    if a <= 0: return
    man(c, x, y, s, a=a, rim=rim)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawOval(skia.Rect.MakeLTRB(-72, -322, 72, -276), fill(color, a))
    c.drawRect(skia.Rect.MakeLTRB(-56, -300, 56, -264), fill(color, a))
    V = skia.Path(); V.moveTo(-58, -268); V.cubicTo(-30, -248, 40, -246, 66, -260); V.lineTo(56, -272); V.lineTo(-56, -274); V.close()
    c.drawPath(V, fill("#1a1d26", a))
    c.drawRect(skia.Rect.MakeLTRB(-56, -284, 56, -276), fill(GOLD, a * .8))
    W_ = skia.Path(); W_.moveTo(0, -306); W_.lineTo(-34, -300); W_.lineTo(-10, -296); W_.close(); c.drawPath(W_, fill(GOLD, a))
    W_ = skia.Path(); W_.moveTo(0, -306); W_.lineTo(34, -300); W_.lineTo(10, -296); W_.close(); c.drawPath(W_, fill(GOLD, a))
    c.drawCircle(0, -302, 6, fill(GOLD, a))
    for k in range(3): c.drawLine(-140 + k * 14, -40, -112 + k * 14, -40, stroke(GOLD, 4, a * .8))   # cuff stripes hint
    c.restore()

def doctor(c, x, y, s, a=1.0, rim=FRANK):
    if a <= 0: return
    figure(c, x, y, s, a=a, hat=False, rim=rim)
    c.save(); c.translate(x, y); c.scale(s, s)
    L = skia.Path(); L.moveTo(-34, -160); L.lineTo(-10, 0); L.lineTo(-140, 0); L.cubicTo(-140, -100, -80, -146, -34, -160); c.drawPath(L, fill("#e9e6dc", a * .9))
    R = skia.Path(); R.moveTo(34, -160); R.lineTo(10, 0); R.lineTo(140, 0); R.cubicTo(140, -100, 80, -146, 34, -160); c.drawPath(R, fill("#e9e6dc", a * .9))
    S = skia.Path(); S.moveTo(-28, -168); S.cubicTo(-70, -100, -40, -40, 0, -50); S.cubicTo(40, -40, 70, -100, 28, -168)
    c.drawPath(S, stroke("#6b7385", 6, a)); c.drawCircle(0, -48, 14, fill("#9aa3b5", a))
    c.restore()

def lawyer(c, x, y, s, a=1.0, rim=FRANK):
    if a <= 0: return
    man(c, x, y, s, a=a, rim=rim)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawRoundRect(skia.Rect.MakeXYWH(70, -90, 150, 110), 10, 10, fill("#3a2618", a)); c.drawRect(skia.Rect.MakeXYWH(120, -110, 50, 24), stroke("#3a2618", 8, a))
    c.drawRect(skia.Rect.MakeXYWH(70, -50, 150, 6), fill(GOLD, a * .6))
    c.restore()

def professor(c, x, y, s, a=1.0, rim=FRANK):
    if a <= 0: return
    man(c, x, y, s, a=a, rim=rim, glasses=True)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawRect(skia.Rect.MakeXYWH(-230, -100, 130, 100), fill("#5a3c22", a)); c.drawRect(skia.Rect.MakeXYWH(-222, -92, 114, 84), fill("#e9e2cf", a))
    c.drawLine(-165, -92, -165, -8, stroke("#5a3c22", 3, a))
    c.restore()

def check(c, x, y, w, rot=0, a=1.0, amount="$", payee="CASH", n=1, void=0.0):
    """Generic bank check (illustration, scribbled signature)."""
    h = w * .42; card(c, x, y, w, h, rot=rot, a=a, color="#dfe8d8", r=4)
    text(c, f"No. {1000 + n}", w * .9, h * .16, w * .035, "type", "#3a4a3a", a, align="r")
    text(c, "PAY TO THE ORDER OF", w * .06, h * .4, w * .03, "sansb", "#3a4a3a", a, align="l")
    c.drawLine(w * .34, h * .42, w * .7, h * .42, stroke("#6a7a6a", 2, a)); text(c, payee, w * .36, h * .39, w * .04, "type", "#1d1a14", a, align="l")
    c.drawRect(skia.Rect.MakeXYWH(w * .73, h * .28, w * .22, h * .17), stroke("#6a7a6a", 2, a, cap=False)); text(c, amount, w * .84, h * .41, w * .045, "typeb", "#1d1a14", a)
    c.drawLine(w * .06, h * .62, w * .55, h * .62, stroke("#6a7a6a", 2, a))
    c.drawLine(w * .6, h * .8, w * .94, h * .8, stroke("#6a7a6a", 2, a)); scribble(c, w * .62, h * .76, w * .3, a=a, seed=n, size=w / 900)
    for k in range(9): c.drawRect(skia.Rect.MakeXYWH(w * .06 + k * w * .035, h * .86, w * .02, h * .06), fill("#3a4a3a", a * .7))
    if void > 0: text(c, "FAKE", w / 2, h * .66, w * .16, "sansb", RED, a * void * .8)
    tag(c, "ILLUSTRATION", w * .06, h * .97, a, max(9, w * .02))
    c.restore()

def globe(c, cx, cy, r, a=1.0, rot=0.0, pins=0, seed=5, color=GOLD):
    c.drawCircle(cx, cy, r, fill("#0f1626", a)); c.drawCircle(cx, cy, r, stroke("#3a4766", 4, a))
    c.save(); c.clipPath(skia.Path().addCircle(cx, cy, r))
    for k in range(-3, 4): c.drawOval(skia.Rect.MakeLTRB(cx - r, cy + k * r / 4 - 4, cx + r, cy + k * r / 4 + 4), stroke("#26314a", 2, a))
    for k in range(6):
        ph = (k / 6 + rot) % 1.0; ww = r * abs(math.cos(ph * math.pi))
        c.drawOval(skia.Rect.MakeLTRB(cx - ww, cy - r, cx + ww, cy + r), stroke("#26314a", 2, a))
    rnd = random.Random(seed)
    for i in range(26):
        px = cx + rnd.uniform(-.8, .8) * r; py = cy + rnd.uniform(-.6, .6) * r
        if math.hypot(px - cx, py - cy) > r * .9: px, py = cx + (px - cx) * .6, cy + (py - cy) * .6
        if i < pins:
            c.drawCircle(px, py, r * .05, fill(color, a * .25)); c.drawCircle(px, py, r * .022, fill(color, a))
    c.restore()

def hardback(c, x, y, w, rot=0, a=1.0, title=("CATCH ME", "IF YOU CAN"), year="1980", glow=0.0, color="#7a1f1a"):
    """Generic hardback (not the real cover design)."""
    h = w * 1.45
    c.save(); c.translate(x, y); c.rotate(rot)
    if glow > 0: c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2 - 30, -h / 2 - 30, w + 60, h + 60), 30, 30, fill(GOLD, .25 * glow * a, 50))
    c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2 + 10, -h / 2 + 16, w, h), 6, 6, fill("#000000", .5 * a, 16))
    c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), 6, 6, fill(color, a))
    c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w * .07, h), fill("#000000", .25 * a))
    c.drawRect(skia.Rect.MakeXYWH(-w / 2 + w * .14, -h / 2 + h * .08, w * .76, h * .84), stroke(GOLD, max(2, w * .012), a * .8, cap=False))
    for i, ln in enumerate(title):
        sz = w * .13
        while tw(ln, "disp", sz) > w * .66: sz -= 1
        text(c, ln, w * .04, -h * .18 + i * sz * 1.15, sz, "disp", "#f3e3b8", a)
    c.drawLine(-w * .2, h * .08, w * .28, h * .08, stroke(GOLD, max(2, w * .01), a * .8))
    if year: text(c, year, w * .04, h * .3, w * .08, "sansb", GOLD, a, spacing=w * .01)
    tag(c, "ILLUSTRATION", -w * .3, h * .45, a, max(9, w * .03))
    c.restore()

def reel(c, x, y, r, a=1.0, rot=0.0):
    c.drawCircle(x, y, r, fill("#1c2030", a)); c.drawCircle(x, y, r, stroke("#9aa3b5", r * .06, a))
    for k in range(6):
        ang = rot + k * math.pi / 3; c.drawCircle(x + math.cos(ang) * r * .55, y + math.sin(ang) * r * .55, r * .2, fill("#07080b", a))
    c.drawCircle(x, y, r * .12, fill("#9aa3b5", a))
    S = skia.Path(); S.moveTo(x + r * .2, y + r); S.cubicTo(x + r * 1.2, y + r * 1.1, x + r * 1.6, y + r * .6, x + r * 2.2, y + r * .9)
    c.drawPath(S, stroke("#2a2e3a", r * .18, a, cap=False))

def marquee(c, cx, y, w, a=1.0, txt="BROADWAY", t=0.0, sub="2011"):
    h = w * .32
    c.drawRect(skia.Rect.MakeXYWH(cx - w / 2, y, w, h), fill("#1a1410", a)); c.drawRect(skia.Rect.MakeXYWH(cx - w / 2, y, w, h), stroke(GOLD, 5, a))
    n = int(w / 34)
    for k in range(n):
        on = .55 + .45 * math.sin(t * 6 + k)
        for yy in (y + 14, y + h - 14): c.drawCircle(cx - w / 2 + 17 + k * (w - 34) / (n - 1), yy, 6, fill("#ffd98a", a * on))
    sz = h * .38
    while tw(txt, "sansb", sz) > w * .84: sz -= 2
    text(c, txt, cx, y + h * .55, sz, "sansb", "#ffe9b8", a, spacing=sz * .08)
    if sub: text(c, sub, cx, y + h * .82, h * .14, "sansb", GOLD, a, spacing=4)

def tv(c, x, y, w, a=1.0, inner=None, glow=0.0):
    h = w * .78
    c.drawRoundRect(skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h), 30, 30, fill("#3a2a1c", a))
    sx, sy, sw, sh_ = x - w * .42, y - h * .4, w * .64, h * .8
    c.drawRoundRect(skia.Rect.MakeXYWH(sx, sy, sw, sh_), 26, 26, fill("#1a2338", a))
    if inner:
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(sx, sy, sw, sh_), 26, 26)); inner(c, sx, sy, sw, sh_); c.restore()
    c.drawRoundRect(skia.Rect.MakeXYWH(sx, sy, sw, sh_), 26, 26, fill("#bcd2ff", (.06 + .1 * glow) * a))
    for k in range(2): c.drawCircle(x + w * .34, y - h * .2 + k * h * .22, w * .045, fill("#c9a56a", a))
    for k in range(5): c.drawLine(x + w * .26, y + h * .15 + k * 12, x + w * .42, y + h * .15 + k * 12, stroke("#1a120a", 4, a))
    c.drawLine(x - w * .3, y + h / 2, x - w * .36, y + h / 2 + 40, stroke("#2a1c10", 10, a)); c.drawLine(x + w * .3, y + h / 2, x + w * .36, y + h / 2 + 40, stroke("#2a1c10", 10, a))

def mic(c, x, y, s, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawLine(0, 0, 0, 260, stroke("#6b7385", 8, a)); c.drawLine(-60, 260, 60, 260, stroke("#6b7385", 10, a))
    c.drawRoundRect(skia.Rect.MakeXYWH(-22, -70, 44, 80), 22, 22, fill("#9aa3b5", a))
    for k in range(4): c.drawLine(-18, -54 + k * 14, 18, -54 + k * 14, stroke("#4a5160", 3, a))
    c.restore()

def podium(c, cx, base, w=260, a=1.0, speaker=True, rim=FRANK):
    if speaker: man(c, cx, base - w * .9, w / 300, a=a, rim=rim)
    P = skia.Path(); P.moveTo(cx - w / 2, base - w * 1.1); P.lineTo(cx + w / 2, base - w * 1.1); P.lineTo(cx + w * .38, base); P.lineTo(cx - w * .38, base); P.close()
    c.drawPath(P, fill("#3a2618", a)); c.drawPath(P, stroke(GOLD, 3, a * .6))
    mic(c, cx, base - w * 1.25, w / 520, a)

def studio(c, W, H, a=1.0, rise=0.0, lights=1.0, names=True, dim=0.0, who=1, empty=False):
    """Game-show set: three spotlights, a long desk, three men, numbered plates. who = the one who stands."""
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#0b0d14", a))
    for k in range(14): c.drawRect(skia.Rect.MakeXYWH(k * W / 14 + 10, 0, W / 14 - 20, H * .62), fill("#141a2a", a * .8))
    cx = W / 2; xs = [cx - 470, cx, cx + 470]
    for i, x in enumerate(xs):
        la = lights * (1 - dim) * (1.4 if (i == who and rise > 0) else 1.0)
        P = skia.Path(); P.moveTo(x - 40, 0); P.lineTo(x + 40, 0); P.lineTo(x + 230, H * .82); P.lineTo(x - 230, H * .82); P.close()
        c.drawPath(P, fill("#fff1c8", .07 * la * a, 30))
        c.drawOval(skia.Rect.MakeLTRB(x - 230, H * .78, x + 230, H * .86), fill("#fff1c8", .06 * la * a, 20))
    for i, x in enumerate(xs):
        if empty: continue
        up = rise if i == who else 0.0
        man(c, x, H * .74 - up * 170, 1.05, a=a, rim=(FRANK if (i == who and rise > 0) else "#6d7284"))
    c.drawRect(skia.Rect.MakeXYWH(cx - 760, H * .7, 1520, H * .3), fill("#1d2233", a))
    c.drawRect(skia.Rect.MakeXYWH(cx - 760, H * .7, 1520, 14), fill(GOLD, a * .8))
    for i, x in enumerate(xs):
        c.drawRoundRect(skia.Rect.MakeXYWH(x - 120, H * .76, 240, 90), 10, 10, fill("#e9dfc8", a))
        text(c, f"No. {i + 1}", x, H * .76 + 62, 46, "typeb", INK, a)

def speech(c, s, x, y, size, p, a=1.0, w=None):
    if p <= 0: return
    w = w or tw(s, "serifb", size) + 60; h = size * 1.9
    c.drawRoundRect(skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h), 22, 22, fill(PAPER, a * eo(p)))
    P = skia.Path(); P.moveTo(x - 20, y + h / 2 - 2); P.lineTo(x, y + h / 2 + 30); P.lineTo(x + 20, y + h / 2 - 2); P.close(); c.drawPath(P, fill(PAPER, a * eo(p)))
    typed(c, s, x, y + size * .35, size, seg(p, .1, 1), "serifb", INK, a, align="c")

def inmate_card(c, x, y, w, rot=0, a=1.0, p=1.0, num_glow=0.0, circ=0.0, blur=0.0):
    """Prison record card (RECONSTRUCTION: invented layout, documented number and dates)."""
    h = w * .62; card(c, x, y, w, h, rot=rot, a=a, color="#ece1c4", r=3)
    text(c, "GREAT MEADOW PRISON · COMSTOCK, N.Y.", w * .05, h * .11, w * .033, "sansb", "#3b3324", a, align="l", spacing=2)
    c.drawLine(w * .05, h * .15, w * .95, h * .15, stroke("#5a4320", 2, a))
    c.drawRect(skia.Rect.MakeXYWH(w * .05, h * .2, w * .28, h * .5), fill("#2a2d36", a))
    c.save(); c.clipRect(skia.Rect.MakeXYWH(w * .05, h * .2, w * .28, h * .5)); figure(c, w * .19, h * .7, w / 1500, a=a, hat=False, rim="#6d7284"); c.restore()
    rows = [("NAME", "ABAGNALE, FRANK"), ("RECEIVED", "7-26-1965"), ("RELEASED", "12-24-1968")]
    for i, (k, v) in enumerate(rows):
        yy = h * (.3 + i * .14)
        text(c, k, w * .38, yy, w * .025, "sansb", "#6b5a3a", a, align="l", spacing=2)
        typed(c, v, w * .38, yy + h * .065, w * .045, clamp(p * 3 - i), "typeb", "#1d1a14", a)
    if circ > 0:
        for i in (1, 2):
            P = skia.Path(); P.addOval(skia.Rect.MakeXYWH(w * .36, h * (.3 + i * .14) - h * .03, w * .38, h * .12))
            pm = skia.PathMeasure(P, False); sg = skia.Path(); pm.getSegment(0, pm.getLength() * eo(circ), sg, True); c.drawPath(sg, stroke(RED, 5, a * .9))
    text(c, "INMATE No.", w * .77, h * .3, w * .025, "sansb", "#6b5a3a", a, align="l", spacing=2)
    if num_glow > 0: c.drawRoundRect(skia.Rect.MakeXYWH(w * .74, h * .33, w * .23, h * .14), 10, 10, fill(GOLD, .35 * num_glow * a, 14))
    num = "25367" if blur <= 0 else "?????"
    typed(c, num, w * .77, h * .44, w * .06, clamp(p * 1.5 - .3), "typeb", "#8e1f18", a)
    for k in range(5): c.drawRect(skia.Rect.MakeXYWH(w * .05 + k * w * .18, h * .78, w * .16, h * .14), stroke("#8c7d60", 2, a, cap=False))
    for k in range(5): thumbprint(c, w * .13 + k * w * .18, h * .85, h * .05, a=a * .6, color="#5a4a3a")
    tag(c, "RECONSTRUCTION · NUMBER AND DATES FROM THE NEW YORK STATE ARCHIVES (VIA A. LOGAN)", w * .05, h * .97, a, max(9, w * .016))
    c.restore()

def house(c, cx, base, w, a=1.0, lit=1.0, door=0.0):
    h = w * .6
    c.drawRect(skia.Rect.MakeXYWH(cx - w / 2, base - h, w, h), fill("#1a1d27", a))
    R = skia.Path(); R.moveTo(cx - w * .58, base - h); R.lineTo(cx, base - h - w * .36); R.lineTo(cx + w * .58, base - h); R.close(); c.drawPath(R, fill("#10131b", a))
    for k in (-1, 1):
        c.drawRect(skia.Rect.MakeXYWH(cx + k * w * .28 - w * .1, base - h * .72, w * .2, h * .3), fill("#ffcf7a", a * .75 * lit))
        c.drawRect(skia.Rect.MakeXYWH(cx + k * w * .28 - w * .1, base - h * .72, w * .2, h * .3), stroke("#07080b", 6, a, cap=False))
    c.drawRect(skia.Rect.MakeXYWH(cx - w * .08, base - h * .5, w * .16, h * .5), fill("#ffcf7a" if door > 0 else "#2a1c10", a * (.4 + .5 * door) if door > 0 else a))
    if door > 0: c.drawRect(skia.Rect.MakeXYWH(cx - w * .08, base - h * .5, w * .16 * (1 - door * .8), h * .5), fill("#2a1c10", a))

def house_key(c, x, y, s, a=1.0, rot=0.0, glow=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if glow > 0: c.drawCircle(0, 0, 160, fill(GOLD, .3 * glow * a, 60))
    c.drawCircle(-90, 0, 50, stroke(GOLD, 20, a)); c.drawRect(skia.Rect.MakeXYWH(-40, -10, 170, 20), fill(GOLD, a))
    for k, hh in enumerate((30, 18, 34)): c.drawRect(skia.Rect.MakeXYWH(70 + k * 22, 10, 14, hh), fill(GOLD, a))
    c.restore()

def plane(c, x, y, s, a=1.0, rot=0.0, color="#c9cfdb"):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.drawRoundRect(skia.Rect.MakeXYWH(-140, -16, 280, 32), 16, 16, fill(color, a))
    P = skia.Path(); P.moveTo(-20, 0); P.lineTo(-70, -110); P.lineTo(-40, -110); P.lineTo(50, 0); P.lineTo(-40, 110); P.lineTo(-70, 110); P.close(); c.drawPath(P, fill(color, a))
    T = skia.Path(); T.moveTo(-120, 0); T.lineTo(-150, -50); T.lineTo(-130, -50); T.lineTo(-95, 0); T.lineTo(-130, 50); T.lineTo(-150, 50); T.close(); c.drawPath(T, fill(color, a))
    c.restore()

def hospital(c, cx, base, w, a=1.0, lit=0.0):
    h = w * .55
    c.drawRect(skia.Rect.MakeXYWH(cx - w / 2, base - h, w, h), fill("#1a1f2c", a))
    rnd = random.Random(3)
    for r in range(4):
        for k in range(8):
            on = lit * (rnd.random() < .6)
            c.drawRect(skia.Rect.MakeXYWH(cx - w / 2 + 30 + k * (w - 60) / 8, base - h + 30 + r * (h - 60) / 4, (w - 60) / 8 - 20, (h - 60) / 4 - 22), fill("#ffcf7a" if on else "#0d1018", a * (.7 if on else 1)))
    c.drawRect(skia.Rect.MakeXYWH(cx - 30, base - h - 90, 60, 90), fill("#1a1f2c", a))
    c.drawRect(skia.Rect.MakeXYWH(cx - 22, base - h - 70, 44, 12), fill(RED, a)); c.drawRect(skia.Rect.MakeXYWH(cx - 6, base - h - 86, 12, 44), fill(RED, a))

def cross(c, x, y, s, p, a=1.0):
    if p <= 0: return
    q = eo(p); c.drawLine(x - s, y - s, x - s + 2 * s * min(1, q * 2), y - s + 2 * s * min(1, q * 2), stroke(RED, s * .22, a))
    if q > .5: c.drawLine(x + s, y - s, x + s - 2 * s * (q - .5) * 2, y - s + 2 * s * (q - .5) * 2, stroke(RED, s * .22, a))

def folders(c, cx, base, n, p, a=1.0, seed=2):
    rnd = random.Random(seed)
    for i in range(n):
        q = eo(seg(p, i / n * .8, i / n * .8 + .3))
        if q <= 0: continue
        y = base - i * 34 - (1 - q) * 200; r = rnd.uniform(-4, 4)
        c.save(); c.translate(cx + rnd.uniform(-30, 30), y); c.rotate(r)
        c.drawRoundRect(skia.Rect.MakeXYWH(-230, -28, 460, 40), 6, 6, fill("#c9a56a" if i % 2 else "#b8935a", a * q))
        c.drawRect(skia.Rect.MakeXYWH(-200, -36, 120, 14), fill("#d8b77c", a * q))
        c.restore()

def timeline(c, x0, x1, y, a=1.0, p=1.0, blocks=3, hi=-1, labels=True):
    """1965-1974; custody blocks from the record (red). Gaps are left grey."""
    def X(yr): return x0 + (x1 - x0) * (yr - 1965) / 9.5
    c.drawRoundRect(skia.Rect.MakeXYWH(x0, y - 22, x1 - x0, 44), 22, 22, fill("#ffffff", .08 * a))
    for yr in range(1965, 1975):
        c.drawLine(X(yr), y + 30, X(yr), y + 46, stroke("#6d7284", 3, a))
        text(c, str(yr), X(yr) + (x1 - x0) / 19, y + 86, 26, "sansb", "#9aa3b5", a)
    B = [(1965.56, 1968.98, "GREAT MEADOW"), (1969.7, 1970.45, "FRANCE · SWEDEN"), (1970.84, 1974.1, "GEORGIA · FEDERAL")]
    for i, (s, e, nm) in enumerate(B[:blocks]):
        q = eo(seg(p, i * .25, i * .25 + .45)) if blocks > 0 else 0
        if q <= 0: continue
        c.drawRoundRect(skia.Rect.MakeXYWH(X(s), y - 22, (X(e) - X(s)) * q, 44), 18, 18, fill(CELL, a * (1 if hi in (-1, i) else .55)))
        if labels: text(c, nm, (X(s) + X(e)) / 2, y - 44, 22, "sansb", WHITE, a * q * .9, spacing=2)

def counter_text(c, v, x, y, size, a=1.0, fmt="${:,}", color=WHITE):
    text(c, fmt.format(int(round(v))), x, y, size, "disp", color, a)

# ================================================================== scenes
def sc_cold(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        studio(c, W, H, lights=eo(seg(t, 0, 1.2)))
        label(c, "A TELEVISION STUDIO · 1977", cx, 90, 32, seg(t, .2, 1.6))
        text(c, "Three men. One desk.", cx, 170, 54, "serifb", WHITE, ap(t, d * .5))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        studio(c, W, H)
        for i, x in enumerate([cx - 470, cx, cx + 470]):
            speech(c, "My name is Frank Abagnale.", x, 230 + (i % 2) * 70, 30, seg(t, .2 + i * d * .22, .2 + i * d * .22 + .9))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        studio(c, W, H, dim=.3)
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#000000", .35))
        text(c, "TWO OF THEM ARE LYING", cx, 200, 84, "disp", WHITE, ap(t, .1))
        for i, x in enumerate([cx - 470, cx, cx + 470]):
            text(c, "?", x, 420, 130, "disp", GOLD, ap(t, d * .35 + i * .3) * (.6 + .4 * math.sin(t * 3 + i)))
        label(c, "A PANEL OF CELEBRITIES ASKS THE QUESTIONS", cx, 300, 26, seg(t, d * .3, d * .8))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        r = eo(seg(t, d * .55, d * .85))
        studio(c, W, H, rise=r, dim=.5 * r)
        text(c, "\u201cWill the real Frank Abagnale", cx, 130, 66, "serifb", WHITE, ap(t, .1))
        text(c, "please stand up?\u201d", cx, 215, 66, "serifb", GOLD, ap(t, .5))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        c.drawCircle(cx, cy + 40, 420, fill(GOLD, .08, 120))
        man(c, cx, H - 40, 1.6)
        hardback(c, cx - 620, cy + 40, 170, rot=-6, a=ap(t, d * .12))
        reel(c, cx + 560, cy - 20, 90, a=ap(t, d * .22), rot=t)
        marquee(c, cx + 600, cy + 150, 360, a=ap(t, d * .32), t=t)
        text(c, "THE BIGGEST FAKE", cx, 130, 92, "disp", WHITE, ap(t, d * .5))
        text(c, "IN THE ROOM?", cx, 235, 92, "disp", GOLD, ap(t, d * .6))
        c.restore()

def sc_title(ctx):
    c, cx, cy, t = ctx.c, ctx.cx, ctx.cy, ctx.t
    c.drawCircle(cx, cy - 20, 420, fill(GOLD, .05, 120))
    label(c, "CASE CLOSED FILES  ·  NO. 015", cx, cy - 170, 26, seg(t, .1, .7))
    text(c, "THE REAL", cx, cy - 20 + (1 - ap(t, .2, .6)) * 30, 120, "disp", WHITE, ap(t, .2, .6), spacing=4)
    text(c, "FRANK ABAGNALE", cx, cy + 130 + (1 - ap(t, .5, .6)) * 30, 120, "disp", GOLD, ap(t, .5, .6), spacing=4)
    text(c, "A true story · and the story he told", cx, cy + 240, 34, "serif", WHITE, ap(t, 1.0) * .8)

def sc_legend(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        c.drawCircle(cx, cy + 60, 360, fill(GOLD, .1 * ap(t, .3), 100))
        hardback(c, cx, cy + 80, 330, rot=-3 + 3 * eo(seg(t, 0, 1.5)), glow=ap(t, .5))
        label(c, "THE STORY HE TOLD", cx, 140, 40, seg(t, .1, 1.2))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        plane(c, lerp(cx - 800, cx + 800, seg(t, 0, d)), 405, .6, a=.7, rot=-4)
        pilot(c, cx, H - 20, 1.75)
        label(c, "AGES 16 TO 21 · HE SAID", cx, 110, 30, seg(t, .1, 1.2))
        chip(c, "AIRLINE PILOT", cx, 210, a=ap(t, .3), size=50)
        text(c, "without ever learning to fly", cx, 310, 44, "serif", WHITE, ap(t, d * .4) * .9)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        doctor(c, cx, H - 20, 1.75)
        label(c, "HE SAID", cx, 110, 30, seg(t, .1, .9))
        chip(c, "DOCTOR · GEORGIA", cx, 210, a=ap(t, .2), size=50)
        text(c, "almost a year · the night shift", cx, 330, 44, "serif", WHITE, ap(t, d * .4) * .9)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        lawyer(c, cx - 300, H - 20, 1.7, a=ap(t, .1))
        professor(c, cx + 330, H - 20, 1.7, a=ap(t, d * .5))
        label(c, "HE SAID", cx, 110, 30, seg(t, .1, .9))
        chip(c, "LAWYER · LOUISIANA", cx - 300, 220, a=ap(t, .3), size=40)
        chip(c, "PROFESSOR · UTAH", cx + 330, 320, a=ap(t, d * .55), size=40)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        globe(c, cx, cy + 140, 290, rot=t * .05, pins=int(26 * seg(t, d * .4, d * .9)))
        for k in range(5):
            q = ap(t, .2 + k * .25)
            check(c, cx - 520 + k * 260, cy + 330 - (k % 2) * 60, 330, rot=-8 + k * 4, a=q, amount="$" + str(1000 + k * 380), n=k)
        v = 2500000 * eo(seg(t, .2, d * .8))
        counter_text(c, v, cx, 150, 110, color=GOLD)
        label(c, "26 COUNTRIES · HE SAID", cx, 230, 30, seg(t, d * .4, d * .7))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        c.drawCircle(cx, cy + 80, 380, fill(GOLD, .1, 100))
        man(c, cx, H - 20, 1.7)
        doc(c, cx + 520, cy + 120, 330, rot=5, a=ap(t, .2), head="CONSULTANT", lines=("Fraud expert", "Works with the", "FBI, he said"), p=seg(t, .4, 2.0), tag_="ILLUSTRATION")
        text(c, "THEY HIRED HIM.", cx, 150, 96, "disp", WHITE, ap(t, d * .3))
        stamp(c, "THAT WAS THE STORY", cx, 290, 58, seg(t, d * .6, d * .6 + .3), rot=-4, color=GOLD)
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#05060a", .6))
        c.drawCircle(cx, cy + 90, 330, fill(GOLD, .12 * (.6 + .4 * math.sin(t * 2.5)), 120))
        inmate_card(c, cx, cy + 90, 760, rot=-2, a=ap(t, .3), p=0, blur=1, num_glow=.5 + .5 * math.sin(t * 2.5))
        text(c, "ONE SMALL CARD.", cx, 150, 84, "disp", WHITE, ap(t, d * .2))
        text(c, "ONE NUMBER.", cx, 245, 84, "disp", GOLD, ap(t, d * .45))
        c.restore()

def sc_rise(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        for k in range(6):
            q = eo(seg(t, k * .15, k * .15 + .6)); x = cx - 650 + k * 260; hh = 120 + k * 110
            c.drawRect(skia.Rect.MakeXYWH(x - 90, H - 120 - hh * q, 180, hh * q), fill(GOLD, .15 + k * .12))
        text(c, "THE RISE", cx, 200, 120, "disp", WHITE, ap(t, .2))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        def inner(cc, sx, sy, sw, sh_): man(cc, sx + sw / 2, sy + sh_ + 40, sw / 420)
        tv(c, cx - 380, cy + 120, 560, a=ap(t, .1), inner=inner, glow=.5 + .5 * math.sin(t * 5))
        tv(c, cx + 380, cy + 120, 560, a=ap(t, d * .4), inner=inner, glow=.5 + .5 * math.sin(t * 4 + 1))
        label(c, "MORNING TELEVISION", cx - 380, 200, 28, seg(t, .2, 1.2))
        label(c, "THE TONIGHT SHOW", cx + 380, 200, 28, seg(t, d * .45, d * .8))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        hardback(c, cx, cy + 90, 300, rot=-4 * (1 - eo(seg(t, 0, 1))), a=ap(t, .1), glow=.6)
        label(c, "1980 · WRITTEN WITH STAN REDDING", cx, 120, 30, seg(t, d * .35, d * .8))
        text(c, "\u201cWrite a book.\u201d  (one account)", cx, 210, 42, "serif", WHITE, ap(t, .4) * .85)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        reel(c, cx - 430, cy + 60, 170, a=ap(t, .1), rot=t * .8)
        doc(c, cx + 300, cy + 90, 400, rot=4, a=ap(t, .2), head="FILM RIGHTS", lines=("Catch Me If You Can", "Flat fee", "1980"), p=seg(t, .4, 2.0))
        counter_text(c, 250000 * eo(seg(t, d * .3, d * .8)), cx, 170, 100, color=GOLD)
        text(c, "by one report", cx, 240, 34, "serif", WHITE, ap(t, d * .5) * .75)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        podium(c, cx, H - 230, 280)
        crowd(c, cx, H + 40, n=11, s=.75, spread=170, t=t)
        chip(c, "$20,000 - $30,000 A TALK", cx, 140, a=ap(t, d * .45), size=46)
        text(c, "teaching companies to stop fraud", cx, 250, 42, "serif", WHITE, ap(t, .3) * .85)
        text(c, "(reported fees)", cx, 300, 30, "serif", WHITE, ap(t, d * .5) * .6)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        reel(c, cx - 380, cy + 40, 200, rot=t * 1.2)
        label(c, "2002 · THE FILM", cx - 380, 160, 34, seg(t, .1, 1.0))
        marquee(c, cx + 380, cy - 60, 560, a=ap(t, d * .6), t=t)
        text(c, "a Spielberg film · then a musical", cx, H - 90, 42, "serif", WHITE, ap(t, d * .3) * .85)
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        c.drawCircle(cx - 200, cy + 80, 400, fill(GOLD, .14, 120))
        man(c, cx - 200, H - 20, 1.7)
        text(c, "A HERO.", cx - 200, 170, 100, "disp", GOLD, ap(t, .1))
        z = ap(t, d * .55)
        magnifier(c, cx + 560 - (1 - z) * 300, cy, 170, a=z)
        text(c, "But someone was checking.", cx + 480, cy + 330, 44, "serifb", WHITE, z)
        c.restore()

def sc_doubt(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        newspaper(ctx, cx, cy + 60, 760, 860, -2, ["NO EVIDENCE"], "a young reporter checks one story", "SAN FRANCISCO · 1978", a=ap(t, .1), hp=seg(t, .4, d * .7), circle=seg(t, d * .7, d))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        panel(c, cx, cy + 30, 1000, 760)
        label(c, "OKLAHOMA · 1978 · LINE BY LINE", cx, cy - 290, 28, seg(t, .1, 1.0))
        for i, s in enumerate(["PAN AM PILOT", "GEORGIA DOCTOR", "FBI CONTACT", "$2.5 MILLION"]):
            y = cy - 170 + i * 140
            text(c, s, cx - 360, y + 20, 52, "typeb", WHITE, ap(t, .2 + i * .2), align="l")
            cross(c, cx + 340, y, 34, seg(t, d * .3 + i * d * .15, d * .3 + i * d * .15 + .4))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        banknote(c, cx, cy + 260, 520, rot=-6 + 3 * math.sin(t), a=ap(t, .3), txt="3")
        quote_card(c, cx, cy - 120, 1200, "I'd say this guy is as phony as a three-dollar bill.", "A PAN AM SPOKESMAN, 1978", p=seg(t, .1, d * .6))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        hospital(c, cx, H - 120, 1000, lit=.0)
        doctor(c, cx, H - 60, 1.0, a=.5)
        cross(c, cx, H - 300, 120, seg(t, d * .5, d * .8))
        label(c, "THE GEORGIA HOSPITAL", cx, 110, 30, seg(t, .1, 1.0))
        text(c, "No overnight pediatrician shift like that.", cx, 200, 52, "serifb", WHITE, ap(t, d * .3))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        doc(c, cx - 330, cy + 90, 420, rot=-4, a=ap(t, .1), head="STATE BAR", lines=("Name: Abagnale", "Aliases: all", "Exam taken: none"), p=seg(t, .3, d * .5), sig=0)
        doc(c, cx + 330, cy + 90, 420, rot=4, a=ap(t, d * .45), head="PAYROLL", lines=("Attorney General", "Search: Abagnale", "Result: no trace"), p=seg(t, d * .5, d * .9), sig=0)
        label(c, "LOUISIANA", cx, 110, 34, seg(t, .1, 1.0))
        stamp(c, "NO RECORD", cx, cy + 120, 90, seg(t, d * .8, d * .8 + .3), rot=-8)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        quote_card(c, cx, cy, 1300, "The man is not an imposter, he is a liar.", "FIRST ASSISTANT ATTORNEY GENERAL OF LOUISIANA, 1981", p=seg(t, d * .2, d * .7), size=58)
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        f = seg(t, d * .3, d)
        for k in range(3):
            c.save(); c.translate(cx - 600 + k * 120, cy + 180 + k * 30); c.scale(.35, .35)
            newspaper(ctx, 0, 0, 760, 860, -6 + k * 5, ["NO EVIDENCE"], "", "1978", a=1 - .7 * f)
            c.restore()
        hardback(c, cx + 300, cy + 60, lerp(200, 380, eo(f)), glow=f)
        text(c, "local papers · no internet", cx - 480, 170, 40, "serif", WHITE, ap(t, .2) * .85)
        text(c, "THE LEGEND KEPT GROWING", cx, H - 70, 64, "disp", GOLD, ap(t, d * .6))
        c.restore()

def sc_trick(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        text(c, "HOW THE STORY WORKED", cx, 220, 96, "disp", WHITE, ap(t, .1))
        for k, s in enumerate(["TOO BIG", "BLUR IT", "BORROW TRUST", "COPIES = PROOF", "NEVER STOP"]):
            x = cx - 680 + k * 340; q = ap(t, .4 + k * .25)
            panel(c, x, cy + 120, 300, 260, q)
            text(c, str(k + 1), x, cy + 90, 90, "disp", GOLD, q)
            text(c, s, x, cy + 190, 30, "sansb", WHITE, q)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        step_head(c, cx, 1, "Too big to check", t)
        globe(c, cx, cy + 200, 270, rot=t * .05, pins=26)
        for k in range(4):
            text(c, "?", cx - 520 + k * 340 + (k > 1) * 360, cy + 180 + (k % 2) * 120, 110, "disp", GOLD, ap(t, d * .4 + k * .2) * .8)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        step_head(c, cx, 2, "Blur the details", t)
        card(c, cx, cy + 140, 780, 500, rot=-2, color="#efe6cc")
        for i, s in enumerate(["Victim:", "Bank:", "Hotel:", "Airline:"]):
            typed(c, s, 60, 90 + i * 110, 42, 1, "typeb", "#1d1a14")
            c.drawRect(skia.Rect.MakeXYWH(260, 55 + i * 110, 440 * eo(seg(t, .5 + i * .3, 1 + i * .3)), 50), fill("#14110c"))
        c.restore()
        text(c, "\u201cnames changed\u201d · \u201ctoo embarrassed\u201d", cx, H - 45, 44, "serifb", GOLD, ap(t, d * .55))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        step_head(c, cx, 3, "Borrow trust", t)
        def inner(cc, sx, sy, sw, sh_): man(cc, sx + sw / 2, sy + sh_ + 40, sw / 420)
        tv(c, cx - 560, cy + 220, 380, a=ap(t, .2), inner=inner)
        tv(c, cx, cy + 220, 380, a=ap(t, d * .3), inner=inner)
        hardback(c, cx + 560, cy + 210, 200, a=ap(t, d * .6))
        for k, (s, x) in enumerate([("GAME SHOW", cx - 560), ("TALK SHOW", cx), ("BOOK", cx + 560)]):
            label(c, s, x, cy + 440, 26, seg(t, .3 + k * d * .3, .9 + k * d * .3))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        step_head(c, cx, 4, "The copies become the proof", t)
        n = int(1 + 23 * eo(seg(t, .3, d * .9)))
        for i in range(n):
            x = cx - 690 + (i % 8) * 197; y = cy + 30 + (i // 8) * 170
            if i % 3 == 1: reel(c, x, y + 20, 52, rot=t + i)
            else: hardback(c, x, y + 30, 90, rot=(i % 5 - 2) * 3)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        step_head(c, cx, 5, "Never stop telling it", t)
        podium(c, cx, H - 120, 260)
        yr = int(lerp(1977, 2022, eo(seg(t, .3, d * .95))))
        text(c, str(yr), cx - 560, cy + 160, 150, "disp", GOLD, ap(t, .2))
        text(c, "on stage · in books · in interviews", cx + 520, cy + 160, 38, "serif", WHITE, ap(t, d * .3) * .85)
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        text(c, "NOT ON A BANK.", cx, 260, 110, "disp", WHITE, ap(t, d * .15))
        text(c, "ON ALL OF US.", cx, 390, 110, "disp", GOLD, ap(t, d * .35))
        q = ap(t, d * .6)
        folders(c, cx - 60, H - 120, 6, seg(t, d * .55, d), a=q)
        magnifier(c, cx + 200, H - 300, 120, a=q)
        c.restore()

def sc_logan(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        c.drawCircle(cx + 200, cy, 380, fill("#ffcf7a", .08, 100))
        man(c, cx, H - 20, 1.6, rim=PRESS, glasses=True, tie=False)
        c.drawLine(cx + 330, H - 260, cx + 420, H - 460, stroke("#6b7385", 10)); c.drawOval(skia.Rect.MakeXYWH(cx + 360, H - 520, 150, 70), fill("#ffcf7a", .9))
        label(c, "ALAN LOGAN · SCIENCE WRITER", cx, 130, 34, seg(t, .1, 1.2))
        text(c, "He had grown suspicious.", cx, 230, 50, "serifb", WHITE, ap(t, d * .45))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        folders(c, cx, H - 140, 10, seg(t, .2, d * .8))
        for k, s in enumerate(["PRISON FILES", "OLD NEWSPAPERS", "PEOPLE WHO KNEW HIM"]):
            chip(c, s, cx, 150 + k * 110, a=ap(t, .3 + k * d * .25), size=42, color=GOLD if k != 2 else PRESS)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        hardback(c, cx, cy + 110, 320, title=("THE GREATEST", "HOAX ON", "EARTH"), year="2020", color="#1f3a5a", glow=ap(t, .5))
        label(c, "WHAT HE FOUND", cx, 140, 36, seg(t, .1, 1.0))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        label(c, "NEW YORK STATE ARCHIVES", cx, 110, 34, seg(t, .1, 1.0))
        inmate_card(c, cx, cy + 90 + (1 - eo(seg(t, 0, 1))) * 400, 1000, rot=-1, p=seg(t, d * .25, d * .6), num_glow=seg(t, d * .7, d * .9))
        text(c, "INMATE No. 25367", cx, 200, 60, "disp", GOLD, ap(t, d * .75))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        inmate_card(c, cx, cy + 120, 1000, rot=-1, p=1, circ=seg(t, d * .2, d * .6))
        text(c, "JULY 1965  to  CHRISTMAS EVE 1968", cx, 140, 58, "disp", WHITE, ap(t, .2))
        text(c, "(apart from a short spell on parole)", cx, 210, 34, "serif", WHITE, ap(t, d * .6) * .75)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        x0, x1 = cx - 560, cx + 560
        def X(age): return x0 + (x1 - x0) * (age - 15) / 7
        label(c, "HIS AGE", cx, 120, 30, seg(t, .1, 1))
        for age in range(15, 23):
            text(c, str(age), X(age), cy - 160, 40, "disp", "#9aa3b5", ap(t, .2))
        q1 = eo(seg(t, .2, d * .4)); q2 = eo(seg(t, d * .45, d * .85))
        c.drawRoundRect(skia.Rect.MakeXYWH(X(16), cy - 80, (X(21) - X(16)) * q1, 90), 30, 30, fill(GOLD, .9))
        text(c, "HE SAID: FLYING THE WORLD", (X(16) + X(21)) / 2, cy - 20, 36, "sansb", INK, q1)
        c.drawRoundRect(skia.Rect.MakeXYWH(X(17.25), cy + 60, (X(20.67) - X(17.25)) * q2, 90), 30, 30, fill(CELL))
        text(c, "THE RECORD: GREAT MEADOW", (X(17.25) + X(20.67)) / 2, cy + 120, 34, "sansb", WHITE, q2)
        text(c, "17 when he went in. 20 when he came out.", cx, H - 120, 46, "serifb", WHITE, ap(t, d * .6))
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        plane(c, cx, 275, .55, a=.5)
        cross(c, cx, 275, 80, seg(t, .3, .9), a=.9)
        c.drawRect(skia.Rect.MakeXYWH(cx - 360, cy + 20, 720, 520), fill("#0d1018"))
        man(c, cx, H - 20, 1.25, rim=FRANK, a=.85)
        bars(c, cx - 360, cy + 20, 720, 520, n=8, color="#3a4152")
        text(c, "NOT IN A COCKPIT.", cx, 140, 76, "disp", WHITE, ap(t, d * .2))
        text(c, "IN A CELL.", cx, 470, 96, "disp", RED, ap(t, d * .5))
        c.restore()

def sc_record(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    TL = lambda t, p, blocks, hi=-1: timeline(c, cx - 820, cx + 820, H - 170, p=p, blocks=blocks, hi=hi)
    t, a, d = beat(ctx, 0)
    if a > 0:
        text(c, "THE PAPER TRAIL", cx, 300, 120, "disp", WHITE, ap(t, .1))
        label(c, "IN CUSTODY, FROM THE RECORDS", cx, 400, 30, seg(t, .3, 1.2), RED)
        TL(t, 0, 0)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        car(c, cx - 380, cy + 60, 1.4)
        label(c, "1965 · CALIFORNIA", cx - 380, 160, 30, seg(t, .1, 1))
        text(c, "a stolen Ford Mustang", cx - 380, 240, 44, "serifb", WHITE, ap(t, .3))
        chip(c, "ARRESTED BY THE FBI", cx + 420, cy - 120, a=ap(t, d * .3), size=40, color=PRESS)
        chip(c, "THEN: GREAT MEADOW", cx + 420, cy + 20, a=ap(t, d * .6), size=40, color=RED)
        TL(t, seg(t, d * .55, d * 1.3) * .45, 1)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        house(c, cx - 420, H - 290, 460, lit=.9)
        pilot(c, cx + 60, H - 290, .9)
        label(c, "FEBRUARY 1969 · BATON ROUGE", cx, 110, 30, seg(t, .1, 1))
        chip(c, "POSING AS A TWA PILOT", cx + 60, 240, a=ap(t, d * .2), size=40)
        counter_text(c, 1200 * eo(seg(t, d * .45, d * .75)), cx + 560, cy - 20, 90, color=GOLD, fmt="~${:,}")
        text(c, "taken from the family (reports)", cx + 560, cy + 40, 30, "serif", WHITE, ap(t, d * .6) * .8)
        stamp(c, "ARRESTED", cx + 560, cy + 170, 60, seg(t, d * .8, d * .8 + .3), rot=-7)
        TL(t, 1, 1)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        for k, (s, x) in enumerate([("FRANCE", cx - 330), ("SWEDEN", cx + 330)]):
            q = ap(t, .2 + k * d * .25)
            c.drawRect(skia.Rect.MakeXYWH(x - 220, cy - 260, 440, 380), fill("#0d1018", q))
            bars(c, x - 220, cy - 260, 440, 380, n=6, color="#3a4152")
            label(c, s, x, cy + 180, 40, seg(t, .3 + k * d * .25, 1.2 + k * d * .25))
        text(c, "LATE 1969", cx, 110, 40, "disp", WHITE, ap(t, .1))
        text(c, "June 1970: sent back to America", cx, cy + 270, 44, "serifb", GOLD, ap(t, d * .65))
        TL(t, seg(t, 0, d * .6) * .4 + .25, 2, hi=1)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        n = int(10 * eo(seg(t, d * .25, d * .75)) + .5)
        for i in range(n):
            check(c, cx - 680 + (i % 5) * 340, cy - 80 + (i // 5) * 170, 300, rot=(i % 3 - 1) * 4, amount="$", n=i)
        label(c, "THE PAN AM CHECKS · BY LOGAN'S COUNT", cx, 110, 30, seg(t, .1, 1))
        text(c, f"{n} CHECKS", cx - 340, H - 290, 70, "disp", WHITE, ap(t, d * .3))
        text(c, "UNDER $1,500", cx + 340, H - 290, 70, "disp", GOLD, ap(t, d * .75))
        TL(t, 1, 2)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        c.drawRect(skia.Rect.MakeXYWH(cx - 700, cy - 300, 560, 440), fill("#0d1018"))
        bars(c, cx - 700, cy - 300, 560, 440, n=7, color="#3a4152")
        person(c, lerp(cx - 120, cx + 520, eo(seg(t, d * .3, d * .7))), cy + 140, 300, rim=FRANK, step=t * .8)
        label(c, "NOVEMBER 1970 · GEORGIA", cx, 110, 30, seg(t, .1, 1))
        chip(c, "ESCAPED A COUNTY JAIL", cx + 420, cy - 220, a=ap(t, d * .3), size=36)
        chip(c, "CAUGHT IN NEW YORK · 4 DAYS LATER", cx + 300, cy - 90, a=ap(t, d * .7), size=34, color=PRESS)
        TL(t, seg(t, d * .5, d) * .5 + .5, 3, hi=2)
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        text(c, "TEN YEARS · PAROLED 1974", cx, 230, 84, "disp", WHITE, ap(t, .1))
        text(c, "Free between 1965 and 1970? Only a few months, by one estimate.", cx, 340, 44, "serifb", GOLD, ap(t, d * .45))
        TL(t, 1, 3)
        c.restore()

def sc_answer(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        man(c, cx, H - 20, 1.7)
        text(c, "WHAT DOES ABAGNALE SAY?", cx, 160, 84, "disp", WHITE, ap(t, .1))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        quote_card(c, cx, cy + 30, 1500, "I impersonated a doctor for a few days, I was a lawyer for a few days. In the book, it's like I am doing this for a year.", "ABAGNALE TO USA TODAY, 2002", p=seg(t, d * .2, d * .8), size=48)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        hardback(c, cx - 520, cy + 60, 260, rot=-5)
        text(c, "\u201cover-dramatized", cx + 200, cy - 140, 64, "serifb", WHITE, ap(t, .2))
        text(c, "and exaggerated\u201d", cx + 200, cy - 60, 64, "serifb", WHITE, ap(t, .5))
        label(c, "ABAGNALE ON HIS CO-WRITER, 2002", cx + 200, cy + 10, 24, seg(t, .6, 1.4))
        chip(c, "NEVER ON THE TEN MOST WANTED LIST", cx + 200, cy + 200, a=ap(t, d * .55), size=38, color=RED)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        doc(c, cx - 360, cy + 80, 440, rot=-4, a=ap(t, .1), head="UNIVERSITY", lines=("Faculty: no record", "Staff: no record"), p=seg(t, .3, d * .45), sig=0, tag_="ILLUSTRATION")
        doc(c, cx + 360, cy + 80, 440, rot=4, a=ap(t, d * .45), head="THE FBI", lines=("Lectures: from", "time to time", "Honors claimed:", "denied"), p=seg(t, d * .5, d * .95), sig=0, tag_="ILLUSTRATION")
        label(c, "WHAT THE INSTITUTIONS SAY", cx, 110, 30, seg(t, .1, 1))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        quote_card(c, cx, cy, 1400, "I have not read the book, nor do I think it is worthy of a comment.", "ABAGNALE, BY EMAIL, ON LOGAN'S BOOK", p=seg(t, d * .1, d * .7), size=54)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        man(c, cx - 520, H - 20, 1.3, rim=PRESS, tie=False)
        man(c, cx + 520, H - 20, 1.3)
        mic(c, cx - 330, cy + 40, .9)
        inmate_card(c, cx, cy + 80, 520, rot=-6 + 4 * math.sin(t), a=ap(t, d * .3))
        label(c, "LAS VEGAS · 2022", cx, 110, 32, seg(t, .1, 1))
        text(c, "a podcaster with the prison card", cx, 190, 44, "serifb", WHITE, ap(t, .3))
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        man(c, cx, H - 20, 1.4)
        for k, x in enumerate((cx - 600, cx + 600)):
            if k == 0: hardback(c, x, cy + 120, 200)
            else: reel(c, x, cy + 120, 110, rot=t)
        stamp(c, "HE DENIES LYING", cx, 200, 84, seg(t, .1, .5), rot=-4)
        text(c, "Not responsible for the book, the film or the musical, he says.", cx, 340, 42, "serifb", WHITE, ap(t, d * .4))
        c.restore()

def sc_parks(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        house(c, cx, H - 120, 700, lit=.8)
        text(c, "THE PEOPLE", cx, 180, 110, "disp", WHITE, ap(t, .2))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        house(c, cx - 200, H - 120, 720, lit=1, door=eo(seg(t, .2, 1.2)))
        person(c, lerp(cx + 700, cx + 260, eo(seg(t, .3, d * .8))), H - 110, 340, rim=FRANK, step=t)
        label(c, "BATON ROUGE · 1969", cx, 110, 30, seg(t, .1, 1))
        text(c, "a charming young \u201cpilot\u201d", cx + 420, 220, 44, "serifb", GOLD, ap(t, d * .5))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        house(c, cx - 450, H - 120, 520, lit=.5)
        house_key(c, cx + 300, cy + 60, 2.0, rot=-20 + 5 * math.sin(t), glow=ap(t, d * .4))
        label(c, "1981 · THE MOTHER, TO A LOCAL PAPER", cx, 110, 28, seg(t, .1, 1))
        text(c, "He kept a key to the house.", cx + 300, cy + 300, 50, "serifb", WHITE, ap(t, d * .5))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        house_key(c, cx, cy - 60, 2.2, rot=-15, glow=.6 + .3 * math.sin(t * 2))
        text(c, "She no longer trusted people", cx, H - 230, 56, "serifb", WHITE, ap(t, .3))
        text(c, "the way she used to.", cx, H - 150, 56, "serifb", WHITE, ap(t, .8))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        c.drawLine(cx, 140, cx, H - 60, stroke("#2e3446", 4))
        label(c, "THE FILM", cx - 480, 130, 34, seg(t, .1, 1))
        reel(c, cx - 560, cy + 40, 150, rot=t)
        plane(c, cx - 420 + t * 40, cy - 160, .7, a=.7, rot=-8)
        label(c, "THE RECORD", cx + 480, 130, 34, seg(t, d * .4, d * .4 + 1), RED)
        q = ap(t, d * .45)
        house(c, cx + 480, H - 140, 420, a=q, lit=.4)
        house_key(c, cx + 480, H - 470, 1.0, a=q, rot=-15, glow=q * .5)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        studio(c, W, H, dim=.6)
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#000000", .45))
        text(c, "It always looks like a game,", cx, 220, 64, "serifb", WHITE, ap(t, .2))
        text(c, "from the outside.", cx, 310, 64, "serifb", GOLD, ap(t, d * .45))
        c.restore()

def sc_end(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        hardback(c, cx, cy + 90, 300, glow=.7 + .3 * math.sin(t * 2))
        label(c, "SOUTH CAROLINA · TODAY", cx, 120, 32, seg(t, .1, 1.2))
        text(c, "still one of the best-known true stories", cx, H - 60, 44, "serif", WHITE, ap(t, d * .5) * .85)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        folders(c, cx - 360, H - 140, 9, 1)
        label(c, "LOGAN'S RECORDS", cx - 360, 140, 30, seg(t, .1, 1))
        chip(c, "CHECKED AGAIN: BACKED UP", cx - 360, 230, a=ap(t, d * .25), size=36, color=PRESS)
        man(c, cx + 480, H - 20, 1.3)
        text(c, "Never answered", cx + 480, 200, 54, "serifb", WHITE, ap(t, d * .55))
        text(c, "point by point.", cx + 480, 270, 54, "serifb", GOLD, ap(t, d * .65))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        for k, f in enumerate((pilot, doctor, lawyer, professor)):
            f(c, cx - 790 + k * 250, H - 40, .85, a=ap(t, .1 + k * .2))
        inmate_card(c, cx + 480, cy + 140, 640, rot=3, a=ap(t, d * .5), num_glow=.6)
        text(c, "WHICH LIFE IS REAL?", cx, 160, 96, "disp", WHITE, ap(t, d * .3))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        inmate_card(c, cx, cy + 120, 900, rot=-1, num_glow=.5)
        text(c, "ACCOUNTS DIFFER.", cx, 140, 80, "disp", WHITE, ap(t, .1))
        text(c, "THE PAPERWORK DOESN'T.", cx, 235, 80, "disp", GOLD, ap(t, d * .45))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        f = eo(seg(t, d * .3, d * .8))
        check(c, cx, cy + 120, 700, rot=-3, a=1 - f)
        hardback(c, cx, cy + 120, 320, a=f, glow=f)
        text(c, "HIS GREATEST CON?", cx, 150, 90, "disp", WHITE, ap(t, .1))
        text(c, "A STORY.", cx, 260, 90, "disp", GOLD, ap(t, d * .7))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        studio(c, W, H)
        for i, x in enumerate([cx - 470, cx, cx + 470]):
            speech(c, "My name is Frank Abagnale.", x, 230 + (i % 2) * 70, 30, seg(t, .1 + i * d * .2, .1 + i * d * .2 + .8))
        label(c, "1977", cx, 70, 30, seg(t, .1, .8))
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        studio(c, W, H, empty=True, lights=1 - .5 * seg(t, 0, d))
        text(c, "STILL WAITING.", cx, 260, 110, "disp", GOLD, ap(t, .4))
        c.restore()

def sc_outro(ctx):
    c, cx, cy, t = ctx.c, ctx.cx, ctx.cy, ctx.t
    stamp(c, "CASE CLOSED", cx, cy - 110, 150, seg(t, .15, .45), rot=-5)
    label(c, "CASE CLOSED FILES", cx, cy + 110, 30, seg(t, .6, 1.4), GOLD)
    text(c, "New case every week. Subscribe so you don't miss it.", cx, cy + 210, 40, "serif", WHITE, ap(t, 1.1))

SCENES = {k[3:]: v for k, v in list(globals().items()) if k.startswith("sc_") and callable(v)}
HITS = [("cold", 3, 0, .85), ("legend", 5, 0, .62), ("doubt", 1, 0, .32), ("doubt", 1, 0, .47), ("doubt", 1, 0, .62), ("doubt", 1, 0, .77),
        ("doubt", 4, 0, .82), ("logan", 3, 0, .72), ("logan", 6, 0, .52), ("record", 2, 0, .82), ("answer", 6, 0, .12),
        ("outro", -1, .15, 0)]
SHORT_HITS = [("logan", 3, 0, .72), ("logan", 6, 0, .52)]
WARM = {}

THUMB_WORDS = [(["NOT A", "PILOT."], 165), (["IN A", "CELL."], 175), (["HIS REAL", "RECORD"], 140)]
def thumbnail(c, W, H, word):
    word, size = word
    sh = skia.GradientShader.MakeRadial(center=(W * .36, H * .52), radius=900, colors=[col("#3a3220"), col("#16141c"), col("#07080b")], positions=[0, .5, 1])
    c.drawPaint(skia.Paint(Shader=sh))
    bars(c, -40, -20, W * .75, H + 40, n=9, color="#20242f")
    c.drawCircle(W * .34, H * .55, 300, fill(GOLD, .22, 90))
    inmate_card(c, W * .3, H * .56, 660, rot=-5, num_glow=1.0)
    pilot(c, W * .93, H + 40, 1.1)
    for i, ln in enumerate(word):
        sz = size
        while tw(ln, "sansb", sz) > 400: sz -= 6
        big_word(c, ln, W * .74, H * .26 + i * size * 1.02, sz, "#ffd36b" if i == len(word) - 1 else "#ffffff")

# ---------------- the Short (60-100 s, 9:16) ----------------
from shorts import hook_card, cta_card
def _art(c, cx, cy, t, d):
    q = .35 * eo(seg(t, 0, .8)); c.saveLayerAlpha(None, int(255 * q)); inmate_card(c, cx, cy + 340, 760, rot=-5, blur=1); c.restore()
SCENES["hook_a"] = hook_card(["CATCH ME IF YOU CAN", "WAS A TRUE STORY.", "OR WAS IT?"], stamp_text="CASE 015", prop=_art, rim=GOLD)
SCENES["cta_a"] = cta_card("CASE 015 · THE REAL STORY", "FULL CASE")
SHORT_HITS += [("hook_a", -1, .15, .62)]
SHORT_VIEW = {}

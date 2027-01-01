from lib import *

HULL = GOLD           # George Hull
LAW = "#7fa7d9"       # scientists / the law (blue)
BRIT = "#9aa3b5"      # other men (grey)
FOL = "#c9b38a"       # Newell, crowds (wheat)
COIN = "#e8c25a"
BARN = "#d9704f"      # Barnum (red)
STONE = "#bdb5a3"     # gypsum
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

def courtroom(c, W, H, a=1.0, lab="UNITED STATES DISTRICT COURT", base=640):
    c.drawRect(R(0, 0, W, H), fill("#120d0a", a))
    for k in range(9): c.drawRect(R(k * W / 8 - 30, 0, 60, base), fill("#1c140e", a))
    bench(c, W / 2, base, w=1500, a=a, lab=lab)
    c.drawRect(R(0, base, W, H - base), fill("#1a120c", a))
    for k in range(3): c.drawRect(R(0, base + 120 + k * 120, W, 26), fill("#2a1c12", a))


# ------------------------------------------------------------------ new for 019 (reusable)
def _cap(x0, y0, x1, y1, r):
    """capsule path between two points"""
    L = math.hypot(x1 - x0, y1 - y0); P = skia.Path()
    P.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-r, -r, L + 2 * r, 2 * r), r, r))
    m = skia.Matrix(); m.setRotate(math.degrees(math.atan2(y1 - y0, x1 - x0))); m.postTranslate(x0, y0)
    P.transform(m); return P
def _ell(x, y, rx, ry):
    P = skia.Path(); P.addOval(skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry)); return P
def _union(paths):
    out = paths[0]
    for q in paths[1:]: out = skia.Op(out, q, skia.PathOp.kUnion_PathOp)
    return out
_GP = {}
def giant_path():
    if "g" not in _GP:
        body = [_ell(.055, -.005, .05, .058), _cap(.09, .0, .15, .0, .032), _ell(.28, .0, .16, .076), _ell(.44, .018, .075, .064),
                _cap(.45, .02, .67, -.015, .052), _cap(.67, -.015, .89, .04, .04), _cap(.89, .045, .955, -.025, .027)]
        arm = [_cap(.18, -.045, .3, .03, .03), _cap(.3, .03, .4, .0, .026)]
        _GP["g"] = _union(body + arm); _GP["arm"] = _union(arm); _GP["leg"] = _cap(.45, .02, .67, -.015, .052)
        _GP["back"] = _union([_cap(.46, .035, .7, .055, .046), _cap(.7, .055, .9, .075, .034), _cap(.9, .075, .96, .02, .024)])
    return _GP["g"], _GP["arm"], _GP["leg"]

def giant(c, x, y, L, a=1.0, reveal=1.0, pores=0.0, marks=0.0, hair=0.0, glow=0.0, stain=0.0, outline=0.0, color=STONE, seed=4, mark_circles=0.0):
    """The stone man lying on his side, head left. (x, y) = head end on the body's centre line, L = length in px.
    reveal 0..1 uncovers from the feet; pores = needle holes; marks = fresh tool marks; hair = beard/hair (carving stage);
    stain = acid browning; outline = gold line-drawing mode (idea / blueprint); mark_circles = red circles on tool marks."""
    if a <= 0 or reveal <= 0: return
    G, ARM, LEG = giant_path()
    c.save(); c.translate(x, y); c.scale(L, L)
    if reveal < 1: c.clipRect(skia.Rect.MakeLTRB(1 - reveal - .02, -.3, 1.2, .3))
    if glow: c.drawPath(G, fill(GOLD, .35 * glow * a, .06))
    if outline > 0:
        pm = skia.PathMeasure(G, False); c.drawPath(G, stroke(GOLD, 3 / L, a * outline))
        c.drawPath(ARM, stroke(GOLD, 2 / L, a * outline * .7)); c.drawPath(LEG, stroke(GOLD, 2 / L, a * outline * .7))
        c.restore(); return
    base = mix(color, "#8a6a44", stain)
    sh = skia.GradientShader.MakeLinear(points=[(0, -.09), (0, .09)], colors=[col(mix(base, "#ffffff", .18), a), col(mix(base, "#1a1510", .45), a)])
    c.drawPath(G, fill("#000000", .5 * a, .02))
    c.drawPath(_GP["back"], fill(mix(base, "#000000", .35), a)); c.drawPath(_GP["back"], stroke(mix(base, "#000000", .6), 2 / L, a))
    c.drawPath(G, skia.Paint(Shader=sh, AntiAlias=True))
    c.save(); c.clipPath(G, True)
    rnd = random.Random(seed)
    if stain > 0:
        for k in range(26): c.drawCircle(rnd.uniform(0, 1), rnd.uniform(-.09, .09), rnd.uniform(.01, .04), fill("#5a3a1c", .22 * stain * a, .01))
    if pores > 0:
        rnd = random.Random(seed + 1)
        for k in range(900):
            px, py = rnd.uniform(0, 1), rnd.uniform(-.09, .09)
            if px > pores: continue
            c.drawCircle(px, py, .0016, fill("#3a3226", .55 * a))
    if marks > 0:
        rnd = random.Random(seed + 2)
        for k in range(18):
            px, py = rnd.uniform(.12, .9), rnd.uniform(-.06, .06); ang = rnd.uniform(-.6, .6)
            c.drawLine(px, py, px + .03 * math.cos(ang), py + .03 * math.sin(ang), stroke("#f4efe4", .0035, .8 * marks * a))
            if mark_circles > 0 and k % 6 == 0: c.drawCircle(px + .015, py, .028, stroke(RED, .005, a * mark_circles))
    c.restore()
    c.drawPath(G, stroke(mix(base, "#000000", .5), 2.2 / L, a))
    c.drawPath(ARM, stroke(mix(base, "#000000", .45), 1.8 / L, a * .8))
    c.drawLine(.03, -.018, .055, -.016, stroke("#3a3226", 2 / L, a * .8))      # closed eye
    c.drawLine(.01, .022, .035, .026, stroke("#3a3226", 1.6 / L, a * .6))       # mouth
    if hair > 0:
        H_ = skia.Path(); H_.addArc(skia.Rect.MakeLTRB(.005, -.066, .105, .05), 180, 200); c.drawPath(H_, stroke("#6a604e", .02, a * hair))
        B_ = skia.Path(); B_.moveTo(.0, .01); B_.cubicTo(.0, .09, .09, .09, .095, .02); c.drawPath(B_, fill("#6a604e", a * hair))
    c.restore()

def ground(c, W, top, a=1.0, H=1080):
    """field surface + soil cross-section below 'top'"""
    c.drawRect(R(0, top, W, H - top), fill("#2a1f16", a))
    for k in range(5): c.drawRect(R(0, top + 60 + k * 90, W, 28), fill("#332619", a * .8))
    c.drawRect(R(0, top - 6, W, 14), fill("#3b4a2a", a))
    rnd = random.Random(5)
    for k in range(60):
        x = rnd.uniform(0, W); c.drawLine(x, top - 4, x + rnd.uniform(-6, 6), top - 20 - rnd.uniform(0, 14), stroke("#4f6a35", 3, a))

def pit(c, cx, top, w, depth, a=1.0, p=1.0):
    """hole dug into the ground (cross-section), p = how deep it is dug so far"""
    d = depth * p
    P = skia.Path(); P.moveTo(cx - w / 2, top); P.lineTo(cx + w / 2, top); P.lineTo(cx + w / 2 - 30, top + d); P.lineTo(cx - w / 2 + 30, top + d); P.close()
    c.drawPath(P, fill("#120d09", a)); c.drawPath(P, stroke("#4a3826", 4, a))

def shovel(c, x, y, s, rot=0, a=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.drawLine(0, -170, 0, 0, stroke("#6b4a2b", 10, a)); c.drawLine(-22, -170, 22, -170, stroke("#6b4a2b", 10, a))
    P = skia.Path(); P.moveTo(-28, 0); P.lineTo(28, 0); P.lineTo(22, 60); P.quadTo(0, 80, -22, 60); P.close(); c.drawPath(P, fill("#8d93a8", a))
    c.restore()

def digger(c, x, y, h, t, a=1.0, rim="#2b3044", phase=0.0):
    k = .5 + .5 * math.sin(t * 4 + phase)
    person(c, x, y, h, a=a, rim=rim, crouch=.3 + .3 * k, arms=.6 * k)
    shovel(c, x + h * .12, y - h * (.45 - .2 * k), h / 320, rot=-25 + 30 * k, a=a)
    if k > .8:
        for j in range(4): c.drawCircle(x + h * .3 + j * 12, y - h * .4 - j * 14, 6, fill("#4a3826", a))

def preacher(c, x, y, s, a=1.0, rim=BRIT):
    figure(c, x, y, s, a=a, hat=False, rim=rim)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawRoundRect(skia.Rect.MakeXYWH(-34, -172, 68, 20), 8, 8, fill("#f4efe4", a))
    c.drawRect(skia.Rect.MakeXYWH(-8, -156, 16, 60), fill("#f4efe4", a * .0)); c.restore()

def tophat(c, x, y, s, a=1.0, rim=BARN, color="#07080b"):
    """Bust in a tall top hat with a bow tie (silhouette)."""
    if a <= 0: return
    figure(c, x, y, s, color=color, a=a, hat=False, rim=rim)
    c.save(); c.translate(x, y); c.scale(s, s)
    B = skia.Path(); B.addOval(skia.Rect.MakeLTRB(-92, -268, 92, -240))
    C = skia.Path(); C.moveTo(-54, -254); C.lineTo(-60, -400); C.lineTo(60, -400); C.lineTo(54, -254); C.close()
    for Q in (B, C):
        c.drawPath(Q, fill(rim, a * .4, 14))
    for Q in (B, C): c.drawPath(Q, fill(color, a))
    for Q in (B, C): c.drawPath(Q, stroke(rim, 2.5, a * .85))
    c.drawRect(skia.Rect.MakeLTRB(-56, -290, 56, -272), fill(rim, a * .8))
    bow = skia.Path(); bow.moveTo(0, -150); bow.lineTo(-34, -168); bow.lineTo(-34, -132); bow.close(); bow.moveTo(0, -150); bow.lineTo(34, -168); bow.lineTo(34, -132); bow.close()
    c.drawPath(bow, fill(rim, a * .9)); c.restore()

def cigar(c, x, y, L, a=1.0, t=0.0, rot=-8):
    c.save(); c.translate(x, y); c.rotate(rot)
    c.drawRoundRect(skia.Rect.MakeXYWH(0, -L * .06, L, L * .12), L * .06, L * .06, fill("#6b4327", a))
    c.drawRect(skia.Rect.MakeXYWH(L * .7, -L * .065, L * .09, L * .13), fill(GOLD, a))
    c.drawCircle(L, 0, L * .06, fill("#ff8a3a", a * (.6 + .3 * math.sin(t * 5))))
    c.restore()
    for j in range(5):
        age = (t * .4 + j / 5) % 1
        c.drawCircle(x + L * math.cos(math.radians(rot)) + math.sin(age * 6 + j) * 20, y - 30 - age * 260, 14 + age * 40, fill("#aab0c0", .16 * a * (1 - age), 10))

def bible(c, cx, cy, w, a=1.0, p=1.0, verse=("There were giants", "in the earth", "in those days."), hl=0.0):
    h = w * .62
    c.drawRoundRect(R(cx - w / 2 - 14, cy - h / 2 - 10, w + 28, h + 24), 10, 10, fill("#3a1a14", a))
    for k in (-1, 1):
        P = skia.Path(); x0 = cx; x1 = cx + k * w / 2
        P.moveTo(x0, cy - h / 2 + 10); P.quadTo((x0 + x1) / 2, cy - h / 2 - 14, x1, cy - h / 2); P.lineTo(x1, cy + h / 2); P.quadTo((x0 + x1) / 2, cy + h / 2 - 14, x0, cy + h / 2 + 8); P.close()
        c.drawPath(P, fill("#eee3c8", a))
    c.drawLine(cx, cy - h / 2 + 10, cx, cy + h / 2 + 8, stroke("#8a7a5a", 3, a))
    text(c, "GENESIS 6", cx - w / 4, cy - h / 2 + 60, w * .035, "serifb", "#5a3a22", a, spacing=3)
    rnd = random.Random(3)
    for k in range(9):
        yy = cy - h / 2 + 100 + k * (h - 140) / 9
        c.drawRect(R(cx - w / 2 + 40, yy, (w / 2 - 80) * rnd.uniform(.7, 1), 6), fill("#a89a7a", a * .6))
    for i, ln in enumerate(verse):
        yy = cy - h / 2 + 110 + i * w * .07
        if hl > 0: c.drawRect(R(cx + 30, yy - w * .045, (w / 2 - 70) * eo(hl), w * .06), fill("#e8c45a", .5 * a))
        typed(c, ln, cx + 40, yy, w * .042, clamp(p * len(verse) - i), "serifb", "#2a1a10", a)

def block3d(c, x, y, w, h, dz=80, a=1.0, color=STONE):
    """grey stone block: front face at (x, y) top-left, w x h, with an isometric top/side"""
    top = skia.Path(); top.moveTo(x, y); top.lineTo(x + dz, y - dz * .6); top.lineTo(x + w + dz, y - dz * .6); top.lineTo(x + w, y); top.close()
    side = skia.Path(); side.moveTo(x + w, y); side.lineTo(x + w + dz, y - dz * .6); side.lineTo(x + w + dz, y + h - dz * .6); side.lineTo(x + w, y + h); side.close()
    c.drawRect(R(x + 14, y + 20, w + dz, h), fill("#000000", .45 * a, 18))
    c.drawRect(R(x, y, w, h), fill(color, a)); c.drawPath(top, fill(mix(color, "#ffffff", .25), a)); c.drawPath(side, fill(mix(color, "#000000", .3), a))
    rnd = random.Random(int(w))
    for k in range(7):
        yy = y + rnd.uniform(.1, .9) * h; c.drawLine(x + 6, yy, x + w - 6, yy + rnd.uniform(-8, 8), stroke(mix(color, "#000000", .15), 2, a))

def quarry_wall(c, W, base, a=1.0):
    rnd = random.Random(9)
    P = skia.Path(); P.moveTo(0, base); P.lineTo(0, base - 520)
    for k in range(13): P.lineTo(k * W / 12, base - 520 + rnd.uniform(-40, 40))
    P.lineTo(W, base); P.close(); c.drawPath(P, fill("#5b5a55", a))
    c.save(); c.clipPath(P, True)
    for k in range(9): c.drawRect(R(0, base - 500 + k * 58, W, 22), fill("#7a776e" if k % 2 else "#4a4944", a * .7))
    c.restore(); c.drawRect(R(0, base, W, 1080 - base), fill("#2a2620", a))

def horse(c, x, base, s, a=1.0, t=0.0, color="#07080b", rim=None):
    c.save(); c.translate(x, base); c.scale(s, s)
    ph = math.sin(t * 6)
    st = stroke(color, 16, a)
    for k, (lx, sgn) in enumerate(((-70, 1), (-50, -1), (60, -1), (80, 1))):
        c.drawLine(lx, -120, lx + 14 * ph * sgn, 0, st)
    c.drawOval(R(-100, -190, 220, 90), fill(color, a))
    N = skia.Path(); N.moveTo(90, -170); N.lineTo(150, -260); N.lineTo(185, -240); N.lineTo(130, -140); N.close(); c.drawPath(N, fill(color, a))
    c.drawOval(R(150, -275, 70, 38), fill(color, a))
    c.drawLine(-100, -160, -140, -90, stroke(color, 12, a))
    if rim: c.drawOval(R(-100, -190, 220, 90), stroke(rim, 2, a * .6))
    c.restore()

def wagon(c, x, base, s, a=1.0, t=0.0, load=None, horses=2, tilt=0.0, broken=0.0, moving=True):
    """farm wagon heading right pulled by horses; load(c) draws the cargo at the bed's top-left (0,0), bed 520 wide."""
    c.save(); c.translate(x, base); c.scale(s, s)
    for k in range(horses): horse(c, 640 + k * 60, 0, .8, a=a, t=(t if moving else 0) + k * .4)
    c.drawLine(520, -110, 680, -130, stroke("#3a2a1c", 6, a))
    c.save(); c.rotate(-tilt * 6)
    if load: c.save(); c.translate(20, -150); load(c); c.restore()
    c.drawRect(R(0, -150, 540, 60), fill("#4a3220", a)); c.drawRect(R(0, -150, 540, 60), stroke("#2a1c12", 4, a))
    c.restore()
    for k, wx in enumerate((90, 450)):
        r = 58; c.save(); c.translate(wx, -r + (broken * 30 if k == 1 else 0)); c.rotate((t * 120 if moving else 0) % 360)
        c.drawCircle(0, 0, r, stroke("#2a1c12", 10, a))
        for j in range(8):
            if k == 1 and broken > 0 and j in (1, 2, 5): continue
            ang = j * math.pi / 4; c.drawLine(0, 0, r * math.cos(ang), r * math.sin(ang), stroke("#3a2a1c", 5, a))
        c.restore()
    c.restore()

def crate(c, x, y, w, h, a=1.0, lab="FINISHED MARBLE", rot=0):
    c.save(); c.translate(x, y); c.rotate(rot)
    c.drawRect(R(-w / 2, -h / 2, w, h), fill("#7a5a36", a))
    for k in range(1, 4): c.drawLine(-w / 2, -h / 2 + k * h / 4, w / 2, -h / 2 + k * h / 4, stroke("#5a4026", 3, a))
    for k in (-.42, 0, .42): c.drawRect(R(k * w - 10, -h / 2, 20, h), fill("#3a3e48", a))
    c.drawRect(R(-w / 2, -h / 2, w, h), stroke("#3a3e48", 8, a))
    if lab: text(c, lab, 0, h * .12, min(h * .34, w * .06), "typeb", "#1d1610", a * .85, spacing=4)
    c.restore()

def bridge(c, cx, base, w, a=1.0, crack=0.0):
    c.drawRect(R(cx - w / 2, base, w, 26), fill("#4a3220", a))
    for k in range(7):
        xx = cx - w / 2 + 40 + k * (w - 80) / 6; c.drawLine(xx, base + 26, xx - 40, base + 240, stroke("#3a2618", 12, a)); c.drawLine(xx, base + 26, xx + 40, base + 240, stroke("#3a2618", 12, a))
    c.drawRect(R(cx - w / 2 - 200, base + 240, w + 400, 200), fill("#0d1420", a))
    for k in range(6): c.drawLine(cx - w / 2 - 200 + k * 180, base + 280 + (k % 2) * 30, cx - w / 2 - 100 + k * 180, base + 280 + (k % 2) * 30, stroke("#2c3550", 3, a))
    if crack > 0:
        P = skia.Path(); P.moveTo(cx + 40, base); pts = [(cx + 20, base + 40), (cx + 60, base + 80), (cx + 30, base + 140), (cx + 70, base + 220)]
        n = int(len(pts) * crack + .999)
        for px, py in pts[:n]: P.lineTo(px, py)
        c.drawPath(P, stroke(RED, 8, a)); c.drawPath(P, stroke("#ffd0c0", 2, a))

def quilt(c, x, y, w, h, a=1.0, seed=1, sway=0.0):
    rnd = random.Random(seed); cols = ["#6b2f2f", "#2f4a6b", "#8a6a2e", "#3e5a3a", "#5a3a5a"]
    c.save(); c.translate(x, y); c.skew(sway * .03, 0)
    n = 5; m = 7
    for i in range(n):
        for j in range(m): c.drawRect(R(i * w / n, j * h / m, w / n, h / m), fill(rnd.choice(cols), a * .9))
    for i in range(n + 1): c.drawLine(i * w / n, 0, i * w / n, h, stroke("#d8cdb4", 2, a * .5))
    for j in range(m + 1): c.drawLine(0, j * h / m, w, j * h / m, stroke("#d8cdb4", 2, a * .5))
    c.restore()

def workshop(c, W, H, a=1.0, quilts=1.0, t=0.0):
    c.drawRect(R(0, 0, W, H), fill("#1a1410", a))
    for r in range(22):
        yy = r * 34; off = 0 if r % 2 else 40
        c.drawLine(0, yy, W, yy, stroke("#241b15", 3, a, cap=False))
        for k in range(26): c.drawLine(off + k * 80, yy, off + k * 80, yy + 34, stroke("#241b15", 3, a, cap=False))
    for k, wx in enumerate((90, W - 350)):
        c.drawRect(R(wx, 140, 260, 340), fill("#24324a", a)); c.drawRect(R(wx, 140, 260, 340), stroke("#0d0a08", 10, a))
        if quilts > 0: quilt(c, wx - 20, 120, 300, 380 * eo(quilts), a=a, seed=k + 2, sway=math.sin(t + k))
    c.drawCircle(W / 2, 200, 420, fill("#ffcf7a", .08 * a, 120))
    c.drawRect(R(0, H - 190, W, 190), fill("#120e0b", a))

def bucket(c, x, base, s, a=1.0, foam=True):
    c.save(); c.translate(x, base); c.scale(s, s)
    P = skia.Path(); P.moveTo(-50, -120); P.lineTo(50, -120); P.lineTo(40, 0); P.lineTo(-40, 0); P.close()
    c.drawPath(P, fill("#6b4a2b", a))
    for yy in (-100, -30): c.drawLine(-48, yy, 48, yy, stroke("#3a3e48", 7, a))
    if foam:
        for k in range(5): c.drawCircle(-40 + k * 20, -124, 16, fill("#f4efe4", a))
    H_ = skia.Path(); H_.addArc(R(-50, -190, 100, 140), 180, 180); c.drawPath(H_, stroke("#8d93a8", 4, a))
    c.restore()

def needle_mallet(c, x, y, s, rot=0, a=1.0, glint=0.0, face=False):
    """wooden mallet whose striking face is studded with steel needles; face=True shows the face head-on"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if face:
        c.drawRoundRect(R(-160, -160, 320, 320), 30, 30, fill("#6e6f76", a)); c.drawRoundRect(R(-160, -160, 320, 320), 30, 30, stroke("#2a2c33", 8, a))
        for i in range(9):
            for j in range(9):
                px, py = -128 + i * 32, -128 + j * 32
                c.drawCircle(px, py, 6, fill("#2a2c33", a)); c.drawCircle(px - 1.5, py - 1.5, 3, fill("#e8ecf4", a * (.5 + .5 * glint)))
        c.restore(); return
    c.drawRect(R(-14, 0, 28, 330), fill("#6b4a2b", a))
    c.drawRoundRect(R(-130, -90, 260, 100), 14, 14, fill("#8a5e34", a))
    c.drawRect(R(-130, -90, 24, 100), fill("#6e6f76", a))
    for j in range(8):
        yy = -82 + j * 12; c.drawLine(-130, yy, -160, yy, stroke("#d9dde6", 3, a))
        if glint: c.drawCircle(-160, yy, 3, fill("#ffffff", a * glint))
    c.restore()

def basket(c, x, base, w, a=1.0, open_=0.0, needles=0.0):
    h = w * .45
    if needles > 0:
        for k in range(7):
            ang = math.radians(-60 + k * 20); L = w * .5 * eo(needles)
            c.drawLine(x, base - h * .9, x + L * math.sin(ang), base - h * .9 - L * math.cos(ang), stroke("#d9dde6", 4, a))
            c.drawCircle(x + L * math.sin(ang), base - h * .9 - L * math.cos(ang), 4, fill("#ffffff", a * needles))
    P = skia.Path(); P.moveTo(x - w / 2, base - h); P.lineTo(x + w / 2, base - h); P.lineTo(x + w * .4, base); P.lineTo(x - w * .4, base); P.close()
    c.drawPath(P, fill("#8a6a3e", a))
    c.save(); c.clipPath(P, True)
    for k in range(12): c.drawLine(x - w / 2 + k * w / 11, base - h, x - w / 2 + k * w / 11 + 30, base, stroke("#5a4226", 5, a))
    for k in range(5): c.drawLine(x - w / 2, base - h + k * h / 4, x + w / 2, base - h + k * h / 4, stroke("#a8844e", 4, a))
    c.restore()
    c.save(); c.translate(x - w / 2, base - h); c.rotate(-22 * open_)
    c.drawRoundRect(R(0, -20, w, 24), 10, 10, fill("#a8844e", a)); c.restore()

def tent(c, cx, base, w, a=1.0, lit=.6, sign="SEE THE GIANT", price="50\u00a2", open_=.6):
    h = w * .55
    P = skia.Path(); P.moveTo(cx - w / 2, base); P.lineTo(cx - w * .32, base - h * .62); P.lineTo(cx, base - h); P.lineTo(cx + w * .32, base - h * .62); P.lineTo(cx + w / 2, base); P.close()
    c.drawPath(P, fill("#d8cdb4", a))
    c.save(); c.clipPath(P, True)
    for k in range(9): c.drawRect(R(cx - w / 2 + k * w / 8 - w / 32, base - h, w / 16, h), fill("#b53a2e", a * .55))
    c.restore()
    c.drawLine(cx, base - h, cx, base - h - 60, stroke("#3a2a1c", 6, a))
    F = skia.Path(); F.moveTo(cx, base - h - 60); F.lineTo(cx + 60, base - h - 45); F.lineTo(cx, base - h - 30); F.close(); c.drawPath(F, fill(RED, a))
    D = skia.Path(); D.moveTo(cx - w * .1 * open_, base); D.lineTo(cx, base - h * .45); D.lineTo(cx + w * .1 * open_, base); D.close(); c.drawPath(D, fill("#ffcf7a", a * lit))
    if sign:
        c.drawRect(R(cx - w * .34, base - h * .6 - 70, w * .68, 80), fill("#1a1410", a)); c.drawRect(R(cx - w * .34, base - h * .6 - 70, w * .68, 80), stroke(GOLD, 3, a))
        sz = 44
        while tw(sign, "serifb", sz) > w * .62: sz -= 2
        text(c, sign, cx, base - h * .6 - 14, sz, "serifb", GOLD, a)
    if price:
        c.drawCircle(cx + w * .42, base - h * .3, 70, fill(GOLD, a)); text(c, price, cx + w * .42, base - h * .3 + 20, 56, "disp", INK, a)

def stagecoach(c, x, base, s, a=1.0, t=0.0):
    def load(cc):
        cc.drawRoundRect(R(20, -170, 470, 180), 20, 20, fill("#1c1f2a", a))
        for k in range(3): cc.drawRect(R(60 + k * 140, -140, 90, 70), fill("#ffcf7a", a * .5))
        cc.drawRect(R(0, -200, 510, 30), fill("#2a2e3a", a))
    wagon(c, x, base, s, a=a, t=t, load=load, horses=2)

def tracks(c, W, y, a=1.0):
    c.drawLine(0, y, W, y, stroke("#5b5f69", 6, a))
    for k in range(40): c.drawRect(R(k * 52, y + 4, 30, 10), fill("#3a2a1c", a))

def flatcar(c, x, y, s, a=1.0, load=True):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawRect(R(-330, -60, 660, 34), fill("#1c1f2a", a))
    for wx in (-260, -180, 180, 260): c.drawCircle(wx, -20, 22, fill("#0d0f15", a)); c.drawCircle(wx, -20, 22, stroke("#3a4152", 3, a))
    if load: crate(c, 0, -120, 600, 120, a=a)
    c.restore()

def calmonths(c, cx, cy, p, a=1.0, t=0.0):
    months = ["NOV", "DEC", "JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT"]
    n = len(months); k = min(n - 1, int(p * n)); w = 360
    card(c, cx, cy, w, w * 1.1, a=a, color="#efe6cc", r=6)
    c.drawRect(R(0, 0, w, 90), fill(RED, a)); text(c, "1868" if k < 2 else "1869", w / 2, 64, 46, "sansb", WHITE, a, spacing=6)
    text(c, months[k], w / 2, w * .62, 150, "disp", "#2a2216", a)
    c.restore()
    for i in range(n): c.drawCircle(cx - (n - 1) * 30 + i * 60, cy + w * .72, 12, fill(GOLD if i <= k else "#3a3e48", a))

def map_ne(c, cx, cy, w, a=1.0, pins=(), p=1.0, route=None, rp=0.0, lab=True):
    """Schematic northern US, Iowa to New York (no real outline). pins: list of (name, fx, fy, pin_p);
    route: list of (fx, fy) the dashed line follows (rp 0..1)."""
    h = w * .45; x0 = cx - w / 2; y0 = cy - h / 2
    c.drawRoundRect(R(x0, y0, w, h), 18, 18, fill("#0d1016", .9 * a)); c.drawRoundRect(R(x0, y0, w, h), 18, 18, stroke("#2e3446", 4, a))
    for i in range(1, 12): c.drawLine(x0 + i * w / 12, y0 + 10, x0 + i * w / 12, y0 + h - 10, stroke("#ffffff", 1, .05 * a, cap=False))
    for j in range(1, 6): c.drawLine(x0 + 10, y0 + j * h / 6, x0 + w - 10, y0 + j * h / 6, stroke("#ffffff", 1, .05 * a, cap=False))
    if route:
        pts = [(x0 + fx * w, y0 + fy * h) for fx, fy in route]
        dashed(c, pts, eio(rp), w=5, a=a)
    for name, fx, fy, pp in pins: pin(c, x0 + fx * w, y0 + fy * h, 1.4, name, p * pp, a=a, below=name not in ABOVE)
    if lab: text(c, "SCHEMATIC MAP", x0 + 24, y0 + h - 20, 16, "sansb", "#59607a", a, align="l", spacing=3)

PLACES = {"ACKLEY, IOWA": (.16, .6), "FORT DODGE": (.1, .5), "CHICAGO": (.42, .62), "BINGHAMTON": (.8, .7), "CARDIFF, N.Y.": (.78, .3),
          "SYRACUSE": (.72, .32), "NEW YORK CITY": (.84, .82), "BOSTON": (.95, .4)}
ABOVE = {"CARDIFF, N.Y.", "SYRACUSE", "BOSTON"}
def pl(*names, p=1.0): return [(n, PLACES[n][0], PLACES[n][1], p) for n in names]

def ballot(c, x, y, w, rot=0, a=1.0, p=1.0):
    h = w * 1.3; card(c, x, y, w, h, rot=rot, a=a, color="#f1ead6", r=3)
    text(c, "BALLOT", w / 2, h * .1, w * .09, "serifb", "#2a2216", a, spacing=6)
    c.drawLine(w * .1, h * .14, w * .9, h * .14, stroke("#5a4320", 2, a))
    for i, s in enumerate(("FOR TOWN OFFICE", "__________", "__________", "WRITE-IN:")):
        text(c, s, w * .1, h * (.28 + i * .12), w * .055, "type", "#1d1a14", a, align="l")
    typed(c, "The Giant", w * .14, h * .8, w * .1, p, "serifb", "#1f2a5a", a)
    c.drawRect(R(w * .76, h * .72, w * .12, w * .12), stroke("#1d1a14", 3, a))
    if p > .8: c.drawLine(w * .78, h * .72 + w * .06, w * .82, h * .72 + w * .11, stroke(RED, 5, a)); c.drawLine(w * .82, h * .72 + w * .11, w * .9, h * .68, stroke(RED, 5, a))
    text(c, "ILLUSTRATION", w * .06, h - w * .03, max(10, w * .025), "sansb", "#8c7d60", a, align="l", spacing=2)
    c.restore()

def pie(c, x, y, r, frac, a=1.0, color=GOLD):
    c.drawCircle(x, y, r, fill("#2a2e3a", a))
    P = skia.Path(); P.moveTo(x, y); P.arcTo(R(x - r, y - r, 2 * r, 2 * r), -90, 360 * frac, False); P.close(); c.drawPath(P, fill(color, a))
    c.drawCircle(x, y, r, stroke("#0d1016", 4, a))

def drop(c, x, y, s, a=1.0):
    P = skia.Path(); P.moveTo(x, y - 30 * s); P.cubicTo(x + 24 * s, y, x + 20 * s, y + 24 * s, x, y + 24 * s); P.cubicTo(x - 20 * s, y + 24 * s, x - 24 * s, y, x, y - 30 * s)
    c.drawPath(P, fill("#7fa7d9", a))

def museum(c, cx, base, w=1100, a=1.0, name="MUSEUM", lit=.6):
    h = w * .42
    c.drawRect(R(cx - w / 2, base - h, w, h), fill("#2a2620", a))
    P = skia.Path(); P.moveTo(cx - w / 2 - 30, base - h); P.lineTo(cx, base - h - w * .14); P.lineTo(cx + w / 2 + 30, base - h); P.close(); c.drawPath(P, fill("#3a342c", a))
    for k in range(5):
        xx = cx - w * .4 + k * w * .2; c.drawRect(R(xx - w * .05, base - h * .78, w * .1, h * .55), fill("#ffcf7a", a * lit))
        c.drawRect(R(xx - w * .05, base - h * .78, w * .1, h * .55), stroke("#1a1410", 8, a))
    sz = w * .04
    while tw(name, "serifb", sz) > w * .8: sz -= 2
    text(c, name, cx, base - h + w * .05, sz, "serifb", GOLD, a, spacing=3)

def fence(c, x0, x1, y, a=1.0):
    for k in range(int((x1 - x0) / 80) + 1): c.drawLine(x0 + k * 80, y, x0 + k * 80, y - 110, stroke("#5a4a3a", 8, a))
    for yy in (y - 90, y - 45): c.drawLine(x0, yy, x1, yy, stroke("#5a4a3a", 7, a))

def quake(c, cx, cy, r, p, a=1.0, color=WHITE):
    """sound waves; p shrinks them (muffled)"""
    for k in range(4):
        rr = r * (1 + k * .4) * (1 - .6 * p)
        P = skia.Path(); P.addArc(R(cx - rr, cy - rr, 2 * rr, 2 * rr), -40, 80); c.drawPath(P, stroke(color, 5, a * (1 - k * .2) * (1 - .7 * p)))

def moon(c, x, y, r, a=1.0):
    c.drawCircle(x, y, r * 2.4, fill("#e8e2c8", .06 * a, 40)); c.drawCircle(x, y, r, fill("#e8e2c8", a * .9))

# ------------------------------------------------------------------ scenes
def sky(c, W, H, a=1.0, warm=.3, hz=700):
    sh = skia.GradientShader.MakeLinear(points=[(0, 0), (0, hz)], colors=[col("#0d1222", a), col(mix("#1c2338", "#6a4a32", warm), a)])
    c.drawRect(R(0, 0, W, hz), skia.Paint(Shader=sh))

def field_scene(c, W, H, t, top=720, warm=.45, diggers=True, barn_a=1.0):
    sky(c, W, H, warm=warm, hz=top)
    farm(c, 360, top, w=620, a=barn_a, lit=.5)
    ground(c, W, top, H=H)
    pit(c, 1250, top, 560, 200)
    if diggers:
        digger(c, 1130, top + 150, 250, t, rim="#2b3044")
        digger(c, 1370, top + 150, 250, t, rim="#2b3044", phase=2.1)

def sc_cold(ctx):
    c, W, H, cx, cy, T = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy, ctx.t
    t, a, d = beat(ctx, 0)
    if a > 0:
        field_scene(c, W, H, T)
        label(c, "16 OCTOBER 1869 · CARDIFF, NEW YORK", cx, 110, 34, seg(t, .1, 1.0))
        text(c, "Digging a well behind the barn.", cx, 210, 56, "serifb", WHITE, ap(t, d * .3))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        ground(c, W, 160, H=H); sky(c, W, H, hz=160)
        pit(c, cx, 160, 1500, 760)
        label(c, "ABOUT 3 FEET DOWN", 300, 240, 30, seg(t, .1, .8), WHITE, align="l")
        hit = seg(t, d * .25, d * .3)
        giant(c, cx - 900, 760, 1800, reveal=.1 + .06 * eo(seg(t, d * .3, d * .8)))
        if hit > 0 and hit < 1:
            for k in range(10):
                ang = k * .63; c.drawLine(cx + 780, 700, cx + 780 + 90 * math.cos(ang) * hit, 700 + 90 * math.sin(ang) * hit, stroke("#ffe2a0", 5, 1 - hit))
        shovel(c, cx + 760 - 30 * eo(seg(t, 0, d * .25)), 640, 1.2, rot=-35, a=1 - seg(t, d * .5, d * .7))
        text(c, "A stone foot.", cx, 380, 90, "serifb", WHITE, ap(t, d * .45))
        text(c, "A giant one.", cx, 480, 64, "serifb", GOLD, ap(t, d * .7))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        ground(c, W, 160, H=H); sky(c, W, H, hz=160)
        pit(c, cx, 160, 1800, 820)
        r = .16 + .84 * eio(seg(t, 0, d * .75))
        giant(c, cx - 880, 700, 1760, reveal=r, marks=.0)
        for k, s in enumerate(("A LEG.", "A BODY.", "A FACE.")):
            chip(c, s, cx - 520 + k * 520, 280, a=ap(t, d * (.12 + k * .2)), size=44, color=WHITE if k < 2 else GOLD)
        q = seg(t, d * .75, d * .95)
        c.drawLine(cx - 880, 920, cx - 880 + 1700 * eo(q), 920, stroke(GOLD, 4, q))
        label(c, "MORE THAN 10 FEET LONG", cx, 980, 30, q, GOLD)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        ground(c, W, 760, H=H); sky(c, W, H, warm=.5, hz=760)
        pit(c, cx + 250, 760, 1100, 280)
        giant(c, cx - 250, 900, 1000, a=.9)
        c.drawCircle(cx - 560, 600, 320, fill(FOL, .1, 100))
        hatman(c, cx - 560, 760, 1.5, rim=FOL, wide_brim=True)
        chip(c, "WILLIAM NEWELL", cx + 200, 240, a=ap(t, d * .15), size=46, color=FOL)
        text(c, "He is not surprised.", cx + 200, 420, 70, "serifb", WHITE, ap(t, d * .45))
        text(c, "He knows what is down there.", cx + 200, 520, 54, "serifb", GOLD, ap(t, d * .7))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        sky(c, W, H, warm=.35, hz=800); ground(c, W, 800, H=H)
        tent(c, cx, 800, 800, a=ap(t, .3), sign="", price="")
        queue(c, cx + 480, cx + 1000, 800, 7, h=230, t=T, move=10)
        queue(c, cx - 480, cx - 1000, 800, 7, h=230, t=T, seed=3)
        text(c, "Who put it there?", cx, 180, 84, "serifb", WHITE, ap(t, d * .2))
        text(c, "And why did America fall for it?", cx, 290, 62, "serifb", GOLD, ap(t, d * .5))
        text(c, "?", cx, 620, 200, "disp", GOLD, ap(t, d * .6) * (.75 + .25 * math.sin(T * 3)))
        c.restore()

def sc_title(ctx):
    c, cx, cy, t = ctx.c, ctx.cx, ctx.cy, ctx.t
    c.drawCircle(cx, cy + 300, 520, fill(GOLD, .06, 140))
    giant(c, cx - 700, cy + 330, 1400, a=ap(t, .6) * .85, glow=.6, pores=1)
    label(c, "CASE CLOSED FILES  ·  NO. 019", cx, cy - 300, 26, seg(t, .1, .7))
    text(c, "THE STONE GIANT", cx, cy - 150 + (1 - ap(t, .2, .6)) * 30, 120, "disp", WHITE, ap(t, .2, .6), spacing=4)
    text(c, "OF CARDIFF", cx, cy + 0 + (1 - ap(t, .5, .6)) * 30, 120, "disp", GOLD, ap(t, .5, .6), spacing=4)
    text(c, "Iowa, Chicago and New York, 1866 to 1870 · a true story", cx, cy + 100, 34, "serif", WHITE, ap(t, 1.0) * .8)

def sc_who(ctx):
    c, W, H, cx, cy, T = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy, ctx.t
    t, a, d = beat(ctx, 0)
    if a > 0:
        text(c, "THREE YEARS EARLIER", cx, 160, 80, "disp", WHITE, ap(t, .1))
        map_ne(c, cx, cy + 110, 1500, pins=pl("CARDIFF, N.Y.") + pl("ACKLEY, IOWA", p=seg(t, d * .6, d)),
               route=[PLACES["CARDIFF, N.Y."], (.5, .35), PLACES["ACKLEY, IOWA"]], rp=seg(t, d * .1, d * .7))
        label(c, "A THOUSAND MILES WEST", cx, 990, 30, seg(t, d * .5, d))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        c.drawCircle(cx - 420, H - 300, 420, fill(GOLD, .08, 120))
        hatman(c, cx - 420, H + 40, 1.6, rim=HULL)
        cigar(c, cx - 360, H - 330, 130, t=T)
        label(c, "ACKLEY, IOWA · 1866", cx + 380, 200, 30, seg(t, .1, .9))
        chip(c, "GEORGE HULL", cx + 380, 360, a=ap(t, d * .5), size=60)
        text(c, "Cigar maker · Binghamton, New York", cx + 380, 480, 40, "serif", WHITE, ap(t, d * .25))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        hatman(c, cx - 480, H + 40, 1.4, rim=HULL)
        preacher(c, cx + 480, H + 40, 1.4, rim=BRIT)
        for k in range(6):
            x = cx - 160 + k * 64; yy = 560 + math.sin(T * 8 + k) * 30
            c.drawLine(x, yy - 40, x + 30, yy + 40, stroke(RED if k % 2 else WHITE, 6, ap(t, d * .3)))
        chip(c, "THE REVEREND MR. TURK", cx + 480, 240, a=ap(t, d * .3), size=40, color=WHITE)
        label(c, "A TRAVELLING METHODIST PREACHER", cx + 480, 340, 24, seg(t, d * .4, d), WHITE)
        text(c, "An argument.", cx - 480, 260, 64, "serifb", GOLD, ap(t, d * .15))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        bible(c, cx, cy + 60, 1300, p=seg(t, d * .35, d * .9), hl=seg(t, d * .85, d))
        label(c, "ONE LINE · GENESIS, CHAPTER 6", cx, 110, 32, seg(t, .1, d * .5))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        preacher(c, cx - 520, H + 40, 1.2, rim=BRIT); hatman(c, cx + 520, H + 40, 1.2, rim=HULL)
        chip(c, "TRUE. WORD FOR WORD.", cx - 520, 250, a=ap(t, d * .05), size=44, color=WHITE)
        chip(c, "NOT A WORD OF IT.", cx + 520, 250, a=ap(t, d * .25), size=44)
        label(c, "AN ATHEIST", cx + 520, 370, 28, seg(t, d * .4, d * .8), GOLD)
        stamp(c, "HULL LOST", cx, 560, 90, seg(t, d * .72, d * .82), rot=-8)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        c.drawRect(R(0, 0, W, H), fill("#0a0c14", 1))
        moon(c, W - 260, 200, 70)
        c.drawRect(R(120, 160, 420, 520), stroke("#2e3446", 10)); c.drawLine(330, 160, 330, 680, stroke("#2e3446", 8)); c.drawLine(120, 420, 540, 420, stroke("#2e3446", 8))
        hatman(c, 330, H + 60, 1.2, rim=HULL)
        giant(c, 760, 560, 1020, outline=seg(t, d * .2, d * .7))
        label(c, "BY HIS OWN LATER ACCOUNT", cx + 300, 160, 28, seg(t, .1, .8))
        text(c, "\u201ca stone \u2026 passed off", cx + 300, 800, 56, "serifb", WHITE, ap(t, d * .45))
        text(c, "as a petrified man\u201d", cx + 300, 880, 56, "serifb", GOLD, ap(t, d * .6))
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        for k, (s, colr) in enumerate((("2 YEARS", WHITE), ("A LOT OF MONEY", WHITE), ("1 VERY STRANGE TOOL", GOLD))):
            chip(c, s, cx - 560 + k * 560, 300, a=ap(t, d * (.05 + k * .14)), size=40, color=colr)
        basket(c, cx, 880, 520, a=ap(t, d * .45))
        text(c, "?", cx, 560, 160, "disp", GOLD, ap(t, d * .5) * (.75 + .25 * math.sin(T * 3)))
        label(c, "FOUND IN ANY SEWING BASKET · HOLD ON TO THAT", cx, 990, 28, seg(t, d * .6, d))
        c.restore()

def sc_quarry(ctx):
    c, W, H, cx, cy, T = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy, ctx.t
    t, a, d = beat(ctx, 0)
    if a > 0:
        sky(c, W, H, warm=.6, hz=900); quarry_wall(c, W, 900)
        label(c, "FORT DODGE, IOWA · JUNE 1868", cx, 110, 34, seg(t, .1, 1.0), WHITE)
        chip(c, "GYPSUM", cx, 560, a=ap(t, d * .3), size=70)
        text(c, "Soft, grey, easy to carve", cx, 700, 46, "serif", WHITE, ap(t, d * .5))
        person(c, 300, 1010, 240, rim="#2b3044", crouch=.2, arms=.5 + .3 * math.sin(T * 4))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        p = eo(seg(t, d * .1, d * .5))
        block3d(c, cx - 700, 560, 1200 * p + 1, 300, dz=120)
        hatman(c, cx - 760, H + 60, .9, rim=HULL); hatman(c, cx + 760, H + 60, .9, rim=BRIT)
        label(c, "HULL", cx - 760, 820, 24, seg(t, .2, .8), HULL, rule=False); label(c, "H. B. MARTIN", cx + 760, 820, 24, seg(t, .2, .8), BRIT, rule=False)
        for k, s in enumerate(("12 FEET LONG", "4 FEET WIDE", "2 FEET THICK")):
            chip(c, s, cx - 520 + k * 520, 200, a=ap(t, d * (.35 + k * .1)), size=38, color=WHITE)
        counter_text(c, lerp(0, 5, eo(seg(t, d * .6, d * .85))), cx, 990, 90, ap(t, d * .6), fmt="ABOUT {} TONS", color=GOLD)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        sky(c, W, H, warm=.6, hz=900); quarry_wall(c, W, 900, a=.6)
        block3d(c, cx - 420, 700, 700, 180, dz=80)
        for k, x in enumerate((220, 420, W - 260)): person(c, x, 960, 250, rim="#2b3044")
        chip(c, "WHAT'S IT FOR?", 320, 540, a=ap(t, d * .1), size=38, color=WHITE)
        text(c, "\u201cA monument to Abraham Lincoln.\u201d", cx, 240, 64, "serifb", WHITE, ap(t, d * .35))
        label(c, "THEY WERE TOLD", cx, 340, 28, seg(t, d * .45, d))
        stamp(c, "NOT TRUE", cx + 500, 560, 70, seg(t, d * .75, d * .85), rot=-10)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        sky(c, W, H, warm=.4, hz=800)
        crack = seg(t, d * .35, d * .6)
        bridge(c, cx + 100, 800, 1200, crack=crack)
        x = lerp(-300, cx - 500, eo(seg(t, 0, d * .35)))
        chunk = seg(t, d * .7, d * .9)
        def load(cc):
            block3d(cc, 0, -110, 480 - 120 * chunk, 110, dz=40)
        wagon(c, x, 800, 1.0, t=T, load=load, broken=crack, moving=crack < .5)
        if chunk > 0: block3d(c, x + 360, 700 + 260 * eo(chunk), 110, 100, dz=30, a=1 - seg(t, d * .9, d))
        label(c, "THE STORY GOES", cx, 110, 30, seg(t, .1, .8))
        text(c, "Bridges cracked. So did the wagon.", cx, 220, 60, "serifb", WHITE, ap(t, d * .45))
        chip(c, "SO HE HACKED A PIECE OFF", cx, 340, a=ap(t, d * .72), size=38)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        tracks(c, W, 760)
        tx = lerp(W + 700, cx + 700, eo(seg(t, 0, d * .5)))
        train(c, tx, 760, 1.0, t=T, cars=0)
        flatcar(c, tx - 900, 760, .8)
        panel(c, cx, 280, 900, 260, ap(t, d * .2))
        label(c, "DESTINATION", cx, 200, 26, seg(t, d * .2, d * .5))
        text(c, "NEW YORK", cx - 200, 320, 70, "disp", WHITE, ap(t, d * .25) * (1 - .6 * seg(t, d * .45, d * .6)))
        sw = tw("NEW YORK", "disp", 70); c.drawLine(cx - 200 - sw / 2 - 10, 296, cx - 200 - sw / 2 - 10 + (sw + 20) * eo(seg(t, d * .4, d * .55)), 296, stroke(RED, 10))
        text(c, "CHICAGO", cx + 230, 320, 70, "disp", GOLD, ap(t, d * .6))
        c.restore()

def sc_carve(ctx):
    c, W, H, cx, cy, T = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy, ctx.t
    t, a, d = beat(ctx, 0)
    if a > 0:
        workshop(c, W, H, quilts=0)
        label(c, "CHICAGO · 1868", cx, 100, 32, seg(t, .1, .8))
        for k, (nm, rim) in enumerate((("EDWARD BURGHARDT", WHITE), ("HENRY SALLE", BRIT), ("FRED MOHRMANN", BRIT))):
            x = cx - 560 + k * 560; q = ap(t, d * (.05 + k * .25))
            man(c, x, H + 40, 1.1, a=q, rim=rim, tie=False)
            chip(c, nm, x, 640, a=q, size=32, color=GOLD if k == 0 else WHITE)
        label(c, "A GERMAN STONECUTTER, AND TWO MORE MEN", cx, 200, 26, seg(t, d * .3, d), WHITE)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        workshop(c, W, H, quilts=seg(t, d * .2, d * .5), t=T)
        block3d(c, cx - 420, 700, 800, 160, dz=70)
        quake(c, cx - 20, 600, 260, seg(t, d * .3, d * .6))
        label(c, "OFF HOURS · SUNDAYS", cx, 100, 30, seg(t, .1, .8))
        chip(c, "QUILTS MUFFLE THE HAMMERING", cx, 960, a=ap(t, d * .4), size=36)
        bucket(c, 180, 1040, 1.0, a=ap(t, d * .7)); bucket(c, 300, 1040, .8, a=ap(t, d * .75))
        label(c, "+ BUCKETS OF BEER", 240, 800, 24, seg(t, d * .7, d), GOLD, rule=False)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        workshop(c, W, H, quilts=1, t=T)
        giant(c, cx - 300, 760, 1100, a=.35 + .65 * ap(t, d * .3))
        c.drawCircle(cx - 650, H - 300, 300, fill(GOLD, .12, 100))
        hatman(c, cx - 650, H + 40, 1.2, rim=HULL)
        dashed(c, [(cx - 560, 700), (cx - 260, 760)], seg(t, d * .3, d * .6), color=GOLD, w=5)
        text(c, "The model?", cx, 260, 70, "serifb", WHITE, ap(t, d * .1))
        chip(c, "HULL HIMSELF", cx, 400, a=ap(t, d * .5), size=54)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        workshop(c, W, H, quilts=1, t=T)
        giant(c, cx - 750, 620, 1500, hair=1 - eo(seg(t, d * .45, d * .8)))
        label(c, "BY ONE ACCOUNT, A GEOLOGIST SAID:", cx, 150, 28, seg(t, .1, d * .4))
        text(c, "Hair does not turn to stone.", cx, 260, 70, "serifb", WHITE, ap(t, d * .3))
        chip(c, "SO OFF IT CAME", cx, 900, a=ap(t, d * .7), size=44)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        workshop(c, W, H, quilts=1, t=T)
        giant(c, cx - 800, 600, 1600)
        person(c, cx + 840, 880, 300, rim=HULL)
        q = seg(t, d * .1, d * .4)
        c.drawLine(cx - 790, 760, cx - 790 + 1560 * eo(q), 760, stroke(GOLD, 4, q))
        counter_text(c, lerp(0, 10, eo(q)), cx - 180, 860, 90, q, fmt="{} FT 4\u00bd IN", color=GOLD)
        counter_text(c, lerp(0, 2990, eo(seg(t, d * .4, d * .7))), cx, 250, 84, ap(t, d * .4), fmt="JUST UNDER 3,000 LB" if seg(t, d * .4, d * .7) >= 1 else "{:,} LB", color=WHITE)
        label(c, "TWISTED ON ITS SIDE, AS IF IN PAIN", cx, 980, 26, seg(t, d * .7, d), WHITE)
        label(c, "FOR SCALE: A MAN, 6 FT", cx + 840, 940, 18, seg(t, d * .5, d), HULL, rule=False)
        c.restore()

def sc_age(ctx):
    c, W, H, cx, cy, T = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy, ctx.t
    t, a, d = beat(ctx, 0)
    if a > 0:
        text(c, "Now it had to look old.", cx, 200, 80, "serifb", WHITE, ap(t, .1))
        text(c, "Very old.", cx, 300, 64, "serifb", GOLD, ap(t, d * .3))
        basket(c, cx, 900, 560, open_=seg(t, d * .5, d * .75), needles=seg(t, d * .65, d * .95))
        label(c, "THE SEWING BASKET", cx, 990, 28, seg(t, d * .5, d))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        c.drawCircle(cx - 350, cy + 60, 420, fill(GOLD, .06, 100))
        needle_mallet(c, cx - 350, cy - 60, 1.5, rot=-15, glint=.5 + .5 * math.sin(T * 4))
        needle_mallet(c, cx + 500, cy + 40, 1.1, face=True, glint=.5 + .5 * math.sin(T * 4 + 1), a=ap(t, d * .3))
        label(c, "A MALLET FACED WITH STEEL NEEDLES", cx, 120, 32, seg(t, .1, d * .5))
        chip(c, "DARNING NEEDLES, BY ONE ACCOUNT", cx + 500, 900, a=ap(t, d * .55), size=32, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        p = seg(t, d * .05, d * .95)
        giant(c, -400, 560, 3000, pores=p * 0.85 + .15)
        mx = -400 + 3000 * (p * .85 + .15); tap = abs(math.sin(T * 10))
        needle_mallet(c, min(mx, W - 200), 380 - 40 * tap, .9, rot=-60 + 20 * tap)
        panel(c, cx, 920, 1100, 150)
        text(c, "Every blow: tiny holes. Like pores.", cx, 940, 56, "serifb", WHITE, ap(t, d * .3))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        st = eo(seg(t, d * .45, d * .9))
        giant(c, cx - 850, 520, 1700, pores=1, stain=st)
        vial(c, cx + 700, 1000, 1.2, fillc="#c9c06a", level=.6, a=ap(t, d * .4))
        label(c, "ACID", cx + 700, 1040, 26, seg(t, d * .4, d * .7), GOLD, rule=False)
        for k, (s, colr) in enumerate((("SAND + WATER: WEAR IT DOWN", WHITE), ("SULPHURIC ACID: STAIN IT", GOLD))):
            chip(c, s, cx - 200, 820 + k * 110, a=ap(t, d * (.1 + k * .35)), size=36, color=colr)
        text(c, "Ages old. Supposedly.", cx, 170, 64, "serifb", WHITE, ap(t, d * .7))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        counter_text(c, lerp(0, 2600, eo(seg(t, d * .05, d * .4))), cx, 460, 200, ap(t, .1), fmt="${:,}", color=GOLD)
        label(c, "SPENT SO FAR", cx, 560, 32, seg(t, d * .2, d * .6))
        chip(c, "SOME SAY NEARLY $3,000", cx, 700, a=ap(t, d * .45), size=40, color=WHITE)
        cigar(c, cx - 110, 900, 220, t=T, a=ap(t, d * .6))
        label(c, "A FORTUNE, FOR A CIGAR MAKER", cx, 1010, 26, seg(t, d * .7, d))
        c.restore()

def sc_bury(ctx):
    c, W, H, cx, cy, T = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy, ctx.t
    t, a, d = beat(ctx, 0)
    if a > 0:
        tracks(c, W, 800)
        x = lerp(-600, cx + 200, eo(seg(t, 0, d * .6)))
        flatcar(c, x, 800, 1.2)
        train(c, x + 1000, 800, 1.0, t=T, cars=0)
        label(c, "AUTUMN 1868 · HEADING EAST", cx, 140, 32, seg(t, .1, .9))
        chip(c, "ALMOST 12 FEET LONG", cx, 300, a=ap(t, d * .5), size=40, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        map_ne(c, cx, cy + 40, 1500, pins=pl("BINGHAMTON", "CARDIFF, N.Y."), route=[PLACES["BINGHAMTON"], PLACES["CARDIFF, N.Y."]], rp=seg(t, d * .2, d * .9))
        chip(c, "5 DAYS", cx - 250, 160, a=ap(t, d * .3), size=50); chip(c, "60 MILES", cx + 250, 160, a=ap(t, d * .45), size=50, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        sky(c, W, H, warm=.3, hz=820); c.drawRect(R(0, 820, W, H - 820), fill("#1f1a12"))
        def load(cc): crate(cc, 260, -50, 520, 100, lab="")
        wagon(c, cx - 700, 820, 1.0, t=T, load=load)
        for k, s in enumerate(("MACHINERY", "IRON CASTINGS", "A TOBACCO PRESS", "A SOLDIER'S MONUMENT")):
            q = ap(t, d * (.2 + k * .17))
            chip(c, s, 360 + (k % 2) * 700 + (k // 2) * 200, 200 + (k // 2) * 130, a=q, size=38, color=WHITE if k % 2 else GOLD)
        label(c, "WHAT'S IN THE BOX?", cx, 90, 28, seg(t, .1, d * .3))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        sky(c, W, H, warm=.0, hz=800); moon(c, W - 300, 180, 60)
        farm(c, 620, 800, w=900, lit=.6)
        c.drawRect(R(0, 800, W, H - 800), fill("#151810"))
        hatman(c, cx + 520, H + 40, 1.2, rim=FOL, wide_brim=True)
        label(c, "9 NOVEMBER 1868 · NEAR CARDIFF", cx, 100, 30, seg(t, .1, .9))
        chip(c, "WILLIAM \u201cSTUB\u201d NEWELL", cx + 520, 420, a=ap(t, d * .4), size=40, color=FOL)
        label(c, "HULL'S COUSIN", cx + 520, 520, 26, seg(t, d * .55, d), WHITE)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        c.drawRect(R(0, 0, W, 300), fill("#0a0d18")); moon(c, W - 260, 120, 44)
        ground(c, W, 300, H=H)
        pit(c, cx, 300, 1500, 580)
        low = eo(seg(t, d * .05, d * .4))
        giant(c, cx - 700, lerp(200, 740, low), 1400)
        fill_p = seg(t, d * .45, d * .8)
        if fill_p > 0: c.drawRect(R(cx - 760, 890 - 590 * fill_p, 1520, 590 * fill_p), fill("#2a1f16"))
        rnd = random.Random(2)
        for k in range(40):
            gp = seg(t, d * .8 + k * .004, d * .95 + k * .004)
            if gp > 0:
                x = cx - 720 + k * 36; c.drawLine(x, 300, x + rnd.uniform(-8, 8), 300 - 34 * gp, stroke("#5f8a3a", 4)); c.drawCircle(x, 300 - 34 * gp, 8 * gp, fill("#6fa04a"))
        label(c, "AT NIGHT · ABOUT 5 FEET DOWN", cx, 90, 28, seg(t, .1, .8), WHITE)
        chip(c, "CLOVER ON TOP", cx, 200, a=ap(t, d * .85), size=36)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        calmonths(c, cx, cy - 60, seg(t, d * .25, d * .95))
        text(c, "They waited.", cx, 170, 80, "serifb", WHITE, ap(t, d * .1))
        c.restore()

def sc_show(ctx):
    c, W, H, cx, cy, T = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy, ctx.t
    t, a, d = beat(ctx, 0)
    if a > 0:
        field_scene(c, W, H, T)
        chip(c, "GIDEON EMMONS", 1130, 420, a=ap(t, d * .3), size=32, color=WHITE)
        chip(c, "HENRY NICHOLS", 1430, 520, a=ap(t, d * .4), size=32, color=WHITE)
        label(c, "OCTOBER 1869", cx, 110, 30, seg(t, .1, .9))
        stamp(c, "RIGHT ON THAT SPOT", cx - 480, 300, 56, seg(t, d * .75, d * .85), rot=-6, color=GOLD)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        sky(c, W, H, warm=.5, hz=860); ground(c, W, 860, H=H)
        tent(c, cx - 100, 860, 1000, a=ap(t, .3))
        chip(c, "SOME SAY 25\u00a2 AT FIRST", cx, 170, a=ap(t, d * .5), size=40, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        sky(c, W, H, warm=.5, hz=860); ground(c, W, 860, H=H)
        tent(c, 360, 860, 600, sign="", price="")
        queue(c, 700, W - 80, 860, 11, h=220, t=T, move=6, rim=FOL)
        stagecoach(c, lerp(W, W - 1100, eo(seg(t, d * .4, d * .8))), 1040, .7, t=T)
        counter_text(c, lerp(0, 2600, eo(seg(t, d * .1, d * .5))), cx, 240, 130, ap(t, d * .1), fmt="{:,} A DAY", color=GOLD)
        label(c, "ON WEEKENDS · HUNDREDS ON WEEKDAYS", cx, 330, 26, seg(t, d * .2, d * .6), WHITE)
        chip(c, "STAGECOACH FROM SYRACUSE: $1", cx, 450, a=ap(t, d * .6), size=34, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        man(c, cx - 620, H + 40, 1.2, rim=LAW, glasses=True)
        label(c, "DR. JOHN BOYNTON", cx - 620, 560, 26, seg(t, .1, .8), LAW)
        giant(c, cx - 200, 380, 900, pores=1)
        for k, s in enumerate(("PETRIFIED MAN?", "ANCIENT STATUE?")):
            q = ap(t, d * (.1 + k * .15)); won = k == 1 and seg(t, d * .5, d * .6) > 0
            chip(c, s, cx + 50 + k * 480, 620, a=q, size=40, color=GOLD if won else "#3a3e48")
        chip(c, "CARVED BY FRENCH MISSIONARIES, ~250 YEARS AGO?", cx + 280, 800, a=ap(t, d * .65), size=30, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        quote_card(c, cx, cy, 1400, "The most remarkable object yet brought to light in this country.", "JAMES HALL, NEW YORK STATE GEOLOGIST · AS REPORTED", p=seg(t, d * .1, d * .8), size=60)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        bible(c, cx + 380, cy + 80, 900, p=1, hl=1)
        giant(c, 60, 300, 900, glow=.7)
        preacher(c, 480, H + 40, 1.1, rim=BRIT, a=ap(t, d * .5))
        text(c, "One of the giants of Genesis?", cx, 150, 64, "serifb", WHITE, ap(t, d * .1))
        label(c, "JUST AS THE REVEREND TURK BELIEVED", 480, 620, 24, seg(t, d * .55, d), WHITE)
        c.restore()

def sc_sold(ctx):
    c, W, H, cx, cy, T = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy, ctx.t
    t, a, d = beat(ctx, 0)
    if a > 0:
        for k in range(5):
            x = 200 + k * 260; q = ap(t, .1 + k * .12)
            hatman(c, x, H + 40, .9, rim=(WHITE if k == 2 else "#2b3044"), a=q)
        label(c, "DAVID HANNUM + 4 MEN", 720, 640, 26, seg(t, d * .2, d * .6), WHITE)
        pie(c, cx + 520, 420, 200, .75 * eo(seg(t, d * .2, d * .5)))
        label(c, "3/4 SHARE", cx + 520, 700, 30, seg(t, d * .4, d * .7))
        counter_text(c, lerp(0, 30000, eo(seg(t, d * .45, d * .75))), cx + 520, 840, 100, ap(t, d * .45), fmt="${:,}", color=GOLD)
        chip(c, "SOME SAY $23,000", cx + 520, 960, a=ap(t, d * .8), size=32, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        skyline(c, W, 820, 19, "#1a2030", hmin=80, hmax=260, lit=.3)
        c.drawRect(R(0, 820, W, H - 820), fill("#15130f"))
        def load(cc): giant(cc, 0, -40, 540)
        wagon(c, lerp(-900, cx - 300, eo(seg(t, 0, d * .6))), 880, 1.0, t=T, load=load)
        label(c, "TO SYRACUSE · EARLY NOVEMBER", cx, 120, 30, seg(t, .1, .8))
        hatman(c, W - 160, H + 100, .9, rim=HULL, a=.5)
        label(c, "HULL STAYED OUT OF SIGHT", cx + 300, 1000, 28, seg(t, d * .5, d), HULL, rule=False)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        ballot(c, cx, cy + 40, 560, rot=-3, p=seg(t, d * .2, d * .7))
        label(c, "NOVEMBER 1869 · AROUND SYRACUSE", cx, 100, 28, seg(t, .1, .8))
        chip(c, "A FEW WRITE-IN VOTES", cx + 640, 500, a=ap(t, d * .6), size=36)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        giant(c, -300, 560, 2600, pores=1, marks=1, mark_circles=seg(t, d * .5, d * .8))
        magnifier(c, cx + 200, 520, 220, a=ap(t, d * .3))
        text(c, "But there was a problem.", cx, 180, 76, "serifb", WHITE, ap(t, .1))
        label(c, "WRITTEN ALL OVER HIS SKIN", cx, 950, 30, seg(t, d * .5, d))
        c.restore()

def sc_doubt(ctx):
    c, W, H, cx, cy, T = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy, ctx.t
    t, a, d = beat(ctx, 0)
    if a > 0:
        melt = seg(t, d * .1, d * .5)
        block3d(c, cx - 760, 520 + 160 * melt, 500, 240 - 160 * melt, dz=60)
        for k in range(6):
            q = (T * .8 + k / 6) % 1; drop(c, cx - 600 + k * 60, 300 + q * 240, 1.0, a=1 - q)
        chip(c, "GYPSUM DISSOLVES IN WATER", cx - 520, 900, a=ap(t, d * .1), size=34, color=LAW)
        giant(c, cx + 60, 560, 820, marks=1, mark_circles=seg(t, d * .6, d * .85))
        label(c, "BUT: SHARP, FRESH TOOL MARKS", cx + 470, 900, 28, seg(t, d * .6, d), RED)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        man(c, cx - 560, H + 40, 1.3, rim=LAW, beard=True)
        chip(c, "ANDREW DICKSON WHITE", cx + 300, 260, a=ap(t, d * .1), size=44, color=LAW)
        label(c, "FIRST PRESIDENT, CORNELL UNIVERSITY", cx + 300, 370, 24, seg(t, d * .2, d * .6), WHITE)
        for k, (s, ok) in enumerate((("GYPSUM", True), ("THE LOCAL STONE", False))):
            q = ap(t, d * (.45 + k * .12)); x = cx + 80 + k * 460
            block3d(c, x - 120, 560, 240, 160, dz=40, a=q, color=STONE if ok else "#6a6a62")
            label(c, s, x, 800, 26, seg(t, d * (.45 + k * .12), d), WHITE, rule=False)
            mark(c, x + 10, 900, 40, seg(t, d * .7, d * .85), ok)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        c.drawCircle(cx - 480, H - 300, 380, fill(LAW, .1, 120))
        man(c, cx - 480, H + 40, 1.5, rim=LAW, beard=True, glasses=True)
        chip(c, "OTHNIEL CHARLES MARSH", cx + 380, 320, a=ap(t, d * .2), size=44, color=LAW)
        label(c, "PALEONTOLOGIST · YALE", cx + 380, 430, 28, seg(t, d * .35, d), WHITE)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        quote_card(c, cx, cy - 40, 1400, "It is of very recent origin, and a most decided humbug.", "O. C. MARSH · NOVEMBER 1869", p=seg(t, .1, d * .7), size=62)
        stamp(c, "HUMBUG", cx + 470, cy + 260, 90, seg(t, d * .75, d * .85), rot=-10)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        c.drawRect(R(0, 0, W, H), fill("#05060a"))
        sp = eo(seg(t, d * .35, d * .6))
        P = skia.Path(); P.moveTo(cx - 60, 0); P.lineTo(cx + 60, 0); P.lineTo(cx + 420, H); P.lineTo(cx - 420, H); P.close(); c.drawPath(P, fill("#fff2c8", .12 * sp, 30))
        tophat(c, cx, H + 40, 1.4, a=sp, rim=BARN)
        text(c, "It was not the end.", cx, 170, 70, "serifb", WHITE, ap(t, .1))
        label(c, "THE GREATEST SHOWMAN IN AMERICA", cx, 280, 30, seg(t, d * .5, d), BARN)
        c.restore()

def sc_barnum(ctx):
    c, W, H, cx, cy, T = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy, ctx.t
    t, a, d = beat(ctx, 0)
    if a > 0:
        c.drawCircle(cx - 500, H - 300, 380, fill(BARN, .1, 120))
        tophat(c, cx - 500, H + 40, 1.4, rim=BARN)
        chip(c, "P. T. BARNUM", cx + 380, 200, a=ap(t, .1), size=54, color=BARN)
        counter_text(c, lerp(0, 50000, eo(seg(t, d * .1, d * .4))), cx + 380, 440, 140, ap(t, d * .1), fmt="${:,}", color=GOLD)
        label(c, "BY ONE ACCOUNT", cx + 380, 530, 26, seg(t, d * .2, d * .5))
        chip(c, "OR $60,000 TO RENT IT FOR 3 MONTHS", cx + 380, 700, a=ap(t, d * .55), size=32, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        stamp(c, "NO.", cx, 190, 90, seg(t, .05, .4), rot=-6)
        giant(c, 60, 520, 780, pores=1, stain=.4)
        k = eo(seg(t, d * .45, d * .8))
        giant(c, cx + 60, 520, 780, a=k, color="#e6e2d8")
        label(c, "THE FAKE", 450, 700, 28, seg(t, d * .3, d * .6), WHITE)
        label(c, "BARNUM'S COPY", cx + 450, 700, 28, seg(t, d * .6, d), BARN)
        text(c, "A copy, of a fake.", cx, 900, 70, "serifb", GOLD, ap(t, d * .75))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        skyline(c, W, 860, 41, "#141a28", hmin=200, hmax=420, lit=.25)
        storefront(c, cx - 480, 860, w=640, h=480, sign="THE GIANT", lit=.5)
        storefront(c, cx + 480, 860, w=640, h=480, sign="THE REAL GIANT!", lit=.8, sub="BARNUM")
        c.drawRect(R(0, 860, W, H - 860), fill("#15130f"))
        label(c, "NEW YORK CITY · DECEMBER 1869 · A FEW BLOCKS APART", cx, 100, 26, seg(t, .1, .9), WHITE)
        bar(c, cx - 700, 940, 440, 40, .45 * eo(seg(t, d * .3, d * .7)), STONE)
        bar(c, cx + 260, 940, 440, 40, .95 * eo(seg(t, d * .3, d * .8)), BARN)
        chip(c, "THE COPY DREW BIGGER CROWDS", cx, 230, a=ap(t, d * .7), size=38, color=BARN)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        quote_card(c, cx, cy - 60, 1400, "There's a sucker born every minute.", "CREDITED TO BARNUM · MAYBE HANNUM · NOBODY KNOWS", p=seg(t, d * .1, d * .5), size=66)
        label(c, "THE STORY GOES", cx, 100, 28, seg(t, .1, .8))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        courtroom(c, W, H, lab="SUPREME COURT OF NEW YORK")
        giant(c, cx - 600, 800, 1200, pores=1)
        panel(c, cx, 250, 1560, 240)
        label(c, "HANNUM SUES BARNUM · THE STORY GOES", cx, 90, 28, seg(t, .1, .8))
        text(c, "\u201cBring your giant here,", cx, 210, 60, "serifb", WHITE, ap(t, d * .4))
        text(c, "and let him swear to his own genuineness.\u201d", cx, 290, 50, "serifb", GOLD, ap(t, d * .55))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        gavel(c, cx - 400, 560, 1.6, rot=-20 + 30 * eo(seg(t, d * .1, d * .25)))
        text(c, "Hannum got nowhere.", cx + 300, 420, 70, "serifb", WHITE, ap(t, d * .2))
        chip(c, "THE TRUTH WAS COMING OUT", cx + 300, 580, a=ap(t, d * .55), size=40, color=RED)
        c.restore()

def sc_unravel(ctx):
    c, W, H, cx, cy, T = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy, ctx.t
    t, a, d = beat(ctx, 0)
    if a > 0:
        doc(c, cx - 450, cy + 60, 560, rot=-3, head="RECEIPT", p=seg(t, d * .05, d * .5), hl=(2, seg(t, d * .45, d * .6)),
            lines=("Cardiff, N.Y.", "Paid by W. C. Newell", "to George Hull", "the sum of $ ---"))
        def load(cc): crate(cc, 260, -50, 520, 100, lab="")
        c.save(); c.translate(cx + 80, 0); c.scale(.7, .7)
        wagon(c, 0, 1100, 1.0, t=T, load=load, horses=4, a=ap(t, d * .6)); c.restore()
        label(c, "FARMERS REMEMBERED: A 4-HORSE WAGON, AN IRON-BOUND BOX", cx + 450, 380, 22, seg(t, d * .6, d), WHITE)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        man(c, cx - 560, H + 40, 1.2, rim=BRIT)
        chip(c, "GALUSHA PARSONS", cx - 560, 540, a=ap(t, d * .1), size=36, color=WHITE)
        label(c, "LAWYER, FORT DODGE", cx - 560, 640, 24, seg(t, d * .2, d), GOLD)
        block3d(c, cx + 60, 480, 560, 200, dz=80, a=ap(t, d * .3))
        dashed(c, [(cx + 340, 740), (cx + 340, 880)], seg(t, d * .45, d * .65), color=GOLD, w=5)
        giant(c, cx + 60, 940, 560, a=ap(t, d * .6))
        text(c, "Our own gypsum.", cx + 340, 300, 64, "serifb", GOLD, ap(t, d * .5))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        workshop(c, W, H, quilts=1, t=T)
        for k in range(3): man(c, cx - 520 + k * 520, H + 40, 1.0, rim=BRIT, tie=False)
        label(c, "REPORTERS FOUND THE STONECUTTERS", cx, 120, 30, seg(t, .1, .9), WHITE)
        stamp(c, "CONFESSED", cx, 480, 110, seg(t, d * .45, d * .6), rot=-8)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        c.drawCircle(cx - 520, H - 300, 420, fill(GOLD, .12, 120))
        hatman(c, cx - 520, H + 40, 1.5, rim=HULL)
        for k, s in enumerate(("THE ARGUMENT", "THE QUARRY", "THE NEEDLES")):
            chip(c, s, cx + 380, 260 + k * 150, a=ap(t, d * (.15 + k * .15)), size=46, color=GOLD if k == 2 else WHITE)
        label(c, "WHEN? DEC 1869 TO EARLY 1870 · ACCOUNTS DIFFER", cx + 380, 760, 24, seg(t, d * .65, d), WHITE)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        courtroom(c, W, H, lab="COURT")
        label(c, "FEBRUARY 1870", cx, 100, 32, seg(t, .1, .8))
        panel(c, cx, 840, 1400, 280)
        text(c, "Barnum could not be sued", cx, 820, 66, "serifb", WHITE, ap(t, d * .15))
        text(c, "for calling a fake giant a fake.", cx, 910, 60, "serifb", GOLD, ap(t, d * .4))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        giant(c, 860, 760, 960, glow=.6, a=ap(t, .3))
        hatman(c, 440, H + 40, 1.3, rim=HULL)
        text(c, "He didn't believe in giants.", cx, 200, 68, "serifb", WHITE, ap(t, d * .3))
        text(c, "He made a country believe in one.", cx, 300, 68, "serifb", GOLD, ap(t, d * .6))
        c.restore()

def sc_end(ctx):
    c, W, H, cx, cy, T = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy, ctx.t
    t, a, d = beat(ctx, 0)
    if a > 0:
        map_ne(c, cx, cy + 20, 1500, pins=pl("SYRACUSE", "NEW YORK CITY", "BOSTON", p=seg(t, d * .1, d * .5)),
               route=[PLACES["SYRACUSE"], PLACES["NEW YORK CITY"], PLACES["BOSTON"]], rp=seg(t, d * .1, d * .5))
        chip(c, "ON TOUR", cx, 140, a=ap(t, .1), size=50)
        chip(c, "LATER: A BARN IN FITCHBURG, MASS.", cx, 930, a=ap(t, d * .6), size=36, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        c.drawLine(200, 560, W - 200, 560, stroke(GOLD, 4))
        for k, (yr, s) in enumerate((("1901", "SHOWN IN BUFFALO"), ("1913", "BOUGHT, REPORTEDLY $10,000"), ("", "BACK TO FORT DODGE"))):
            x = 420 + k * 540; q = ap(t, d * (.1 + k * .28))
            c.drawCircle(x, 560, 18, fill(GOLD, q))
            if yr: text(c, yr, x, 480, 80, "disp", WHITE, q)
            label(c, s, x, 650, 26, seg(t, d * (.1 + k * .28), d), GOLD if k == 2 else WHITE, rule=False)
        label(c, "WHERE THE STONE CAME FROM", cx + 540, 760, 24, seg(t, d * .8, d), GOLD)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        hatman(c, cx - 560, H + 40, 1.4, rim=HULL, a=1 - .6 * seg(t, d * .7, d))
        for k, (s, colr) in enumerate((("CLEARED ABOUT $20,000? (ONE ACCOUNT)", WHITE), ("NEVER MADE HIS FORTUNE? (ANOTHER)", WHITE), ("A SECOND FAKE GIANT: EXPOSED", RED), ("DIED IN OBSCURITY", GOLD))):
            chip(c, s, cx + 300, 240 + k * 150, a=ap(t, d * (.05 + k * .2)), size=34, color=colr)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        sky(c, W, H, warm=.4, hz=620)
        museum(c, cx, 620, 1100, name="FARMERS' MUSEUM · COOPERSTOWN, N.Y.")
        ground(c, W, 620, H=H)
        pit(c, cx, 700, 1200, 240)
        giant(c, cx - 540, 820, 1080, pores=1, stain=.4)
        fence(c, cx - 700, cx + 700, 700)
        label(c, "SINCE THE LATE 1940s", cx, 100, 30, seg(t, .1, .9), WHITE)
        chip(c, "IN A PIT", cx, 1010, a=ap(t, d * .7), size=40)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        giant(c, -1400, 700, 4200, pores=1, stain=.3)
        c.drawCircle(cx + 100, 520, 180, stroke(GOLD, 6, ap(t, d * .3)))
        needle_mallet(c, cx + 560, 300, 1.1, rot=-50, a=.35 * ap(t, d * .4), glint=1)
        text(c, "Every pore: a needle mark.", cx, 940, 64, "serifb", WHITE, ap(t, d * .1))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        sky(c, W, H, warm=.5, hz=520); ground(c, W, 520, H=H)
        pit(c, cx, 520, 1400, 300)
        giant(c, cx - 620, 690, 1240, pores=1, stain=.3)
        queue(c, cx - 1000, cx - 760, 520, 3, h=220, rim=FOL); queue(c, cx + 760, cx + 1000, 520, 3, h=220, rim=FOL, seed=4)
        shovel(c, cx + 700, 470, 1.0, rot=20, a=ap(t, d * .5))
        text(c, "People still pay to look.", cx, 140, 70, "serifb", WHITE, ap(t, d * .1))
        label(c, "THREE FEET DOWN · 16 OCTOBER 1869", cx, 240, 28, seg(t, d * .5, d))
        c.restore()

def sc_outro(ctx):
    c, cx, cy, t = ctx.c, ctx.cx, ctx.cy, ctx.t
    stamp(c, "CASE CLOSED", cx, cy - 110, 150, seg(t, .15, .45), rot=-5)
    label(c, "CASE CLOSED FILES", cx, cy + 110, 30, seg(t, .6, 1.4), GOLD)
    text(c, "New case every week. Subscribe so you don't miss it.", cx, cy + 210, 40, "serif", WHITE, ap(t, 1.1))

SCENES = {k[3:]: v for k, v in list(globals().items()) if k.startswith("sc_") and callable(v)}
HITS = [("cold", 1, 0, .27), ("who", 4, 0, .74), ("quarry", 2, 0, .77), ("quarry", 3, 0, .4), ("carve", 2, 0, .5), ("age", 2, 0, .2),
        ("bury", 4, 0, .3), ("show", 0, 0, .77), ("doubt", 3, 0, .77), ("barnum", 1, 0, .1), ("barnum", 5, 0, .2),
        ("unravel", 2, 0, .5), ("outro", -1, .15, 0)]
SHORT_HITS = []
WARM = {}

THUMB_WORDS = [(["IT'S", "FAKE."], 150, 0), (["10 FEET", "OF LIES"], 130, 1), (["MADE WITH", "NEEDLES"], 120, 2)]
def thumbnail(c, W, H, word):
    words, size, v = word
    sh = skia.GradientShader.MakeRadial(center=(W * .36, H * .62), radius=900, colors=[col("#3a2a18"), col("#16121a"), col("#07080b")], positions=[0, .5, 1])
    c.drawPaint(skia.Paint(Shader=sh))
    c.drawRect(R(0, H * .72, W, H * .28), fill("#20170f"))
    c.drawRect(R(W * .02, H * .6, W * .68, H * .22), fill("#0f0b08"))
    giant(c, -W * .02, H * .66, W * .74, pores=1, glow=1.1, stain=.2)
    if v == 2: needle_mallet(c, W * .36, H * .3, .8, rot=-35, glint=1)
    hatman(c, W * .82, H + 70, 1.15, rim=GOLD)
    for i, ln in enumerate(words):
        sz = size
        while tw(ln, "sansb", sz) > 560: sz -= 6
        big_word(c, ln, W * .7, H * .2 + i * size * 1.02, sz, "#ffd36b" if i == len(words) - 1 else "#ffffff")

# ---------------- the Short (60-100 s, 9:16) ----------------
from shorts import hook_card, cta_card
def _art(c, cx, cy, t, d):
    q = .45 * eo(seg(t, 0, .8)); c.saveLayerAlpha(None, int(255 * q))
    giant(c, cx - 480, cy + 620, 960, pores=1, glow=.8); c.restore()
SCENES["hook_a"] = hook_card(["THEY DUG UP", "A 10-FOOT", "STONE MAN.", "IT WAS FAKE."], stamp_text="CASE 019", prop=_art, rim=GOLD)
SCENES["cta_a"] = cta_card("CASE 019 · CARDIFF GIANT", "FULL CASE")
SHORT_HITS += [("hook_a", -1, .15, .62)]
SHORT_VIEW = {}

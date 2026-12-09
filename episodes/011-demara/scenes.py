from lib import *

FRED = "#9fc3d9"      # Fred Demara's rim colour (pale steel blue)
CYRC = "#9fd39a"      # the real Dr Joseph Cyr (green)
LAW = "#8fa0c8"       # officers, officials
CROWD = "#2b3044"
HULL = "#394155"
BOOK = "#5a2a24"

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

# ------------------------------------------------------------------ copied from 010 (reusable)
def scribble(c, x, y, w, a=1.0, color="#1f2a5a", seed=1, size=1.0):
    rnd = random.Random(seed); P = skia.Path(); P.moveTo(x, y); n = 14
    for k in range(1, n + 1):
        xx = x + w * k / n; yy = y + rnd.uniform(-18, 14) * size
        P.quadTo(xx - w / n * .5, y + rnd.uniform(-28, 22) * size, xx, yy)
    c.drawPath(P, stroke(color, 2.6 * size, a))
    c.drawLine(x + w * .05, y + 20 * size, x + w * .9, y + 14 * size, stroke(color, 2 * size, a * .8))

def doc(c, x, y, w, rot=0, a=1.0, head="PAROLE", lines=(), p=1.0, sig=1.0, signer="", tag="RECONSTRUCTION", seal=False, hsize=.075):
    h = w * 1.2; card(c, x, y, w, h, rot=rot, a=a, color="#efe6cc", r=3)
    text(c, head, w / 2, h * .12, w * hsize, "serifb", "#2a2216", a, spacing=w * .006)
    c.drawLine(w * .1, h * .16, w * .9, h * .16, stroke("#5a4320", 2, a))
    for i, l in enumerate(lines): typed(c, l, w * .1, h * (.27 + i * .08), w * .042, clamp(p * len(lines) - i), "type", "#1d1a14", a)
    if sig > 0:
        c.save(); c.clipRect(skia.Rect.MakeXYWH(w * .45, h * .7, w * .5 * eo(sig), h * .2)); scribble(c, w * .5, h * .8, w * .38, a=a, seed=11, size=w / 700); c.restore()
        if signer: text(c, signer, w * .7, h * .88, w * .036, "sansb", "#5a4d38", a * seg(sig, .6, 1))
    if seal: c.drawCircle(w * .2, h * .82, w * .07, fill("#8e1f18", .85 * a))
    if tag: text(c, tag, w * .06, h - w * .03, max(10, w * .022), "sansb", "#8c7d60", a, align="l", spacing=2)
    c.restore()

def nametag(c, s, x, y, size, a=1.0, rot=0, color=PAPER, ink=INK, strike=0.0):
    w = tw(s, "typeb", size) + size * 1.2; h = size * 1.7
    c.save(); c.translate(x, y); c.rotate(rot)
    c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2 + 5, -h / 2 + 8, w, h), 6, 6, fill("#000000", .45 * a, 8))
    c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), 6, 6, fill(color, a))
    text(c, s, 0, size * .35, size, "typeb", ink, a)
    if strike > 0: c.drawLine(-w / 2 + 10, 0, -w / 2 + 10 + (w - 20) * eo(strike), 0, stroke(RED, size * .14, a))
    c.restore()

def bars(c, W, H, a=1.0, n=9, color="#2a2e3a", x0=0):
    for i in range(n): c.drawRect(skia.Rect.MakeXYWH(x0 + (i + .5) * W / n - 14, 0, 28, H), fill(color, a))
    c.drawRect(skia.Rect.MakeXYWH(x0, H * .18, W, 22), fill(color, a)); c.drawRect(skia.Rect.MakeXYWH(x0, H * .8, W, 22), fill(color, a))

def magnifier(c, x, y, r, a=1.0):
    c.drawCircle(x, y, r, fill("#ffffff", .06 * a)); c.drawCircle(x, y, r, stroke("#c9cfdb", r * .1, a))
    c.drawLine(x + r * .72, y + r * .72, x + r * 1.5, y + r * 1.5, stroke("#6b4a2b", r * .18, a))

def library(c, cx, base, w=900, a=1.0, p=1.0, color=GOLD):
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

# ------------------------------------------------------------------ new for 011
def officer(c, x, y, s, a=1.0, rim=FRED, color="#07080b", braid=False, badge=True):
    """Bust in a peaked naval officer's cap."""
    if a <= 0: return
    figure(c, x, y, s, color=color, a=a, hat=False, rim=rim)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawOval(skia.Rect.MakeLTRB(-74, -322, 74, -276), fill(color, a))
    c.drawRect(skia.Rect.MakeLTRB(-56, -300, 56, -262), fill(color, a))
    V = skia.Path(); V.moveTo(-58, -266); V.cubicTo(-30, -246, 40, -244, 66, -258); V.lineTo(56, -270); V.lineTo(-56, -272); V.close()
    c.drawPath(V, fill("#1a1d26", a))
    if rim:
        c.drawOval(skia.Rect.MakeLTRB(-74, -322, 74, -276), stroke(rim, 2.5, a * .8)); c.drawRect(skia.Rect.MakeLTRB(-56, -284, 56, -270), fill(rim, a * .35))
    if badge: c.drawCircle(0, -286, 10, fill(GOLD, a))
    if braid: c.drawLine(-44, -258, 50, -260, stroke(GOLD, 5, a))
    # uniform: lapels + buttons
    c.drawLine(-30, -160, -6, -60, stroke("#2a2f3c", 4, a)); c.drawLine(30, -160, 6, -60, stroke("#2a2f3c", 4, a))
    for k in range(3): c.drawCircle(0, -50 + k * 34, 6, fill(GOLD, a * .8))
    c.restore()

def soldier(c, x, y, s, a=1.0, rim=FRED, color="#07080b"):
    """Bust in a soft army garrison cap."""
    figure(c, x, y, s, color=color, a=a, hat=False, rim=rim)
    c.save(); c.translate(x, y); c.scale(s, s)
    P = skia.Path(); P.moveTo(-58, -262); P.lineTo(-50, -300); P.cubicTo(-10, -312, 30, -312, 60, -296); P.lineTo(58, -262); P.close()
    c.drawPath(P, fill(color, a))
    if rim: c.drawPath(P, stroke(rim, 2.5, a * .8))
    c.restore()

def monk(c, x, y, s, a=1.0, rim=FRED, color="#0b0a09"):
    """Bust of a monk in a hooded habit."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    P = skia.Path(); P.moveTo(-160, 0); P.cubicTo(-160, -120, -110, -170, -70, -200)
    P.cubicTo(-90, -280, -50, -330, 0, -332); P.cubicTo(50, -330, 90, -280, 70, -200)
    P.cubicTo(110, -170, 160, -120, 160, 0); P.close()
    if rim: c.drawPath(P, fill(rim, a * .5, 16))
    c.drawPath(P, fill(color, a))
    c.drawOval(skia.Rect.MakeLTRB(-40, -290, 40, -196), fill("#000000", a))
    c.drawLine(0, -180, 0, -20, stroke("#1c1a18", 6, a)); c.drawLine(-14, -60, 14, -60, stroke("#3a352c", 4, a))
    if rim: c.drawPath(P, stroke(rim, 2.5, a * .8))
    c.restore()

def chaplain(c, x, y, s, a=1.0, rim=FRED, color="#07080b"):
    """Bust of a clergyman with a white collar."""
    figure(c, x, y, s, color=color, a=a, hat=False, rim=rim, wide=1.1)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawRoundRect(skia.Rect.MakeLTRB(-32, -182, 32, -164), 6, 6, fill("#f4efe4", a))
    c.drawRect(skia.Rect.MakeLTRB(-10, -182, 10, -164), fill("#d8d2c2", a))
    c.restore()

def doctor(c, x, y, s, a=1.0, rim=CYRC, color="#07080b", bag=True):
    """Bust of a young civilian doctor with a stethoscope (the real Dr Cyr)."""
    figure(c, x, y, s, color=color, a=a, hat=False, rim=rim)
    c.save(); c.translate(x, y); c.scale(s, s)
    P = skia.Path(); P.moveTo(-36, -166); P.cubicTo(-70, -100, -40, -40, 0, -50); P.cubicTo(40, -40, 70, -100, 36, -166)
    c.drawPath(P, stroke("#c9cfdb", 6, a)); c.drawCircle(0, -48, 13, fill("#c9cfdb", a))
    c.restore()
    if bag:
        bx, by = x + 190 * s, y - 40 * s
        c.drawRoundRect(skia.Rect.MakeXYWH(bx - 70 * s, by - 50 * s, 140 * s, 90 * s), 14 * s, 14 * s, fill("#2a1a12", a))
        c.drawArc(skia.Rect.MakeXYWH(bx - 30 * s, by - 80 * s, 60 * s, 60 * s), 180, 180, False, stroke("#2a1a12", 9 * s, a))
        c.drawLine(bx - 70 * s, by - 18 * s, bx + 70 * s, by - 18 * s, stroke(GOLD, 3 * s, a * .7))

def boy(c, x, y, s, a=1.0, rim=FRED):
    figure(c, x, y, s * .8, a=a, hat=False, rim=rim, wide=.8)
    c.save(); c.translate(x, y); c.scale(s * .8, s * .8)
    P = skia.Path(); P.moveTo(-58, -262); P.lineTo(-56, -290); P.cubicTo(-20, -312, 40, -312, 64, -290); P.lineTo(92, -276); P.lineTo(56, -270); P.close()
    c.drawPath(P, fill("#07080b", a))
    if rim: c.drawPath(P, stroke(rim, 2.5, a * .8))
    c.restore()

def destroyer(c, x, y, w, a=1.0, t=0.0, color=HULL, rim="#7d8bab", flash=0.0, lit=.5, smoke=1.0, flip=False):
    """Side view of a 1950s destroyer; (x, y) = waterline centre, bow to the right."""
    if a <= 0: return
    u = w / 1000; c.save(); c.translate(x, y); c.scale(-u if flip else u, u)
    if smoke > 0:
        for fx in (-60, -170):
            for k in range(6):
                q = ((t * .25 + k / 6) % 1)
                c.drawCircle(fx - q * 260, -200 - q * 120, 18 + q * 40, fill("#3a3f4c", a * smoke * .35 * (1 - q), 10))
    P = skia.Path(); P.moveTo(-500, -34); P.lineTo(300, -40); P.lineTo(470, -58); P.lineTo(522, -76)
    P.lineTo(476, 14); P.lineTo(-470, 14); P.lineTo(-505, -6); P.close()
    if rim: c.drawPath(P, fill(rim, a * .25, 14))
    c.drawPath(P, fill(color, a))
    c.drawRect(skia.Rect.MakeLTRB(-470, 4, 476, 14), fill("#11141c", a))
    # superstructure
    for L, T, R in ((-260, -82, 40), (40, -128, 190), (70, -170, 170)):
        c.drawRect(skia.Rect.MakeLTRB(L, T, R, -36), fill(color, a))
    c.drawRect(skia.Rect.MakeLTRB(80, -164, 160, -150), fill("#0c0e14", a))
    for fx, fh in ((-60, 150), (-170, 140)):
        F = skia.Path(); F.moveTo(fx - 26, -80); F.lineTo(fx - 18, -80 - fh); F.lineTo(fx + 26, -80 - fh); F.lineTo(fx + 30, -80); F.close()
        c.drawPath(F, fill(color, a)); c.drawRect(skia.Rect.MakeLTRB(fx - 18, -80 - fh, fx + 26, -70 - fh), fill("#0c0e14", a))
    c.drawLine(120, -170, 112, -300, stroke(color, 8, a)); c.drawLine(80, -262, 150, -262, stroke(color, 6, a))
    c.drawLine(112, -300, -300, -40, stroke(color, 2, a * .6)); c.drawLine(112, -300, 470, -60, stroke(color, 2, a * .6))
    # guns
    for gx, dirn in ((300, 1), (220, 1), (-380, -1)):
        c.drawRoundRect(skia.Rect.MakeLTRB(gx - 40, -78 if gx != 220 else -96, gx + 40, -38), 10, 10, fill(color, a))
        yy = -62 if gx != 220 else -82
        c.drawLine(gx, yy, gx + dirn * 110, yy - 8, stroke(color, 8, a))
    for k in range(14):
        c.drawCircle(-420 + k * 60, -16, 4, fill("#ffcf7a" if (k * 7) % 5 < 5 * lit else "#0c0e14", a * .8))
    if flash > 0:
        c.drawCircle(345, -76, 70 * flash, fill("#ffd36b", a * flash, 30)); c.drawCircle(345, -76, 28 * flash, fill("#fff3d0", a * flash))
    if rim: c.drawPath(P, stroke(rim, 2.5, a * .7))
    c.restore()

def junk(c, x, y, s, a=1.0, t=0.0, people=0, rim=None):
    """Small wooden sailing boat (junk) with a battened sail; (x, y) = waterline centre."""
    if a <= 0: return
    c.save(); c.translate(x, y + math.sin(t * 1.6) * 4 * s); c.rotate(math.sin(t * 1.3) * 1.5); c.scale(s, s)
    P = skia.Path(); P.moveTo(-200, -60); P.cubicTo(-120, 10, 120, 10, 210, -70); P.lineTo(170, -50); P.lineTo(-170, -44); P.close()
    c.drawPath(P, fill("#3a2616", a)); c.drawPath(P, stroke("#6b4a2b", 3, a))
    c.drawLine(-20, -50, -10, -340, stroke("#2a1a10", 8, a))
    S = skia.Path(); S.moveTo(-10, -330); S.lineTo(120, -300); S.lineTo(150, -90); S.lineTo(-14, -80); S.close()
    c.drawPath(S, fill("#6a4a30", a * .95))
    for k in range(6): c.drawLine(-12, -300 + k * 40, 125 + k * 5, -280 + k * 38, stroke("#2a1a10", 3, a))
    for k in range(people):
        px = -150 + k * 46; c.drawCircle(px, -78, 13, fill("#07080b", a)); c.drawRoundRect(skia.Rect.MakeXYWH(px - 15, -66, 30, 26), 8, 8, fill("#07080b", a))
        if rim: c.drawCircle(px, -78, 13, stroke(rim, 2, a * .7))
    c.restore()

def textbook(c, x, y, w, rot=0, a=1.0, open_=0.0, title="GENERAL SURGERY", glow=0.0, flip=0.0, t=0.0):
    """Medical textbook: closed (open_=0) or open with typed lines and a simple diagram."""
    if a <= 0: return
    h = w * .66; c.save(); c.translate(x, y); c.rotate(rot)
    if glow: c.drawCircle(0, 0, w * .75, fill("#ffe3a0", .12 * glow * a, w * .2))
    if open_ < .5:
        k = 1 - open_ * 2; bw = w * .5
        c.drawRect(skia.Rect.MakeXYWH(-bw / 2 + 8, -h / 2 + 12, bw, h), fill("#000000", .45 * a, 12))
        c.drawRect(skia.Rect.MakeXYWH(-bw / 2, -h / 2, bw * max(.05, k), h), fill(BOOK, a))
        if k > .6:
            c.drawRect(skia.Rect.MakeXYWH(-bw / 2 + bw * .08, -h / 2 + h * .08, bw * .84, h * .84), stroke(GOLD, 2, a * .7))
            for i, wd in enumerate(title.split(" ")): text(c, wd, 0, -h * .14 + i * w * .07, w * .05, "serifb", GOLD, a)
            text(c, "· TEXTBOOK ·", 0, h * .3, w * .025, "sansb", GOLD, a * .8, spacing=3)
    else:
        q = (open_ - .5) * 2
        c.drawRect(skia.Rect.MakeXYWH(-w / 2 * q + 8, -h / 2 + 12, w * q, h), fill("#000000", .45 * a, 12))
        c.drawRect(skia.Rect.MakeXYWH(-w / 2 * q - 6, -h / 2 - 6, w * q + 12, h + 12), fill(BOOK, a))
        for sx in (-1, 1):
            c.drawRect(skia.Rect.MakeXYWH(min(0, sx * w / 2 * q), -h / 2, w / 2 * q, h), fill("#efe6cc", a))
        c.drawLine(0, -h / 2, 0, h / 2, stroke("#b8a888", 3, a))
        if q > .8:
            rnd = random.Random(5)
            for i in range(11):
                c.drawRect(skia.Rect.MakeXYWH(-w * .45, -h * .4 + i * h * .072, w * .38 * rnd.uniform(.6, 1), h * .025), fill("#6a5c44", .55 * a))
            ox, oy = w * .24, -h * .02
            c.drawOval(skia.Rect.MakeXYWH(ox - w * .1, oy - h * .36, w * .2, h * .66), stroke("#3a3226", 2.5, a))
            for j in range(4): c.drawArc(skia.Rect.MakeXYWH(ox - w * .09, oy - h * .26 + j * h * .1, w * .18, h * .12), 200, 140, False, stroke("#6a5c44", 2, a))
            hp = skia.Path(); hx, hy, r = ox + w * .02, oy - h * .06, w * .022
            hp.moveTo(hx, hy + r * 1.6); hp.cubicTo(hx - r * 2.2, hy, hx - r * 1.2, hy - r * 1.4, hx, hy - r * .5); hp.cubicTo(hx + r * 1.2, hy - r * 1.4, hx + r * 2.2, hy, hx, hy + r * 1.6)
            c.drawPath(hp, stroke("#8e2a22", 2.5, a))
            text(c, "FIG. 12", ox, h * .42, w * .022, "sansb", "#6a5c44", a, spacing=2)
        if flip > 0:
            fq = (flip % 1); cw = math.cos(fq * math.pi) * w / 2 * q
            c.drawRect(skia.Rect.MakeXYWH(min(0, cw), -h / 2, abs(cw), h), fill("#f6efdc", a * .95))
            c.drawRect(skia.Rect.MakeXYWH(min(0, cw), -h / 2, abs(cw), h), stroke("#b8a888", 2, a))
    c.restore()

def lamp(c, x, y, s, a=1.0):
    c.drawCircle(x, y + 60 * s, 260 * s, fill("#ffcf7a", .12 * a, 80 * s))
    P = skia.Path(); P.moveTo(x - 70 * s, y); P.lineTo(x - 30 * s, y - 70 * s); P.lineTo(x + 30 * s, y - 70 * s); P.lineTo(x + 70 * s, y); P.close()
    c.drawPath(P, fill("#2a3a2a", a)); c.drawCircle(x, y + 4 * s, 16 * s, fill("#fff3d0", a))

def porthole(c, x, y, r, a=1.0, night=True):
    c.drawCircle(x, y, r, fill("#0b1020" if night else "#2a3a58", a)); c.drawCircle(x, y, r, stroke("#5b5f69", r * .16, a))
    for k in range(6):
        an = k * math.pi / 3; c.drawCircle(x + math.cos(an) * r * 1.12, y + math.sin(an) * r * 1.12, r * .06, fill("#8a8f99", a))

def cabin(ctx, a=1.0, door=0.0):
    """Ship's cabin: riveted steel wall, porthole, a desk."""
    c, W, H, cx = ctx.c, ctx.W, ctx.H, ctx.cx
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#1a1e27", a))
    for j in range(5): c.drawLine(0, 150 + j * 190, W, 150 + j * 190, stroke("#232834", 4, a))
    for i in range(12):
        for j in range(5): c.drawCircle(80 + i * 160, 150 + j * 190 - 14, 4, fill("#2e3442", a))
    porthole(c, cx + 600, 300, 90, a)
    c.drawRect(skia.Rect.MakeLTRB(0, H * .78, W, H), fill("#2b1d13", a)); c.drawRect(skia.Rect.MakeLTRB(0, H * .78, W, H * .79), fill("#4a3422", a))
    if door > 0:
        dx = cx - 820; c.drawRect(skia.Rect.MakeXYWH(dx, 140, 300, H * .78 - 140), fill("#2e3442", a))
        c.drawRect(skia.Rect.MakeXYWH(dx + 300 * (1 - door), 140, 300 * door, H * .78 - 140), fill("#0c0e14", a))

def medal(c, x, y, r, a=1.0, color=GOLD, ribbon="#3a6fb0"):
    P = skia.Path(); P.moveTo(x - r * .6, y - r * 2.4); P.lineTo(x + r * .6, y - r * 2.4); P.lineTo(x + r * .35, y - r * .8); P.lineTo(x - r * .35, y - r * .8); P.close()
    c.drawPath(P, fill(ribbon, a)); c.drawRect(skia.Rect.MakeXYWH(x - r * .12, y - r * 2.4, r * .24, r * 1.6), fill("#e9dfc6", a * .8))
    c.drawCircle(x, y, r, fill(color, a)); c.drawCircle(x, y, r * .78, stroke("#8a6a2a", r * .06, a))
    S = skia.Path()
    for k in range(10):
        rr = r * (.55 if k % 2 == 0 else .24); an = -math.pi / 2 + k * math.pi / 5
        (S.moveTo if k == 0 else S.lineTo)(x + math.cos(an) * rr, y + math.sin(an) * rr)
    S.close(); c.drawPath(S, fill("#a67c2e", a))

def tooth(c, x, y, s, a=1.0):
    P = skia.Path(); P.moveTo(-60, -50); P.cubicTo(-70, -90, -30, -100, 0, -84); P.cubicTo(30, -100, 70, -90, 60, -50)
    P.cubicTo(56, 0, 50, 40, 36, 90); P.cubicTo(26, 100, 16, 60, 8, 20); P.lineTo(-8, 20); P.cubicTo(-16, 60, -26, 100, -36, 90); P.cubicTo(-50, 40, -56, 0, -60, -50); P.close()
    c.save(); c.translate(x, y); c.scale(s, s); c.drawPath(P, fill("#f1ead8", a)); c.drawPath(P, stroke("#b8ab8c", 3, a)); c.restore()

def crutches(c, x, y, s, a=1.0, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    for dx in (-40, 40):
        c.drawLine(dx, -300, dx * .3, 0, stroke("#8a6a44", 10, a)); c.drawLine(dx - 40, -300, dx + 40, -300, stroke("#8a6a44", 14, a))
        c.drawLine(dx * .8 - 16, -160, dx * .8 + 16, -160, stroke("#8a6a44", 10, a))
    c.restore()

def projector(c, x, y, s, a=1.0, t=0.0, beam=1.0):
    if beam > 0:
        P = skia.Path(); P.moveTo(x + 120 * s, y - 60 * s); P.lineTo(x + 900 * s, y - 330 * s); P.lineTo(x + 900 * s, y + 210 * s); P.close()
        c.drawPath(P, fill("#fff1c8", .08 * a * beam, 20))
    c.drawRoundRect(skia.Rect.MakeXYWH(x - 120 * s, y - 100 * s, 230 * s, 120 * s), 14 * s, 14 * s, fill("#2a2f3c", a))
    c.drawRect(skia.Rect.MakeXYWH(x + 100 * s, y - 80 * s, 40 * s, 40 * s), fill("#3a4152", a))
    for k, (rx, ry) in enumerate(((x - 60 * s, y - 200 * s), (x + 60 * s, y - 200 * s))):
        c.drawCircle(rx, ry, 70 * s, fill("#1a1d26", a)); c.drawCircle(rx, ry, 70 * s, stroke("#5b6070", 5 * s, a))
        for j in range(3):
            an = t * 2 + j * 2.09; c.drawCircle(rx + math.cos(an) * 38 * s, ry + math.sin(an) * 38 * s, 14 * s, fill("#0c0e14", a))
    c.drawRect(skia.Rect.MakeXYWH(x - 20 * s, y + 20 * s, 40 * s, 140 * s), fill("#2a2f3c", a))

def mill_town(ctx, t, a=1.0):
    c, W, H = ctx.c, ctx.W, ctx.H
    skyline(c, W, H * .8, 21, "#141722", a, 80, 240, lit=.2)
    for k, mx in enumerate((W * .18, W * .5, W * .8)):
        c.drawRect(skia.Rect.MakeXYWH(mx - 200, H * .8 - 260, 400, 260), fill("#2a1e1a", a))
        for i in range(8):
            for j in range(3): c.drawRect(skia.Rect.MakeXYWH(mx - 180 + i * 46, H * .8 - 230 + j * 70, 28, 44), fill("#ffcf7a" if (i + j + k) % 3 == 0 else "#120e0c", a * .85))
        c.drawRect(skia.Rect.MakeXYWH(mx + 140, H * .8 - 480, 40, 230), fill("#2a1e1a", a))
        for j in range(5):
            q = (t * .2 + j / 5) % 1
            c.drawCircle(mx + 160 + q * 200, H * .8 - 500 - q * 160, 20 + q * 50, fill("#4a4c56", a * .4 * (1 - q), 12))
    c.drawRect(skia.Rect.MakeLTRB(0, H * .8, W, H), fill("#101218", a))

def abbey(c, cx, base, w=700, a=1.0, lit=.6):
    h = w * .45
    c.drawRect(skia.Rect.MakeXYWH(cx - w / 2, base - h, w, h), fill("#262a36", a))
    P = skia.Path(); P.moveTo(cx - w / 2 - 20, base - h); P.lineTo(cx - w * .1, base - h - w * .2); P.lineTo(cx + w * .3, base - h); P.close(); c.drawPath(P, fill("#323848", a))
    c.drawRect(skia.Rect.MakeXYWH(cx + w * .26, base - h - w * .42, w * .16, w * .42), fill("#262a36", a))
    T = skia.Path(); T.moveTo(cx + w * .24, base - h - w * .42); T.lineTo(cx + w * .34, base - h - w * .6); T.lineTo(cx + w * .44, base - h - w * .42); T.close(); c.drawPath(T, fill("#323848", a))
    c.drawLine(cx + w * .34, base - h - w * .6, cx + w * .34, base - h - w * .7, stroke(GOLD, 4, a)); c.drawLine(cx + w * .31, base - h - w * .66, cx + w * .37, base - h - w * .66, stroke(GOLD, 4, a))
    for k in range(6):
        wx = cx - w * .42 + k * w * .12
        c.drawRect(skia.Rect.MakeXYWH(wx, base - h * .7, w * .06, h * .4), fill("#ffcf7a" if k % 2 else "#141720", a * (.8 if k % 2 else 1)))
        c.drawArc(skia.Rect.MakeXYWH(wx, base - h * .7 - w * .03, w * .06, w * .06), 180, 180, True, fill("#ffcf7a" if k % 2 else "#141720", a * (.8 if k % 2 else 1)))

def cheque(c, x, y, w, rot=0, a=1.0, amount="$ ---"):
    h = w * .42; card(c, x, y, w, h, rot=rot, a=a, color="#dfe6d4", r=4)
    text(c, "PAY TO THE ORDER OF", w * .06, h * .3, w * .03, "sansb", "#4a5a44", a, align="l", spacing=2)
    c.drawLine(w * .06, h * .45, w * .7, h * .45, stroke("#6a7a64", 2, a)); text(c, amount, w * .85, h * .35, w * .045, "typeb", "#1d1a14", a)
    scribble(c, w * .5, h * .78, w * .36, a=a, seed=7, size=w / 900)
    text(c, "ILLUSTRATION", w * .05, h - w * .025, max(10, w * .02), "sansb", "#6a7a64", a, align="l", spacing=2)
    c.restore()

def magazine(c, x, y, w, rot=0, a=1.0, head=("THE MASTER", "IMPOSTOR"), date="JANUARY 1952"):
    """Generic news-magazine page (no real masthead)."""
    h = w * 1.32; card(c, x, y, w, h, rot=rot, a=a, color="#e9e2d0", r=3)
    c.drawRect(skia.Rect.MakeXYWH(w * .06, w * .06, w * .88, h * .52), fill("#1c2230", a))
    figure(c, w * .5, w * .06 + h * .52, w / 520, a=a, hat=False, rim=FRED)
    text(c, date, w * .5, h * .62, w * .045, "sansb", "#6a5c44", a, spacing=3)
    for i, ln in enumerate(head): text(c, ln, w * .5, h * .72 + i * w * .11, w * .1, "serifb", "#14110c", a)
    for i in range(3): c.drawRect(skia.Rect.MakeXYWH(w * .1, h * .87 + i * w * .03, w * .8 * (.9 - i * .1), w * .012), fill("#8a7c62", .55 * a))
    text(c, "ILLUSTRATION", w * .06, h - w * .025, max(10, w * .022), "sansb", "#8c7d60", a, align="l", spacing=2)
    c.restore()

def island(ctx, t, a=1.0, school=1.0):
    c, W, H, cx = ctx.c, ctx.W, ctx.H, ctx.cx
    sea(ctx, t, H * .74, a)
    P = skia.Path(); P.moveTo(cx - 760, H * .75); P.cubicTo(cx - 520, H * .5, cx + 420, H * .48, cx + 760, H * .75); P.close()
    c.drawPath(P, fill("#151c18", a))
    for k in range(11): tree(c, cx - 640 + k * 64 + (k % 3) * 20, H * .7 - math.sin(k / 10 * math.pi) * 110, .7 + (k % 2) * .2, a=a, seed=k)
    if school > 0:
        sx, sb = cx + 160, H * .62
        c.drawRect(skia.Rect.MakeXYWH(sx - 150, sb - 130, 300, 130), fill("#3a3226", a * school))
        R = skia.Path(); R.moveTo(sx - 170, sb - 130); R.lineTo(sx, sb - 210); R.lineTo(sx + 170, sb - 130); R.close(); c.drawPath(R, fill("#4a2a22", a * school))
        c.drawRect(skia.Rect.MakeXYWH(sx - 22, sb - 270, 44, 70), fill("#3a3226", a * school))
        for k in range(4): c.drawRect(skia.Rect.MakeXYWH(sx - 130 + k * 70, sb - 100, 40, 54), fill("#ffcf7a", a * school * .85))

def cutter(c, x, y, s, a=1.0, t=0.0):
    """Small Coast Guard boat with a diagonal stripe (no insignia)."""
    c.save(); c.translate(x, y + math.sin(t * 2) * 3 * s); c.scale(s, s)
    P = skia.Path(); P.moveTo(-220, -50); P.lineTo(230, -60); P.lineTo(200, 10); P.lineTo(-200, 10); P.close()
    c.drawPath(P, fill("#e6e2d8", a))
    S = skia.Path(); S.moveTo(120, -58); S.lineTo(150, -58); S.lineTo(120, 10); S.lineTo(90, 10); S.close(); c.drawPath(S, fill(RED, a))
    c.drawRect(skia.Rect.MakeLTRB(-120, -130, 40, -52), fill("#d4d0c6", a)); c.drawRect(skia.Rect.MakeLTRB(-100, -116, 20, -90), fill("#2a3a58", a))
    c.drawLine(-40, -130, -40, -210, stroke("#9aa0aa", 5, a))
    for k in range(4): c.drawLine(-240 - k * 40, 0 + k * 6, -200 - k * 40, 2 + k * 6, stroke("#c9d4e6", 3, a * .5))
    c.restore()

def beer_glass(c, x, y, s, a=1.0):
    P = skia.Path(); P.moveTo(-60, -200); P.lineTo(60, -200); P.lineTo(48, 0); P.lineTo(-48, 0); P.close()
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawPath(P, fill("#d9a441", a * .55)); c.drawRect(skia.Rect.MakeLTRB(-60, -214, 60, -180), fill("#f4efe4", a * .8))
    c.drawPath(P, stroke("#e9dfc6", 3, a)); c.restore()

def prison(ctx, a=1.0):
    c, W, H, cx = ctx.c, ctx.W, ctx.H, ctx.cx
    c.drawRect(skia.Rect.MakeLTRB(0, H * .45, W, H * .85), fill("#2e2a26", a))
    for j in range(6):
        for i in range(24): c.drawRect(skia.Rect.MakeXYWH(i * 82 + (j % 2) * 40, H * .45 + j * 66, 78, 62), stroke("#25211e", 3, a))
    for tx in (cx - 700, cx + 700):
        c.drawRect(skia.Rect.MakeXYWH(tx - 70, H * .2, 140, H * .65), fill("#35302b", a))
        c.drawRect(skia.Rect.MakeXYWH(tx - 100, H * .17, 200, 70), fill("#2a2622", a)); c.drawRect(skia.Rect.MakeXYWH(tx - 60, H * .19, 120, 36), fill("#ffcf7a", a * .7))
    for k in range(40): c.drawCircle(k * 50, H * .44 + (k % 2) * 6, 10, stroke("#5b5f69", 2, a))
    c.drawRect(skia.Rect.MakeLTRB(0, H * .85, W, H), fill("#14110e", a))

def wire_strip(c, x, y, w, p, lines, a=1.0):
    """Teletype paper coming out of a news-wire machine."""
    c.drawRoundRect(skia.Rect.MakeXYWH(x - w * .6, y, w * 1.2, 160), 16, 16, fill("#2a2f3c", a))
    c.drawRect(skia.Rect.MakeXYWH(x - w * .45, y + 30, w * .9, 20), fill("#0c0e14", a))
    hh = 70 + 60 * len(lines) * eo(p)
    c.drawRect(skia.Rect.MakeXYWH(x - w / 2, y + 40 - hh, w, hh), fill("#efe6cc", a))
    for i, l in enumerate(lines):
        yy = y + 40 - hh + 60 + i * 60
        if yy < y + 20: typed(c, l, x - w / 2 + 30, yy, 34, clamp(p * len(lines) * 1.3 - i), "typeb", "#1d1a14", a)

def car(c, x, y, s, a=1.0, color="#0d0f14"):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawRoundRect(skia.Rect.MakeXYWH(-180, -80, 360, 70), 24, 24, fill(color, a))
    P = skia.Path(); P.moveTo(-110, -80); P.cubicTo(-90, -140, 70, -140, 100, -80); P.close(); c.drawPath(P, fill(color, a))
    c.drawRect(skia.Rect.MakeXYWH(-80, -120, 70, 36), fill("#2a3a58", a)); c.drawRect(skia.Rect.MakeXYWH(4, -120, 70, 36), fill("#2a3a58", a))
    for wx in (-110, 110): c.drawCircle(wx, -10, 34, fill("#050608", a)); c.drawCircle(wx, -10, 14, fill("#3a3f4c", a))
    c.drawCircle(176, -50, 10, fill("#ffe9a8", a)); c.restore()

def quote_card(c, cx, cy, lines, who, a=1.0, size=58, w=1500):
    h = len(lines) * size * 1.35 + 150
    panel(c, cx, cy, w, h, a)
    text(c, "“", cx - w / 2 + 70, cy - h / 2 + 120, 160, "disp", GOLD, a * .6)
    for i, l in enumerate(lines): text(c, l, cx, cy - h / 2 + 90 + i * size * 1.35, size, "serifb", WHITE, a)
    text(c, who, cx, cy + h / 2 - 40, 32, "sansb", GOLD, a, spacing=2)

def crew_grid(c, x, y, cols, rows, a=1.0, p=1.0, gold=-1, r=12, gap=34, color="#5a6378"):
    n = cols * rows
    for k in range(n):
        q = seg(p, k / n * .8, k / n * .8 + .2)
        if q <= 0: continue
        px = x + (k % cols) * gap; py = y + (k // cols) * gap * 1.4
        cl = GOLD if k == gold else color
        c.drawCircle(px, py, r * eo(q), fill(cl, a)); c.drawRoundRect(skia.Rect.MakeXYWH(px - r, py + r * 1.1, r * 2, r * 1.6 * eo(q)), r * .6, r * .6, fill(cl, a))

STEP_Y = 120
def step_head(c, cx, n, s, t, colr=GOLD):
    label(c, f"STEP {n}", cx, STEP_Y, 28, seg(t, .05, .8), colr)
    text(c, s, cx, STEP_Y + 90, 72, "disp", WHITE, ap(t, .15))

# ================================================================== scenes
def night_sea(ctx, t, a=1.0, y=.74):
    c, W, H = ctx.c, ctx.W, ctx.H
    for k in range(40):
        rnd = random.Random(k); c.drawCircle(rnd.uniform(0, W), rnd.uniform(0, H * .5), rnd.uniform(1, 2.5), fill("#cfd8ff", .25 * a))
    c.drawCircle(W * .82, H * .18, 46, fill("#e9e2c8", .5 * a, 6))
    sea(ctx, t, H * y, a)

def sc_cold(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        night_sea(ctx, t)
        destroyer(c, cx + 300, H * .76, 1150, t=t)
        junk(c, cx - 900 + eo(seg(t, 0, d)) * 420, H * .78, .9, t=t, people=4)
        label(c, "1951 · OFF THE WEST COAST OF KOREA", cx, 70, 28, seg(t, .2, 1.8))
        chip(c, "A CANADIAN DESTROYER: THE CAYUGA", cx + 300, H * .9 + 40, a=ap(t, d * .5), size=30, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        night_sea(ctx, t, y=.7)
        c.save(); c.translate(cx - 120, 0); junk(c, 0, H * .72, 2.0, t=t, people=5, rim=CROWD); c.restore()
        panel(c, cx + 500, cy - 230, 760, 170, ap(t, .3))
        text(c, "WOUNDED", cx + 500, cy - 230, 64, "disp", WHITE, ap(t, .3))
        text(c, "South Korean fighters", cx + 500, cy - 170, 36, "serif", GOLD, ap(t, .45))
        chip(c, "ONE HAS A BULLET IN HIS CHEST", cx + 500, cy - 60, a=ap(t, d * .55), size=30, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        cabin(ctx)
        officer(c, cx - 420, H + 30, 2.0, rim=FRED)
        panel(c, cx + 400, cy - 140, 860, 200, ap(t, .2))
        text(c, "SURGEON-LIEUTENANT", cx + 400, cy - 160, 40, "sansb", GOLD, ap(t, .2), spacing=4)
        text(c, "JOSEPH CYR", cx + 400, cy - 80, 84, "disp", WHITE, ap(t, .35))
        text(c, "the ship's only doctor", cx + 400, cy + 40, 40, "serif", WHITE, ap(t, d * .3))
        text(c, "200+ men", cx + 400, cy + 170, 90, "disp", GOLD, ap(t, d * .55))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        cabin(ctx, door=eo(seg(t, .3, 1.3)))
        lamp(c, cx + 150, 330, 1.3)
        c.drawRect(skia.Rect.MakeXYWH(cx - 300, H * .66, 900, 40), fill("#3a2618"))
        textbook(c, cx + 150, H * .58, 620, rot=-2, open_=eo(seg(t, d * .35, d * .75)), glow=.6)
        label(c, "HIS CABIN · DOOR SHUT", cx, 70, 28, seg(t, .1, 1.2))
        text(c, "he opens a textbook", cx + 150, H - 50, 44, "serifb", GOLD, ap(t, d * .6))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        k = seg(t, d * .5, d * .58)
        def A():
            textbook(c, cx - 360, cy + 60, 640, rot=-3, open_=1)
            stamp(c, "NO MEDICAL SCHOOL", cx - 360, cy + 60, 64, seg(t, .3, .65), rot=-8)
            nametag(c, "JOSEPH CYR", cx + 480, cy - 60, 70, rot=3, strike=seg(t, d * .25, d * .25 + .6))
            text(c, "not his name", cx + 480, cy + 90, 48, "serifb", GOLD, ap(t, d * .3))
        def B():
            c.drawCircle(cx, cy + 120, 420, fill(FRED, .07, 120))
            officer(c, cx, H + 60, 2.2, rim=FRED)
            text(c, "?", cx, cy + 80, 220, "disp", FRED, ap(t, d * .6))
            text(c, "WHO IS HE?", cx, 150, 100, "disp", WHITE, ap(t, d * .6))
        xfade(c, k, A, B)
        c.restore()

def sc_title(ctx):
    c, cx, cy, t = ctx.c, ctx.cx, ctx.cy, ctx.t
    c.drawCircle(cx, cy - 20, 420, fill("#ffcf7a", .05, 120))
    textbook(c, cx, cy - 260, 300, a=ap(t, .1, .6), rot=-4)
    label(c, "CASE CLOSED FILES  ·  NO. 011", cx, cy - 110, 26, seg(t, .1, .7))
    text(c, "THE GREAT", cx, cy + 30 + (1 - ap(t, .2, .6)) * 30, 120, "disp", WHITE, ap(t, .2, .6), spacing=4)
    text(c, "IMPOSTOR", cx, cy + 170 + (1 - ap(t, .5, .6)) * 30, 150, "disp", GOLD, ap(t, .5, .6), spacing=8)
    text(c, "A true story · Korea, 1951", cx, cy + 260, 34, "serif", WHITE, ap(t, 1.0) * .8)

# ------------------------------------------------------------------ the boy
def sc_boy(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        mill_town(ctx, t)
        text(c, "30 YEARS EARLIER", cx, 170, 70, "disp", WHITE, ap(t, .2))
        label(c, "LAWRENCE, MASSACHUSETTS · A MILL TOWN", cx, 250, 28, seg(t, .5, 1.8))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        mill_town(ctx, t, a=.35)
        boy(c, cx - 520, H + 20, 2.0)
        panel(c, cx + 330, cy - 110, 1000, 190, ap(t, .2))
        text(c, "FERDINAND WALDO", cx + 330, cy - 120, 62, "serifb", FRED, ap(t, .25))
        text(c, "DEMARA JR.", cx + 330, cy - 50, 62, "serifb", FRED, ap(t, .35))
        chip(c, "BORN DECEMBER 1921", cx + 330, cy + 80, a=ap(t, d * .3), size=32, color=WHITE)
        text(c, "everyone called him “Fred”", cx + 330, cy + 200, 46, "serif", GOLD, ap(t, d * .6))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        k = seg(t, d * .55, d * .62)
        def A():
            c.drawRect(skia.Rect.MakeXYWH(cx + 80, 200, 760, 540), fill("#e9e2c8", .14))
            projector(c, cx - 520, cy + 140, 1.4, t=t)
            label(c, "HIS FATHER: FILM PROJECTIONIST", cx, 80, 30, seg(t, .1, 1.3))
            text(c, "THE FAMILY WAS COMFORTABLE", cx + 460, cy - 20, 44, "sansb", WHITE, ap(t, .6), spacing=2)
        def B():
            text(c, "THE DEPRESSION", cx, cy - 160, 110, "disp", WHITE, 1)
            bar(c, cx - 600, cy, 1200, 70, 1 - .9 * eo(seg(t, d * .62, d * .9)), GOLD)
            stamp(c, "LOST NEARLY EVERYTHING", cx, cy + 220, 64, seg(t, d * .85, d * .85 + .35), rot=-6)
        xfade(c, k, A, B)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        doc(c, cx - 440, cy + 40, 520, rot=-4, head="SCHOOL REPORT", lines=["Conduct ....... poor", "Arithmetic .... D", "Attention ..... D", "Restless."], p=seg(t, .2, d * .4), sig=0, tag="ILLUSTRATION")
        for i in range(6):
            doc(c, cx + 430 + i * 14, cy + 60 - i * 16, 420, rot=3 - i * 2, a=ap(t, d * .3 + i * .12), head="SCIENTIFIC PAPER", lines=["....................", "...................."], sig=0, tag="")
        c.drawCircle(cx + 500, cy - 20, 300, fill("#ffe3a0", .1 * ap(t, d * .55), 80))
        text(c, "MEMORISED", cx + 500, cy - 300, 72, "disp", GOLD, ap(t, d * .55))
        chip(c, "BY HIS FATHER'S ACCOUNT", cx + 500, H - 70, a=ap(t, d * .65), size=28, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        c.drawCircle(cx, cy, 380, fill("#ffe3a0", .08, 100))
        text(c, "REMEMBER THAT.", cx, cy + 30, 130, "disp", GOLD, ap(t, .05, .4))
        text(c, "a memory for whole papers", cx, cy + 140, 44, "serif", WHITE, ap(t, .4))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, H * .8, W, H), fill("#11141c"))
        abbey(c, cx + 380, H * .8, 640)
        monk(c, cx - 560, H + 30, 1.8)
        label(c, "AGE 16 · TRAPPIST MONKS · RHODE ISLAND", cx, 70, 28, seg(t, .1, 1.4))
        text(c, "a silent order", cx + 380, 170, 46, "serifb", GOLD, ap(t, .8))
        stamp(c, "NOT CUT OUT FOR IT", cx + 360, cy + 30, 64, seg(t, d * .65, d * .65 + .35), rot=-7)
        c.restore()

# ------------------------------------------------------------------ the names
def sc_names(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        soldier(c, cx - 420, H + 30, 2.0)
        text(c, "1941", cx + 380, cy - 120, 150, "disp", GOLD, ap(t, .1))
        label(c, "U.S. ARMY", cx + 380, cy + 10, 40, seg(t, .4, 1.3))
        text(c, "it did not suit him either", cx + 380, cy + 150, 44, "serif", WHITE, ap(t, d * .5))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, H * .84, W, H), fill("#11141c"))
        nametag(c, "ANTHONY IGNOLIA", cx - 330, cy - 160, 62, rot=-3, a=ap(t, .2))
        text(c, "an army friend's name", cx - 330, cy - 30, 40, "serifb", GOLD, ap(t, .5))
        person(c, cx + 200 + eo(seg(t, d * .3, d)) * 520, H * .86, 420, rim=FRED, step=t * 1.4)
        stamp(c, "AWOL", cx - 330, cy + 180, 100, seg(t, d * .5, d * .5 + .35), rot=-8)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        sea(ctx, t, H * .62)
        label(c, "NEXT: THE U.S. NAVY", cx, 70, 30, seg(t, .1, 1.2))
        soldier(c, cx, H * .62 + 10, 1.2, a=1 - seg(t, d * .4, d * .75))
        text(c, "a faked suicide", cx, 230, 80, "disp", WHITE, ap(t, d * .3))
        stamp(c, "MISSING", cx + 460, cy + 30, 90, seg(t, d * .7, d * .7 + .35), rot=-6)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        nametag(c, "DR. ROBERT LINTON FRENCH", cx, 180, 64, a=ap(t, .1), color=GOLD)
        doc(c, cx - 380, cy + 160, 520, rot=-3, a=ap(t, d * .2), head="DOCTORATE", lines=["Psychology", "Ph.D."], p=seg(t, d * .3, d * .6), signer="", tag="ILLUSTRATION")
        figure(c, cx + 460, H + 30, 1.6, hat=False, rim=FRED, a=ap(t, .3))
        stamp(c, "NEVER EARNED", cx - 380, cy + 200, 70, seg(t, d * .75, d * .75 + .35), rot=-8)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        library(c, cx - 380, H * .78, 900, p=seg(t, .1, 2.0))
        label(c, "GANNON COLLEGE · ERIE, PENNSYLVANIA", cx - 380, 120, 28, seg(t, .2, 1.5))
        chip(c, "DEAN OF PHILOSOPHY", cx - 380, H * .86, a=ap(t, d * .2), size=34)
        doc(c, cx + 520, cy + 40, 460, rot=4, a=ap(t, d * .45), head="HOW TO BRING UP", lines=["YOUR CHILD", "", "by R. L. French"], p=seg(t, d * .5, d * .75), sig=0, tag="ILLUSTRATION", hsize=.07)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        cheque(c, cx - 420, cy - 120, 640, rot=-4, a=ap(t, .1))
        stamp(c, "FORGED", cx - 420, cy - 120, 80, seg(t, .5, .85), rot=-10)
        chip(c, "WASHINGTON STATE: COLLEGE TEACHER", cx + 380, cy + 140, a=ap(t, d * .4), size=32, color=WHITE)
        chip(c, "LOS ANGELES: HOSPITAL ORDERLY", cx + 380, cy + 260, a=ap(t, d * .65), size=32, color=WHITE)
        c.restore()

# ------------------------------------------------------------------ caught
def sc_caught(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        card(c, cx - 380, cy + 40, 560, 700, rot=-3); C = c
        text(C, "WANTED", 280, 110, 96, "disp", "#2a2216"); text(C, "U.S. NAVY · DESERTER", 280, 170, 30, "sansb", "#5a4320", spacing=3)
        C.drawRect(skia.Rect.MakeXYWH(130, 220, 300, 330), fill("#1c2230")); figure(C, 280, 550, 1.0, hat=False, rim=FRED)
        text(C, "ILLUSTRATION", 30, 680, 14, "sansb", "#8c7d60", align="l", spacing=3)
        c.restore()
        text(c, "BUT THERE WAS", cx + 430, cy - 120, 70, "disp", WHITE, ap(t, .1))
        text(c, "A PROBLEM", cx + 430, cy - 40, 70, "disp", GOLD, ap(t, .3))
        panel(c, cx + 430, cy + 160, 760, 140, ap(t, d * .5))
        text(c, "in wartime, desertion could", cx + 430, cy + 150, 38, "serif", WHITE, ap(t, d * .5))
        text(c, "carry the death penalty", cx + 430, cy + 200, 38, "serifb", RED, ap(t, d * .6))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        bars(c, W, H, a=.9)
        figure(c, cx, H + 30, 1.6, hat=False, rim=FRED, a=.7)
        label(c, "CAUGHT BY THE FBI", cx, 90, 32, seg(t, .1, 1.2))
        nametag(c, "SENTENCE: 6 YEARS", cx - 430, cy, 56, rot=-3, a=ap(t, d * .2), strike=seg(t, d * .55, d * .75))
        chip(c, "BY ONE ACCOUNT", cx - 430, cy + 100, a=ap(t, d * .25), size=26, color=WHITE)
        panel(c, cx + 430, cy, 720, 170, ap(t, d * .6))
        text(c, "SERVED 18 MONTHS", cx + 430, cy + 22, 54, "disp", GOLD, ap(t, d * .6))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        nametag(c, "CECIL HAMANN", cx - 400, 200, 70, rot=-2, a=ap(t, .2))
        for i in range(5):
            bx = cx + 240 + i * 90; c.drawRect(skia.Rect.MakeXYWH(bx, cy - 140 + (i % 2) * 20, 80, 360 - (i % 2) * 20), fill(("#5a2a24", "#2a3a5a", "#3a4a2a")[i % 3], ap(t, .3 + i * .1)))
            c.drawRect(skia.Rect.MakeXYWH(bx + 10, cy - 60, 60, 12), fill(GOLD, ap(t, .3 + i * .1)))
        text(c, "LAW · AT NIGHT", cx + 420, cy + 320, 52, "disp", WHITE, ap(t, d * .35))
        label(c, "NORTHEASTERN UNIVERSITY · BOSTON", cx - 400, cy + 80, 26, seg(t, d * .4, d * .8))
        figure(c, cx - 400, H + 30, 1.3, hat=True, rim=FRED, a=ap(t, .4))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, H * .8, W, H), fill("#11141c"))
        abbey(c, cx + 420, H * .8, 760, lit=.8)
        monk(c, cx - 480, H + 30, 1.9)
        label(c, "A TEACHING ORDER OF BROTHERS · MAINE", cx, 70, 28, seg(t, .1, 1.5))
        nametag(c, "BROTHER JOHN", cx + 420, 210, 64, rot=2, a=ap(t, d * .45), color=GOLD)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        library(c, cx, H * .7, 1000, p=seg(t, .1, 2.2))
        label(c, "A NEW COLLEGE · ALFRED, MAINE", cx, 90, 30, seg(t, .1, 1.3))
        chip(c, "CHARTERED BY THE STATE OF MAINE", cx, H * .78, a=ap(t, d * .35), size=32)
        text(c, "today: a university in Ohio, under another name", cx, H * .9, 40, "serif", WHITE, ap(t, d * .6))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        monk(c, cx - 380, H + 30, 1.9)
        nametag(c, "HEAD OF THE COLLEGE", cx + 380, cy - 140, 52, rot=-2, strike=seg(t, .4, 1.0))
        stamp(c, "OFFENDED", cx + 380, cy + 40, 90, seg(t, d * .3, d * .3 + .35), rot=-6)
        text(c, "looking for his next life", cx + 380, H - 130, 48, "serifb", GOLD, ap(t, d * .6))
        c.restore()

# ------------------------------------------------------------------ the borrowed name
def sc_cyr(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        doctor(c, cx - 200, H + 30, 1.9)
        label(c, "1950", cx, 80, 40, seg(t, .1, .9))
        panel(c, cx + 300, cy - 210, 780, 200, ap(t, d * .25))
        text(c, "DR. JOSEPH CYR", cx + 300, cy - 220, 70, "disp", CYRC, ap(t, d * .25))
        text(c, "Grand Falls, New Brunswick, Canada", cx + 300, cy - 150, 36, "serif", WHITE, ap(t, d * .35))
        text(c, "THE REAL ONE", cx + 300, cy - 50, 34, "sansb", GOLD, ap(t, d * .5), spacing=4)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        doctor(c, cx - 380, H + 30, 1.6, bag=False)
        monk(c, cx + 380, H + 30, 1.6)
        doc(c, cx, cy - 40, 360, rot=-2, a=ap(t, d * .3), head="APPLICATION", lines=["U.S. medical", "licence", "Name: ____"], p=seg(t, d * .35, d * .7), sig=0, hsize=.09)
        text(c, "“let me help with the paperwork”", cx, 120, 48, "serifb", GOLD, ap(t, d * .5))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        heads = ("MEDICAL DEGREE", "LICENCE", "IDENTITY")
        for i, hd in enumerate(heads):
            q = eo(seg(t, .2 + i * .5, .9 + i * .5))
            doc(c, cx - 240 + i * 240 + (1 - q) * -500, cy + 40 + abs(i - 1) * 30, 380, rot=(i - 1) * 6, a=q, head=hd, lines=["Joseph C. Cyr", "M.D.", ""], sig=1, signer="", hsize=.08)
        label(c, "HE HANDED OVER HIS PAPERS", cx, 70, 30, seg(t, .1, 1.3))
        text(c, "proof of who he was", cx, H - 50, 48, "serifb", CYRC, ap(t, d * .6))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        doc(c, cx - 160, cy + 20, 400, rot=-4, head="MEDICAL DEGREE", lines=["Joseph C. Cyr", "M.D."], sig=1, hsize=.08)
        doc(c, cx + 160, cy + 40, 400, rot=4, a=ap(t, d * .3), head="COPY", lines=["Joseph C. Cyr", "M.D."], sig=1, tag="", hsize=.1)
        monk(c, cx + 650, H + 30, 1.4, a=1 - seg(t, d * .6, d * .95))
        text(c, "VANISHED", cx, 140, 100, "disp", WHITE, ap(t, d * .7))
        chip(c, "COPIES, BY ONE ACCOUNT", cx, H - 70, a=ap(t, d * .3), size=28, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        doctor(c, cx - 320, H + 30, 1.5, bag=False)
        officer(c, cx + 320, H + 30, 1.5, rim=FRED, a=ap(t, d * .3))
        nametag(c, "JOSEPH CYR", cx, cy - 60, 72, color=GOLD)
        dashed(c, [(cx - 320, cy + 40), (cx + 320, cy + 40)], seg(t, .2, d * .5), color=RED)
        text(c, "THE BORROWED NAME", cx, 140, 90, "disp", WHITE, ap(t, .2))
        text(c, "he had no idea", cx - 320, cy + 110, 40, "serifb", CYRC, ap(t, d * .55))
        c.restore()

# ------------------------------------------------------------------ the navy
def sc_navy(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        night_sea(ctx, t, y=.72)
        destroyer(c, cx, H * .74, 1100, t=t)
        label(c, "MARCH 1951", cx, 80, 36, seg(t, .1, 1.0))
        text(c, "CANADA IS AT WAR IN KOREA", cx, 200, 64, "disp", WHITE, ap(t, .4))
        chip(c, "ITS NAVY NEEDS DOCTORS", cx, 300, a=ap(t, d * .5), size=36)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        storefront(c, cx, H * .82, 1100, 560, sign="NAVAL RECRUITING", lit=.6, sub="SAINT JOHN · NEW BRUNSWICK", door_open=seg(t, d * .4, d * .7))
        c.drawRect(skia.Rect.MakeLTRB(0, H * .82, W, H), fill("#11141c"))
        person(c, cx - 600 + eo(seg(t, .1, d * .7)) * 560, H * .84, 400, rim=FRED, step=t * 1.4)
        text(c, "“Doctor Joseph Cyr.”", cx, H - 50, 50, "serifb", GOLD, ap(t, d * .6))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        c.drawRect(skia.Rect.MakeXYWH(cx - 600, H * .74, 1200, 40), fill("#3a2618"))
        officer(c, cx - 320, H * .76, 1.3, rim=LAW, braid=True)
        figure(c, cx + 320, H * .76, 1.3, hat=False, rim=FRED)
        quote_card(c, cx, 230, ["Make me an officer, fast,", "or I join the army."], "PARAPHRASED · BY ONE ACCOUNT", a=ap(t, .3), size=50, w=980)
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        label(c, "HOW LONG IT TOOK TO JOIN", cx, 90, 30, seg(t, .1, 1.2))
        text(c, "USUALLY", cx - 520, cy - 150, 44, "sansb", WHITE, ap(t, .2), align="l")
        bar(c, cx - 520, cy - 120, 1040, 80, eo(seg(t, .3, d * .35)), "#7a8aa8")
        text(c, "about 2 months", cx + 520, cy - 150, 44, "serif", WHITE, ap(t, .5), align="r")
        text(c, "HIM", cx - 520, cy + 60, 44, "sansb", GOLD, ap(t, d * .35), align="l")
        bar(c, cx - 520, cy + 90, 1040, 80, .07 * eo(seg(t, d * .4, d * .5)), GOLD)
        text(c, "a matter of days", cx + 520, cy + 60, 44, "serifb", GOLD, ap(t, d * .45), align="r")
        stamp(c, "SURGEON-LIEUTENANT", cx, cy + 320, 70, seg(t, d * .7, d * .7 + .35), rot=-4, color=GREEN)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, H * .8, W, H), fill("#11141c"))
        storefront(c, cx - 300, H * .8, 700, 480, sign="NAVAL HOSPITAL", lit=.7, sub="NEAR HALIFAX")
        sea(ctx, t, H * .8, a=ap(t, d * .45))
        destroyer(c, cx + 330, H * .82, 620, t=t, a=ap(t, d * .45), smoke=.6)
        chip(c, "NEXT: THE CAYUGA", cx + 330, H * .55, a=ap(t, d * .6), size=32, color=WHITE)
        c.restore()

# ------------------------------------------------------------------ the trick
def sc_trick(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        text(c, "HOW THE CON WORKED", cx, 220, 96, "disp", WHITE, ap(t, .1))
        for i, s in enumerate(("IDENTITY", "SPEED", "KNOWLEDGE", "MEMORY", "NERVE")):
            x = cx - 680 + i * 340; q = ap(t, .4 + i * .15)
            panel(c, x, cy + 120, 300, 220, q)
            text(c, str(i + 1), x, cy + 110, 90, "disp", GOLD, q); text(c, s, x, cy + 190, 30, "sansb", WHITE, q, spacing=3)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        step_head(c, cx, 1, "A real identity", t)
        doc(c, cx - 300, cy + 200, 420, rot=-4, head="MEDICAL DEGREE", lines=["Joseph C. Cyr", "M.D."], sig=1, hsize=.08)
        doc(c, cx + 60, cy + 220, 420, rot=3, head="LICENCE", lines=["Joseph C. Cyr"], sig=1, hsize=.08)
        stamp(c, "GENUINE", cx + 500, cy + 120, 90, seg(t, d * .35, d * .35 + .35), rot=-8, color=GREEN)
        text(c, "check them: a real doctor", cx + 500, cy + 300, 40, "serifb", GOLD, ap(t, d * .5))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        step_head(c, cx, 2, "Speed", t)
        destroyer(c, cx - 300, cy + 300, 900, t=t, smoke=.8)
        panel(c, cx + 540, cy + 100, 560, 220, ap(t, .4))
        text(c, "DOCTORS", cx + 540, cy + 90, 70, "disp", WHITE, ap(t, .4)); text(c, "NEEDED NOW", cx + 540, cy + 170, 54, "disp", RED, ap(t, .6))
        text(c, "no time to look closely", cx, H - 50, 44, "serifb", GOLD, ap(t, d * .55))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        step_head(c, cx, 3, "Borrowed knowledge", t)
        for k in range(6): tree(c, cx + 260 + k * 110, H * .9, 1.2 + (k % 2) * .3, seed=k)
        c.drawRect(skia.Rect.MakeLTRB(0, H * .9, W, H), fill("#11141c"))
        doc(c, cx - 300, cy + 170, 520, rot=-3, head="MEDICAL GUIDE", lines=["for lumber camps", "", "- rule of thumb 1", "- rule of thumb 2", "- rule of thumb 3"], p=seg(t, d * .35, d * .85), sig=0, hsize=.08)
        officer(c, cx - 700, H + 30, 1.0, rim=LAW, a=ap(t, d * .2))
        chip(c, "“FOR THE LUMBER CAMPS”", cx + 560, cy - 20, a=ap(t, d * .3), size=30, color=WHITE)
        text(c, "now he had the rules too", cx + 560, cy + 70, 40, "serifb", GOLD, ap(t, d * .8))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        step_head(c, cx, 4, "His memory", t)
        textbook(c, cx - 360, cy + 180, 620, open_=1, flip=t * 2.2, glow=.5)
        figure(c, cx + 520, H + 30, 1.6, hat=False, rim=FRED)
        for k in range(5):
            q = (t * .7 + k / 5) % 1
            c.drawCircle(lerp(cx - 120, cx + 500, q), cy + 180 - math.sin(q * math.pi) * 160 - 40, 10, fill(GOLD, .8 * (1 - abs(q - .5) * 2)))
        text(c, "read it fast, and keep it", cx + 520, cy - 40, 42, "serifb", GOLD, ap(t, d * .4))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        step_head(c, cx, 5, "Confidence", t)
        officer(c, cx - 360, H + 30, 2.0, rim=FRED)
        c.save(); c.translate(cx + 440, cy + 160); suspicion(Ctx(c, 0, 0, 0, 0, []), .03, 0, a=ap(t, .4)); c.restore()
        text(c, "he never hesitated", cx + 440, cy + 300, 46, "serifb", GOLD, ap(t, d * .55))
        c.restore()

# ------------------------------------------------------------------ the Cayuga
def sc_cayuga(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#1a2232", .6))
        for k in range(5): tree(c, 60 + k * 90, H * .7, 1.0 + (k % 2) * .3, seed=k)
        sea(ctx, t, H * .7, a=1, color="#0d121c")
        destroyer(c, cx + 120 + eo(seg(t, d * .5, d)) * 400, H * .73, 1100, t=t)
        label(c, "15 JUNE 1951 · ESQUIMALT, BRITISH COLUMBIA", cx, 70, 28, seg(t, .2, 1.8))
        chip(c, "3 DAYS LATER: SAILS FOR KOREA", cx, 170, a=ap(t, d * .55), size=34, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        crew_grid(c, cx - 710, 250, 30, 7, p=seg(t, .1, d * .7), gold=15 + 30 * 3)
        text(c, "MORE THAN 200 MEN", cx, 150, 72, "disp", WHITE, ap(t, .2))
        chip(c, "ONE DOCTOR", cx, H - 90, a=ap(t, d * .6), size=40)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        route(ctx, seg(t, .2, d * .8), "ESQUIMALT", "HAWAII")
        crutches(c, cx + 600, H * .9, 1.4, a=1 - seg(t, d * .7, d * .9), rot=10 * seg(t, d * .7, d * .9))
        label(c, "AN OFFICER'S INFECTED TOE", cx, 80, 30, seg(t, .1, 1.3))
        text(c, "by Hawaii: crutches down", cx, H - 70, 50, "serifb", GOLD, ap(t, d * .65))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        officer(c, cx - 420, H + 30, 2.0, rim=LAW, braid=True)
        panel(c, cx + 420, cy - 200, 860, 170, ap(t, .2))
        text(c, "THE CAPTAIN", cx + 420, cy - 220, 36, "sansb", GOLD, ap(t, .2), spacing=4)
        text(c, "COMMANDER JAMES PLOMER", cx + 420, cy - 160, 50, "serifb", WHITE, ap(t, .3))
        tooth(c, cx + 420, cy + 140 - eo(seg(t, d * .55, d * .85)) * 80, 1.6, a=ap(t, d * .3))
        text(c, "an inflamed tooth", cx + 420, H - 60, 44, "serifb", GOLD, ap(t, d * .35))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        quote_card(c, cx, cy - 140, ["The nicest job of tooth pulling", "I'd ever had."], "THE CAPTAIN, BY ONE ACCOUNT", a=ap(t, .1), size=60)
        tooth(c, cx - 560, cy + 260, 1.1, a=ap(t, .3))
        text(c, "a doctor and a dentist", cx + 120, cy + 240, 50, "serifb", WHITE, ap(t, d * .5))
        text(c, "THE SHIP FELT LUCKY", cx + 120, cy + 330, 54, "disp", GOLD, ap(t, d * .7))
        c.restore()

# ------------------------------------------------------------------ the wounded
def sc_wounded(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        night_sea(ctx, t)
        destroyer(c, cx + 200, H * .76, 1000, t=t, flip=False)
        junk(c, cx - 380, H * .78, 1.0, t=t, people=5, rim=CROWD)
        label(c, "BACK TO WHERE WE BEGAN", cx, 70, 30, seg(t, .1, 1.3))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        label(c, "HOW MANY WOUNDED?", cx, 120, 34, seg(t, .1, 1.2))
        for i, (n, s) in enumerate((("3", "several accounts"), ("16", "others"), ("19", "as many as"))):
            x = cx - 370 + i * 370; q = ap(t, .4 + i * d * .2)
            text(c, n, x, cy + 80, 220, "disp", GOLD if i == 0 else WHITE, q); text(c, s, x, cy + 160, 34, "serif", WHITE, q)
        chip(c, "ACCOUNTS DIFFER", cx, H - 120, a=ap(t, .3), size=34, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        cabin(ctx)
        lamp(c, cx - 200, 330, 1.2)
        textbook(c, cx - 200, H * .6, 560, open_=1, flip=t * 3, glow=.6)
        figure(c, cx + 480, H + 30, 1.5, hat=False, rim=GREEN, a=ap(t, d * .5))
        chip(c, "THE SICK BERTH ATTENDANT", cx + 480, cy - 120, a=ap(t, d * .55), size=28, color=WHITE)
        text(c, "he read fast", cx - 200, 130, 60, "disp", WHITE, ap(t, .3))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        label(c, "DIAGRAM", cx, 70, 28, seg(t, .1, .9))
        ox, oy = cx - 300, cy + 40
        c.drawOval(skia.Rect.MakeXYWH(ox - 200, oy - 340, 400, 680), stroke(GOLD, 4, .9))
        for j in range(5): c.drawArc(skia.Rect.MakeXYWH(ox - 170, oy - 250 + j * 70, 340, 110), 200, 140, False, stroke("#6a7284", 3))
        hp = skia.Path(); hx, hy, r = ox + 20, oy - 40, 34
        hp.moveTo(hx, hy + r * 1.6); hp.cubicTo(hx - r * 2.2, hy, hx - r * 1.2, hy - r * 1.4, hx, hy - r * .5); hp.cubicTo(hx + r * 1.2, hy - r * 1.4, hx + r * 2.2, hy, hx, hy + r * 1.6)
        c.drawPath(hp, stroke(RED, 4)); c.drawCircle(hx - 70, hy - 20, 10, fill(WHITE, ap(t, .4)))
        dashed(c, [(hx - 70, hy - 20), (hx - 300, hy - 200)], seg(t, .4, 1.0), color=WHITE, w=3)
        text(c, "a bullet close to the heart", cx + 320, cy - 160, 44, "serifb", WHITE, ap(t, .4))
        text(c, "about 10 minutes to remove", cx + 320, cy - 95, 38, "serif", GOLD, ap(t, d * .3))
        chip(c, "AS TIME MAGAZINE REPORTED", cx + 320, cy - 25, a=ap(t, d * .35), size=24, color=WHITE)
        text(c, "another: shot through the lung", cx + 320, cy + 150, 40, "serifb", WHITE, ap(t, d * .7))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        for i in range(5):
            x = cx - 400 + i * 200; figure(c, x, cy + 260, .8, hat=False, rim=GREEN, a=ap(t, .1 + i * .12))
        text(c, "EVERY ONE LIVED", cx, 200, 100, "disp", GOLD, ap(t, d * .3))
        chip(c, "BY MOST ACCOUNTS", cx, cy + 360, a=ap(t, d * .4), size=30, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        medal(c, cx - 280, cy + 60, 110, a=ap(t, .1))
        text(c, "PUT FORWARD FOR A MEDAL", cx, 140, 70, "disp", WHITE, ap(t, .2))
        newspaper(ctx, cx + 230, cy + 70, 480, 560, 4, ["NAVY DOCTOR", "SAVES WOUNDED"], "operations at sea off Korea", "THE NEWS · 1951", a=ap(t, d * .45), hp=seg(t, d * .5, d * .8))
        c.restore()

# ------------------------------------------------------------------ the signal
def sc_signal(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        medal(c, cx - 200, cy + 120, 130)
        text(c, "THAT WAS HIS MISTAKE.", cx, 220, 100, "disp", WHITE, ap(t, .05, .4))
        stamp(c, "PUBLICITY", cx + 300, cy + 140, 70, seg(t, d * .5, d * .5 + .35), rot=-8)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        wire_strip(c, cx - 300, cy + 180, 640, seg(t, .2, d * .8), ["NAVY DOCTOR OPERATES", "ON WOUNDED AT SEA", "OFF KOREA ...", "SURGEON-LT. J. CYR"])
        label(c, "ON THE NEWS WIRES", cx, 70, 30, seg(t, .1, 1.2))
        for k in range(9):
            rnd = random.Random(k); px, py = cx + 380 + rnd.uniform(-260, 260), cy + rnd.uniform(-200, 200)
            pin(c, px, py, .8, "", seg(t, d * .3 + k * .15, d * .3 + k * .15 + .4))
        text(c, "across Canada", cx + 380, cy + 300, 48, "serifb", GOLD, ap(t, d * .4))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        doctor(c, cx - 500, H + 30, 1.7, bag=False)
        newspaper(ctx, cx + 260, cy + 60, 560, 640, -3, ["NAVY DOCTOR", "SAVES WOUNDED"], "Surgeon-Lt. Joseph Cyr", "THE NEWS · 1951", hp=1, circle=seg(t, d * .45, d * .7))
        label(c, "GRAND FALLS, NEW BRUNSWICK", cx, 70, 28, seg(t, .1, 1.3))
        chip(c, "BY SOME ACCOUNTS, HIS MOTHER SAW IT FIRST", cx + 260, H - 60, a=ap(t, d * .25), size=26, color=WHITE)
        text(c, "reading about himself", cx - 500, cy - 280, 44, "serifb", CYRC, ap(t, d * .6))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        night_sea(ctx, t, y=.8)
        fl = max(0, math.sin(t * 5)) ** 8
        destroyer(c, cx - 480, H * .82, 820, t=t, flash=fl)
        label(c, "OCTOBER 1951 · A NIGHT BOMBARDMENT", cx, 70, 28, seg(t, .1, 1.5))
        doc(c, cx + 420, cy + 40, 600, rot=2, a=ap(t, d * .2), head="NAVAL MESSAGE", lines=["CAPTAIN'S EYES ONLY.", "YOUR MEDICAL OFFICER", "IS BELIEVED TO BE", "AN IMPOSTOR."], p=seg(t, d * .3, d * .85), sig=0, hsize=.07)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        cabin(ctx, door=1 - eo(seg(t, d * .55, d * .9)))
        officer(c, cx - 200, H + 30, 1.7, rim=LAW, braid=True)
        officer(c, cx + 560, H + 30, 1.7, rim=FRED)
        text(c, "“I AM A REAL SURGEON”", cx + 300, 170, 60, "disp", WHITE, ap(t, d * .25))
        text(c, "he denied everything", cx + 300, 240, 40, "serif", GOLD, ap(t, d * .35))
        stamp(c, "LOCKED IN", cx - 670, cy - 40, 70, seg(t, d * .85, d * .85 + .3), rot=-8)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill("#283246", .5))
        sea(ctx, t, H * .78, color="#121826")
        c.drawRect(skia.Rect.MakeLTRB(0, H * .74, W, H * .79), fill("#3a404c"))
        person(c, cx - 700 + eo(seg(t, .2, d * .6)) * 300, H * .75, 380, rim=FRED, step=t * .8 * (1 - seg(t, d * .6, d * .6 + .1)))
        stamp(c, "GAVE HIMSELF UP", cx + 300, cy - 80, 72, seg(t, d * .55, d * .55 + .35), rot=-6)
        chip(c, "AFTER A FEW DAYS · BY ONE ACCOUNT", cx, 90, a=ap(t, .2), size=28, color=WHITE)
        c.restore()

# ------------------------------------------------------------------ after
def sc_after(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        medal(c, cx - 420, cy + 40, 130)
        text(c, "THE NAVY'S HERO SURGEON", cx, 180, 76, "disp", WHITE, ap(t, .1))
        officer(c, cx + 560, H + 30, 1.5, rim=FRED)
        stamp(c, "NEVER STUDIED MEDICINE", cx - 180, cy + 300, 60, seg(t, d * .45, d * .45 + .35), rot=-5)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        text(c, "ACCOUNTS DIFFER", cx, 140, 80, "disp", WHITE, ap(t, .1))
        for i, (h1, h2, h3) in enumerate((("TIME MAGAZINE", "discharged", "in disgrace"), ("OTHER ACCOUNTS", "quietly let go,", "with his back pay"))):
            x = cx - 430 + i * 860; q = ap(t, d * (.25 + i * .35))
            panel(c, x, cy + 100, 760, 360, q)
            label(c, h1, x, cy - 20, 30, seg(t, d * (.25 + i * .35), d * (.25 + i * .35) + 1), GOLD, q)
            text(c, h2, x, cy + 110, 56, "serifb", WHITE, q); text(c, h3, x, cy + 180, 56, "serifb", RED if i == 0 else GREEN, q)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, H * .78, W, H), fill("#1a1d26"))
        for k in range(14): c.drawRect(skia.Rect.MakeXYWH(((k * 160 - t * 200) % (W + 200)) - 100, H * .86, 80, 8), fill("#3a3f4c"))
        for k in range(6): tree(c, ((k * 380 - t * 60) % (W + 400)) - 200, H * .78, 1.3, seed=k)
        car(c, cx - 200, H * .9, 1.6)
        c.drawRect(skia.Rect.MakeXYWH(cx + 520, H * .5, 16, H * .3), fill("#5b5f69"))
        c.drawRoundRect(skia.Rect.MakeXYWH(cx + 360, H * .4, 340, 120), 10, 10, fill("#e9e2c8"))
        text(c, "U.S. BORDER", cx + 530, H * .4 + 78, 44, "sansb", INK)
        label(c, "NOVEMBER 1951", cx, 80, 34, seg(t, .1, 1.0))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        quote_card(c, cx, cy - 40, ["No man without medical knowledge", "could have done what he did in Korea."], "A CANADIAN NAVY COMMODORE · TIME, 1951", a=ap(t, .1), size=56, w=1640)
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        magazine(c, cx - 300, cy + 30, 540, rot=-4, a=ap(t, .1))
        label(c, "HE SOLD HIS STORY", cx + 460, cy - 120, 32, seg(t, .2, 1.3))
        text(c, "a national magazine", cx + 460, cy - 30, 48, "serifb", WHITE, ap(t, .5))
        text(c, "JANUARY 1952", cx + 460, cy + 80, 64, "disp", GOLD, ap(t, d * .5))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        for i in range(7):
            magazine(c, cx - 700 + i * 230, cy + 60 + (i % 2) * 40, 300, rot=-6 + i * 2, a=ap(t, i * .12))
        text(c, "HIS FACE, EVERYWHERE", cx, 120, 80, "disp", WHITE, ap(t, d * .3))
        c.restore()

# ------------------------------------------------------------------ the island
def sc_island(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        prison(ctx)
        officer(c, cx, H + 30, 1.4, rim=FRED, badge=False)
        nametag(c, "BEN JONES", cx, 120, 64, rot=-2, a=ap(t, .3))
        label(c, "TEXAS · THE MID-1950s", cx, 230, 28, seg(t, .3, 1.3))
        chip(c, "RAN A MAXIMUM SECURITY WING, BY SOME ACCOUNTS", cx, H * .4, a=ap(t, d * .55), size=28, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        bars(c, W, H, a=.85)
        magazine(c, cx - 200, cy + 40, 520, rot=-6)
        magnifier(c, cx - 120, cy - 40, 120, a=ap(t, .3))
        stamp(c, "RECOGNISED", cx + 480, cy - 40, 90, seg(t, d * .5, d * .5 + .35), rot=-8)
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        island(ctx, t)
        label(c, "SEPTEMBER 1956 · NORTH HAVEN, MAINE", cx, 70, 28, seg(t, .1, 1.5))
        nametag(c, "MARTIN GODGART", cx, 200, 66, rot=-2, a=ap(t, d * .5), color=GOLD)
        text(c, "the new teacher", cx, 300, 42, "serifb", WHITE, ap(t, d * .6))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        c.drawRoundRect(skia.Rect.MakeXYWH(cx - 880, 160, 900, 520), 10, 10, fill("#1e3a2c"))
        c.drawRoundRect(skia.Rect.MakeXYWH(cx - 880, 160, 900, 520), 10, 10, stroke("#6b4a2b", 16))
        for i, s in enumerate(("ENGLISH", "LATIN", "FRENCH")):
            typed(c, s, cx - 820, 270 + i * 120, 70, seg(t, .2 + i * .4, .7 + i * .4), "serifb", "#e9e6dc")
        chip(c, "SEA SCOUTS", cx - 430, H - 230, a=ap(t, d * .35), size=36, color=WHITE)
        c.drawRect(skia.Rect.MakeXYWH(cx + 300, cy - 120, 420, 380), fill("#3a2e22", ap(t, d * .55)))
        c.drawRect(skia.Rect.MakeXYWH(cx + 330, cy - 90, 360, 230), fill("#c9a56a", ap(t, d * .55))); c.drawCircle(cx + 640, cy + 20, 14, fill("#6b4a2b", ap(t, d * .55)))
        nametag(c, "SANTA CLAUS", cx + 510, cy + 200, 44, a=ap(t, d * .6), rot=2)
        text(c, "a post office box for children's letters", cx + 510, H - 70, 34, "serif", GOLD, ap(t, d * .7))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        figure(c, cx - 560, H + 30, 1.6, hat=False, rim=LAW)
        beer_glass(c, cx, cy + 240, 1.6)
        thumbprint(c, cx + 20, cy + 110, 50, p=seg(t, d * .3, d * .6))
        magnifier(c, cx + 20, cy + 110, 110, a=ap(t, d * .3))
        label(c, "HIS CLOSEST FRIEND GREW SUSPICIOUS", cx, 80, 28, seg(t, .1, 1.5))
        chip(c, "FINGERPRINTS → STATE POLICE", cx + 520, cy - 60, a=ap(t, d * .65), size=30, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        island(ctx, t, school=.8)
        cutter(c, cx - 900 + eo(seg(t, 0, d * .6)) * 500, H * .8, .9, t=t)
        label(c, "14 FEBRUARY 1957 · VALENTINE'S DAY", cx, 70, 28, seg(t, .1, 1.5))
        quote_card(c, cx, 230, ["What took you so long?"], "DEMARA, BY ONE ACCOUNT", a=ap(t, d * .5), size=60, w=1000)
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        bench(c, cx, H * .62, 1100, lab="SUPERIOR COURT")
        gavel(c, cx + 500, H * .5, 1.2, a=ap(t, .2))
        stamp(c, "SUSPENDED SENTENCE", cx, 170, 80, seg(t, .3, .65), rot=-4, color=GREEN)
        text(c, "“he had done some good”", cx, H * .78, 52, "serifb", GOLD, ap(t, d * .5))
        chip(c, "THE JUDGE", cx, H * .88, a=ap(t, d * .55), size=26, color=WHITE)
        c.restore()

# ------------------------------------------------------------------ the end
def filmstrip(c, x, y, w, a=1.0, t=0.0, lab="1961 FILM"):
    h = w * .32
    c.drawRect(skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h), fill("#0c0d12", a))
    for k in range(int(w / 40)):
        xx = x - w / 2 + 12 + ((k * 40 + t * 60) % w)
        if xx < x + w / 2 - 20:
            c.drawRect(skia.Rect.MakeXYWH(xx, y - h / 2 + 8, 18, 14), fill("#e9e2c8", a * .7)); c.drawRect(skia.Rect.MakeXYWH(xx, y + h / 2 - 22, 18, 14), fill("#e9e2c8", a * .7))
    for k in range(3):
        fx = x - w / 2 + w * (.06 + k * .32); c.drawRect(skia.Rect.MakeXYWH(fx, y - h / 2 + 30, w * .28, h - 60), fill("#2a3042", a))
        figure(c, fx + w * .14, y + h / 2 - 30, w / 2400, hat=False, rim=FRED, a=a)
    text(c, lab, x, y + h / 2 + 50, 32, "sansb", GOLD, a, spacing=3)

def sc_end(ctx):
    c, W, H, cx, cy = ctx.c, ctx.W, ctx.H, ctx.cx, ctx.cy
    t, a, d = beat(ctx, 0)
    if a > 0:
        card(c, cx - 450, cy + 20, 440, 620, rot=-4, color="#1c2a44")
        text(c, "THE GREAT", 220, 220, 54, "disp", WHITE); text(c, "IMPOSTOR", 220, 290, 60, "disp", GOLD)
        c.drawLine(80, 330, 360, 330, stroke(GOLD, 3)); text(c, "A TRUE STORY", 220, 380, 24, "sansb", WHITE, spacing=4)
        figure(c, 220, 600, .7, hat=False, rim=FRED); text(c, "ILLUSTRATION", 20, 610, 13, "sansb", "#8a96b0", align="l", spacing=3)
        c.restore()
        label(c, "A BESTSELLING BOOK", cx - 450, 120, 30, seg(t, .1, 1.2))
        filmstrip(c, cx + 420, cy + 20, 760, a=ap(t, d * .45), t=t)
        text(c, "then a film, with Tony Curtis", cx + 420, cy - 220, 44, "serifb", WHITE, ap(t, d * .5))
        c.restore()
    t, a, d = beat(ctx, 1)
    if a > 0:
        c.drawCircle(cx, cy, 460, fill(FRED, .06, 120))
        text(c, "WHY DID HE DO IT?", cx, 200, 52, "sansb", GOLD, ap(t, .1), spacing=4)
        text(c, "“Rascality.", cx, cy + 20, 140, "disp", WHITE, ap(t, d * .25))
        text(c, "Pure rascality.”", cx, cy + 180, 120, "disp", GOLD, ap(t, d * .5))
        c.restore()
    t, a, d = beat(ctx, 2)
    if a > 0:
        storefront(c, cx + 380, H * .82, 1000, 560, sign="HOSPITAL", lit=.6, sub="ANAHEIM · CALIFORNIA")
        c.drawRect(skia.Rect.MakeLTRB(0, H * .82, W, H), fill("#11141c"))
        chaplain(c, cx - 520, H + 30, 1.9)
        chip(c, "MINISTER · HOSPITAL CHAPLAIN", cx - 520, 140, a=ap(t, .3), size=30)
        text(c, "the chief of staff stood up for him", cx + 380, H - 50, 42, "serifb", GOLD, ap(t, d * .6))
        c.restore()
    t, a, d = beat(ctx, 3)
    if a > 0:
        text(c, "1921 – 1982", cx, cy, 150, "disp", WHITE, ap(t, .1))
        text(c, "died June 1982 · age 60", cx, cy + 110, 48, "serif", GOLD, ap(t, .5))
        c.restore()
    t, a, d = beat(ctx, 4)
    if a > 0:
        sea(ctx, t, H * .76, a=.8)
        destroyer(c, cx, H * .78, 1200, t=t, a=.85, smoke=0, lit=.8)
        label(c, "1979 · A CAYUGA REUNION · ESQUIMALT", cx, 120, 32, seg(t, .1, 1.5))
        c.restore()
    t, a, d = beat(ctx, 5)
    if a > 0:
        crowd(c, cx + 120, H + 40, n=9, s=.9, rim=CROWD, spread=200)
        chaplain(c, cx - 760 + eo(seg(t, .1, d * .45)) * 300, H + 30, 1.6)
        textbook(c, cx + 560, 300, 260, rot=6, a=ap(t, d * .4))
        text(c, "THEY WELCOMED HIM IN", cx, 170, 80, "disp", GOLD, ap(t, d * .6))
        chip(c, "BY THE CREW'S OWN TELLING", cx, 260, a=ap(t, d * .65), size=26, color=WHITE)
        c.restore()
    t, a, d = beat(ctx, 6)
    if a > 0:
        names = ["ANTHONY IGNOLIA", "DR. ROBERT LINTON FRENCH", "CECIL HAMANN", "BROTHER JOHN", "DR. JOSEPH CYR", "BEN JONES", "MARTIN GODGART"]
        for i, n in enumerate(names):
            x = cx + (-1 if i % 2 == 0 else 1) * 430; y = 160 + i * 100
            nametag(c, n, x, y, 40, a=ap(t, i * .2) * (1 - .6 * seg(t, d * .6, d * .8)), rot=(-2 if i % 2 else 2))
        text(c, "FERDINAND WALDO DEMARA", cx, H - 120, 64, "disp", FRED, ap(t, d * .65) * .85)
        text(c, "himself", cx, H - 50, 44, "serifb", GOLD, ap(t, d * .75))
        c.restore()

def sc_outro(ctx):
    c, cx, cy, t = ctx.c, ctx.cx, ctx.cy, ctx.t
    stamp(c, "CASE CLOSED", cx, cy - 110, 150, seg(t, .15, .45), rot=-5)
    label(c, "CASE CLOSED FILES", cx, cy + 110, 30, seg(t, .6, 1.4), GOLD)
    text(c, "New case every week. Subscribe so you don't miss it.", cx, cy + 210, 40, "serif", WHITE, ap(t, 1.1))

SCENES = {k[3:]: v for k, v in list(globals().items()) if k.startswith("sc_") and callable(v)}
HITS = [("cold", 4, 0, .12), ("boy", 2, 0, .88), ("boy", 5, 0, .67), ("names", 1, 0, .52), ("names", 2, 0, .72), ("names", 3, 0, .77),
        ("names", 5, 0, .12), ("caught", 5, 0, .32), ("navy", 3, 0, .72), ("trick", 1, 0, .37), ("wounded", 4, 0, .32),
        ("signal", 0, 0, .52), ("signal", 4, 0, .87), ("signal", 5, 0, .57), ("after", 0, 0, .47), ("island", 1, 0, .52), ("island", 6, 0, .1),
        ("outro", -1, .15, 0)]
SHORT_HITS = []
WARM = {}

THUMB_WORDS = [(["NOT A", "DOCTOR"], 130), (["NO MED", "SCHOOL"], 130), (["WHO IS", "HE?"], 140)]
def thumbnail(c, W, H, word):
    word, size = word
    sh = skia.GradientShader.MakeRadial(center=(W * .62, H * .5), radius=900, colors=[col("#243048"), col("#141a26"), col("#07080b")], positions=[0, .5, 1])
    c.drawPaint(skia.Paint(Shader=sh))
    c.drawCircle(W * .5, H * .62, 330, fill("#ffcf7a", .18, 90))
    textbook(c, W * .52, H * .7, 560, rot=-5, open_=1, glow=.9)
    officer(c, W * .85, H * 1.06, 1.5, rim=FRED)
    for i, ln in enumerate(word):
        sz = size
        while tw(ln, "sansb", sz) > 560: sz -= 6
        big_word(c, ln, W * .25, H * .22 + i * size * 1.0, sz, "#ffd36b" if i == len(word) - 1 else "#ffffff")

# ---------------- the Short (60-100 s, 9:16) ----------------
from shorts import hook_card, cta_card
def _art(c, cx, cy, t, d):
    q = .9 * eo(seg(t, 0, .8)); textbook(c, cx, cy + 330, 420, a=q, rot=-5, open_=1, glow=.6)
SCENES["hook_a"] = hook_card(["A WAR SURGEON.", "NO TRAINING.", "A BORROWED NAME."], stamp_text="KOREA 1951", prop=_art, rim=FRED)
SCENES["cta_a"] = cta_card("CASE 011 · DEMARA", "FULL CASE")
SHORT_HITS += [("hook_a", -1, .15, .62)]
SHORT_VIEW = {}

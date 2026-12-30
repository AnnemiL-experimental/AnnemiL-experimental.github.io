"""March 2021: the K3 from Beijing to Moscow, and the pigeons at the end of it."""
import math, random
from sep25 import P, L, R, C, E, G
W, FAR, H = 8200, 4600, 360   # near strip, far strip, height
def ridge(q, w, base, amp, step=60, rough=1):
    a = [(q.uniform(.6, 1.4), q.uniform(0, 6.3), f) for f in (1100, 460, 190)]
    def y(x):
        k = amp(x / w); return base(x / w) - k * (sum(m * math.sin(x / f + p) / (i + 1) for i, (m, p, f) in enumerate(a)) * .5 + .5)
    pts = [(x, y(x) + q.uniform(-1, 1) * rough * amp(x / w) * .12) for x in range(-20, w + step, step)]
    return pts, y
def smooth(pts, floor):
    s = f'M{pts[0][0]} {floor}L{pts[0][0]} {pts[0][1]:.0f}'
    for (x, y), (x2, y2) in zip(pts, pts[1:]): s += f'Q{x} {y:.0f} {(x + x2) / 2:.0f} {(y + y2) / 2:.0f}'
    return s + f'L{pts[-1][0]} {floor}Z'
def ramp(*k):
    def f(t):
        for (a, v), (b_, v2) in zip(k, k[1:]):
            if t <= b_: return v + (v2 - v) * max(0, (t - a) / (b_ - a))
        return k[-1][1]
    return f
def grad(i, stops): return f'<linearGradient id="{i}">' + ''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>'
def far():
    q = random.Random(3); a, _ = ridge(q, FAR, ramp((0, 120), (.2, 150), (.4, 150), (.5, 130), (.7, 150), (1, 160)), ramp((0, 100), (.2, 40), (.42, 50), (.52, 120), (.66, 110), (.76, 30), (1, 16)), 46, 1.4); c, y = ridge(q, FAR, ramp((0, 170), (1, 178)), ramp((0, 60), (.2, 20), (.45, 34), (.52, 6), (.68, 6), (.76, 24), (1, 14)), 54)
    snow, peaks = '', [(x + q.uniform(-26, 26), q.uniform(46, 104), q.uniform(120, 190)) for x in range(2080, 3230, 74)]
    for x, top, w in sorted(peaks, key=lambda k: k[1]):
        h = 190 - top; at = lambda t, d: (x + d * w * t, top + h * t); l, r_ = at(.34, -1), at(.4, 1)
        snow += P(f'M{x - w:.0f} 190L{x - w * .5:.0f} {top + h * .46:.0f}L{x:.0f} {top:.0f}L{x + w * .46:.0f} {top + h * .5:.0f}L{x + w:.0f} 190Z', '#93AABD') + P(f'M{x:.0f} {top:.0f}L{x + w * .46:.0f} {top + h * .5:.0f}L{x + w:.0f} 190H{x + w * .2:.0f}L{x + w * .02:.0f} {top + h * .6:.0f}L{x + w * .1:.0f} {top + h * .34:.0f}Z', '#7990A6')
        snow += P(f'M{x:.0f} {top:.0f}L{x - w * .36:.0f} {top + h * .33:.0f}L{x - w * .22:.0f} {top + h * .3:.0f}L{x - w * .17:.0f} {top + h * .45:.0f}L{x - w * .06:.0f} {top + h * .31:.0f}L{x + w * .02:.0f} {top + h * .42:.0f}L{x + w * .1:.0f} {top + h * .34:.0f}Z', '#FBFDFE') + P(f'M{x:.0f} {top:.0f}L{x + w * .1:.0f} {top + h * .34:.0f}L{x + w * .16:.0f} {top + h * .29:.0f}L{x + w * .24:.0f} {top + h * .44:.0f}L{x + w * .34:.0f} {top + h * .37:.0f}Z', '#D5E1EA')
    s = '<defs>' + grad('fa12', ((0, '#A9BCB2'), (.18, '#C9B79A'), (.32, '#C5BC97'), (.46, '#9FB4C4'), (.7, '#A8BCCB'), (.8, '#B7C4CB'), (1, '#C3B9C2'))) + grad('fb12', ((0, '#8CA58B'), (.2, '#D1B384'), (.34, '#BDB478'), (.48, '#A9BDC8'), (.52, '#CFE3EC'), (.68, '#D6E6EC'), (.76, '#8A9FA0'), (1, '#A5A0AE'))) + '</defs>'
    return f'<svg class="far12" viewBox="0 -100 {FAR} 460" aria-hidden="true">{s}<g transform="translate(0 -84)">{P(smooth(a, H), "url(#fa12)")}{snow}{P(smooth(c, H), "url(#fb12)")}</g></svg>'
# ── what stands along the line ──
def block(q, x, y, h):
    c = q.choice(('#E6DCC8', '#D8CDB8', '#C9C6BA')); w = q.choice((66, 84, 104)); return R(x, y - h, w, h, c) + R(x + w - 14, y - h, 14, h, '#000', 0, 'opacity=".1"') + ''.join(R(x + 8 + i * 15, y - h + 9 + j * 15, 8, 9, q.choice(('#7E97A3', '#94ABB4', '#F3E2AE'))) for i in range(int((w - 20) // 15)) for j in range(int((h - 12) // 15)))
def bush(q, x, y, s, cs): return ''.join(E(f'{x + q.uniform(-20, 20) * s:.0f}', f'{y - 26 * s - q.uniform(-16, 16) * s:.0f}', f'{q.uniform(9, 17) * s:.0f}', f'{q.uniform(8, 14) * s:.0f}', q.choice(cs)) for _ in range(9))
def blossom(q, x, y, s): return L(f'M{x} {y}V{y - 24 * s:.0f}M{x} {y - 12 * s:.0f}l{-9 * s:.0f} {-11 * s:.0f}M{x} {y - 14 * s:.0f}l{10 * s:.0f} {-10 * s:.0f}', '#6A5140', f'{3.4 * s:.1f}') + bush(q, x, y, s, ('#F4D9DE', '#EBC1CB', '#FBEDEE', '#E3AEBB'))
def ger(x, y, s): return G(f'translate({x} {y}) scale({s})', E(0, 2, 42, 5, '#6E6B45', 'opacity=".4"') + P('M-34 0V-22Q0 -30 34 -22V0Z', '#F6F2E6') + P('M-38 -21Q-20 -42 -5 -45H5Q20 -42 38 -21Q0 -31 -38 -21Z', '#E9E3D2') + P('M12 -26Q24 -25 34 -22V0H20Z', '#D7CFB9') + L('M-34 -13Q0 -20 34 -13', '#B9833A', 2) + R(-8, -20, 16, 20, '#C4532E', 1) + R(-5, -17, 10, 14, '#E08A3C') + L('M4 -45V-58', '#4B4A46', 3) + L('M-20 -36L-32 -16M20 -36L32 -16', '#B7AC92', 1.4))
def horse(q, x, y, s): c = q.choice(('#6B4228', '#9A6A3C', '#3F2C22', '#CDB089')); f = q.choice((-1, 1)); return G(f'translate({x:.0f} {y:.0f}) scale({s * f:.2f} {s})', P('M-20 -28Q-4 -33 12 -30L20 -14Q26 -2 32 -1L30 5Q22 4 18 -2L10 -14L9 0H5L4 -15H-10L-13 0H-17L-17 -16Q-22 -20 -20 -28Z', c) + L('M-20 -27Q-28 -20 -26 -8', '#2A1C14', 3.4) + L('M12 -30Q20 -22 22 -12', '#2A1C14', 3))
def sheep(q, x, y): return ''.join(E(f'{x + q.uniform(-34, 34):.0f}', f'{y + q.uniform(-7, 5):.0f}', 5, 3.6, q.choice(('#F5F1E6', '#E7E0CF', '#FFFDF6'))) for _ in range(9))
def birch(q, x, y, h, snow=1):
    w = h * q.uniform(.022, .034); s = P(f'M{x - w:.1f} {y}L{x - w * .5:.1f} {y - h:.0f}H{x + w * .5:.1f}L{x + w:.1f} {y}Z', '#F2F0EA') + P(f'M{x + w * .25:.1f} {y}L{x + w * .15:.1f} {y - h:.0f}H{x + w * .5:.1f}L{x + w:.1f} {y}Z', '#C9CBCC')
    s += ''.join(R(f'{x + q.uniform(-w, w * .1):.1f}', f'{y - h * q.uniform(.02, .9):.0f}', f'{w * q.uniform(.6, 1.1):.1f}', f'{q.uniform(1.4, 3):.1f}', '#33363A') for _ in range(9))
    d = ''
    for i in range(13):
        t = .38 + i * .047; f = 1 if i % 2 else -1; n = h * .2 * (1.25 - t) * q.uniform(.8, 1.15); yy = y - h * t; ex, ey = x + f * n * .62, yy - n * 1.05; d += f'M{x:.0f} {yy:.0f}Q{x + f * n * .4:.0f} {yy - n * .35:.0f} {ex:.0f} {ey:.0f}'
        for k in (.5, .75, 1): bx, by = x + (ex - x) * k, yy + (ey - yy) * k; d += f'M{bx:.0f} {by:.0f}l{f * n * .26:.0f} {-n * .12:.0f}l{f * n * .06:.0f} {n * .3:.0f}'
    return s + L(d, '#7A666A', 1, 'opacity=".85"')
def fir(q, x, y, h): return R(x - 2, y - 10, 5, 10, '#4A3A30') + ''.join(P(f'M{x} {y - h + i * h * .2:.0f}L{x - h * (.1 + i * .055):.0f} {y - h * .62 + i * h * .18:.0f}Q{x} {y - h * .68 + i * h * .18:.0f} {x + h * (.1 + i * .055):.0f} {y - h * .62 + i * h * .18:.0f}Z', c) + L(f'M{x} {y - h + i * h * .2 + 2:.0f}L{x - h * (.07 + i * .04):.0f} {y - h * .68 + i * h * .18:.0f}', '#F4F8FA', 2.6) for i, c in ((3, '#2F4F4A'), (2, '#365A52'), (1, '#3E655B'), (0, '#477064')))
def izba(x, y, s, c, t): return G(f'translate({x} {y}) scale({s})', R(-40, -34, 80, 34, c) + ''.join(L(f'M-40 {yy}H40', '#000', 1, 'opacity=".18"') for yy in (-27, -20, -13, -6)) + P('M-48 -33L0 -66L48 -33Z', '#7C5A44') + P('M-50 -33L0 -69L50 -33L44 -35L0 -61L-44 -35Z', '#F7FAFB') + ''.join(R(xx, -28, 17, 20, t, 1) + R(xx + 3, -25, 11, 14, '#FFE0A0') + L(f'M{xx + 8.5} -25v14M{xx + 3} -19h11', t, 1.6) + P(f'M{xx - 2} -28L{xx + 8.5} -35L{xx + 19} -28Z', t) for xx in (-32, -8, 16)) + P('M20 -52V-72H28V-47Z', '#A65A48') + R(18, -75, 12, 4, '#F7FAFB', 1))
def near():
    q = random.Random(5); base = ramp((0, 236), (.16, 226), (.44, 226), (.5, 252), (.66, 252), (.72, 232), (1, 236)); a, y = ridge(q, W, base, ramp((0, 16), (.18, 26), (.42, 26), (.5, 3), (.66, 3), (.74, 14), (1, 6)), 70, .4)
    s = '<defs>' + grad('na12', ((0, '#9DAF6C'), (.11, '#B7B070'), (.17, '#D6B47C'), (.27, '#D9B981'), (.32, '#B9B466'), (.44, '#A9AE6A'), (.49, '#E8EFF1'), (.7, '#EEF3F5'), (1, '#E6EAEE'))) + '</defs>' + P(smooth(a, H + 100), 'url(#na12)')
    at = lambda x: y(x) + 8; put = []
    for x in range(20, 1180, 118):
        if q.random() < .74: put.append((at(x) - 6, block(q, x, at(x) + 4, q.uniform(46, 128) * (1 if x < 820 else .55))))
        put.append((at(x) + 12, blossom(q, x + q.randint(10, 100), int(at(x)) + 14, q.uniform(.9, 1.5))))
    for x in range(1180, 2600, 74): put.append((at(x) + 20, ''.join(E(f'{x + q.uniform(-30, 30):.0f}', f'{at(x) + q.uniform(12, 50):.0f}', q.uniform(4, 11), q.uniform(2, 5), q.choice(('#A98D58', '#C49E66', '#8F7D50'))) for _ in range(4))))
    for x in (1500, 1960, 2330): put.append((at(x), P(f'M{x} {at(x):.0f}q30 -26 74 -22q30 -18 60 2q40 2 66 22Z', '#C69A62') + P(f'M{x + 74} {at(x) - 22:.0f}q30 -18 60 2q-20 6 -26 20h-40Z', '#B0834F')))
    for x, yy, z in ((2720, 10, 1), (2810, 16, 1.2), (3080, 6, .8), (3330, 14, 1.15), (3420, 8, .85)): put.append((at(x) + yy, ger(x, int(at(x) + yy), z)))
    for x in (2600, 2648, 2668, 2884, 2935, 2990, 3010, 3150, 3205, 3228, 3262, 3486, 3530, 3585, 3606): put.append((at(x) + 24, horse(q, x, at(x) + q.uniform(16, 34), q.uniform(.5, .8))))
    for x in (2900, 2960, 3190, 3500, 3550): put.append((at(x) + 18, sheep(q, x, at(x) + 24)))
    # Baikal, still frozen in March
    s += P('M4010 262Q4300 246 4700 250T5420 258L5480 300Q4700 312 3960 296Z', '#8FC3D6') + P('M4040 268Q4500 252 5400 264L5420 280Q4700 270 4030 284Z', '#C4E4EC') + ''.join(L(f'M{x:.0f} {q.uniform(262, 298):.0f}' + ''.join(f'l{q.uniform(18, 60):.0f} {q.uniform(-9, 9):.0f}' for _ in range(3)), '#fff', q.uniform(1, 2.2)) for x in [q.uniform(4050, 5300) for _ in range(46)]) + ''.join(P(f'M{x:.0f} {yy:.0f}l{r:.0f} {-r * .9:.0f}l{r * .8:.0f} {r * .3:.0f}l{r * .3:.0f} {r * .6:.0f}Z', '#5FA9C6') + P(f'M{x:.0f} {yy:.0f}l{r:.0f} {-r * .9:.0f}l{r * .2:.0f} {r * .9:.0f}Z', '#DDF3F8') for x, yy, r in [(q.uniform(4060, 5300), q.uniform(268, 296), q.uniform(9, 24)) for _ in range(22)])
    for x in range(5480, 7560, 24):
        r = q.random()
        if r < .62: put.append((at(x) + q.uniform(-4, 26), birch(q, x + q.randint(-9, 9), int(at(x) + q.uniform(2, 30)), q.uniform(120, 215))))
        elif r < .8: put.append((at(x) - 8, fir(q, x, int(at(x)) + 4, q.uniform(70, 130))))
    for x, c, t in ((5900, '#8A5A3C', '#3F7FB5'), (6010, '#5F7F6E', '#F4F6F4'), (6640, '#3F7FB5', '#F4F6F4'), (6760, '#A87343', '#4C8A5B'), (7240, '#8A5A3C', '#F4F6F4')): put.append((at(x) + 27, izba(x, int(at(x)) + 30, 1.12, c, t)))
    for x in range(7580, W, 108): put.append((at(x), block(q, x, at(x) + 6, q.uniform(60, 140))))
    s += ''.join(p for _, p in sorted(put, key=lambda p: p[0])) + ''.join(L(f'M{x} {at(x) - 52:.0f}V{at(x) + 30:.0f}M{x - 11} {at(x) - 46:.0f}h22', '#5A5148', 3) + L(f'M{x} {at(x) - 46:.0f}Q{x + 110} {at(x) - 30:.0f} {x + 220} {at(x + 220) - 46:.0f}', '#5A5148', 1) for x in range(1200, 5400, 220))
    return f'<svg class="near12" viewBox="0 -100 {W} 460" aria-hidden="true"><g transform="translate(0 -92)">{s}</g></svg>'
def wheel(x, r=14): return G(f'translate({x} 289)', G('', C(0, 0, r, '#23272B') + C(0, 0, r - 4, '#5E676D') + L(f'M{4 - r} 0H{r - 4}M0 {4 - r}V{r - 4}', '#2F353A', 2.4) + C(0, 0, 3.4, '#C6CCD0'), c='wh12'))
def carriage(x, me=0):
    s = R(6, 186, 408, 22, '#7B858A', 9) + R(6, 196, 408, 4, '#5E676D') + R(0, 202, 420, 74, '#2C5E45', 4) + R(0, 248, 420, 6, '#EFC24A') + R(0, 258, 420, 2.4, '#EFC24A') + R(0, 268, 420, 10, '#1F4433') + R(150, 276, 120, 12, '#363D42', 2) + R(420, 226, 12, 44, '#1B2024')
    for i in range(9):
        xx = 44 + i * 37.5; s += R(xx, 212, 28, 29, '#DCE5E3', 3) + R(xx + 2, 214, 24, 25, '#FFE7AE' if (i * 7 + x) % 3 else '#8FA7AE', 2)
        if me and i == 5: s += R(xx + 2, 214, 24, 25, '#FFE7AE', 2) + P(f'M{xx + 5} 239Q{xx + 5} 221 {xx + 14} 220Q{xx + 23} 221 {xx + 22} 239Z', '#1D181A') + E(xx + 15.5, 227, 4.6, 5.6, '#F0CDB6') + P(f'M{xx + 9} 239Q{xx + 15} 231 {xx + 21} 239Z', '#A9BF94') + L(f'M{xx + 10} 226Q{xx + 14} 219 {xx + 20} 225', '#1D181A', 2.6)
        else: s += P(f'M{xx + 2} 214h9q-1 10 -9 15ZM{xx + 26} 214h-9q1 10 9 15Z', '#FBFAF4')
    s += R(8, 208, 24, 62, '#274F3B', 2) + R(12, 214, 16, 20, '#9DB4B6', 2) + R(388, 208, 24, 62, '#274F3B', 2) + R(392, 214, 16, 20, '#9DB4B6', 2) + R(160, 203.500, 100, 8, '#F7F5EC', 1) + '<text x="210" y="210.300" font-size="7" font-weight="700" text-anchor="middle" font-family="Songti SC,Noto Serif SC,serif" fill="#A2271F">北京 — 莫斯科</text>'
    return G(f'translate({x} 0)', s + R(30, 276, 76, 8, '#363D42', 2) + R(314, 276, 76, 8, '#363D42', 2) + wheel(46) + wheel(90) + wheel(330) + wheel(374))
def loco(x): return G(f'translate({x} 0)', P('M0 276V194Q0 186 10 186H330Q352 186 362 206L384 246V276Z', '#2C5E45') + P('M0 252H386V262H0Z', '#EFC24A') + P('M384 246L362 206Q352 186 330 186H300V252H386Z', '#D9E0DA') + P('M318 198H338Q348 199 353 210L362 230H318Z', '#24383F') + P('M324 203H336L346 226H324Z', '#6E949C') + R(6, 180, 292, 10, '#7B858A', 4) + R(60, 170, 90, 12, '#5E676D', 4) + R(180, 173, 60, 9, '#5E676D', 3) + ''.join(R(20 + i * 44, 204, 32, 30, '#1F4433', 3) + ''.join(L(f'M{23 + i * 44} {209 + j * 5}h26', '#4C8468', 1.6) for j in range(5)) for i in range(6)) + C(374, 240, 6, '#FFF3C4') + C(374, 240, 10, '#FFF3C4', 'opacity=".35"') + '<text x="150" y="246" font-size="0"></text>' + P('M0 270H388L396 292H372L366 280H0Z', '#C2352B') + R(24, 276, 120, 9, '#363D42', 2) + R(236, 276, 120, 9, '#363D42', 2) + ''.join(wheel(xx, 15) for xx in (40, 84, 128, 252, 296, 340)))
def train(): return f'<svg class="train12" viewBox="0 -100 2600 460" role="img" aria-label="A long green train, Beijing to Moscow. Somebody with long black hair looks out of one of the windows.">' + ''.join(carriage(32 + i * 434, i == 4) for i in range(5)) + loco(32 + 5 * 434) + '</svg>'
# ── Red Square ──
def onion(i, x, y, r, a, c, kind):
    d = f'M{x - r * .62:.0f} {y}C{x - r * 1.36:.0f} {y - r * .5:.0f} {x - r * 1.06:.0f} {y - r * 1.36:.0f} {x - r * .34:.0f} {y - r * 1.84:.0f}Q{x - r * .06:.0f} {y - r * 2.08:.0f} {x} {y - r * 2.45:.0f}Q{x + r * .06:.0f} {y - r * 2.08:.0f} {x + r * .34:.0f} {y - r * 1.84:.0f}C{x + r * 1.06:.0f} {y - r * 1.36:.0f} {x + r * 1.36:.0f} {y - r * .5:.0f} {x + r * .62:.0f} {y}Z'
    s = f'<clipPath id="on{i}"><path d="{d}"/></clipPath>' + P(d, a) + f'<g clip-path="url(#on{i})">'
    if kind == 'rib':
        for k in range(-3, 4): s += P(f'M{x + k * r * .34 - r * .06:.0f} {y}Q{x + k * r * .52 - r * .1:.0f} {y - r:.0f} {x} {y - r * 2.2:.0f}Q{x + k * r * .52 + r * .1:.0f} {y - r:.0f} {x + k * r * .34 + r * .08:.0f} {y}Z', c)
    elif kind == 'twist':
        for k in range(-5, 6): s += P(f'M{x - r * 1.4:.0f} {y + k * r * .5:.0f}Q{x:.0f} {y - r * .1 + k * r * .5:.0f} {x + r * 1.4:.0f} {y - r * 1.2 + k * r * .5:.0f}v{-r * .24:.0f}Q{x:.0f} {y - r * .36 + k * r * .5:.0f} {x - r * 1.4:.0f} {y - r * .24 + k * r * .5:.0f}Z', c)
    elif kind == 'zig':
        for k in range(8): yy = y - r * .1 - k * r * .3; s += P('M' + 'L'.join(f'{x - r * 1.2 + j * r * .2:.0f} {yy - (j % 2) * r * .2:.0f}' for j in range(13)) + 'L' + 'L'.join(f'{x - r * 1.2 + j * r * .2:.0f} {yy - (j % 2) * r * .2 - r * .13:.0f}' for j in reversed(range(13))) + 'Z', c)
    else:
        for k in range(9):
            for j in range(-4, 5): xx, yy, z = x + (j + (k % 2) * .5) * r * .32, y - r * .12 - k * r * .23, r * .13; s += P(f'M{xx:.0f} {yy - z:.0f}L{xx + z:.0f} {yy:.0f}L{xx:.0f} {yy + z:.0f}L{xx - z:.0f} {yy:.0f}Z', c)
    s += P(f'M{x + r * .3:.0f} {y}Q{x + r * .95:.0f} {y - r * .9:.0f} {x + r * .1:.0f} {y - r * 2.3:.0f}L{x + r * 2} {y - r * 2}V{y}Z', '#3A1F3E', 'opacity=".2"') + P(f'M{x - r * .7:.0f} {y - r * .9:.0f}Q{x - r * .62:.0f} {y - r * 1.4:.0f} {x - r * .3:.0f} {y - r * 1.62:.0f}Q{x - r * .5:.0f} {y - r * 1.2:.0f} {x - r * .52:.0f} {y - r * .7:.0f}Z', '#fff', 'opacity=".42"') + '</g>'
    return s + C(x, y - r * 2.45, r * .1, '#E2B23C') + L(f'M{x} {y - r * 2.45:.0f}V{y - r * 3.05:.0f}M{x - r * .17:.0f} {y - r * 2.84:.0f}h{r * .34:.0f}M{x - r * .1:.0f} {y - r * 2.94:.0f}h{r * .2:.0f}', '#E2B23C', max(2, r * .06))
def drum(x, y, w, h, tiers=2):
    s = R(x - w / 2, y - h, w, h, '#B24A38') + R(x + w * .2, y - h, w * .3, h, '#8C3529') + R(x - w * .56, y - h, w * 1.12, 7, '#F3EBDD') + R(x - w * .56, y - 8, w * 1.12, 8, '#F3EBDD')
    for t in range(tiers):
        yy = y - h + 16 + t * (h - 26) / tiers; n = 3; ww = w / n
        for i in range(n): xx = x - w / 2 + ww * (i + .5); s += P(f'M{xx - ww * .4:.1f} {yy + 26:.0f}V{yy + 12:.0f}Q{xx:.1f} {yy - 6:.0f} {xx + ww * .4:.1f} {yy + 12:.0f}V{yy + 26:.0f}Z', '#F3EBDD') + P(f'M{xx - ww * .25:.1f} {yy + 26:.0f}V{yy + 13:.0f}Q{xx:.1f} {yy + 1:.0f} {xx + ww * .25:.1f} {yy + 13:.0f}V{yy + 26:.0f}Z', '#5C2A2A' if (t + i) % 2 else '#3C7A66')
        s += R(x - w / 2, yy + 30, w, 4, '#E2B23C')
    return s
def basil(x, y, z, i0='a'):
    T = [(-150, -120, 62, 130, 40, '#2F6E58', '#EBC24E', 'zig'), (150, -120, 62, 140, 42, '#C23B2C', '#F1E7D2', 'twist'), (-78, -170, 56, 130, 38, '#2D5DA6', '#F4EEE0', 'rib'), (80, -176, 56, 132, 38, '#D9A233', '#2F6E58', 'twist')]
    s = R(-186, -178, 372, 110, '#A5432F') + R(-186, -182, 372, 7, '#F3EBDD') + ''.join(P(f'M{-180 + k * 40} -120v-22q17 -34 34 0v22Z', '#F3EBDD') + P(f'M{-174 + k * 40} -120v-20q11 -22 22 0v20Z', '#5C2A2A') for k in range(9)) + ''.join(drum(a, b + 10, w, h) + onion(f'{i0}{k}', a, b + 10 - h, r, c, d, kd) for k, (a, b, w, h, r, c, d, kd) in enumerate(T))
    s += drum(0, -150, 92, 90) + ''.join(P(f'M{-54 + k * 27} -238q13.500 -34 27 0Z', '#F3EBDD') + P(f'M{-49 + k * 27} -238q8.500 -22 17 0Z', '#2F6E58' if k % 2 else '#C23B2C') for k in range(4)) + P('M-46 -240L-12 -440H12L46 -240Z', '#B9503E') + P('M10 -240L6 -440H12L46 -240Z', '#8C3529') + ''.join(L(f'M{-40 + t * 6.7:.0f} {-262 - t * 36}L0 {-250 - t * 36}L{40 - t * 6.7:.0f} {-262 - t * 36}', '#F3EBDD', 4) for t in range(5)) + ''.join(L(f'M{a} -240L{a * .26:.0f} -440', '#E2B23C', 2) for a in (-46, -16, 16, 46)) + R(-13, -462, 26, 24, '#F3EBDD') + onion(f'{i0}m', 0, -462, 21, '#E2B23C', '#F6DC8C', 'rib')
    for k, (a, w, h, r, c, d, kd) in enumerate(((-108, 50, 92, 31, '#7E3F8C', '#EBC24E', 'dia'), (0, 60, 104, 37, '#2F7F8C', '#F4EEE0', 'dia'), (112, 50, 92, 32, '#2F6E58', '#C23B2C', 'dia'), (-212, 46, 84, 28, '#C23B2C', '#2F6E58', 'rib'), (214, 46, 88, 28, '#2D5DA6', '#EBC24E', 'zig'))): s += drum(a, -70, w, h, 1) + onion(f'{i0}s{k}', a, -70 - h, r, c, d, kd)
    s += R(-262, -72, 524, 72, '#B24A38') + R(-268, -78, 536, 10, '#F3EBDD') + ''.join(P(f'M{-252 + k * 42} -4V-38Q{-235 + k * 42} -64 {-218 + k * 42} -38V-4Z', '#F3EBDD') + P(f'M{-246 + k * 42} -4V-36Q{-235 + k * 42} -54 {-224 + k * 42} -36V-4Z', '#5C2A2A') for k in range(12)) + P('M-300 0V-52L-262 -92L-224 -52V0Z', '#A8432F') + P('M-306 -50L-262 -98L-218 -50Z', '#2F6E58') + P('M224 0V-52L262 -92L300 -52V0Z', '#8C3529') + P('M218 -50L262 -98L306 -50Z', '#2F6E58')
    s += P('M-268 -78H268V-82Q200 -90 120 -84T-60 -85T-268 -82Z', '#fff', 'opacity=".9"')
    return G(f'translate({x} {y}) scale({z})', s)
def tower(x, y, z, clock=1):
    s = R(-46, -210, 92, 210, '#A5402F') + R(14, -210, 32, 210, '#843125') + ''.join(R(-40 + k * 20, -224, 12, 16, '#A5402F') for k in range(5)) + R(-50, -210, 100, 7, '#F3EBDD') + P('M-22 0V-44Q0 -72 22 -44V0Z', '#3C1F1D') + R(-34, -300, 68, 82, '#A5402F') + R(12, -300, 22, 82, '#843125') + R(-38, -304, 76, 6, '#F3EBDD') + (C(-2, -258, 25, '#17181C', 'stroke="#E2B23C" stroke-width="4"') + ''.join(C(f'{-2 + 18 * math.cos(k * math.pi / 6):.1f}', f'{-258 + 18 * math.sin(k * math.pi / 6):.1f}', 1.7, '#E2B23C') for k in range(12)) + L('M-2 -258V-273M-2 -258L9 -252', '#E2B23C', 2.6) if clock else ''.join(P(f'M{-26 + k * 18} -236v-28q6 -10 12 0v28Z', '#3C1F1D') for k in range(3))) + R(-22, -340, 44, 38, '#A5402F') + ''.join(P(f'M{-18 + k * 13} -304v-22q4.500 -8 9 0v22Z', '#3C1F1D') for k in range(3)) + P('M-28 -340L0 -440L28 -340Z', '#2F6E58') + P('M4 -340L0 -440L28 -340Z', '#24564A') + P('M0 -470L5 -455H20L8 -446L12 -431L0 -440L-12 -431L-8 -446L-20 -455H-5Z', '#C9332B')
    return G(f'translate({x} {y}) scale({z})', s)
def square():
    q = random.Random(25); s = '<defs><linearGradient id="rs12" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#93A6C4"/><stop offset=".6" stop-color="#E6C9CB"/><stop offset="1" stop-color="#F8DFC6"/></linearGradient><linearGradient id="rg12" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B9AEB6"/><stop offset="1" stop-color="#6E6876"/></linearGradient></defs>' + R(0, 0, 1600, 560, 'url(#rs12)') + ''.join(E(q.uniform(0, 1600), q.uniform(60, 420), q.uniform(70, 200), q.uniform(4, 13), '#fff', 'opacity=".2"') for _ in range(26))
    s += ''.join(R(x, 548 - h, 90, h, '#C6AFBA') for x, h in ((0, 90), (96, 60), (190, 80), (1010, 50)))
    s += R(880, 424, 720, 124, '#A5402F') + ''.join(P(f'M{x} 426v-18l5 6l5 -6v18Z', '#A5402F') for x in range(880, 1600, 17)) + R(880, 470, 720, 4, '#843125') + ''.join(R(x, 480, 3, 66, '#843125', 0, 'opacity=".5"') for x in range(900, 1600, 58)) + tower(1010, 550, .96) + tower(1500, 550, .6, 0) + ''.join(fir(q, x, 556, 66 + (x % 5) * 5) for x in range(1100, 1480, 44)) + basil(560, 556, 1.02)
    s += R(0, 546, 1600, 354, 'url(#rg12)'); y = 552.; k = 0
    while y < 900:
        h = 5 + (y - 546) * .062; w = 14 + (y - 546) * .2; x = -w * (k % 2) * .5
        while x < 1600: s += R(f'{x:.0f}', f'{y:.0f}', f'{w - 2:.0f}', f'{h - 1.500:.1f}', q.choice(('#A89EA8', '#948B98', '#8A8190', '#B3A9B0', '#7D7585')), f'{h * .3:.1f}', f'opacity="{q.uniform(.35, .8):.2f}"'); x += w
        y += h; k += 1
    return s + ''.join(E(q.uniform(0, 1600), q.uniform(566, 890), q.uniform(40, 150), q.uniform(4, 11), '#F7F6F8', 'opacity=".55"') for _ in range(18)) + P('M0 546H1600V552Q1200 560 800 553T0 556Z', '#F7F6F8')
def feeder():
    """Seen from behind and a little to the side, one hand out. Feet at 0,0; 330 high."""
    return (E(0, 2, 74, 9, '#3E3848', 'opacity=".35"') + P('M-24 -70L-21 -6H-4L-3 -70ZM6 -70L8 -6H25L28 -70Z', '#1E1C22') + P('M-26 -12H-2V2H-32Q-34 -8 -26 -12ZM5 -12H28Q36 -6 34 2H5Z', '#121116') + P('M-40 -250Q-52 -150 -50 -62Q0 -50 50 -64Q50 -160 38 -250Q20 -264 -2 -264Q-26 -264 -40 -250Z', '#8B8D93') + P('M16 -262Q32 -258 38 -250Q50 -160 50 -64Q34 -59 20 -58Q26 -160 16 -262Z', '#74767D') + L('M-2 -140V-56', '#6A6C73', 3) + R(-26, -152, 50, 9, '#74767D', 3) + C(-20, -147.500, 2.6, '#4C4E55') + C(18, -147.500, 2.6, '#4C4E55')
        + P('M-40 -248Q-58 -220 -58 -156Q-58 -138 -46 -134Q-36 -136 -34 -152L-26 -222Z', '#7F8188') + P('M34 -250Q52 -240 64 -214L92 -176L84 -162Q60 -178 44 -202L28 -226Z', '#8B8D93') + P('M86 -178L104 -172Q112 -168 106 -163L98 -160Q88 -160 82 -166Z', '#F0CDB6') + ''.join(C(x, y, 1.7, '#C98232') for x, y in ((104, -170), (99, -172), (109, -160)))
        + R(-8, -276, 20, 18, '#E2B9A2') + E(2, -294, 23, 27, '#F0CDB6') + P('M-28 -290Q-30 -326 4 -326Q32 -324 30 -290Q34 -240 32 -196Q22 -186 14 -200Q6 -182 -4 -196Q-14 -180 -22 -198Q-34 -190 -36 -206Q-32 -250 -28 -290Z', '#1D181A') + L('M-18 -316Q-26 -260 -26 -204M-4 -322Q-10 -260 -8 -200M12 -320Q14 -260 10 -204M22 -312Q26 -260 24 -200', '#443A3E', 2))
def pigeon(x, y, z, c='#8E9AAA', peck=0, f=1): return G(f'translate({x} {y}) scale({z * f} {z})', E(-2, 24, 26, 4, '#3E3848', 'opacity=".3"') + L('M-2 14V23M7 14V23M-2 23h7M7 23h7', '#D9576A', 2.6) + P('M-44 9L-20 -4Q-6 -16 10 -14Q22 -8 18 6Q8 17 -6 16Q-24 15 -44 9Z', c) + P('M-34 7Q-14 -10 6 -6Q4 8 -16 11Z', '#5F6B7B') + L('M-22 4Q-8 -4 3 -1M-26 7Q-10 3 0 4', '#39424E', 2.6) + G(f'rotate({peck} 10 -4)', P('M4 -8Q8 -28 20 -29Q30 -27 27 -17Q22 2 12 5Z', '#4D7F7A') + P('M6 -4Q14 2 20 -4Q17 5 12 5Q7 4 6 -4Z', '#7E5C93') + C(21.500, -22, 2.3, '#F08A24') + C(21.500, -22, 1, '#111') + P('M27 -23L37 -18L26 -16Z', '#D8C3A0')))
def cover():
    q = random.Random(9); birds = sorted([(150, 1130, 1.9, '#8E9AAA', 62, 1), (430, 1150, 2.1, '#A7B0BC', 0, 1), (740, 1128, 1.9, '#8E9AAA', 58, -1), (300, 1076, 1.25, '#D9D3C8', 0, -1), (570, 1080, 1.2, '#8E9AAA', 60, 1), (90, 1056, .85, '#A7B0BC', 0, 1), (800, 1058, .9, '#7C8898', 0, -1)], key=lambda b: b[1])
    return (G('translate(-60 575) scale(.8)', square()) + R(0, 0, 900, 577, '#93A6C4')).replace('#93A6C4', '#C6D3DD') + ''.join(pigeon(*b) for b in birds) + ''.join(C(q.uniform(60, 860), q.uniform(1070, 1185), 3.4, '#C98232') for _ in range(24))
def end(): return f'<section class="end12"><svg viewBox="0 0 1600 900" preserveAspectRatio="xMidYMax slice" role="img" aria-label="Red Square at dusk in March. Somebody in a grey coat with long black hair feeds the pigeons."><image href="/assets/issues/k3/square.jpg" width="1600" height="900"/></svg><canvas></canvas></section>'
def bake(root):
    """Delete k3/*.jpg to have them painted again."""
    import subprocess, tempfile, pathlib
    d = pathlib.Path(root) / 'k3'; d.mkdir(exist_ok=True); (d / 'me.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-80 -340 210 360" width="420" height="720">{feeder()}</svg>')
    for name, w, h, W_, H_, fn in (('square.jpg', 1600, 900, 2560, 1440, square), ('cover.jpg', 900, 1200, 900, 1200, cover)):
        if (d / name).exists(): continue
        f = pathlib.Path(tempfile.mkdtemp()) / 'x.svg'; f.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{W_}" height="{H_}">{fn()}</svg>'); subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '80', str(f), '--out', str(d / name)], check=True, capture_output=True)

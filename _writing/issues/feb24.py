"""February 2024: a plot of bitter melons of one's own. A bitter melon left on the vine ripens, splits, and is sweet only round the seeds."""
import math, random, re
from sep25 import P, L, R, C, E, G
SKIN, HAIR, KNIT = '#EBC3A2', '#1D181A', '#A9BF94'
def mix(a, b, t): return '#' + ''.join(f'{round(int(a[i:i + 2], 16) + (int(b[i:i + 2], 16) - int(a[i:i + 2], 16)) * t):02X}' for i in (1, 3, 5))
GREEN, RIPE = ('#2F5A22', '#5E9238', '#B9D67A'), ('#B8521A', '#EE8E28', '#FFD27A')

def girth(t): return 62 * math.sin(math.pi * min(1, .04 + .96 * t) ** .82) ** .6 * (1 - .22 * t) if t < 1 else 0
def gourd(cols=GREEN, seed=3, rows=23):
    """160 x 420, hanging from 80 6: warts in rows, lit from the upper left."""
    q = random.Random(seed); d, m, h = cols; pts = [i / 40 for i in range(41)]; y = lambda t: 26 + 384 * t
    s = P('M' + 'L'.join(f'{80 - girth(t):.1f} {y(t):.1f}' for t in pts) + 'L' + 'L'.join(f'{80 + girth(t):.1f} {y(t):.1f}' for t in reversed(pts)) + 'Z', mix(d, m, .35)) + L('M80 4Q84 18 80 34', '#6B8A3A', 7)
    for j, a in enumerate((-78, 78, -62, 62, -46, 46, -31, 31, -15, 15, 0)):
        th = math.radians(a); lit = max(0, math.cos(th + .5)); long_ = j % 2
        for i in range(rows):
            t = (i + .5 + (.5 if (a // 15) % 2 else 0)) / rows + q.uniform(-.008, .008)
            if not .02 < t < .985: continue
            r = girth(t); x = 80 + r * math.sin(th); w, z = (1.6 + 7.4 * math.cos(th)) * (.55 + .45 * r / 62) * q.uniform(.85, 1.15), 8.6 * q.uniform(.85, 1.2) * (.7 + .3 * r / 62)
            s += E(f'{x:.1f}', f'{y(t):.1f}', f'{w:.1f}', f'{z:.1f}', mix(d, m, .25 + .75 * lit)) + (E(f'{x - w * .25:.1f}', f'{y(t) - z * .3:.1f}', f'{w * .5:.1f}', f'{z * .45:.1f}', mix(m, h, lit * .95)) if lit > .35 else '')
    return s
def flesh():
    """What it is like inside: 160 x 420, the same shape."""
    q = random.Random(5); pts = [i / 40 for i in range(41)]; y = lambda t: 26 + 384 * t
    return P('M' + 'L'.join(f'{80 - girth(t):.1f} {y(t):.1f}' for t in pts) + 'L' + 'L'.join(f'{80 + girth(t):.1f} {y(t):.1f}' for t in reversed(pts)) + 'Z', '#F2B04C') + ''.join(E(80 + q.uniform(-.8, .8) * girth(t), y(t), q.uniform(4, 11), q.uniform(5, 12), q.choice(['#F9CB78', '#F6BE62', '#E99A38']), 'opacity=".7"') for t in [q.uniform(.06, .95) for _ in range(90)]) + L('M80 40V396', '#FBE0A8', 5, 'opacity=".6"')
def seed():
    """44 x 34: the red coat of the seed. This is the sweet part."""
    return P('M3 18C4 6 16 2 26 4C38 5 43 12 41 19C39 29 28 33 18 31C8 30 3 26 3 18Z', '#B3131C') + P('M5 17C6 8 16 4 25 5C36 7 40 12 38 18C36 25 27 28 18 27C10 26 5 23 5 17Z', '#DE2A2A') + P('M10 13Q16 7 26 9Q18 11 13 17Z', '#FFB3A0') + C(32, 14, 1.8, '#FFD9CC')
def leafpath():
    out = []
    lobes = ((0, 60, .52), (1.0, 55, .5), (-1.0, 55, .5), (1.95, 44, .52), (-1.95, 44, .52))
    for i in range(73):
        a = -math.pi + i * math.pi / 36; r = 9
        for c, n, w in lobes: r = max(r, n * (max(0, 1 - ((a - c) / (w * 1.35)) ** 2) ** .5) * (1 + .045 * math.cos((a - c) * 15)))
        r = max(r, 30 if abs(a) < 2.5 else 6); out.append(f'{r * math.sin(a):.1f} {-r * math.cos(a):.1f}')
    return 'M' + 'L'.join(out) + 'Z'
LEAF = leafpath()
def leaf(): return P(LEAF, 'currentColor') + L('M0 6V-54M0 0L40 -22M0 0L-40 -22M0 4L30 16M0 4L-30 16M0 -20L12 -34M0 -20L-12 -34M20 -11L36 -30M-20 -11L-36 -30', '#DDEBAE', 1.7, 'opacity=".75"')
def flower(): return ''.join(G(f'rotate({a})', P('M0 0C-12 -8 -12 -22 0 -25C12 -22 12 -8 0 0Z', '#F7CF2E'), L('M0 -4V-18', '#D9A514', 1.2)) for a in range(0, 360, 72)) + C(0, 0, 5, '#E08A1E')
SYMS = '<svg class="b-syms" aria-hidden="true"><defs><g id="bl">' + leaf() + '</g><g id="bf">' + flower() + '</g><g id="bg">' + gourd() + '</g><g id="bo">' + gourd(RIPE, 7) + '</g><g id="bs">' + seed() + '</g></defs></svg>'
LG = ('#4C7A2C', '#639138', '#7FA645', '#3D6826', '#93B455')
def use(i, x, y, s, t=0, f='', c='', st=''): return f'<g transform="translate({x:.0f} {y:.0f})"{f" color={chr(34)}{f}{chr(34)}" if f else ""}><g{f" class={chr(34)}{c}{chr(34)}" if c else ""}{f" style={chr(34)}{st}{chr(34)}" if st else ""}><use href="#{i}" transform="rotate({t:.0f}) scale({s:.2f})"/></g></g>'
def pole(x0, x1, y, w=17, tilt=0):
    return G(f'translate({x0} {y}) rotate({tilt})', R(0, -w / 2, x1 - x0, w, '#B79A56', w / 2) + R(0, -w / 2, x1 - x0, w * .32, '#E0CB8C', w / 5) + R(0, w * .22, x1 - x0, w * .26, '#8A6F36', w / 6) + ''.join(R(x, -w / 2 - 1.5, 5, w + 3, '#8A6F36', 2) + R(x + 5, -w / 2, 2, w, '#EBDCA8') for x in range(60, int(x1 - x0) - 20, 132)))
def beam(n):
    """One bar of the trellis with what grows on it, 1800 x 190, measured from its right end."""
    q = random.Random(40 + n); vine = 'M-20 70'; x = 0
    while x < 1800: vine += f'q{q.randint(24, 44)} {-38 if (x // 80) % 2 else 38} 80 0'; x += 80
    tie = ''.join(L(f'M{x} 56l8 30M{x + 7} 56l-6 30M{x + 3} 86q-10 14 -4 26', '#D8C9A0', 3) for x in (330 + n * 37 % 200, 1040, 1500))
    curl = ''.join(L(f'M{x} 78q6 22 -6 30t2 20q10 4 9 -7t-9 -3', '#7FA645', 2.4) for x in [q.randint(80, 1720) for _ in range(6)])
    spots = sorted([1800 * q.random() ** .62 for _ in range(26)]); lv = ''.join(use('bl', x, 66 + q.uniform(-26, 34), q.uniform(.55, 1.15), q.uniform(110, 250), q.choice(LG), 'b-lf', f'--d:{q.uniform(2.6, 5):.1f}s;--w:-{q.uniform(0, 5):.1f}s') for x in spots)
    fl = ''.join(use('bf', q.randint(700, 1760), 84 + q.randint(-22, 26), q.uniform(.6, .9), q.randint(0, 70)) for _ in range(3))
    return f'<svg class="b-beam" viewBox="0 0 1800 190" preserveAspectRatio="xMaxYMin slice" aria-hidden="true">{pole(-20, 1820, 70)}{L(vine, "#5E8A34", 5)}{tie}{curl}{lv}{fl}</svg>'
def rows(posts): return ''.join(f'<div class="b-row">{beam(i)}{a}<button class="b-hook" type="button" aria-label="A bitter melon" data-n="{i}"></button></div>' for i, a in enumerate(posts))
def kit():
    one = lambda n, w, h, s: f'<svg class="b-bit" data-n="{n}" data-w="{w}" data-h="{h}">{s}</svg>'
    return SYMS + '<canvas class="cv-b" aria-hidden="true"></canvas><div class="b-kit" aria-hidden="true">' + one('g0', 160, 420, gourd()) + one('g1', 160, 420, gourd(RIPE)) + one('in', 160, 420, flesh()) + one('seed', 44, 34, seed()) + '</div>'

def sitting():
    """Me on a low stool, half a raw one in hand, chewing. About 330 tall, feet at 0 0."""
    stool = R(-62, -92, 124, 15, '#9A6B3A', 4) + R(-62, -92, 124, 5, '#C08A50', 2) + P('M-50 -78H-36L-42 -2H-58ZM36 -78H50L58 -2H42Z', '#7E5530')
    legs = P('M-52 -112Q-74 -66 -62 -8H-30Q-30 -58 -8 -88H10Q32 -58 32 -8H64Q76 -66 54 -112Z', '#4B5E78') + L('M-46 -92Q-52 -50 -47 -12M48 -92Q54 -50 49 -12', '#3C4C62', 2.4) + P('M-68 -10H-28Q-24 4 -30 6H-78Q-80 -6 -68 -10ZM68 -10H28Q24 4 30 6H78Q80 -6 68 -10Z', '#E9E3D3') + L('M-76 5H-30M76 5H30', '#8E8672', 4)
    body = P('M-56 -100Q-64 -190 -28 -206H28Q64 -190 56 -100Q0 -84 -56 -100Z', KNIT) + ''.join(L(f'M{x} -196Q{x * 1.25:.0f} -150 {x * 1.2:.0f} -98', '#93AB7E', 1.8) for x in range(-36, 37, 9))
    hair0 = P('M-50 -262Q-54 -318 0 -320Q54 -318 50 -262Q50 -214 60 -168Q50 -156 42 -166Q40 -152 30 -160L20 -210H-20L-30 -160Q-40 -152 -42 -166Q-50 -156 -60 -168Q-50 -214 -50 -262Z', HAIR)
    face = R(-10, -222, 20, 26, '#DDAE8A') + E(0, -254, 33, 38, SKIN) + E(-24, -240, 10, 9, '#F0CDB0') + P('M-36 -252Q-36 -296 2 -296Q38 -294 36 -250Q24 -274 6 -282Q-18 -278 -36 -252Z', HAIR) + L('M-22 -258L-12 -253L-22 -248M22 -258L12 -253L22 -248', '#2A1A16', 3) + L('M-24 -268L-10 -264M24 -268L10 -264', '#2A1A16', 2.6) + L('M-9 -230q4 -5 8 0t8 0', '#A8604C', 3) + E(-20, -240, 7, 4, '#E9A08C', 'opacity=".55"') + E(21, -240, 7, 4, '#E9A08C', 'opacity=".55"')
    arm = L('M46 -182Q84 -150 54 -166', KNIT, 1) + L('M44 -184Q82 -148 74 -132Q62 -150 40 -204', KNIT, 25) + G('translate(36 -208) rotate(28) scale(.26)', '<g clip-path="url(#bbite)">' + G('translate(-80 -60)', '<use href="#bg"/>') + '</g>') + C(38, -208, 12, SKIN) + L('M32 -214l10 -3M32 -208l11 -1', '#D9A682', 2.2)
    arm2 = L('M-44 -184Q-74 -146 -34 -118', KNIT, 25) + C(-28, -116, 12, SKIN)
    bowl = P('M-44 -128H36Q34 -92 4 -90H-12Q-42 -92 -44 -128Z', '#F6F3EA') + E(-4, -128, 40, 9, '#E3DECF') + L('M-44 -128A40 9 0 0 0 36 -128', '#2F5FA8', 3) + ''.join(use('bs', x, y, .42, t) for x, y, t in ((-30, -138, 10), (-12, -141, -20), (6, -138, 30), (-20, -145, 60), (-2, -147, 0)))
    return '<defs><clipPath id="bbite"><path d="M-100 -20Q-60 26 -30 -6Q0 34 40 -8Q70 20 100 -10V400H-100Z"/></clipPath></defs>' + stool + legs + body + G('', hair0) + face + L('M-46 -262Q-50 -214 -54 -172M46 -262Q50 -214 54 -172', '#4A3E42', 1.8) + arm2 + bowl + arm

def field():
    """Everybody has a plot. Mine is the one in front."""
    q = random.Random(12); hz = 340; X = lambda x, z: 800 + x * 760 / z; Y = lambda z: hz + 640 / z; pt = lambda x, z: f'{X(x, z):.1f} {Y(z):.1f}'
    quad = lambda a, b, z0, z1, f: P(f'M{pt(a, z0)}L{pt(b, z0)}L{pt(b, z1)}L{pt(a, z1)}Z', f)
    s = R(0, 0, 1600, hz + 20, 'url(#bsky)') + ''.join(E(x, hz + 4, w, h, '#A9B98A', 'opacity=".55"') for x, w, h in [(q.randint(0, 1600), q.randint(20, 60), q.randint(9, 26)) for _ in range(46)]) + R(0, hz, 1600, 700, '#9A7B4E')
    def folk(x, z, c, bend):
        k = 1.05 / z; bx, by = X(x, z), Y(z); body = G('rotate(58 0 -110)', R(-22, -190, 44, 84, c, 16), C(0, -208, 21, '#DDAE8A'), P('M-22 -210Q-20 -234 0 -234Q22 -232 22 -208Q0 -220 -22 -210Z', '#2A2024')) + L('M44 -152L64 -70', c, 14) if bend else R(-24, -190, 48, 86, c, 16) + C(0, -210, 21, '#DDAE8A') + P('M-22 -212Q-20 -236 0 -236Q22 -234 22 -210Q0 -222 -22 -212Z', '#2A2024') + L('M24 -172L44 -116', c, 14)
        return G(f'translate({bx:.1f} {by:.1f}) scale({k:.3f})', E(8, 0, 46, 8, '#3A2A14', 'opacity=".3"'), P('M-20 -112L-18 0H-4L0 -90L4 0H18L20 -112Z', '#4B4A52'), body)
    zs = [1.62, 2.15, 2.9, 4, 5.8, 9, 15, 30]
    for r in range(len(zs) - 2, -1, -1):
        z0, z1 = zs[r], zs[r + 1]; x = -1.35 * z0 - q.random() * .9
        while x < 1.35 * z0:
            w = q.uniform(.85, 1.5); a, b_ = x + .05, x + w - .05; kind = q.randrange(5); haze = min(.72, .1 + r * .1); tone = lambda c: mix(c, '#DDDDAE', haze)
            s += quad(a, b_, z0 + .03 * z0, z1 - .02 * z1, tone(('#7E6238', '#8A6A3E', '#6F7F3A', '#A08A4C', '#75592F')[kind]))
            n = max(3, int((b_ - a) / (.13 if r < 3 else .2)))
            for i in range(n):
                cx = a + (i + .5) * (b_ - a) / n; za, zb = z0 * 1.05, z1 * .97
                if kind in (0, 1) and r < 5:
                    m = max(3, int(9 - r))
                    for j in range(m - 1, -1, -1):
                        z = za + (zb - za) * (j + .5) / m; rr = 34 / z * (1.15 if kind else .8); s += E(f'{X(cx, z):.0f}', f'{Y(z) - rr * .4:.1f}', f'{rr:.1f}', f'{rr * .62:.1f}', tone('#5E8A34' if kind else '#8FA64A')) + (E(f'{X(cx, z) - rr * .2:.0f}', f'{Y(z) - rr * .6:.1f}', f'{rr * .5:.1f}', f'{rr * .3:.1f}', tone('#A9C466')) if r < 3 else '')
                else: s += L(f'M{pt(cx, za)}L{pt(cx, zb)}', tone(('#5E8A34', '#5E8A34', '#4C7A2C', '#C9A84A', '#5B4422')[kind]), f'{26 / z0:.1f}')
            if q.random() < .5 and r < 6: s += folk((a + b_) / 2 + q.uniform(-.2, .2), z0 * 1.12, tone(q.choice(['#B5423A', '#3E5E86', '#C98A3A', '#6B5A7A', '#2F6B62'])), q.random() < .65)
            x += w
    # my own ground, staked out with string
    s += P('M-80 1010L150 752H1470L1690 1010Z', '#6B4C28') + ''.join(L(f'M{x} 1006L{800 + (x - 800) * .56:.0f} 756', '#7E5C34', 13) for x in range(-300, 1960, 116)) + ''.join(E(q.randint(60, 1540), q.randint(776, 990), q.randint(3, 9), 2.6, '#543A1C') for _ in range(90))
    s += ''.join(R(x - 6, y - 74, 12, 80, '#C9A868', 2) + R(x - 6, y - 74, 4, 80, '#E8D09A') for x, y in ((150, 756), (1470, 756))) + L('M150 694Q810 716 1470 694', '#F3EFE3', 3)
    back = ''.join(R(x, y0, 13, 960 - y0, '#A98C4A', 3) + R(x, y0, 4, 960 - y0, '#DCC688', 2) for x, y0 in ((742, 470), (1096, 462), (1452, 470)))
    top = pole(690, 1530, 486, 19, -.4) + pole(700, 1520, 640, 14, .5) + ''.join(L(f'M{x} 486L{x + 6} 940', '#D8C9A0', 2) for x in range(800, 1440, 58))
    lv = ''.join(use('bl', x, y, q.uniform(.5, .98), q.uniform(100, 260), q.choice(LG), 'b-lf' if i % 3 == 0 else '', f'--d:{q.uniform(2.6, 5):.1f}s;--w:-{q.uniform(0, 5):.1f}s' if i % 3 == 0 else '') for i, (x, y) in enumerate([(q.uniform(700, 1520), 486 + abs(q.gauss(0, 1)) * 58 * (1 if q.random() < .72 else -.7)) for _ in range(74)] + [(q.uniform(720, 1500), q.uniform(620, 760)) for _ in range(20)]))
    hang = ''.join(L(f'M{x} {y - 40}V{y + 8}', '#6B8A3A', 3) + f'<g class="b-hang" style="transform-origin:{x}px {y - 40}px;--w:-{i * .7:.1f}s"><use href="#{k}" transform="translate({x - 80 * z:.0f} {y}) scale({z})"/></g>' for i, (x, y, z, k) in enumerate(((818, 548, .5, 'bg'), (912, 520, .62, 'bg'), (1024, 560, .54, 'bo'), (1164, 530, .66, 'bg'), (1266, 570, .5, 'bg'), (1368, 536, .6, 'bo'))))
    fl = ''.join(use('bf', x, y, .7, x % 60) for x, y in ((760, 520), (968, 470), (1108, 610), (1310, 500), (1430, 640)))
    basket = P('M1210 884H1400L1376 968H1236Z', '#B07E3E') + ''.join(L(f'M{1216 + i * 5} {896 + i * 15}H{1394 - i * 5}', '#8A5E2A', 4) for i in range(5)) + ''.join(L(f'M{x} 888L{1305 + (x - 1305) * .78:.0f} 966', '#D3A35E', 4) for x in range(1222, 1396, 19)) + ''.join(f'<g transform="translate({x} {y}) rotate({t}) scale(.34)"><use href="#{k}" x="-80" y="-200"/></g>' for x, y, t, k in ((1262, 872, 78, 'bg'), (1330, 868, 104, 'bg'), (1300, 852, 88, 'bo'))) + E(1305, 884, 96, 10, '#8A5E2A', 'opacity=".55"')
    return f'<svg class="b-field" viewBox="0 0 1600 1000" preserveAspectRatio="xMidYMax slice" role="img" aria-label="Plots of land to the horizon, each with somebody bent over it; in front, a trellis of bitter melons, and somebody with long black hair on a stool, eating one raw"><defs><linearGradient id="bsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F4F0D0"/><stop offset="1" stop-color="#DDDDAE"/></linearGradient></defs>{s}{back}{top}{hang}{lv}{fl}{basket}<g class="b-me" transform="translate(560 958)">{E(0, 2, 118, 14, "#3A2712", "opacity=" + chr(34) + ".4" + chr(34))}{G("", sitting(), c="b-chew")}</g></svg>'

def kept():
    """What was picked out, in a jar."""
    q = random.Random(9); pile = []
    for r in range(9):
        n = 8 if r < 8 else 3
        for i in range(n): pile.append((604 + (i - (n - 1) / 2) * 27 + q.uniform(-6, 6) - 14, 592 - r * 19 + q.uniform(-4, 4), q.randint(-80, 80)))
    seeds = ''.join(f'<g transform="translate({x:.0f} {y:.0f})"><g class="b-sd" style="--w:{i * .07:.2f}s"><use href="#bs" transform="rotate({t} 22 17) scale(.92)"/></g></g>' for i, (x, y, t) in enumerate(pile))
    glass = P('M508 292H700Q700 316 716 330Q732 346 732 376V600Q732 630 702 630H506Q476 630 476 600V376Q476 346 492 330Q508 316 508 292Z', '#FFFFFF', 'opacity=".26"')
    shine = L('M500 372V590', '#FFFFFF', 11, 'opacity=".7"') + L('M518 366V430', '#FFFFFF', 6, 'opacity=".6"') + L('M714 400V584', '#FFFFFF', 5, 'opacity=".45"') + P('M508 292H700Q700 316 716 330Q732 346 732 376V600Q732 630 702 630H506Q476 630 476 600V376Q476 346 492 330Q508 316 508 292Z', 'none', 'stroke="#FFFFFF" stroke-width="4" opacity=".75"') + E(604, 292, 97, 13, 'none', 'stroke="#FFFFFF" stroke-width="5" opacity=".9"')
    lid = G('translate(820 612) rotate(-8)', E(0, 10, 104, 17, '#7E2A1A'), E(0, 0, 104, 17, '#C9452E'), E(0, -2, 88, 12, '#DE6248'))
    rind = ''.join(f'<g transform="translate({x} {y}) rotate({t}) scale(.4)"><g clip-path="url(#brind)"><use href="#{k}"/></g></g>' for x, y, t, k in ((236, 530, 82, 'bg'), (372, 540, 102, 'bo'), (306, 522, 70, 'bg'))); bowl = P('M106 566H386Q378 648 296 654H196Q114 648 106 566Z', '#F6F3EA') + L('M112 590Q246 604 380 590', '#2F5FA8', 6)
    far = ''.join(P(f'M{x} 420Q{x + w / 2} {420 - h} {x + w} 420Z', '#8E8A3E', 'opacity=".5"') for x, w, h in [(q.randint(-60, 1160), q.randint(50, 130), q.randint(20, 60)) for _ in range(22)])
    return ('<svg viewBox="0 0 1200 800" preserveAspectRatio="xMidYMax slice" role="img" aria-label="A glass jar on a plank table, a little over half full of bright red seeds; beside it a bowl of chewed rinds"><defs><linearGradient id="bdusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#EEF0CF"/><stop offset=".42" stop-color="#F7D58A"/><stop offset=".56" stop-color="#EE9A4A"/></linearGradient><clipPath id="brind"><path d="M0 0H160V150Q130 120 104 156T50 150T0 160Z"/></clipPath></defs>'
            + R(-400, 0, 2000, 800, 'url(#bdusk)') + C(604, 400, 66, '#FFF0B8') + far + R(-400, 418, 2000, 200, '#7A6A32') + ''.join(L(f'M{600 + x} 620L{600 + x * .2:.0f} 420', '#5E5226', 8) for x in range(-1400, 1500, 170)) + R(-400, 606, 2000, 200, '#7A4F2C') + R(-400, 606, 2000, 10, '#B98046') + L('M-400 676H1600M-400 742H1600', '#5B3A1E', 4) + ''.join(L(f'M{x} {y}q60 -8 130 0', '#93643A', 3) for x, y in ((60, 646), (420, 712), (820, 660), (980, 724), (240, 776))) + E(620, 636, 190, 14, '#3A2210', 'opacity=".45"') + E(250, 656, 130, 10, '#3A2210', 'opacity=".45"') + rind + bowl + glass + seeds + shine + lid + '</svg>')

def cover():
    u = lambda s: re.sub(r'href="#b', 'href="#cb', s); lv = ''.join(use('bl', x, y, z, t, f) for x, y, z, t, f in ((292, 226, .8, 200, LG[0]), (236, 204, .62, 160, LG[2]), (180, 214, .5, 210, LG[1]), (20, 232, .7, 150, LG[3]), (74, 210, .5, 190, LG[4]), (128, 206, .42, 170, LG[0])))
    red = ''.join(G(f'translate({x} {y}) rotate({t}) scale({z})', seed()) for x, y, t, z in ((116, 296, 20, .74), (96, 330, -30, .8), (128, 352, 60, .7), (88, 372, 10, .84)))
    return (f'<svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMid slice"><defs><g id="cbl">{leaf()}</g><g id="cbf">{flower()}</g></defs>' + R(0, 0, 300, 400, '#DCE3B4') + G('translate(0 172) scale(.62)', pole(-20, 520, 60, 15)) + G('translate(150 206) rotate(-3) scale(.78)', gourd()) + G('translate(16 216) rotate(4) scale(.5)', gourd(RIPE, 7)) + u(lv) + u(use('bf', 206, 226, .7)) + red + '</svg>')

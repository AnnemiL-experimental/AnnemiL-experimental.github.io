"""June 2024, 美国秦岭: the whole drive, as painted strips that road.js lays along the page.
Everything is drawn to one height, 900, with the road's surface at 700."""
import math, os, random
from sep25 import P, L, R, C, E, G
TAU = math.tau
W = 2000

def wave(seed, amp, ks=(1, 2, 3, 5, 8)):
    rnd = random.Random(seed); ws = [(rnd.uniform(.7, 1.3) / k ** .95, k, rnd.uniform(0, TAU)) for k in ks]; n = sum(a for a, _, _ in ws)
    return lambda x: amp * sum(a * math.sin(x / W * TAU * k + f) for a, k, f in ws) / n * 1.5

def wood(top, foot, size, tones, seed, x0=0, x1=W, wrap=True, lit='#FFFFFF22'):
    """A slope of trees, back to front; the folds of the hill choose the green."""
    rnd = random.Random(seed); fold = wave(seed + 9, 1, (2, 5, 9)); out = []; rows = int((foot - min(top(x) for x in range(x0, x1, 40))) / (size * .8)) + 1
    for j in range(rows):
        by = [[] for _ in tones]; hi = []; x = x0 - rnd.random() * size
        while x < x1:
            y = top(x) + j * size * .8 + rnd.uniform(-.3, .3) * size
            if y < foot + size:
                r = size * rnd.uniform(.7, 1.12); t = (fold(x + (y - top(x)) * 1.3) + 1) / 2 + rnd.uniform(-.22, .22) - j / rows * .12
                d = lambda q: f'M{q - r:.0f} {y:.0f}a{r:.0f} {r * 1.1:.0f} 0 0 1 {2 * r:.0f} 0v{r:.0f}h{-2 * r:.0f}Z'
                k = max(0, min(len(tones) - 1, int(t * len(tones))))
                for q in ((x, x + W, x - W) if wrap else (x,)):
                    if x0 - r < q < x1 + r:
                        by[k].append(d(q))
                        if k >= len(tones) - 2 and size > 9: hi.append(f'M{q - r * .62:.0f} {y - r * .35:.0f}a{r * .7:.0f} {r * .7:.0f} 0 0 1 {r * .72:.0f} {-r * .5:.0f}')
            x += size * rnd.uniform(1.05, 1.5)
        out += [P(''.join(a), t) for a, t in zip(by, tones) if a]
        if hi: out.append(L(''.join(hi), lit, size * .16))
    return ''.join(out)
def hill(top, foot=900, x0=0, x1=W): return f'M{x0} {foot}' + ''.join(f'L{x} {top(x):.0f}' for x in range(x0, x1 + 10, 10)) + f'L{x1} {foot}Z'
def svg(w, h, body, y=0): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {y} {w} {h}" width="{w}" height="{h}">{body}</svg>'
def mist(i, y, h, c='#EAF1EA', w=W): return f'<linearGradient id="m{i}" x2="0" y2="1"><stop offset="0" stop-color="{c}" stop-opacity="0"/><stop offset="1" stop-color="{c}" stop-opacity=".85"/></linearGradient>' + R(0, y, w, h, f'url(#m{i})')

def peak(ax, ay, wl, wr, foot, size, tones, seed, cliff=0, rockc=('#D3CFC0', '#B5B1A2', '#949286', '#747A70')):
    """One steep Qinling mountain: spurs and gullies running down from the summit, pines on them, bare granite where nothing can hold."""
    rnd = random.Random(seed); ph, ph2 = rnd.uniform(0, TAU), rnd.uniform(0, TAU); jag = [(rnd.uniform(.4, 1), rnd.uniform(.018, .07), rnd.uniform(0, TAU)) for _ in range(5)]
    def top(x):
        q = abs(x - ax) / (wl if x < ax else wr); n = sum(a * abs(math.sin(x * k + f)) for a, k, f in jag) / 3
        return ay + (foot - ay) * min(1.05, .82 * q ** 1.12 + .18 * q ** 3) - 46 * n * min(1, q * 7) * (1 - min(1, q)) ** .6
    def spur(x, y):   # +1 on a sunlit spur, -1 in a gully
        u = (x - ax) / (y - ay + 46); return .62 * math.sin(u * 8.5 + ph + math.sin(y / 47 + ph2) * .55) + .3 * math.sin(u * 21 + ph2) + (.3 if x < ax + 24 * math.sin(y / 60 + ph) else -.3)
    x0, x1 = int(ax - wl), int(ax + wr); s = P(f'M{x0} {foot}' + ''.join(f'L{x} {top(x):.0f}' for x in range(x0, x1 + 1, 6)) + f'L{x1} {foot}Z', tones[1])
    for j in range(int((foot - ay) / (size * 1.15)) + 1):
        by = [[] for _ in tones]; y = ay + j * size * 1.15; x = x0 + rnd.random() * size
        while x < x1:
            yy = y + rnd.uniform(-.4, .4) * size; t = top(x)
            if t + 1 < yy < foot + size * .5:
                h = size * rnd.uniform(1.5, 2.5); w = size * rnd.uniform(.55, .8); v = (spur(x, yy) + 1.15) / 2.3 + rnd.uniform(-.14, .14)
                by[max(0, min(len(tones) - 1, int(v * len(tones))))].append(f'M{x - w:.0f} {yy:.0f}l{w:.1f} {-h:.0f}l{w:.1f} {h:.0f}Z')
            x += size * rnd.uniform(.85, 1.25)
        s += ''.join(P(''.join(a), t) for a, t in zip(by, tones) if a)
    if cliff:   # one bare face, seamed from top to bottom; the forest closes in round its foot
        x = cx = ax - cliff * .62; cy = top(ax) + 22; low = []; hi = []
        while x < cx + cliff:
            w = rnd.uniform(5, 13) * cliff / 90; q = (x - cx) / cliff; arch = math.sin(max(.05, min(.97, q)) * math.pi) ** .6; a = max(top(x), top(x + w)) + 5 + (1 - arch) * 52 + rnd.uniform(0, 14); z = a + cliff * .74 * arch * rnd.uniform(.86, 1.08)
            k = (0 if q < .3 else 1 if q < .62 else 2) + rnd.choice((0, 0, 1)); mid = a + (z - a) * rnd.uniform(.3, .65); o = rnd.uniform(-3, 3)
            s += P(f'M{x:.0f} {a:.0f}L{x + w + 1:.0f} {a + rnd.uniform(-5, 5):.0f}L{x + w + 1 + o:.0f} {mid:.0f}L{x + w + 1:.0f} {z:.0f}H{x:.0f}L{x + o:.0f} {mid - 6:.0f}Z', rockc[min(3, k)]) + (P(f'M{x + o:.0f} {mid - 6:.0f}L{x + w + 1 + o:.0f} {mid:.0f}L{x + w + 1:.0f} {z:.0f}H{x:.0f}Z', rockc[min(3, k + 1)], 'opacity=".55"') if rnd.random() < .5 else '')
            low.append((x, z, w)); hi.append(f'M{x + w:.0f} {a + 6:.0f}l{o:.0f} {(z - a) * rnd.uniform(.4, .8):.0f}') if rnd.random() < .5 else None; x += w
        s += L(''.join(hi), rockc[3], 1.5); by = [[] for _ in tones[:4]]
        for row in (-1.1, .1, 1.4, 2.8):
            x = cx - size
            while x < cx + cliff + size * 2:
                z = min(low, key=lambda t: abs(t[0] + t[2] / 2 - x))[1] + row * size + rnd.uniform(-.7, .7) * size; h = size * rnd.uniform(1.7, 2.7); w = size * rnd.uniform(.6, .85); by[rnd.choice((0, 1, 1, 2, 2, 3))].append(f'M{x - w:.0f} {z:.0f}l{w:.1f} {-h:.0f}l{w:.1f} {h:.0f}Z'); x += size * rnd.uniform(.6, 1)
        for _ in range(int(cliff / 11)): x, _z, w = rnd.choice(low); y = _z - cliff * rnd.uniform(.1, .62); h = size * rnd.uniform(1.3, 2); by[rnd.choice((0, 1, 2))].append(f'M{x - size * .6:.0f} {y:.0f}l{size * .6:.1f} {-h:.0f}l{size * .6:.1f} {h:.0f}Z')
        s += ''.join(P(''.join(d), t) for d, t in zip(by, tones) if d)
    return s
def range_(peaks, foot, size, tones, seed, rockc=('#D3CFC0', '#B5B1A2', '#949286', '#747A70')):
    out = ''
    for i, (x, y, l, r, c) in enumerate(sorted(peaks, key=lambda p: p[1])):
        for q in (x, x - W, x + W):
            if q + r > 0 and q - l < W: out += peak(q, y, l, r, foot, size, tones, seed + i, c, rockc)
    return out
def clouds(seed, y, n, c='#F4F7F2', o=.8):
    """Cloud lying in the valleys: long flat banks with soft tops."""
    rnd = random.Random(seed); s = ''
    for _ in range(n):
        x, w, yy = rnd.uniform(0, W), rnd.uniform(260, 520), y + rnd.uniform(-26, 30); d = f'M0 0Q{w * .06:.0f} -13 {w * .17:.0f} -11Q{w * .24:.0f} -34 {w * .38:.0f} -25Q{w * .47:.0f} -44 {w * .6:.0f} -26Q{w * .72:.0f} -31 {w * .78:.0f} -12Q{w * .94:.0f} -13 {w:.0f} 0Q{w * .5:.0f} 13 0 0Z'
        for q in (x, x - W): s += G(f'translate({q:.0f} {yy:.0f})', P(d, c, f'opacity="{o * rnd.uniform(.6, 1):.2f}"'))
    return s

def h0():
    # the far ranges, one behind another: long shoulders, a lit side and a shaded side to every spur
    rnd = random.Random(8); s = ''
    for n, lo, hi, a, b_ in ((5, 150, 225, '#BCD0DA', '#B2C8D4'), (6, 232, 300, '#A5C0CC', '#99B7C4'), (7, 318, 380, '#8DAFBB', '#80A5B1')):
        for i in range(n):
            x, y, l, r = (i + rnd.uniform(.2, .8)) * W / n, rnd.uniform(lo, hi), rnd.uniform(330, 470), rnd.uniform(330, 470); us = [.04, .1, .17, .25, .34, .44, .55, .67, .8, 1]; ln = lambda: [(u, y + (650 - y) * (.75 * u ** 1.1 + .25 * u ** 3) - rnd.uniform(-4, 19) * (1 - u)) for u in us]; e, g_ = ln(), ln()
            for q in (x, x - W, x + W):
                s += P(f'M{q:.0f} {y:.0f}' + ''.join(f'L{q + u * r:.0f} {v:.0f}' for u, v in e) + ''.join(f'L{q - u * l:.0f} {v:.0f}' for u, v in reversed(g_)) + 'Z', a) + P(f'M{q:.0f} {y:.0f}L{q + e[2][0] * r:.0f} {e[2][1]:.0f}L{q + e[2][0] * r + 40:.0f} 650H{q + 46:.0f}L{q + 26:.0f} {y + 150:.0f}L{q + 34:.0f} {y + 84:.0f}L{q + 4:.0f} {y + 40:.0f}Z', b_)
                for m in (4, 6): u, v = e[m]; s += P(f'M{q + u * r:.0f} {v:.0f}L{q + e[m + 1][0] * r:.0f} {e[m + 1][1]:.0f}L{q + e[m + 1][0] * r + 30:.0f} 650H{q + u * r + 8:.0f}L{q + u * r + 22:.0f} {v + 60:.0f}Z', b_); u, v = g_[m]; s += P(f'M{q - u * l:.0f} {v:.0f}L{q - g_[m - 2][0] * l:.0f} {g_[m - 2][1]:.0f}L{q - g_[m - 2][0] * l + 20:.0f} 650H{q - u * l + 26:.0f}L{q - u * l + 30:.0f} {v + 70:.0f}Z', b_)
        s += mist(f'z{n}', hi + 40, 190, '#DCE8E8')
    return s + P(f'M0 600H{W}V700H0Z', '#DCE8E8', 'opacity=".85"')
def h1():
    pk = ((120, 312, 430, 390, 0), (430, 392, 330, 350, 62), (760, 272, 440, 430, 104), (1120, 398, 340, 360, 0), (1420, 330, 400, 380, 0), (1720, 262, 440, 420, 116))
    return range_(pk, 660, 7.5, ('#3F7376', '#4D8481', '#5E958D', '#73A699', '#8DB9A8'), 200, ('#CDD5CF', '#B6C2BD', '#9BADA9', '#84999A')) + mist(1, 510, 150, '#E3ECE8') + clouds(3, 470, 10)
def h2():
    pk = ((90, 496, 370, 350, 0), (400, 398, 420, 400, 124), (780, 520, 340, 350, 0), (1090, 446, 390, 380, 0), (1500, 366, 440, 420, 146), (1830, 508, 340, 370, 0))
    return range_(pk, 760, 10, ('#1D4B40', '#27594A', '#346B53', '#47805C', '#629868'), 300) + mist(2, 640, 120, '#DCE8E0') + clouds(6, 668, 6, '#EEF4EE', .7)
def h3():
    f = wave(47, 44); return P(hill(lambda x: 668 + f(x)), '#1F5440') + wood(lambda x: 668 + f(x), 890, 18, ('#1C4A3A', '#235843', '#2E6A4C', '#3C7B53', '#548F5C'), 7)

def bank():
    """The road on solid ground: guard rail, asphalt, a verge of grass."""
    rnd = random.Random(4); s = P(f'M0 748H{W}V900H0Z', '#4E7F47') + wood(lambda x: 792 + wave(60, 9)(x), 900, 22, ('#1E4A33', '#28593A', '#356B41', '#437A47'), 8)
    s += L(''.join(f'M{x} {rnd.uniform(768, 790):.0f}l{rnd.uniform(-4, 4):.0f} -{rnd.uniform(8, 17):.0f}' for x in range(4, W, 9)), '#7FA85B', 2.4)
    return s + deck()
def deck():
    s = R(0, 700, W, 50, '#4A4F54') + R(0, 700, W, 3, '#6A7076') + R(0, 746, W, 9, '#B9BDB8') + R(0, 755, W, 4, '#8D928E') + R(0, 709, W, 2.6, '#E9E6DC')
    s += ''.join(R(x, 725, 60, 3.6, '#F2C541') for x in range(20, W, 125))
    return s + ''.join(R(x, 684, 5, 18, '#8F979A') for x in range(25, W, 50)) + R(0, 682, W, 9, '#C3C9CA') + R(0, 686, W, 2, '#969EA1')
def bridge():
    """Piers so tall their feet stand in the mist."""
    s = R(0, 755, W, 17, '#A9ADA6') + R(0, 770, W, 3, '#81867F')
    for x in range(125, W, 250): s += P(f'M{x - 32} 772H{x + 32}L{x + 21} 794H{x - 21}Z', '#9EA39B') + R(x - 21, 790, 17, 110, '#B7BBB2') + R(x + 4, 790, 17, 110, '#A4A99F') + R(x - 21, 850, 42, 9, '#989D94')
    return s + deck()
def butt():
    """Where the ground falls away and a bridge begins."""
    top = lambda x: 752 + 170 * (max(0, x) / 260) ** 1.3
    return P('M0 755H196V776L150 800H0Z', '#8F948C') + P(hill(lambda x: top(x) + 10, 900, 0, 260), '#28593A') + wood(lambda x: top(x) + 34, 900, 20, ('#1E4A33', '#28593A', '#356B41', '#437A47'), 11, 0, 250, False)
def viaduct():
    """The same sort of bridge, seen far off across a valley, with lorries on it."""
    s = P('M0 178Q700 150 1400 190V199Q700 160 0 188Z', '#D3D8D0') + P('M0 188Q700 160 1400 199V203Q700 165 0 192Z', '#8FA29A')
    for i in range(1, 12): x = i * 117; y = 188 - 28 * math.sin(i / 12 * math.pi) + 3; s += P(f'M{x - 6} {y:.0f}h12l3 {470 - y:.0f}h-18Z', '#C2C9C0') + P(f'M{x + 1} {y:.0f}h5l3 {470 - y:.0f}h-7Z', '#9FAEA5')
    for x, c, w in ((210, '#E4E0D2', 34), (470, '#B9503E', 30), (830, '#EDEBE2', 14), (1010, '#4F7D9B', 32)): y = 178 - 24 * math.sin(x / 1400 * math.pi); s += R(x, y - 13, w, 12, c, 1.5) + R(x + w + 1, y - 9, 7, 8, '#43545A', 1.5)
    return s

STONE = ('#7D7362', '#6B6254', '#877B67', '#5E564B', '#746A5A')
def bed(seed, amp):
    rnd = random.Random(seed); ws = [(rnd.uniform(-1.3, 1.3) / k, k) for k in (2, 4, 6)]; return lambda x: amp * sum(a * math.cos(x / W * TAU * k) for a, k in ws)
def rock(x0, x1, seed=2):
    s = R(x0, 0, x1 - x0, 900, STONE[1]); y = 0; i = 0; rnd = random.Random(seed)
    while y < 900:
        h = rnd.uniform(44, 96); f, a = bed(100 + i, 30), y; s += P(f'M{x0} 900' + ''.join(f'L{x} {a + f(x):.0f}' for x in range(x0, x1 + 20, 20)) + f'L{x1} 900Z', STONE[i % 5]) + L('M' + 'L'.join(f'{x} {a + f(x) + 6:.0f}' for x in range(x0, x1 + 20, 20)), '#FFFFFF14', 3); y += h; i += 1
    for _ in range(int((x1 - x0) / 9)):
        x, y, q = rnd.uniform(x0, x1), rnd.uniform(0, 900), rnd.uniform(3, 11); s += P(f'M{x - q:.0f} {y:.0f}l{q * .7:.0f} {-q * .7:.0f}l{q:.0f} {q * .3:.0f}l{q * .1:.0f} {q * .7:.0f}l{-q * 1.3:.0f} {q * .3:.0f}Z', rnd.choice(('#968A75', '#544D43', '#8A7F6B')))
    return s
def tube(x0, x1): return R(x0, 566, x1 - x0, 200, '#3D3A36') + R(x0, 578, x1 - x0, 176, '#C9A56A') + R(x0, 578, x1 - x0, 34, '#8E7449') + R(x0, 640, x1 - x0, 62, '#E2C48C') + R(x0, 640, x1 - x0, 3, '#A98B57') + ''.join(R(x, 578, 3, 122, '#A98B5766') for x in range(x0, x1, 100))
def lamps(x0, x1): return ''.join(R(x, 588, 44, 6, '#FFF3C4', 3) + P(f'M{x - 4} 594H{x + 48}L{x + 120} 700H{x - 76}Z', '#FFD98A44') for x in range(x0 + 78, x1, 200))
def dig(): return rock(0, W) + tube(0, W)
ROADT = R(0, 700, W, 54, '#45433F') + R(0, 709, W, 2.6, '#E9E6DC') + R(0, 754, W, 14, '#8B8A80')
def mouth():
    """The side of the mountain, cut open, with the tunnel's mouth in it. Mirrored for the way out."""
    side = lambda x: 700 - 760 * max(0, (x - 120) / 780) ** .72 if x > 120 else 700
    cut = 'M190 900V640' + ''.join(f'L{x} {side(x) + 26:.0f}' for x in range(230, 905, 15)) + 'V900Z'
    s = f'<clipPath id="cut"><path d="{cut}"/></clipPath>' + G('', rock(100, 900), tube(200, 900)).replace('<g>', '<g clip-path="url(#cut)">', 1)
    rnd = random.Random(3); trees = ''
    for x in range(128, 900, 13):
        y, q = side(x) + 14, rnd.uniform(17, 27); trees += C(x, round(y + rnd.uniform(-4, 9)), round(q), rnd.choice(('#235843', '#2E6A4C', '#3C7B53', '#1C4A3A'))) + L(f'M{x - q * .6:.0f} {y - q * .3:.0f}a{q * .7:.0f} {q * .7:.0f} 0 0 1 {q * .7:.0f} {-q * .5:.0f}', '#FFFFFF22', 3)
    return s + trees + P('M150 900V592Q150 540 204 540H262V900Z', '#A8A79C') + P('M166 900V610Q166 566 206 566H262V900Z', '#C2C0B2') + P('M186 760V628Q186 582 224 582H262V760Z', '#C9A56A') + L('M150 640H166M150 690H166M150 740H166', '#8B8A80', 2) + G('', ROADT).replace('<g>', '<clipPath id="rd"><rect x="186" y="560" width="800" height="340"/></clipPath><g clip-path="url(#rd)">', 1)

def panes(x, y, w, h, dx, dy, a, b_, rnd, on, lit, f):
    """Windows by day; the ones left on go into `on` for the lights."""
    d, k = '', x + dx * .5
    while k + a < x + w - 2:
        q = y + dy * .6
        while q + b_ < y + h:
            d += f'M{k:.0f} {q:.0f}h{a}v{b_}h-{a}Z'
            if rnd.random() < lit: on.setdefault(rnd.choice(('#FFD98A', '#FFE9B8', '#FFC468')), []).append(f'M{k:.0f} {q:.0f}h{a}v{b_}h-{a}Z')
            q += dy
        k += dx
    return P(d, f)
def cover_up(on, x, y, w):
    """A house in front hides the lights behind it."""
    for c in on: on[c] = [d for d in on[c] if not (x - 5 <= (q := [float(n) for n in d[1:d.index('h')].split()])[0] <= x + w and q[1] > y - 8)]
glow = lambda on: ''.join(P(''.join(d), c) for c, d in on.items())

def manhattan():
    rnd = random.Random(14); on = {}; s = ''; w = 3200
    # the one everybody knows, only as a stepped tower
    e = ''.join(R(1580 - a / 2, y, a, 720 - y, '#D8CDB8') + R(1580 + a * .2, y, a * .3, 720 - y, '#1D222B', 0, 'opacity=".16"') for a, y in ((190, 520), (140, 320), (112, 190), (70, 140), (36, 112))) + P('M1568 112L1577 40H1583L1592 112Z', '#BFC4C4') + L('M1580 40V-14', '#BFC4C4', 4)
    for a, y in ((136, 324), (108, 194)): e += panes(1580 - a / 2, y, a, 520 - y if a == 136 else 126, 15, 19, 6, 11, rnd, on, .4, '#8B8371')
    for row, (n, lo, hi, cols) in enumerate(((44, 190, 420, ('#B9BFC4', '#C7C3BC', '#A9B3BC')), (34, 170, 470, ('#C9B79A', '#A9A79F', '#BFA684', '#94A0A8')), (30, 110, 330, ('#9E6B52', '#D2BE98', '#7E8288', '#B58B68', '#5E646C')))):
        x = -30
        while x < w:
            bw = rnd.uniform(62, 128); q = min(1, x / 700 + .22, (w - x) / 700 + .12); bh = rnd.uniform(lo, hi) * q; y = 720 - bh; c = rnd.choice(cols); dark = '#1D222B'; cover_up(on, x, y, bw)
            s += R(round(x), round(y), round(bw), round(bh + 4), c) + R(round(x + bw * .72), round(y), round(bw * .28), round(bh + 4), dark, 0, 'opacity=".22"')
            if bh > 250 and rnd.random() < .6: t = bw * .56; s += R(round(x + bw * .22), round(y - 40), round(t), 42, c) + R(round(x + bw * .34), round(y - 66), round(t * .55), 28, c) + (L(f'M{x + bw * .5:.0f} {y - 66:.0f}v-46', c, 4) if rnd.random() < .5 else '')
            elif rnd.random() < .5: k = x + bw * rnd.uniform(.2, .6); s += L(f'M{k:.0f} {y:.0f}v-12M{k + 16:.0f} {y:.0f}v-12', '#5B4638', 2.4) + P(f'M{k - 4:.0f} {y - 11:.0f}v-20l12 -10l12 10v20Z', '#7A5A44')
            s += R(round(x), round(y), round(bw), 5, '#FFFFFF', 0, 'opacity=".25"') + panes(x, y, bw, bh, 13 + row * 3, 17 + row * 4, 5 + row * 2, 8 + row * 3, rnd, on, .32, '#3B4652' if row else '#7C8994')
            x += bw + rnd.choice((0, 0, 3, 14))
    cover_up(on, -99, 668, 9999); return e + s, glow(on)

def jam():
    """The two in front of them in the photograph, and the cabs."""
    def car(c, k, tail=1):
        body = {'coupe': 'M8 58Q4 40 26 36L62 31Q88 9 122 9Q158 9 178 32L214 38Q234 42 232 60L228 66H12Z', 'hatch': 'M10 60L12 34L30 12Q34 7 44 7H112Q128 8 144 30L178 36Q190 40 190 60L186 66H14Z', 'cab': 'M8 60Q6 38 24 36L48 33L70 12Q74 8 84 8H134Q146 8 156 18L172 34L204 39Q216 42 215 60L212 66H12Z'}[k]
        glass = {'coupe': 'M74 31Q94 15 118 15V32ZM125 15Q152 15 168 32H125Z', 'hatch': 'M28 32L40 14H72V32ZM79 14H110Q122 16 134 32H79Z', 'cab': 'M58 33L76 15H100V33ZM107 15H134Q144 16 160 34H107Z'}[k]; far = {'coupe': 186, 'hatch': 148, 'cab': 170}[k]
        s = E(118, 82, 112, 6, '#00000044') + P(body, c) + P(glass, '#26323B') + ''.join(C(x, 66, 16, '#17191B') + C(x, 66, 8, '#9AA1A4') for x in (50, far)) + R(5, 42, 13, 9, '#D3302B', 2)
        return s + (R(96, 0, 26, 9, '#F7F2DE', 2) + L('M100 48H142', '#17191B', 5, 'stroke-dasharray="6 7"') if k == 'cab' else '')
    row = [('#EEF0EE', 'coupe'), ('#1F2327', 'hatch'), ('#F2B824', 'cab'), ('#7C868C', 'hatch'), ('#F2B824', 'cab'), ('#A33A2E', 'hatch'), ('#2F4A63', 'coupe'), ('#F2B824', 'cab')]
    s = lights = ''; x = 0
    for c, k in row: s += G(f'translate({x} 0)', car(c, k)); lights += G(f'translate({x} 0)', C(10, 46, 26, '#FF3B2E55') + R(4, 41, 15, 11, '#FF7A66', 2)); x += {'coupe': 252, 'hatch': 212, 'cab': 236}[k]
    return s, lights

def yale():
    """Brown stone, battlements, one very tall tower, elms."""
    rnd = random.Random(5); on = {}; st, dk, lt = '#B49A7C', '#8C745C', '#CBB495'; s = ''
    def hall(x, w, h, roof=1):
        y = 720 - h; o = (P(f'M{x - 6} {y}L{x + 24} {y - 52}H{x + w - 24}L{x + w + 6} {y}Z', '#5B6468') if roof else ''.join(R(x + i, y - 13, 13, 14, st) for i in range(0, w - 8, 24))) + R(x, y, w, h, st) + R(x, y, w, 6, lt)
        for i in range(x + 20, x + w - 24, 46):
            for j in range(int(y) + 24, 622, 62): d = f'M{i} {j + 36}V{j + 10}Q{i + 1} {j} {i + 10} {j - 4}Q{i + 19} {j} {i + 20} {j + 10}V{j + 36}Z'; o += P(d, '#42484C') + L(f'M{i + 10} {j - 2}V{j + 36}M{i} {j + 17}H{i + 20}', lt, 1.6); (on.setdefault('#FFD98A', []).append(d) if rnd.random() < .45 else 0)
        for i in range(x + 40, x + w - 30, 150): o += R(i, y - 78, 16, 44, dk) if roof else ''
        return o
    s += hall(120, 420, 170) + hall(560, 300, 230, 0) + hall(1180, 460, 180) + hall(1660, 300, 140)
    x = 1010; s += R(x - 74, 330, 148, 390, st) + R(x + 26, 330, 48, 390, dk, 0, 'opacity=".5"') + ''.join(R(x + i, 300, 14, 420, lt) for i in (-80, 66))
    for i in (-38, 14): d = f'M{x + i} 520V400Q{x + i + 12} 366 {x + i + 24} 400V520Z'; s += P(d, '#42484C') + L(f'M{x + i + 12} 384V520M{x + i} 440H{x + i + 24}M{x + i} 480H{x + i + 24}', lt, 2); on.setdefault('#FFE9B8', []).append(d)
    s += P(f'M{x - 80} 304l8 -44l8 44ZM{x + 64} 304l8 -44l8 44Z', lt) + P(f'M{x - 56} 330V214L{x - 40} 176H{x + 40}L{x + 56} 214V330Z', st) + P(f'M{x - 22} 320V236Q{x} 196 {x + 22} 236V320Z', '#42484C') + ''.join(P(f'M{x + i - 6} {y}l6 -40l6 40Z', lt) for i, y in ((-50, 214), (50, 214), (-26, 178), (0, 172), (26, 178))) + R(x - 34, 172, 68, 12, lt)
    clock = C(x, 356, 17, '#F0E6CE') + L(f'M{x} 356V345M{x} 356L{x + 8} 360', '#42484C', 2.6); s += clock
    elms = wood(lambda q: 672 + 16 * math.sin(q / 90), 730, 25, ('#2C5B3F', '#386B45', '#4A7F4C', '#5F9355'), 12, 0, 2100, False); return s + elms, glow(on)

def pittsburgh():
    """Houses stacked up a hill, stairs, an incline, yellow bridges, towers behind: the American Chongqing."""
    rnd = random.Random(33); on = {}; w = 3600; s = lights = ''
    for i, (x, bw, bh, c) in enumerate(((1560, 120, 390, '#6F7C88'), (1700, 96, 500, '#87929B'), (1810, 140, 590, '#4B4A4E'), (1964, 110, 430, '#8A7B6C'), (2086, 150, 480, '#7E97A5'), (2250, 104, 360, '#97877A'), (2366, 128, 420, '#5F6D79'), (1450, 100, 280, '#8A7B6C'), (2506, 110, 300, '#77848E'))):
        y = 720 - bh; s += R(x, y, bw, bh, c) + R(x + bw * .66, y, bw * .34, bh, '#000000', 0, 'opacity=".18"')
        if i == 4:   # the glass one with a crown of spires
            for j in range(5): s += P(f'M{x + j * 30} {y}l15 -{52 + 34 * (2 - abs(j - 2))}l15 {52 + 34 * (2 - abs(j - 2))}Z', '#9DB4C0' if j % 2 else '#7E97A5')
        s += panes(x, y, bw, bh - 100, 14, 18, 8, 10, rnd, on, .42, '#2E3943')
    # the hill, and the houses standing on each other's shoulders
    def slope(x): return 720 - 440 * math.exp(-((x - 760) / 520) ** 2) - 60 * math.exp(-((x - 250) / 200) ** 2)
    s += P(hill(slope, 760, 0, 2100), '#2C5540') + wood(slope, 730, 15, ('#234A38', '#2C5A41', '#38694A', '#477A50'), 40, 0, 1950, False)
    ps = []
    for j in range(9):
        for x in range(130 + (j % 2) * 34, 1560, 72):
            y = slope(x + 26) + 34 + j * 46 + rnd.uniform(-7, 7)
            if y < 690 and rnd.random() < .86 and abs(x - (905 + (y - 330) * .62)) > 46: ps.append((y, x + rnd.uniform(-8, 8)))
    for y, x in sorted(ps):
        a, h = rnd.randint(40, 58), rnd.randint(34, 62); c = rnd.choice(('#A5553F', '#C98B5C', '#E3D3B2', '#8D9C8E', '#B86B4A', '#D9B77E', '#7E8FA0', '#EDE4D0')); y -= h; cover_up(on, x, y, a)
        s += L(f'M{x + 5:.0f} {y + h:.0f}v17M{x + a - 5:.0f} {y + h:.0f}v17', '#4A3A30', 3) + R(round(x), round(y), a, h, c) + R(round(x + a * .7), round(y), round(a * .3), h, '#000000', 0, 'opacity=".15"') + P(f'M{x - 5:.0f} {y + 1:.0f}L{x + a / 2:.0f} {y - 19:.0f}L{x + a + 5:.0f} {y + 1:.0f}Z', rnd.choice(('#5B4A44', '#6E3F34', '#4A5358'))) + panes(x, y, a, h, 17, 21, 9, 11, rnd, on, .74, '#39434A')
    ix = lambda y: 905 + (y - 330) * .62
    s += L(f'M{ix(716):.0f} 716L{ix(330):.0f} 330', '#2B211C', 17) + L(f'M{ix(716) - 5:.0f} 716L{ix(330) - 5:.0f} 330M{ix(716) + 5:.0f} 716L{ix(330) + 5:.0f} 330', '#CDBB9C', 2.4) + R(ix(330) - 30, 292, 60, 42, '#B5432F') + P(f'M{ix(330) - 38:.0f} 294h76l-16 -22h-44Z', '#5A2A22')
    # river, and the yellow bridges over it
    s += P('M1330 736L1480 622H3600V736Z', '#4F7F8E') + L(''.join(f'M{rnd.uniform(1520, 3500):.0f} {rnd.uniform(630, 676):.0f}h{rnd.uniform(18, 70):.0f}' for _ in range(90)), '#8FB6BD', 2)
    for x, q in ((1720, 1), (2260, 1), (2800, 1)):
        y = 604; s += L(f'M{x} {y}Q{x + 240} {y - 190} {x + 480} {y}', '#E8B021', 13) + L(f'M{x} {y - 4}Q{x + 240} {y - 158} {x + 480} {y - 4}', '#C48F14', 5) + ''.join(L(f'M{x + i} {y}V{y - 4 * 95 * (i / 480) * (1 - i / 480):.0f}', '#E8B021', 3) for i in range(40, 480, 40)) + R(x - 30, y - 5, 540, 13, '#D9A21C') + R(x - 12, y, 24, 84, '#9A968A') + R(x + 468, y, 24, 84, '#9A968A')
        lights += L(f'M{x} {y}Q{x + 240} {y - 190} {x + 480} {y}', '#F5C042', 11, 'opacity=".5"') + R(x - 30, y - 5, 540, 9, '#F5C042', 0, 'opacity=".32"')
        lights += ''.join(C(x + i, round(y - 4 * 95 * (i / 480) * (1 - i / 480)), 3.4, '#FFF0B0') for i in range(0, 481, 24)) + ''.join(R(x + i, 632, 5, rnd.randint(14, 40), '#FFD98A77') for i in range(0, 480, 24))
    s += wood(lambda q: 696 + 6 * math.sin(q / 70), 740, 17, ('#1E4634', '#27563C', '#336543'), 44, 0, w, False)
    f = wave(70, 40, (1, 2, 3)); s += P(hill(lambda x: 720 - 170 * max(0, min(1, (x - 3180) / 260)) * max(0, min(1, (3600 - x) / 300)), 760, 3170, 3600), '#2C5540') + wood(lambda x: 716 - 170 * max(0, min(1, (x - 3180) / 260)) * max(0, min(1, (3600 - x) / 300)), 740, 16, ('#234A38', '#2C5A41', '#38694A'), 41, 3180, 3600, False)
    return s, glow(on) + lights + ''.join(C(round(ix(y)) + 14, y, 2.6, '#FFE9B8') for y in range(350, 716, 22))
def incline(): return P('M-17 -15H17V12H-17Z', '#D9442F') + R(-13, -11, 26, 11, '#FFE9B0') + R(-17, 9, 34, 5, '#7A2318')

def home():
    """Half past three in the morning, the last house with its porch light on."""
    s = E(480, 703, 470, 11, '#3F7141') + wood(lambda x: 520 + 40 * math.sin(x / 80), 668, 24, ('#1E4634', '#27563C', '#336543', '#45794C'), 9, 640, 900, False)
    s += R(210, 520, 330, 182, '#EFEBDD') + ''.join(R(210, y, 330, 1.6, '#CFCAB8') for y in range(532, 700, 12)) + P('M190 524L300 416H450L560 524Z', '#4B5560') + R(466, 398, 30, 62, '#96513F') + P('M250 524L322 452L394 524Z', '#EFEBDD') + P('M240 528L322 446L404 528L396 534L322 460L248 534Z', '#3B444D')
    s += R(180, 606, 240, 10, '#4B5560') + ''.join(R(x, 614, 7, 88, '#FBF8EE') for x in (188, 262, 330, 404)) + R(176, 694, 250, 12, '#9C9484') + R(284, 624, 40, 72, '#7E3A2E') + C(317, 662, 2.6, '#E8C15A')
    win = [(212, 630, 40, 42), (346, 630, 44, 42), (452, 560, 46, 50), (452, 636, 46, 42), (304, 486, 36, 34)]; s += ''.join(R(x - 4, y - 4, w + 8, h + 8, '#FBF8EE') + R(x, y, w, h, '#33404A') + L(f'M{x + w / 2} {y}v{h}M{x} {y + h / 2}h{w}', '#FBF8EE', 2.4) for x, y, w, h in win)
    s += R(112, 650, 6, 54, '#7A5A3E') + P('M92 634Q92 622 104 622H136V652H92Z', '#44545E') + R(128, 612, 4, 16, '#C8412E') + R(128, 612, 13, 8, '#C8412E')
    lights = P('M304 486h36v34h-36ZM346 630h44v42h-44Z', '#FFD98A') + C(304, 613, 60, '#FFDB8A33') + C(304, 613, 26, '#FFE9B066') + C(304, 613, 6, '#FFF6D8') + P('M288 703L230 712H396L330 703Z', '#FFDB8A44')
    return s, lights

def car(): return ('<path d="M12 64Q8 42 32 39L70 34Q94 9 128 8H160Q186 9 210 35L240 41Q258 46 256 64L251 71H16Z" fill="#F1F2EE"/><path d="M16 58H256L251 71H16Z" fill="#CDD2D0"/><path d="M82 34Q102 15 128 14H140V35ZM147 14H160Q181 15 199 35H147Z" fill="#2A3A45"/><path d="M108 21L96 34H104L118 17ZM166 17L160 35H166L174 19Z" fill="#fff" opacity=".2"/><path d="M30 47H238" stroke="#fff" stroke-width="2"/><path d="M144 36V66M84 38Q80 56 88 68" stroke="#B4BBBA" stroke-width="1.6" fill="none"/><path d="M154 44h14M96 44h14" stroke="#A9B1B0" stroke-width="3" stroke-linecap="round"/><path d="M194 31l12 -4v9h-10Z" fill="#DDE1DE"/>'
    '<path d="M11 45H25V55H10Z" fill="#D3302B"/><path d="M240 46L256 50V58H243Z" fill="#FFE9A8"/>'
    + ''.join(f'<circle cx="{x}" cy="70" r="18" fill="#17191B"/><circle cx="{x}" cy="70" r="10" fill="#AEB5B6"/><path d="M{x - 9} 70h18M{x} 61v18" stroke="#6D7577" stroke-width="2.4"/>' for x in (64, 204)))

def write(root):
    d = os.path.join(root, 'assets/issues/road'); os.makedirs(d, exist_ok=True); out = {}
    for n, f in (('h0', h0), ('h1', h1), ('h2', h2), ('h3', h3), ('bank', bank), ('bridge', bridge), ('dig', lambda: dig() + ROADT), ('glow', lambda: lamps(0, W))): out[n] = svg(W, 900, f())
    out['butt'] = svg(280, 900, butt()); out['viaduct'] = svg(1400, 470, viaduct()); out['mouth'] = svg(900, 900, mouth()); out['car'] = svg(270, 92, car()); out['incline'] = svg(44, 40, G('translate(22 22)', incline()))
    for n, f, w, y, h in (('ny', manhattan, 3200, -20, 760), ('jam', jam, 1880, -4, 96), ('yale', yale, 2100, 100, 640), ('pit', pittsburgh, 3600, 40, 720), ('home', home, 960, 380, 360)): a, l_ = f(); out[n] = svg(w, h, a, y); out[n + '-lit'] = svg(w, h, l_, y)
    crop = lambda name, dx: G(f'translate({dx} 0)', *([globals()[name]()]))
    cover = f'<svg xmlns="http://www.w3.org/2000/svg" width="1012" height="1350" viewBox="1190 60 675 900" preserveAspectRatio="xMidYMax slice"><linearGradient id="sky" x2="0" y2="1"><stop offset="0" stop-color="#A9CBDB"/><stop offset=".55" stop-color="#EEF0DE"/></linearGradient><path d="M1190 0H1870V980H1190Z" fill="url(#sky)"/>{h0()}{h1()}<g transform="translate(1110 316) scale(.62)">{viaduct()}</g>{h2()}{h3()}{bridge()}{mist('c', 800, 100)}<g transform="translate(1430 654) scale(.9)">{E(130, 88, 118, 6, "#000000", "opacity='.3'")}{car()}</g><path d="M1190 899H1870V980H1190Z" fill="#E4EDE4"/></svg>'
    for n, s in out.items():
        p = os.path.join(d, n + '.svg'); s = s.replace(' >', '>').replace(' />', '/>')
        if not os.path.exists(p) or open(p).read() != s: open(p, 'w').write(s)
    # the cover is the same drawing kept as a picture; delete cover.jpg to have it drawn again
    jpg = os.path.join(d, 'cover.jpg')
    if not os.path.exists(jpg):
        import subprocess, tempfile
        with tempfile.NamedTemporaryFile('w', suffix='.svg') as t: t.write(cover); t.flush(); subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '86', t.name, '--out', jpg], check=True, capture_output=True)

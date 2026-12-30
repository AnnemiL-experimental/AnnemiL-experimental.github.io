"""August 2021: beginning to build a nest. A magpie carries the small warm thing out of each post, one at a time."""
import math, random
from sep25 import P, L, R, C, E, G
WOOD = [('#4A3828', '#6B5239'), ('#5E4933', '#8A6C4B'), ('#765B3F', '#A88660'), ('#8C7150', '#BFA077'), ('#6A6153', '#968B78')]
def stick(q, x, y, n, a, dark=0):
    c, hi = q.choice(WOOD[:2] if dark else WOOD); w = q.uniform(3.4, 7); b = q.uniform(-.13, .13) * n; k = q.uniform(-.1, .2)
    s = L(f'M{-n / 2:.0f} 0Q{q.uniform(-.2, .2) * n:.0f} {b:.0f} {n / 2:.0f} {b * k:.0f}', c, f'{w:.1f}') + L(f'M{-n / 2 + 3:.0f} {-w * .24:.1f}Q{q.uniform(-.1, .1) * n:.0f} {b - w * .26:.0f} {n / 2 - 4:.0f} {b * k - w * .24:.1f}', hi, f'{w * .3:.1f}')
    if q.random() < .34: d = q.choice((-1, 1)); s += L(f'M{n * .2:.0f} {b * .7:.0f}l{q.uniform(14, 30):.0f} {d * q.uniform(8, 20):.0f}', c, f'{w * .55:.1f}')
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({a:.0f})">{s}</g>'
# ── what she brings; each about 80 across, centred on 0,0 ──
def leaf_(x, y, a, n, c, v): return G(f'translate({x} {y}) rotate({a})', P(f'M0 0Q{n * .4:.0f} {-n * .34:.0f} {n} 0Q{n * .4:.0f} {n * .34:.0f} 0 0Z', c), L(f'M2 0H{n * .85:.0f}', v, 1.3))
def pebble(): return P('M-26 6C-28 -12 -10 -20 6 -18C24 -16 32 -4 27 8C22 19 -22 20 -26 6Z', '#8E938F') + P('M-20 -2C-14 -14 4 -16 14 -12C2 -10 -10 -6 -20 -2Z', '#C2C7C2') + L('M-10 14Q4 4 24 3', '#E9ECE6', 2.4) + ''.join(C(x, y, 1.5, '#666B69') for x, y in ((0, -4), (10, 9), (-14, 7), (17, -3)))
def quilt():
    s = P('M-36 -26L-8 -31L20 -25L38 -28L34 2L38 27L8 23L-16 29L-38 24L-33 0Z', '#F1E6D2'); cs = ('#C5523F', '#E9C36B', '#6D93A8', '#F1E6D2', '#8FAE8B', '#C5523F')
    s += ''.join(P(f'M{x} {y}h20v15h-20Z', cs[i % 6]) for i, (x, y) in enumerate(((-32, -23), (-10, -24), (12, -22), (-31, -6), (-9, -7), (13, -5), (-33, 10), (-11, 9), (11, 8)))) + ''.join(C(x, y, 2.2, '#FFF7E6') for x, y in ((-26, -17), (-18, -13), (19, 13), (26, 18), (-3, -2), (5, 3)))
    return s + '<path d="M-34 -8Q0 -12 34 -7M-35 8Q0 6 34 7M-11 -27Q-8 0 -12 26M11 -26Q14 0 10 23" fill="none" stroke="#fff" stroke-width="1.5" stroke-dasharray="4 3.5"/>'
def vine(): return L('M-44 16C-30 -22 -10 20 6 -6S34 -20 44 4M6 -6Q14 -28 24 -20Q28 -12 20 -13', '#557A3D', 3.4) + ''.join(leaf_(*a) for a in ((-34, 0, -110, 20, '#7FA653', '#D3E3AE'), (-18, 2, 60, 22, '#5F8B42', '#B8D090'), (-2, 6, -70, 18, '#8DB45E', '#DDEBB9'), (16, -14, 50, 22, '#5F8B42', '#B8D090'), (34, -10, -60, 20, '#7FA653', '#D3E3AE'), (44, 4, 20, 18, '#8DB45E', '#DDEBB9')))
def mistletoe():
    s = L('M-40 20Q-22 12 -10 2M-10 2Q-2 -16 12 -26M-10 2Q12 4 26 14', '#7D8A45', 4)
    s += ''.join(leaf_(*a) for a in ((12, -26, -78, 30, '#93A456', '#CBD592'), (12, -26, -8, 32, '#A9B768', '#DCE3AC'), (26, 14, -26, 30, '#93A456', '#CBD592'), (26, 14, 48, 26, '#7F9148', '#BCC883'), (-22, 11, -120, 28, '#A9B768', '#DCE3AC'), (-22, 11, 80, 24, '#7F9148', '#BCC883')))
    return s + ''.join(C(x, y, 5.6, '#F6F4E6') + C(x - 1.7, y - 1.8, 1.7, '#fff') + C(x + .8, y + 1.5, .9, '#9A9B7C') for x, y in ((-9, -2), (-3, 5), (-14, 6), (12, -22), (25, 12)))
def straw(): return G('rotate(-24)', R(-46, -7, 92, 14, '#E8B54A', 3) + ''.join(P(f'M{x} -7h8l-6 14h-8Z', '#FFF5DC') for x in range(-38, 44, 17)) + E(46, 0, 3.6, 7, '#A97818') + E(46, 0, 1.8, 4.6, '#6E4B0C') + R(-46, -5, 92, 2.4, '#fff', 1, 'opacity=".5"'))
def flower(): return L('M-44 22Q-14 14 12 -10', '#8B7B4C', 3.2) + leaf_(-20, 14, 30, 24, '#A09660', '#D5CDA0') + leaf_(-10, 8, -100, 20, '#8F8553', '#C9C091') + ''.join(G(f'translate(20 -16) rotate({a})', P('M0 0Q-8 -14 -2 -27Q8 -24 6 -10Z', c)) for a, c in ((-150, '#A8706A'), (-104, '#C08A7E'), (-60, '#B47A72'), (-14, '#D2A192'), (30, '#B47A72'), (74, '#C08A7E'), (118, '#A8706A'), (160, '#D2A192'))) + C(20, -16, 7, '#7A5A34') + ''.join(C(20 + 4 * math.cos(i), -16 + 4 * math.sin(i), 1.3, '#D9B96E') for i in range(6))
def ribbon(): return P('M-46 -8C-26 -28 -10 14 10 -2S34 -26 47 -12L44 -1C32 -12 24 0 14 9C-8 24 -26 -10 -42 4Z', '#E3192F') + P('M-20 -8C-10 0 0 6 10 -2L14 9C2 17 -10 10 -20 0Z', '#A10F20') + L('M-42 -6Q-30 -14 -20 -7M18 -4Q30 -16 42 -10', '#FF7F87', 2.2)
def paper(): return G('rotate(-7)', P('M-34 -26H30L37 -18V28H-34Z', '#FBF6E8') + P('M30 -26V-18H37Z', '#D9CFB6') + '<text x="-27" y="-9" font-size="12" font-family="Songti SC,Noto Serif SC,serif" fill="#3A342B">兹证明</text>' + L('M-26 0H26M-26 8H14M-26 16H4', '#B9AF98', 2) + '<circle cx="21" cy="14" r="11" fill="none" stroke="#D2342B" stroke-width="2.4"/>' + P('M21 7L23 12H28L24 15L25.500 20L21 17L16.500 20L18 15L14 12H19Z', '#D2342B'))
def fur():
    q = random.Random(17); return ''.join(L(f'M{q.uniform(-9, 9):.0f} {q.uniform(8, 16):.0f}Q{x * .4:.0f} {q.uniform(-12, 2):.0f} {x:.0f} {-24 + abs(x) * .5 + q.uniform(-5, 7):.0f}', q.choice(('#D9A04E', '#EBC07A', '#C2853A', '#F6DCA6')), 3) for x in [q.uniform(-38, 38) for _ in range(46)])
def newleaf(): return P('M-44 20C-30 -8 10 -30 46 -18C30 4 -8 26 -44 20Z', '#4F8F4B') + P('M-44 20C-20 6 16 -10 46 -18C30 4 -8 26 -44 20Z', '#3B7440') + L('M-42 19C-16 4 16 -11 42 -17', '#A9D28E', 2) + L('M-22 -1C-6 -12 12 -18 28 -18', '#8CC47C', 3)
def ticket(): return G('rotate(6)', P('M-40 -23H40V-6A6 6 0 0 0 40 6V23H-40V6A6 6 0 0 0 -40 -6Z', '#CFE3EC') + R(-40, 15, 80, 8, '#7FB1C8') + '<path d="M20 -22V14" stroke="#7D98A5" stroke-width="1.500" stroke-dasharray="3 3"/>' + L('M-30 -10H-16M0 -10H14', '#2F4A58', 4) + L('M-12 -10H-4M-7 -13l3 3l-3 3', '#D2342B', 1.8) + L('M-30 1H8M-30 8H-6', '#7D98A5', 2) + ''.join(R(25 + (i % 4) * 3, -14 + (i // 4) * 3, 2.6, 2.6, '#2F4A58') for i in (0, 1, 3, 4, 6, 9, 10, 11, 12, 15)))
def gold(): return ''.join(L(d, c, w) for c, w in (('#B07A14', 4.4), ('#F6C945', 2.6), ('#FFF2B0', .9)) for d in ('M-52 2C-38 -22 -20 -24 -8 -8S14 14 24 -8S40 -30 54 -22', 'M-46 12C-30 -6 -16 -12 0 -2S30 10 46 -6', 'M-34 -16C-20 -30 2 -30 12 -18S34 0 50 -12')) + ''.join(P(f'M{x} {y - 9}Q{x} {y} {x + 9} {y}Q{x} {y} {x} {y + 9}Q{x} {y} {x - 9} {y}Q{x} {y} {x} {y - 9}Z', '#FFF7CF') for x, y in ((-22, -20), (32, -14)))
THINGS = [('t0801-0059', pebble, -40, 84, 8), ('t0801-0125', quilt, 72, 72, -14), ('t0802-2041', vine, -112, 58, 24), ('t0804-1242', mistletoe, 14, 46, 6), ('t0808-2141', straw, 142, 30, 4), ('t0809-2342', flower, -152, 4, -26), ('t0812-1735', ribbon, -62, 16, 10), ('t0816-0303', paper, 74, 6, 12), ('t0817-2132', fur, -16, -14, 0), ('t0822-0110', newleaf, -186, -46, -18), ('t0826-0329', ticket, -96, -40, -12), ('t0831-0141', gold, 34, -42, 6)]
K = len(THINGS)
def layers():
    """(what lies behind, [(sticks, thing, sticks over it)])"""
    q = random.Random(826); back = E(0, -38, 196, 40, '#2E2318') + ''.join(stick(q, 200 * math.cos(a) * q.uniform(.86, 1.02), -44 + 40 * math.sin(a) * q.uniform(.8, 1.2), q.uniform(80, 150), math.degrees(math.atan2(40 * math.cos(a), -200 * math.sin(a))) + q.uniform(-20, 20), 1) for a in [math.pi + math.pi * i / 30 for i in range(31)]) + ''.join(L(f'M{q.uniform(-150, 150):.0f} {q.uniform(-40, -20):.0f}q{q.uniform(-30, 30):.0f} -14 {q.uniform(-70, 70):.0f} {q.uniform(-8, 8):.0f}', q.choice(('#C9B27C', '#E0CD9C', '#A8925F')), 2.2) for _ in range(60))
    out = []
    for k in range(K):
        v = (k + .5) / K
        def some(n):
            r = ''
            for _ in range(n):
                t = q.uniform(-1, 1); w = 104 + 104 * v ** .7; r += stick(q, t * w, 112 - 152 * v + 16 * (1 - t * t) + q.uniform(-12, 12), q.uniform(80, 170), -t * 44 * (1 - v * .45) + q.uniform(-21, 21))
            return r
        _, f, x, y, a = THINGS[k]; first = some(24 if k else 30)
        out.append((first, G(f'translate({x} {y}) rotate({a}) scale(1.22)', f()), ''.join(stick(q, x + q.uniform(-34, 34), y + q.uniform(10, 26), q.uniform(70, 120), q.uniform(-24, 24)) for _ in range(2))))
    return back, out
def magpie(fly=0):
    """Facing left; the feet at 0,0."""
    ink, blue, green = '#15171C', '#24508F', '#1C4A4C'
    head = P('M-128 -92L-94 -106Q-88 -122 -68 -122Q-42 -120 -36 -96L-52 -66Q-84 -70 -94 -88Z', ink) + P('M-130 -91L-92 -99L-93 -88Q-112 -86 -130 -91Z', '#2B2E35') + L('M-128 -91Q-110 -92 -94 -93', '#6A707B', 1.4) + C(-76, -104, 4.6, '#3E2B1C') + C(-77.4, -105.4, 1.5, '#fff') + L('M-66 -114Q-52 -112 -46 -98', '#3F5F8E', 2.4, 'opacity=".7"')
    tail = P('M36 -72L200 -26Q208 -18 196 -14L30 -46Z', green) + P('M40 -68L200 -24L196 -19L34 -58Z', '#2F7A74') + L('M44 -56L180 -22', '#0E2527', 2) + P('M168 -36L200 -26Q208 -18 196 -14L166 -20Z', '#4A3A78', 'opacity=".7"')
    body = P('M-90 -86C-86 -106 -54 -112 -34 -104C-4 -98 32 -82 58 -62C44 -36 14 -20 -16 -20C-46 -22 -66 -42 -76 -64C-82 -72 -92 -76 -90 -86Z', ink) + P('M-74 -60C-62 -34 -42 -20 -14 -20C14 -21 40 -38 56 -60C24 -56 -14 -38 -74 -60Z', '#F7F6F0') + P('M-58 -44C-44 -26 -30 -20 -14 -20C14 -21 40 -38 56 -60C34 -44 -10 -28 -58 -44Z', '#CDD3D6')
    if fly:
        wing = lambda c, u: P('M-34 -90C-30 -130 0 -186 60 -214C76 -206 84 -190 80 -176C88 -164 84 -148 72 -140C72 -120 52 -92 18 -76Z', c) + ''.join(P(f'M{x} {y}L{x2} {y2}L{x2 + 9} {y2 + 10}L{x + 14} {y + 12}Z', u) for x, y, x2, y2 in ((-4, -122, 48, -194), (6, -112, 64, -178), (16, -102, 66, -158), (18, -92, 56, -136)))
        up = lambda c, *a: '<g transform="translate(0 -78)">' + G('', '<g transform="translate(0 78)">' + ''.join(a) + '</g>', c=c) + '</g>'
        return up('far10b', wing('#22262E', '#AEB7BD')) + tail + body + head + up('nearb10', wing(ink, '#F7F6F0'), L('M-26 -96C-18 -130 6 -170 56 -204', '#3F6FB5', 4))
    wing = P('M-42 -98C-12 -104 40 -82 104 -44C60 -36 8 -40 -20 -58C-36 -68 -48 -84 -42 -98Z', blue) + P('M-42 -98C-12 -104 40 -82 104 -44C60 -62 10 -78 -40 -84Z', '#3B78C4') + P('M-42 -99C-20 -106 10 -96 26 -84C6 -74 -20 -72 -36 -80Z', '#F7F6F0') + L('M2 -72Q46 -62 88 -46M-6 -62Q36 -50 74 -44', '#132C52', 2)
    return L('M-18 -22L-20 -2M4 -22L4 -2M-20 -2l-13 2M-20 -2l10 3M4 -2l-13 2M4 -2l11 3', '#2B2E35', 4) + G('', tail, c='tailb') + body + wing + G('', head, c='headb')
# ── the tree ──
def limb(q, pts, seed=0):
    """A pale poplar branch through (x, y, half-width)."""
    a = [f'{x - w:.0f} {y:.0f}' for x, y, w in pts]; b = [f'{x + w:.0f} {y:.0f}' for x, y, w in reversed(pts)]; m = [f'{x + w * .15:.0f} {y:.0f}' for x, y, w in reversed(pts)]
    s = P('M' + 'L'.join(a + b) + 'Z', '#C3C4B2', 'stroke="#C3C4B2" stroke-width="10" stroke-linejoin="round"') + P('M' + 'L'.join([f'{x + w:.0f} {y:.0f}' for x, y, w in pts] + m) + 'Z', '#98998A', 'opacity=".75"')
    for (x, y, w), (x2, y2, w2) in zip(pts, pts[1:]):
        for _ in range(int(w * abs(y2 - y) / 420) + 1): t = q.random(); u = q.uniform(-.7, .7); cx, cy, ww = x + (x2 - x) * t, y + (y2 - y) * t, w + (w2 - w) * t; r = q.uniform(2, 5.5) * (.5 + ww / 60); s += P(f'M{cx + u * ww - r * 1.6:.0f} {cy:.0f}Q{cx + u * ww:.0f} {cy - r:.0f} {cx + u * ww + r * 1.6:.0f} {cy:.0f}Q{cx + u * ww:.0f} {cy + r:.0f} {cx + u * ww - r * 1.6:.0f} {cy:.0f}Z', '#4F5046')
    return s
GREEN = [('#4C7A45', '#7FA867'), ('#5F9150', '#97BC76'), ('#7BAA5C', '#B4D08A'), ('#97BE6C', '#CFE2A4')]
def leaves(q, x, y, r, n):
    s = ''
    for _ in range(n):
        a, d = q.uniform(0, math.tau), r * q.random() ** .6; c, v = q.choice(GREEN); z = q.uniform(.7, 1.25)
        s += f'<g transform="translate({x + d * math.cos(a) * 1.25:.0f} {y + d * math.sin(a) * .8:.0f}) rotate({q.uniform(20, 160):.0f}) scale({z:.2f})">' + P('M0 0Q3 -15 17 -13Q30 -8 36 1Q29 10 16 13Q3 14 0 0Z', c) + L('M-9 0H30', v, 1.5) + '</g>'
    return s
def tree(q):
    s = ''.join(L(d, '#A3A493', w) for d, w in (('M960 300Q930 240 905 214', 9), ('M925 190Q960 100 940 -10', 12), ('M1385 260Q1470 210 1540 214', 11), ('M1430 130Q1420 60 1452 -10', 12), ('M1330 380Q1290 270 1300 150', 9), ('M1010 420Q1090 300 1080 190', 9), ('M1455 90Q1540 40 1610 40', 10)))
    s += ''.join(leaves(q, *a) for a in ((915, 200, 56, 26), (965, 40, 100, 62), (1080, 150, 80, 36), (1300, 110, 85, 42), (1450, 50, 125, 74), (1560, 190, 85, 42), (1190, 14, 100, 46)))
    return s + limb(q, [(1206, 940, 62), (1196, 800, 54), (1180, 700, 50), (1120, 590, 34), (1020, 430, 25), (955, 290, 18), (920, 180, 13), (900, 60, 9), (890, -20, 7)]) + limb(q, [(1206, 940, 62), (1204, 760, 54), (1225, 690, 46), (1290, 560, 33), (1352, 370, 26), (1405, 210, 18), (1460, 70, 11), (1480, -20, 7)]) + ''.join(leaves(q, *a) for a in ((925, 90, 60, 22), (1500, 110, 70, 26)))
def sky():
    q = random.Random(83); s = '<defs><linearGradient id="sk10a" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B9D0D6"/><stop offset=".6" stop-color="#E4E4D8"/><stop offset="1" stop-color="#F6E3C8"/></linearGradient></defs>' + R(0, 0, 1600, 900, 'url(#sk10a)')
    s += ''.join(E(x + q.uniform(-120, 120), y + q.uniform(-9, 9), q.uniform(50, 150), q.uniform(5, 15), '#fff', 'opacity=".22"') for x, y in ((250, 170), (620, 310), (1250, 230), (140, 470), (760, 90)) for _ in range(9))
    for lay, c, w in ((0, '#DAD8CB', '#E6E1D0'), (1, '#CBCBC0', '#EADFC4')):
        x = -20
        while x < 1620:
            b, h = q.uniform(50, 130), q.uniform(46, 130) - lay * 26; s += R(f'{x:.0f}', f'{900 - h:.0f}', f'{b:.0f}', f'{h:.0f}', c) + ''.join(R(f'{x + 9 + i * 15:.0f}', f'{910 - h + j * 17:.0f}', 6, 8, w) for i in range(int(b / 15) - 1) for j in range(int(h / 17))); x += b + q.uniform(-4, 22)
    return s
def stage():
    q = random.Random(31); back, lay = layers(); front = ''.join(f'<g class="lv10" style="--w:{-i * 1.3}s;transform-origin:{x}px {y - 60}px">{leaves(q, x, y, r, n)}</g>' for i, (x, y, r, n) in enumerate(((1555, 330, 50, 15), (1000, 128, 50, 13), (1385, 60, 60, 15))))
    first = ''.join(stick(q, q.uniform(-60, 60), 116 + q.uniform(-14, 14), q.uniform(90, 160), q.uniform(-24, 24)) for _ in range(9))
    body = f'<g class="bk10">{back}</g>' + f'<g>{first}</g>' + ''.join(f'<g class="lay10" data-k="{i}">{a}</g>' for i, (a, b, c) in enumerate(lay)) + ''.join(f'<g class="lay10" data-k="{i}"><g class="th10">{b}</g>{c}</g>' for i, (a, b, c) in enumerate(lay))
    return f'<svg class="tree10" viewBox="0 0 1600 900" preserveAspectRatio="xMaxYMid slice" role="img" aria-label="A magpie building a nest in the fork of a poplar. It carries one small thing out of each post: a pebble, a scrap of quilt, a vine, mistletoe, a straw, a dried flower, a red ribbon, a certificate, some dog hair, a new leaf, a train ticket, a gold thread."><image href="/assets/issues/nest/tree.jpg" width="1600" height="900"/><g transform="translate(1195 560)">{body}<g class="sit10"><circle class="land10" cx="0" cy="-2" r="1" fill="none"/><g transform="scale(.86)">{magpie()}</g></g></g>{front}</svg>'
def token(i): return f'<svg class="tok10" data-k="{i}" viewBox="-56 -42 112 84" aria-hidden="true">{THINGS[i][1]()}</svg>'
def flying(): return f'<svg class="fly10" viewBox="-150 -230 380 300" aria-hidden="true">{magpie(1)}<g class="beak10" transform="translate(-132 -70) scale(.8)"></g></svg>'
def whole(x, y, z, bird=1):
    back, lay = layers(); return G(f'translate({x} {y}) scale({z})', back + ''.join(a for a, b, c in lay) + ''.join(b + c for a, b, c in lay) + (G('translate(150 -62) scale(.9)', magpie()) if bird else ''))
def cover(): return G('translate(-1230 -30) scale(1.5)', sky() + tree(random.Random(12))) + R(0, 0, 900, 1200, '#FFC65C', 0, 'opacity=".13"') + whole(420, 800, 1.72)
def bake(root):
    """Delete nest/*.jpg to have them painted again."""
    import subprocess, tempfile, pathlib
    d = pathlib.Path(root) / 'nest'; d.mkdir(exist_ok=True)
    for name, w, h, W, H, fn in (('tree.jpg', 1600, 900, 2560, 1440, lambda: sky() + tree(random.Random(12))), ('cover.jpg', 900, 1200, 900, 1200, cover)):
        if (d / name).exists(): continue
        f = pathlib.Path(tempfile.mkdtemp()) / 'x.svg'; f.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{W}" height="{H}">{fn()}</svg>'); subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '80', str(f), '--out', str(d / name)], check=True, capture_output=True)

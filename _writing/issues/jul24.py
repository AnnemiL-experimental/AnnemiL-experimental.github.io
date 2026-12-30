"""July 2024: a swimming pool from straight above. One of them cannot breathe and swim at the same time; the dog has no such trouble."""
import math, random
from sep25 import P, L, R, C, E, G
def _fur(q, pts, tones, n, len_, w, flow):
    out = {}
    for _ in range(n):
        x, y = pts(q); a = flow(x, y) + q.uniform(-.3, .3); k = q.uniform(.6, 1.2) * len_
        out.setdefault(q.choice(tones), []).append(f'M{x:.0f} {y:.0f}q{k * .5 * math.cos(a) - 2:.0f} {k * .5 * math.sin(a) + 2:.0f} {k * math.cos(a):.0f} {k * math.sin(a):.0f}')
    return ''.join(L(''.join(d), c, w) for c, d in out.items())
def dog_body():
    """Swimming to the right, nose at x = 92. The legs and the tail are drawn by the script."""
    q = random.Random(4)
    def pts(q):
        t = q.uniform(0, 6.283); r = math.sqrt(q.random()); return -14 + 58 * r * math.cos(t), 25 * r * math.sin(t)
    return P('M-78 0C-78 -26 -46 -32 -10 -30C22 -30 46 -22 50 0C46 22 22 30 -10 30C-46 32 -78 26 -78 0Z', '#C98A3F') + P('M-72 -6C-60 -24 -20 -26 20 -22C36 -18 44 -10 46 -2C20 -12 -40 -14 -72 -6Z', '#E0A95C') + _fur(q, pts, ['#BF8238', '#DDA95F', '#C68A3E', '#E3B470'], 230, 15, 1.7, lambda x, y: math.pi + y * .012) + P('M22 -21C38 -26 54 -18 58 0C54 18 38 26 22 21C34 10 34 -10 22 -21Z', '#EFC788')
def dog_head():
    q = random.Random(6)
    def pts(q):
        t = q.uniform(0, 6.283); r = math.sqrt(q.random()); return 48 + 20 * r * math.cos(t), 20 * r * math.sin(t)
    ear = lambda s: P(f'M46 {s * 20}C40 {s * 34} 22 {s * 42} 13 {s * 33}C10 {s * 24} 22 {s * 14} 36 {s * 12}Z', '#A86A2C') + P(f'M42 {s * 21}C36 {s * 31} 24 {s * 36} 17 {s * 31}C18 {s * 24} 28 {s * 18} 38 {s * 16}Z', '#BE7F3A')
    return (P('M22 0C22 -20 36 -28 52 -26C66 -24 72 -17 76 -13C88 -12 93 -7 93 0C93 7 88 12 76 13C72 17 66 24 52 26C36 28 22 20 22 0Z', '#DDA455') + _fur(q, pts, ['#CF9447', '#E9BC78'], 46, 10, 1.6, lambda x, y: math.pi + y * .03)
            + P('M62 -8C68 -13 78 -13 86 -10C95 -6 95 6 86 10C78 13 68 13 62 8C60 3 60 -3 62 -8Z', '#EFCB92') + ear(-1) + ear(1) + P('M85 -6Q94 -7 95 0Q94 7 85 6Q82 0 85 -6Z', '#2A1C16') + E(89, -2, 2, 1.2, '#7B655A')
            + L('M61 -17Q65 -18 67 -15M61 17Q65 18 67 15', '#2A1A12', 4) + L('M56 -19Q61 -22 66 -20M56 19Q61 22 66 20', '#F0CB90', 2) + L('M50 -7Q55 0 50 7', '#C98F45', 2))
def me_head():
    """Long black hair from above; the parting shows."""
    q = random.Random(2)
    mass = P('M27 -6C24 -24 -4 -25 -22 -21C-44 -18 -58 -25 -82 -17C-76 -12 -88 -8 -92 -3C-84 -1 -90 5 -86 9C-78 8 -76 17 -66 19C-50 22 -40 17 -22 21C-4 25 24 24 27 6Q29 0 27 -6Z', '#1D181A')
    hair = ''.join(L(f'M{q.randint(10, 24)} {y * .55:.1f}C0 {y * 1.05:.1f} -30 {y * .9 + q.uniform(-3, 3):.1f} {-58 - q.uniform(0, 24):.0f} {y * .85 + q.uniform(-4, 4):.1f}', c, 1.5) for y, c in zip((-19, -15.5, -12, -8.5, -5, 4, 8, 12, 15.5, 19), ['#3A3134', '#2C2528'] * 5))
    return mass + hair + L('M28 0Q14 1 -2 0', '#E6BC9C', 1.9) + P('M27 -7Q32 0 27 7Q29 0 27 -7Z', '#EBC3A2')
def kit(): return f'<div class="p-kit"><svg class="p-body">{dog_body()}</svg><svg class="p-head">{dog_head()}</svg><svg class="p-hair">{me_head()}</svg></div>'

def deck(x, y, w, h, seed, tw=112):
    """Terracotta tiles, laid the way they are in the photograph of the three petrol cans."""
    q = random.Random(seed); out = f'<clipPath id="pdk{seed}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#pdk{seed})">' + R(x, y, w, h, '#D9C6AC')
    for j in range(math.ceil(h / (tw * .72)) + 1):
        ox = -(j % 2) * tw * .5; i = 0
        while x + ox + i * tw < x + w: out += R(f'{x + ox + i * tw + 2.5:.0f}', f'{y + j * tw * .72 + 2.5:.0f}', tw - 5, f'{tw * .72 - 5:.0f}', q.choice(['#B77B5A', '#C08763', '#AE7152', '#BA8060', '#C48E6C']), 3); i += 1
    return out + '</g>'
def flower(x, y): return G(f'translate({x} {y})', R(-26, -26, 52, 52, '#EAD9B8', 2), R(-22, -22, 44, 44, '#8C2F2A', 1), ''.join(G(f'rotate({a})', P('M0 -4C-9 -12 -5 -20 0 -20S9 -12 0 -4Z', '#E8C98E')) for a in range(0, 360, 45)), C(0, 0, 6, '#EAD9B8'), C(0, 0, 3, '#8C2F2A'))
def coping(y, w=1600, flip=1): return R(0, y, w, 44, '#F0EBDD') + R(0, y + (38 if flip > 0 else 0), w, 6, '#C9C2AE') + ''.join(R(x, y, 2, 44, '#D2CBB8') for x in range(0, w, 100))
def chair():
    """The lifeguard's chair, from above. Nobody in it."""
    return G('translate(1322 92) rotate(5)', R(-58, -40, 146, 116, '#4E2F22', 6, 'opacity=".28"'), R(-70, -58, 140, 108, '#F4F0E4', 6), ''.join(R(-70 + i * 24, -58, 20, 108, '#FFFDF6', 3) for i in range(6)), R(-78, -64, 16, 120, '#D9402F', 5), R(62, -64, 16, 120, '#D9402F', 5), R(-70, -72, 140, 20, '#D9402F', 6), R(-46, 50, 92, 74, '#D8D2C2', 3), ''.join(R(-46, 58 + i * 22, 92, 9, '#FFFDF6', 2) for i in range(3)), L('M-20 -18C-32 8 6 20 20 2S2 -30 -20 -18', '#2B4C8C', 3), P('M14 4h18v9h-8a7 7 0 1 1 -10 -9Z', '#E8B93A'))
def start():
    """The near edge in the hero: starting blocks, the empty chair, a ring nobody threw."""
    block = lambda x, n: G(f'translate({x} 170)', R(-34, -46, 84, 92, '#4E2F22', 5, 'opacity=".25"'), R(-42, -54, 84, 92, '#E9E4D6', 6), R(-36, -48, 72, 80, '#2C6E9E', 4), ''.join(L(f'M-30 {y}H30', '#3D83B4', 3) for y in range(-40, 30, 9)), f'<text x="0" y="6" font-family="Bricolage Grotesque, sans-serif" font-weight="800" font-size="46" text-anchor="middle" fill="#FFF7E2">{n}</text>')
    ring = G('translate(930 82) rotate(20)', C(8, 10, 52, 'none', 'stroke="#4E2F22" stroke-opacity=".28" stroke-width="24"'), C(0, 0, 52, 'none', 'stroke="#F6F1E4" stroke-width="26"'), C(0, 0, 52, 'none', 'stroke="#E2572F" stroke-width="26" stroke-dasharray="40.8 40.8"'), C(0, 0, 65, 'none', 'stroke="#B9B2A0" stroke-width="2.5"'))
    return '<svg class="p-start" viewBox="0 0 1600 250" preserveAspectRatio="xMidYMax slice" aria-hidden="true">' + deck(0, -10, 1600, 200, 3) + flower(700, 74) + coping(188) + ''.join(block(x, n) for n, x in enumerate((180, 420, 660, 1100, 1530), 1)) + ring + chair() + R(0, 232, 1600, 18, '#0F5C78', 0, 'opacity=".35"') + '</svg>'

def cat(kind):
    """Lying down, seen from above and behind: a petrol can with ears. Head up."""
    q = random.Random(11 if kind == 'cream' else 12); cream = kind == 'cream'
    base, dark, light = ('#E3B98A', '#CF9A63', '#F3DDBD') if cream else ('#2B211E', '#17110F', '#4A342A')
    shape = 'M0 -112C34 -112 44 -84 46 -56C66 -20 78 34 62 84C52 112 -52 112 -62 84C-78 34 -66 -20 -46 -56C-44 -84 -34 -112 0 -112Z'
    def pts(q):
        t = q.uniform(0, 6.283); r = math.sqrt(q.random()) * .92; return 60 * r * math.cos(t), 22 + 78 * r * math.sin(t)
    marks = ''.join(L(f'M{s * 6} {y}Q{s * 34} {y - 12} {s * (54 + (y + 60) * .06):.0f} {y + 10}', dark, 7, 'opacity=".55"') for y in range(-44, 84, 21) for s in (-1, 1)) if cream else ''.join(E(*(lambda t, r: (f'{46 * r * math.cos(t):.0f}', f'{20 + 66 * r * math.sin(t):.0f}'))(q.uniform(0, 6.283), math.sqrt(q.random())), q.uniform(5, 12), q.uniform(4, 9), q.choice(['#B5652B', '#8A4A22', '#C98142', '#D9A56A']), f'transform="rotate({q.randint(0, 90)} 0 20)" opacity=".85"') for _ in range(34))
    ears = ''.join(P(f'M{s * 36} -96L{s * 41} -134Q{s * 18} -128 {s * 11} -110Z', base) + P(f'M{s * 32} -102L{s * 36} -124Q{s * 24} -120 {s * 18} -110Z', '#D98F86' if cream else '#5B3A33') for s in (-1, 1))
    tail = L('M34 92Q98 96 92 40Q88 22 74 24', base, 21) + L('M36 90Q94 92 89 42', light if cream else '#7A4524', 5, 'opacity=".6" stroke-dasharray="10 12"')
    return E(10, 28, 78, 100, '#3B2118', 'opacity=".3"') + tail + ears + P(shape, base) + marks + _fur(q, pts, ['#D9A974', '#EDCDA2', base] if cream else ['#3D2A20', '#17110F', '#6B4024'], 240, 12, 1.6, lambda x, y: math.pi / 2 + x * .01) + E(0, -84, 34, 28, light, 'opacity=".35"')
def can():
    """The third one, out of the water and lying down."""
    q = random.Random(20)
    def pts(q):
        t = q.uniform(0, 6.283); r = math.sqrt(q.random()) * .94; return 70 * r * math.cos(t), 30 + 104 * r * math.sin(t)
    return (E(6, 40, 122, 150, '#7E4A33', 'opacity=".45"') + E(12, 34, 92, 126, '#3B2118', 'opacity=".28"') + '<g class="p-tail">' + P('M-14 120C-40 176 -10 214 36 206C58 200 52 184 34 180C14 176 18 146 22 122Z', '#E6B56C') + L('M-2 134Q-14 180 30 192M10 134Q6 168 34 184', '#B97A33', 3) + '</g>'
            + ''.join(E(s * 66, 104, 20, 32, '#C98A3F', f'transform="rotate({-s * 18} {s * 66} 104)"') + E(s * 52, -70, 15, 34, '#D79A4C', f'transform="rotate({s * 14} {s * 52} -70)"') for s in (-1, 1))
            + P('M0 -92C42 -92 60 -58 66 -24C82 26 84 88 62 120C44 146 -44 146 -62 120C-84 88 -82 26 -66 -24C-60 -58 -42 -92 0 -92Z', '#CF9145') + P('M0 -84C22 -80 34 -40 34 10C34 70 22 110 0 118C-22 110 -34 70 -34 10C-34 -40 -22 -80 0 -84Z', '#E3AD62') + _fur(q, pts, ['#C08238', '#E6B870', '#C98C42', '#DDA85C'], 420, 19, 2, lambda x, y: math.pi / 2 + x * .012)
            + G('translate(0 -58) rotate(-90) scale(1.18)', dog_head()))
def finish():
    """The far wall. She has got there; the cats have been there all along."""
    q = random.Random(5); drops = ''.join(E(q.randint(960, 1420), q.randint(330, 800), q.uniform(3, 11), q.uniform(3, 8), '#7E4A33', 'opacity=".5"') for _ in range(46))
    arm = lambda s: P(f'M{s * 24} 262Q{s * 66} 318 {s * 48} 384Q{s * 44} 398 {s * 28} 392Q{s * 20} 330 {s * 4} 290Z', '#A9BF94') + P(f'M{s * 48} 380Q{s * 42} 410 {s * 14} 418Q{s * 4} 414 {s * 8} 402Q{s * 24} 398 {s * 28} 386Z', '#EBC3A2') + L(f'M{s * 12} 407H{s * 24}', '#CC9C7C', 1.6)
    me = '<g class="p-me">' + E(600, 236, 62, 40, '#0C5670', 'opacity=".35"') + G('translate(600 0)', L('M-14 130Q-22 70 -12 6M14 130Q24 74 18 10', '#9FBFB4', 21) + P('M-31 168Q-32 122 -24 104H24Q32 122 31 168Z', '#4B6E80') + P('M-34 262Q-44 200 -31 160H31Q44 200 34 262Q0 284 -34 262Z', '#93B596'), arm(-1), arm(1)) + G('translate(600 268) rotate(90) scale(1.4)', me_head()) + '</g>'
    slip = G('translate(300 730) rotate(-16)', *(G(f'translate({x} {y}) rotate({t})', E(4, 6, 25, 52, '#3B2118', 'opacity=".28"'), P('M-22 -22C-24 -58 24 -58 22 -22C18 6 22 28 18 42C12 56 -12 56 -18 42C-22 28 -18 6 -22 -22Z', '#3C5A7D'), P('M-24 -16C-20 -42 20 -42 24 -16L20 2Q0 -12 -20 2Z', '#5B80A8')) for x, y, t in ((0, 0, 0), (62, 14, 12))))
    towel = G('translate(90 470) rotate(8)', R(8, 10, 170, 250, '#3B2118', 4, 'opacity=".25"'), R(0, 0, 170, 250, '#F4EEDC', 4), ''.join(R(0, y, 170, 16, c) for y, c in ((26, '#E2572F'), (50, '#F0B93A'), (184, '#F0B93A'), (208, '#E2572F'))), P('M170 250L128 250L170 206Z', '#D8D0BA'))
    ladder = ''.join(L(f'M{x} 200V356Q{x} 380 {x + 20} 380', '#C9D2D6', 11) + L(f'M{x - 2} 200V356', '#FFF', 3) for x in (1490, 1554)) + ''.join(R(1488, y, 68, 12, '#DDE4E6', 3, 'opacity=".75"') for y in (222, 262))
    return ('<svg class="p-end-pic" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMax slice">' + R(0, 282, 1600, 24, '#0F5C78', 0, 'opacity=".4"') + deck(0, 336, 1600, 580, 8) + flower(784, 700) + coping(300, flip=1) + drops + ladder + towel + slip + me
            + '<g class="p-cat">' + G('translate(850 500) rotate(-7) scale(1.12)', cat('cream')) + '</g><g class="p-cat" style="--w:-1.7s">' + G('translate(1060 520) rotate(6) scale(1.12)', cat('tortie')) + '</g><g class="p-can">' + G('translate(1290 540) rotate(9) scale(1.14)', can()) + '</g></svg>')

def cover():
    q = random.Random(3); tiles = ''.join(R(x * 25, y * 25, 24, 24, q.choice(['#7FD0DB', '#86D5DF', '#78C9D6', '#8CDAE2']), 1.5) for x in range(12) for y in range(16))
    light = ''.join(L(f'M{x} {y}q{q.randint(8, 20)} {q.randint(-16, 16)} {q.randint(22, 40)} {q.randint(-8, 8)}t{q.randint(14, 34)} {q.randint(-14, 14)}', '#E9FCFB', q.uniform(1.4, 3.4), f'opacity="{q.uniform(.35, .7):.2f}"') for x, y in ((q.randint(-30, 290), q.randint(0, 400)) for _ in range(70)))
    rope = lambda y: L(f'M-10 {y}H310', '#F3EFE4', 7) + L(f'M-10 {y}H310', '#E2572F', 7, 'stroke-dasharray="22 22" style="stroke-linecap:butt"') + L(f'M-10 {y - 2}H310', '#FFF', 1.4, 'opacity=".6"')
    limb = L('M-34 -7L-74 -15M-34 7L-76 12', '#DDB193', 9) + L('M14 -12Q30 -34 56 -24M14 12Q30 34 56 24', '#EBC3A2', 8)
    me = G('translate(18 26)', E(0, 0, 60, 16, '#0D5A74', 'opacity=".3"')) + limb + P('M-44 -12Q-10 -20 18 -15Q26 0 18 15Q-10 20 -44 12Z', '#A9BF94') + P('M-44 -12L-20 -16V16L-44 12Z', '#3B4452') + G('translate(22 0) scale(.95)', me_head())
    paws = ''.join(E(x, y, 11, 6, '#C98A3F', f'transform="rotate({t} {x} {y})"') for x, y, t in ((44, -29, -30), (30, 32, 24), (-52, -30, 20), (-60, 31, -20)))
    wake = L('M58 -34Q0 -56 -96 -62M58 34Q0 56 -96 62', '#F2FFFE', 3, 'opacity=".75"')
    return ('<svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMid slice">' + tiles + R(0, 219, 300, 22, '#1F5C97', 0, 'opacity=".5"') + R(0, 319, 300, 22, '#1F5C97', 0, 'opacity=".5"') + light + rope(172) + rope(280) + rope(386)
            + G('translate(170 228) scale(1.02)', me) + G('translate(120 334)', G('translate(14 22)', E(0, 0, 80, 26, '#0D5A74', 'opacity=".3"')), wake, paws, L('M-74 0Q-92 -10 -106 4', '#E6B56C', 13), dog_body(), dog_head()) + '</svg>')

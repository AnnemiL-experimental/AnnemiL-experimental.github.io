"""October 2021: a shrine on a hill (they wrote temple and monk; the text stays), an old priest with three words of English, and the charm he went inside to fetch.
Otaru, May 2019: on a hill, old green temple buildings, a very, very big cherry tree, the whole sky full of it (their words);
the hall, the lanterns, the stone warehouse, the clock without hands, the painted bridge and the crow are from their photographs."""
import math, random
from sep25 import P, L, R, C, E, G
SKIN, HAIR = '#EBC3A2', '#1D181A'
def pouch(uid, body='#A93A32', deep='#7E2422', gold='#E3BE6E'):
    """120 by 210: brocade, a double-ringed knot, a woven label. The cord starts at 60,0."""
    leaf = lambda x, y: ''.join(f'<path d="M{x} {y}l{9 * math.sin(a):.1f} {-9 * math.cos(a):.1f}" stroke="{gold}" stroke-width="1.300" stroke-linecap="round"/>' for a in (i * math.tau / 6 for i in range(6))) + C(x, y, 2, gold)
    pat = f'<pattern id="{uid}p" width="26" height="30" patternUnits="userSpaceOnUse">{leaf(7, 8)}{leaf(20, 23)}<path d="M13 0V4M0 15H4M26 15H22" stroke="{gold}" stroke-width="1" opacity=".6"/></pattern>'
    shape = 'M16 100Q18 90 34 78L38 66H82L86 78Q102 90 104 100V198Q104 208 94 208H26Q16 208 16 198Z'
    return (f'<defs>{pat}</defs>' + L('M57 0V40M63 0V40', '#F4EEDF', 3) + P(shape, body) + f'<path d="{shape}" fill="url(#{uid}p)" opacity=".55"/>' + P('M16 100Q18 90 34 78L38 66H50Q34 92 34 208H26Q16 208 16 198Z', deep, 'opacity=".35"') + P('M92 208Q98 150 86 78Q102 90 104 100V198Q104 208 94 208Z', '#fff', 'opacity=".1"')
        + L('M42 68Q46 88 40 100M52 68Q54 84 52 94M68 68Q66 84 68 94M78 68Q74 88 80 100', deep, 1.8, 'opacity=".8"') + R(36, 70, 48, 5, '#F4EEDF', 2.5) + L('M60 72C36 40 28 40 32 56S52 66 60 60M60 72C84 40 92 40 88 56S68 66 60 60M60 44C46 24 74 24 60 44M60 72L50 100M60 72L70 100', '#F4EEDF', 3.4) + C(60, 62, 5, '#F4EEDF') + P('M46 98l8 3-6 14-7-3ZM74 98l-8 3 6 14 7-3Z', '#F4EEDF')
        + R(43, 116, 34, 78, '#F6EFDC', 2) + f'<rect x="45.500" y="118.500" width="29" height="73" fill="none" stroke="{gold}" stroke-width="1.500"/><g fill="#3A2320" font-family="\'Shippori Mincho\', \'Songti SC\', serif" font-weight="700" font-size="25" text-anchor="middle"><text x="60" y="149">御</text><text x="60" y="180">守</text></g>')
def canopy(q, x, y, w, h, cols, n=60):
    """A crown of leaves: dark below, light where the sun is."""
    out = [E(x, y, f'{w * .9:.0f}', f'{h * .85:.0f}', cols[0])]; pts = []
    for _ in range(n):
        a, r = q.uniform(0, math.tau), q.random() ** .5; pts.append((x + w * r * math.cos(a), y + h * r * math.sin(a)))
    for px, py in sorted(pts, key=lambda p: -p[1]):
        t = (y + h - py) / (2 * h) + q.uniform(-.18, .18); r = q.uniform(.1, .19) * (w + h) / 2; out.append(E(f'{px:.0f}', f'{py:.0f}', f'{r * 1.25:.0f}', f'{r * .8:.0f}', cols[max(0, min(len(cols) - 1, int(t * len(cols))))]))
    return ''.join(out)
def me():
    """Seen from the side, holding the telephone out. Feet at 0,0."""
    return (P('M-27 -118L-25 -8H-5L0 -92L8 -8H27L25 -118Z', '#2B2F38') + P('M-28 -10H-4L0 0H-30ZM6 -10H28L36 0H4Z', '#141518') + P('M-58 -196Q-68 -190 -66 -130Q-64 -118 -30 -120V-200Z', '#8A5A3C') + P('M-60 -160H-34V-128H-60Z', '#734832') + P('M-36 -196Q-42 -150 -33 -108H30Q37 -152 27 -194Q14 -210 -2 -210Q-24 -210 -36 -196Z', '#A9BF94') + L('M-24 -204Q-14 -168 -24 -130', '#734832', 7)
        + P('M-10 -222H10V-204Q0 -198 -10 -206Z', '#DDB08E') + P('M-20 -256Q-20 -282 5 -282Q27 -280 27 -256L33 -245Q33 -242 28 -241Q29 -226 18 -221Q4 -217 -8 -226Z', SKIN) + P('M26 -262Q20 -290 -4 -289Q-32 -286 -32 -254Q-32 -210 -40 -160Q-36 -146 -24 -148Q-6 -152 -9 -200Q-10 -232 2 -254Q14 -254 26 -262Z', HAIR) + L('M-26 -262Q-28 -210 -33 -164M-18 -266Q-16 -210 -22 -162', '#3A3236', 1.6) + L('M18 -249q4 2 7 0', HAIR, 2) + L('M21 -230q4 1 6 -2', '#B5705C', 1.8) + E(12, -238, 5, 3, '#E39C86', 'opacity=".55"')
        + P('M2 -194Q18 -196 22 -180L42 -150L70 -166L76 -154L44 -130Q34 -128 26 -138L4 -168Z', '#93AB7E') + E(76, -161, 8, 6, SKIN) + G('translate(84 -166) rotate(14)', R(-3, -26, 7, 34, '#17191E', 2), R(4, -24, 1.6, 30, '#DFF3EE')))
PINK = ['#C9A5A8', '#E2C6C6', '#F3E1DE', '#FFF7F2']
def puff(q, x, y, r, shade=0):
    """One bunch of blossom, a few small brown-green leaves in it."""
    o = E(f'{x:.1f}', f'{y:.1f}', f'{r * .92:.1f}', f'{r * .8:.1f}', PINK[0] if shade else PINK[1])
    if q.random() < .3: o += E(f'{x + r * q.uniform(-1, 1):.1f}', f'{y + r * q.uniform(-1, 1):.1f}', f'{r * .34:.1f}', f'{r * .15:.1f}', q.choice(('#8C7A3C', '#6F7F3A', '#7A5A3A')))
    for _ in range(9):
        a, d = q.uniform(0, math.tau), r * q.random() ** .5; px, py = x + d * math.cos(a), y + d * .85 * math.sin(a); t = 1 if py > y + r * .3 else 2 if py > y - r * .1 else 3
        o += C(f'{px:.1f}', f'{py:.1f}', f'{r * q.uniform(.2, .32):.1f}', PINK[max(0, t - shade)])
    for _ in range(2): o += C(f'{x + r * q.uniform(-.6, .6):.1f}', f'{y + r * q.uniform(-.6, .4):.1f}', f'{r * .07:.1f}', '#B4736F')
    return o
def bough(q, x, y, a, n, w, wood, bloom, keep=lambda x, y: 1, step=46, bend=0, size=17):
    """Grow one limb n steps long; twigs come off it, and blossom comes off the twigs."""
    pts = [(x, y)]
    for i in range(n):
        a += q.uniform(-.17, .17) + bend; x += step * math.cos(a); y += step * math.sin(a); pts.append((x, y)); w1 = w * (1 - i / n) ** .8 + 1.4
        (px, py) = pts[-2]
        if w1 < 11 and keep(x, y) < .3: break
        wood.append((w1, L(f'M{px:.0f} {py:.0f}Q{(px + x) / 2 + q.uniform(-5, 5):.0f} {(py + y) / 2 + q.uniform(-5, 5):.0f} {x:.0f} {y:.0f}', '#3E2C2A' if w1 > 5 else '#5A413B', f'{w1:.1f}')))
        if w1 < 15:
            for _ in range(3):
                bx, by = x + q.gauss(0, 24), y + q.gauss(4, 20)
                if q.random() < keep(bx, by): bloom.append((bx, by, q.uniform(.7, 1.15) * size))
        if n > 3 and i > 0 and q.random() < .86: bough(q, x, y, a + q.choice((-1, 1)) * q.uniform(.45, 1), max(2, int((n - i) * .62)), w1 * .55, wood, bloom, keep, step * .9, 0, size)
def tree(q, limbs, keep=lambda x, y: 1, size=17):
    wood, bloom = [], []
    for l in limbs: bough(q, *l[:5], wood, bloom, keep, 46, *l[5:], size=size)
    back = [b for i, b in enumerate(bloom) if i % 3 == 0]; front = [b for i, b in enumerate(bloom) if i % 3]
    return ''.join(puff(q, x, y, r, 1) for x, y, r in back) + ''.join(d for _, d in sorted(wood, key=lambda t: t[0])) + ''.join(puff(q, x, y, r) for x, y, r in front)
MINT, MLIT, MDK, WOOD, WLIT, WDK = '#86CDB0', '#B4E6CE', '#549A82', '#6B4630', '#96694A', '#33211A'
def cap(x, y, k=1):
    """The green end-piece that sits on every gable."""
    return G(f'translate({x} {y}) scale({k})', P('M-15 10Q-20 -6 -13 -16Q-16 -26 -7 -30Q0 -38 7 -30Q16 -26 13 -16Q20 -6 15 10Z', MDK), P('M-10 8Q-13 -8 -7 -16Q-4 -26 2 -28Q-4 -14 2 8Z', MLIT), R(-9, -39, 18, 7, MINT, 3))
def lattice(x, y, w, h, n=8):
    m = round(h / (w / n)); return R(x, y, w, h, '#3A2519') + ''.join(R(f'{x + i * w / n - 1.6:.1f}', y, 3.2, h, '#B98B5E') for i in range(1, n)) + ''.join(R(x, f'{y + i * h / m - 1.6:.1f}', w, 3.2, '#B98B5E') for i in range(1, m)) + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{WLIT}" stroke-width="5"/>'
def lamp(x, y):
    """A paper lantern on a red-and-white pole."""
    return ''.join(R(x - 5, y - 200 + i * 20, 10, 20, ('#C8413B', '#F6F1E8')[i % 2]) for i in range(10)) + R(x - 11, y - 8, 22, 12, '#8D8A80') + P(f'M{x - 27} {y - 262}H{x + 27}L{x + 15} {y - 204}H{x - 15}Z', '#FBF4E6') + P(f'M{x - 9} {y - 262}H{x + 9}L{x + 5} {y - 204}H{x - 5}Z', '#FFE9BC') + L(f'M{x - 27} {y - 262}L{x - 15} {y - 204}H{x + 15}L{x + 27} {y - 262}M{x - 9} {y - 262}L{x - 5} {y - 204}M{x + 9} {y - 262}L{x + 5} {y - 204}', '#C8413B', 3) + R(x - 31, y - 269, 62, 9, '#E9E2D3', 3)
def hall():
    """Mint copper roofs over dark old wood. The door is at 1200, its floor at 660."""
    q = random.Random(7); s = R(858, 430, 684, 232, WOOD) + ''.join(L(f'M858 {y}H1542', '#573723', 1.6) for y in range(446, 660, 13)) + R(858, 470, 684, 9, WLIT)
    s += ''.join(lattice(x, 498, 84, 128) for x in (884, 984, 1332, 1432)) + ''.join(R(x, 430, 14, 232, WLIT) + R(x + 10, 430, 4, 232, WOOD) for x in (862, 970, 1080, 1306, 1418, 1524))
    # the porch: dark inside, a little light at the back
    s += R(1094, 440, 212, 222, '#1D1310') + R(1128, 500, 144, 160, '#3A2418') + ''.join(R(x, 506, 32, 150, '#54351F') + L(f'M{x + 16} 506V600M{x} 530H{x + 32}M{x} 555H{x + 32}M{x} 580H{x + 32}', '#8A6038', 2) for x in (1132, 1168, 1204 - 2, 1238)) + R(1160, 560, 80, 98, '#F2C172', 0, 'opacity=".55"') + R(1166, 622, 68, 38, '#7E5230') + ''.join(L(f'M{x} 624V640', '#4A2E1B', 3) for x in range(1174, 1232, 9))
    s += R(1024, 508, 50, 96, '#F3F1E8') + ''.join(L(f'M{x} {518}V{h}', '#44525F', 2.6, 'stroke-dasharray="6 3"') for x, h in ((1064, 588), (1056, 560), (1048, 578), (1040, 592), (1032, 574))) + P('M1092 470L1118 474Q1108 540 1122 612L1100 616Q1090 540 1092 470Z', '#FAF6EC') + C(1105, 490, 6, '#C8413B') + L('M1105 506V526M1106 536V590', '#C8413B', 4, 'stroke-dasharray="9 5"')
    # the roof
    shape = 'M742 436Q896 404 962 312L1004 238H1396L1438 312Q1504 404 1658 436L1646 456Q1500 432 1372 446Q1300 446 1262 408Q1230 380 1200 380Q1170 380 1138 408Q1100 446 1028 446Q900 432 754 456Z'
    s += P('M742 440H1658L1600 470H800Z', WDK) + ''.join(R(x, 446, 7, 17, WLIT) for x in range(812, 1592, 18)) + P(shape, MINT) + f'<clipPath id="rf10"><path d="{shape}"/></clipPath><g clip-path="url(#rf10)">' + P('M740 456Q900 410 984 312L1024 238H1090Q1040 380 880 456Z', MLIT, 'opacity=".75"') + P('M1660 456Q1500 410 1416 312L1376 238H1340Q1370 380 1510 456Z', MDK, 'opacity=".6"')
    s += ''.join(L(f'M{742 + (y - 238) * -1.1 + 218:.0f} {y}Q1200 {y + 10} {1658 + (y - 238) * 1.1 - 218:.0f} {y}', MDK, 1.5, 'opacity=".7"') for y in range(250, 456, 11)) + ''.join(L(f'M{q.uniform(780, 1620):.0f} {q.uniform(300, 420):.0f}q3 14 -1 {q.uniform(16, 40):.0f}', q.choice(('#D3F2E2', '#4B8C76')), 4, 'opacity=".35"') for _ in range(20)) + '</g>' + L('M748 446Q900 422 1028 437Q1100 436 1138 399Q1170 371 1200 371Q1230 371 1262 399Q1300 436 1372 437Q1500 422 1652 446', MLIT, 5) + L('M752 456Q900 432 1028 447Q1100 446 1138 409Q1170 381 1200 381Q1230 381 1262 409Q1300 446 1372 447Q1500 432 1648 456', MDK, 5)
    # under the curve of the porch roof
    s += P('M1040 452Q1108 450 1146 414Q1174 388 1200 388Q1226 388 1254 414Q1292 450 1360 452L1352 470H1048Z', WDK) + P('M1084 470Q1140 462 1200 412Q1260 462 1316 470Z', WLIT) + P('M1186 424H1214L1206 452H1194Z', WOOD) + R(1052, 462, 296, 14, '#8C7662')
    # the gable behind, with its lattice, then the ridge
    s += P('M1052 330Q1150 312 1200 214Q1250 312 1348 330L1330 342Q1246 322 1200 250Q1154 322 1070 342Z', MLIT) + P('M1070 342Q1154 322 1200 250Q1246 322 1330 342L1322 350H1078Z', '#C9B49A') + '<clipPath id="gb10"><path d="M1108 344Q1166 320 1200 272Q1234 320 1292 344Z"/></clipPath><g clip-path="url(#gb10)">' + lattice(1104, 264, 192, 84, 17) + '</g>' + P('M1190 262Q1200 250 1210 262L1206 288L1200 296L1194 288Z', WOOD) + cap(1200, 222, 1.05) + R(996, 226, 408, 14, MDK, 3) + R(996, 226, 408, 5, MLIT, 2) + cap(1000, 236, 1.15) + cap(1400, 236, 1.15) + cap(1200, 222, 1.05) + cap(1200, 380, .8)
    # posts, veranda, steps
    s += ''.join(R(x, 470, 17, 206, '#8A7B6D') + R(x, 470, 5, 206, '#AC9C8B') + R(x - 5, 668, 27, 14, '#A8A496') for x in (1076, 1308)) + R(838, 656, 724, 13, '#A08D7A') + R(838, 669, 724, 6, '#5C4A3D') + ''.join(R(x, 674, 15, 40, '#8A7B6D') + R(x - 3, 706, 21, 10, '#B5B1A2') for x in (846, 932, 1018, 1366, 1452, 1536)) + ''.join(R(x, 616, w, 6, '#B3A18D') + R(x, 634, w, 5, '#8A7864') + ''.join(R(p, 610, 8, 48, '#97846F') for p in range(x, x + w + 1, 52)) for x, w in ((838, 216), (1346, 216)))
    return s + ''.join(R(1112 - i * 10, 668 + i * 14, 176 + i * 20, 15, ('#8F7E6C', '#A5937F', '#C3C0B2')[i]) + L(f'M{1112 - i * 10} {669 + i * 14}h{176 + i * 20}', '#D6CDBB', 1.6) for i in range(3))
def toro(x, y, k=1):
    """The stone lantern."""
    return G(f'translate({x} {y}) scale({k})', E(0, 0, 62, 9, '#000', 'opacity=".2"'), R(-48, -22, 96, 22, '#A6A293'), R(-34, -42, 68, 22, '#BAB6A6'), P('M-17 -42L-13 -122H13L17 -42Z', '#B0AC9C'), P('M-13 -122H-3L-5 -42H-17Z', '#CFCBBB'), P('M-32 -122H32L26 -136H-26Z', '#A6A293'), R(-22, -178, 44, 42, '#BAB6A6'), R(-10, -170, 20, 27, '#3C3A32'), P('M-54 -176Q-24 -186 -14 -208H14Q24 -186 54 -176L50 -168H-50Z', '#989485'), P('M-54 -176Q-24 -186 -14 -208H-2Q-10 -184 -30 -172Z', '#C6C2B2'), E(0, -214, 14, 7, '#A6A293'), P('M-9 -218Q-12 -232 0 -242Q12 -232 9 -218Z', '#BAB6A6'))
def monk():
    """Old, stooping, very willing. Drawn facing left; feet at 0,0."""
    return (P('M-26 -8H-6L-8 0H-34ZM8 -8H28L26 0H0Z', '#D9CBAE') + P('M-34 -110Q-42 -160 -26 -182Q-14 -194 4 -194Q36 -192 41 -150L42 -104Z', '#24365F') + P('M-34 -116Q4 -106 42 -114L48 -6Q6 4 -40 -6Z', '#1C2A4B') + L('M-22 -108L-26 -6M-6 -106L-8 -3M12 -106L14 -3M28 -108L33 -5', '#111B34', 2.4) + P('M-35 -122Q4 -111 42 -120V-109Q4 -100 -35 -111Z', '#111B34') + L('M-20 -190L2 -150L-8 -118M-8 -192L-22 -160', '#15213F', 2)
        + P('M-14 -196L4 -200L10 -186L-16 -182Z', '#F3EEE2') + '<g class="nod10">' + P('M-40 -222Q-44 -252 -16 -256Q14 -256 14 -226Q14 -200 -8 -196Q-30 -194 -36 -206L-38 -212L-43 -216Q-44 -220 -40 -222Z', '#E2B48F') + E(4, -222, 5, 8, '#CF9A76') + L('M-36 -231q6 -5 13 -1', '#F6F3EA', 4) + L('M-34 -222q5 -4 10 0', '#4A3226', 2) + L('M-34 -208q8 6 14 -1', '#8E4B3A', 2.2) + L('M-20 -224l5 -2M-20 -220l5 1M-14 -249q-8 -2 -16 3', '#C08C69', 1.4) + '</g>'
        + P('M10 -178Q34 -176 34 -146L28 -78Q6 -72 -10 -84L-8 -122L-42 -132L-38 -146L2 -142Z', '#2C4170') + L('M34 -146L28 -78Q6 -72 -10 -84L-8 -122L-42 -132', '#15213F', 2) + E(-44, -139, 8, 6, '#E2B48F') + '<g class="held10">' + G('translate(-61 -150) scale(.3)', '<g class="ha10">' + pouch('hd10') + '</g><g class="hb10">' + pouch('he10', '#2F6B55', '#1D4839') + '</g>') + '</g>')
def ground():
    """Everything that keeps still; baked to a picture."""
    q = random.Random(1028); s = '<defs><linearGradient id="sk10" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2F8FE0"/><stop offset=".62" stop-color="#6FB9EE"/><stop offset="1" stop-color="#C5E4F3"/></linearGradient></defs>' + R(0, 0, 1600, 700, 'url(#sk10)')
    # the sea, the port, the roofs of the town
    s += P('M0 500Q120 470 300 484T620 496V520H0Z', '#7FA3BC') + R(0, 508, 1600, 200, '#2F78B0') + ''.join(L(f'M{q.uniform(0, 760):.0f} {q.uniform(514, 566):.0f}h{q.uniform(14, 50):.0f}', '#8CC0E2', 1.6) for _ in range(50)) + P('M40 546H330L336 552H36Z', '#E4E2D6') + R(326, 526, 7, 22, '#F4F1E6') + R(326, 522, 7, 6, '#C8413B') + P('M150 536h44l-7 8h-32Z', '#F4F1E6') + R(164, 528, 14, 8, '#C8413B')
    for row in range(4):
        for i in range(20):
            x = -10 + 800 * (i + q.random() * .7) / 20; y = 592 + row * 22 + q.uniform(-5, 5); w = q.uniform(20, 36); h = q.uniform(12, 22); s += R(f'{x:.0f}', f'{y - h:.0f}', f'{w:.0f}', f'{h + 22:.0f}', q.choice(('#EFEADB', '#DEDDD0', '#CED4CB', '#E8D8C3'))) + P(f'M{x - 3:.0f} {y - h:.0f}L{x + w / 2:.0f} {y - h - 9:.0f}L{x + w + 3:.0f} {y - h:.0f}Z', q.choice(('#86503F', '#4F738A', '#66706C', '#94604B', '#5C9C86'))) + R(f'{x + w * .3:.0f}', f'{y - h + 5:.0f}', 4, 5, '#7F9296')
    s += P('M0 690Q400 640 800 648H1600V910H0Z', '#A9A58F') + P('M0 742Q500 716 900 742T1600 736V910H0Z', '#6E9A3E') + P('M0 800Q500 760 1000 800T1600 790V910H0Z', '#5D8A37') + ''.join(L(f'M{x:.0f} {y:.0f}l{q.uniform(-4, 4):.0f} -{q.uniform(7, 13):.0f}', q.choice(('#8FBC4C', '#A9CE5E', '#4C7A30')), 2.2) for x, y in sorted(((q.uniform(0, 1600), q.uniform(752, 896)) for _ in range(900)), key=lambda t: t[1])) + ''.join(C(f'{q.uniform(0, 1600):.0f}', f'{q.uniform(770, 890):.0f}', 2.6, '#F2CF3E') for _ in range(34))
    s += ''.join(R(x, 640, 12, 40, '#EDEBE0') for x in range(0, 560, 40)) + R(0, 648, 560, 7, '#F8F6EC') + R(0, 664, 560, 6, '#DDDACC')
    # a second tree, far right, behind the roofs
    s += tree(random.Random(5), ((1590, 700, -1.75, 9, 26), (1590, 560, -2.4, 6, 14)), size=15) + hall() + lamp(1000, 742) + lamp(1398, 742)
    s += P('M1420 742L1600 736V772L1440 776Z', '#F4F3EC') + ''.join(E(f'{q.uniform(1440, 1600):.0f}', f'{q.uniform(744, 768):.0f}', 4, 2, q.choice(('#fff', '#D5D8D6'))) for _ in range(70)) + ''.join(R(x, 728, 26, 52, '#B9B6A8') + R(x, 728, 26, 7, '#D9D6C8') for x in (1412, 1566))
    s += ''.join(P(f'M{x - w} {y}q{w * .3:.0f} -13 {w} -12t{w} 12q-{w * .4:.0f} 13 -{w} 12t-{w} -12Z', q.choice(('#C9C6B4', '#BBB8A6', '#D6D3C3'))) for x, y, w in ((1130, 762, 52), (1040, 790, 60), (930, 806, 58), (812, 826, 66), (690, 850, 70), (560, 876, 78))) + toro(410, 790, 1.12)
    # the very, very big one
    s += E(640, 772, 270, 24, '#3F6328', 'opacity=".55"') + P('M520 782Q566 740 562 640Q560 540 512 470L470 418L520 396Q566 440 592 486Q604 400 640 330L692 344Q668 420 672 480Q720 420 800 386L822 424Q734 470 706 560Q690 680 726 740Q740 766 776 784Q700 772 672 786Q640 768 604 786Q570 772 520 782Z', '#3E2C2A') + L('M584 760Q612 640 588 540M628 770Q640 640 634 500M676 756Q656 660 676 560M610 480Q626 420 654 360M700 520Q740 450 800 412', '#6B4F48', 5) + L('M570 700q16 6 30 0M600 640q14 6 30 0M640 690q14 6 24 0M604 580q12 6 26 0', '#2A1D1C', 4)
    title = lambda x, y: (.8 if x < 575 and 80 < y < 520 else .1 if y > 236 + max(0, 1010 - x) * .62 + max(0, x - 1420) * .5 and x > 830 else 1)
    limbs = ((496, 410, -2.5, 12, 24), (496, 410, -2.95, 11, 20), (500, 414, 2.95, 9, 15, .01), (560, 440, -2.1, 11, 22), (664, 340, -2.0, 9, 24), (664, 340, -1.45, 9, 24), (664, 340, -.85, 13, 26), (806, 404, -.62, 18, 26, .022), (806, 404, -.95, 16, 22, .01), (740, 440, -.3, 5, 13, .02), (1610, 30, 2.7, 10, 16), (1610, 150, 2.95, 9, 14), (-10, 60, .1, 12, 15), (-10, 250, -.12, 10, 13), (200, -10, .6, 9, 12), (900, -10, .5, 10, 13), (1250, -10, .7, 7, 11))
    s += tree(random.Random(2019), limbs, title)
    # thickest on the left, in front of the limbs, so that the words can be read
    q2 = random.Random(77); spots = []
    while len(spots) < 520:
        x, y = q2.uniform(-10, 640), q2.uniform(-10, 560); edge = min(1, max(0, (585 - x) / 60)) if y > 300 else min(1, max(0, (650 - x) / 160))
        if y < 520 + 26 * math.sin(x / 47) and q2.random() < edge: spots.append((x, y))
    for _ in range(420):
        x, y = q2.uniform(540, 1010), q2.uniform(120, 420)
        if y < 408 + 16 * math.sin(x / 31) - max(0, x - 770) * .95: spots.append((x, y))
    s += ''.join(puff(q2, x, y, q2.uniform(15, 22)) for x, y in spots)
    return s + ''.join(E(f'{x:.0f}', f'{y:.0f}', 5, 2.6, q.choice(PINK[1:]), f'transform="rotate({q.uniform(-40, 40):.0f} {x:.0f} {y:.0f})"') for x, y in ((q.uniform(0, 1600) if q.random() < .5 else q.gauss(760, 260), q.uniform(738, 892)) for _ in range(420)))
def temple():
    q = random.Random(10); s = '<image href="/assets/issues/omamori/hill.jpg" width="1600" height="900"/>'
    s += '<g class="mw10"><g class="mf10">' + G('translate(958 806)', E(0, 2, 58, 8, '#000', 'opacity=".2"'), monk()) + '</g></g>' + G('translate(806 822)', E(0, 2, 58, 8, '#000', 'opacity=".2"'), me())
    s += ''.join(f'<g transform="translate({q.uniform(40, 1640):.0f} {q.uniform(150, 480):.0f})"><path class="pt10" style="--d:{q.uniform(0, 13):.1f}s;--w:{q.uniform(8, 14):.1f}s;--x:{q.uniform(-170, 50):.0f}px;--y:{q.uniform(330, 560):.0f}px" d="M0 0Q7 -7 13 -1Q8 6 0 0Z" fill="{q.choice(PINK[2:])}"/></g>' for _ in range(64))
    return f'<svg class="hill10" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMax slice" role="img" aria-label="An old wooden shrine with mint-green copper roofs, on a hill above a small port. A very, very big cherry tree fills the whole sky with blossom. A visitor holds out a telephone; an old priest in deep blue bends towards it.">{s}</svg>'
def warehouse(q, x):
    """The stone one by the canal, seen square on, lamps lit under the eaves."""
    s = f'<clipPath id="wh10"><path d="M{x} 640V400L{x + 250} 196L{x + 500} 400V640Z"/></clipPath><g clip-path="url(#wh10)">' + R(x, 190, 500, 460, '#3B332C')
    for i in range(26):
        for j in range(-1, 12): s += R(f'{x + j * 46 + (i % 2) * 23}', 196 + i * 17, 43, 14, q.choice(('#6E5D47', '#625340', '#78674F', '#574A3B')), 1)
    s += ''.join(f'<ellipse cx="{x + c}" cy="{y}" rx="{a}" ry="{b}" fill="#FFB347" opacity="{o}"/>' for c, y, a, b, o in ((250, 330, 110, 46, .3), (60, 372, 60, 60, .22), (440, 372, 60, 60, .22))) + '</g>'
    return s + L(f'M{x - 18} 414L{x + 250} 194L{x + 518} 414', '#241F22', 13) + L(f'M{x - 18} 408L{x + 250} 188L{x + 518} 408', '#7E8A99', 2.4) + R(x + 238, 226, 24, 34, '#2A2420') + L(f'M{x + 238} 234h24M{x + 238} 242h24M{x + 238} 250h24', '#6E5D47', 2) + ''.join(R(x + c, 322, 34, 40, '#FFD48A') + R(x + c - 15, 322, 13, 40, '#33292A') + R(x + c + 36, 322, 13, 40, '#33292A') + L(f'M{x + c + 17} 322v40M{x + c} 342h34', '#4A3A2C', 2.4) for c in (130, 336)) + ''.join(L(f'M{x + c} 300v-12h9', '#1B1719', 3) + C(x + c, 303, 5, '#FFE7B0') for c in (190, 220, 250, 280, 310))
def clockhouse(x):
    """Weathered boards, white panels, and a clock that has no hands."""
    s = R(x, 250, 270, 400, '#4B4443') + ''.join(L(f'M{x} {y}h270', '#6C625D', 2) for y in range(258, 640, 9)) + R(x + 34, 258, 202, 92, '#C9CEDA') + ''.join(R(x + 34 + i * 40.4 - 3, 258, 6, 92, '#2B2729') for i in range(6)) + ''.join(R(x + c, 276, 17, 54, '#8E8B90') + P(f'M{x + c + 8.5} 284l7 19l-7 19l-7 -19Z', '#D5D8E0') for c in (46, 86, 167, 207)) + R(x - 8, 240, 286, 12, '#231F23') + ''.join(R(x + c, 362, 88, 66, '#D7D9DF') + R(x + c + 6, 368, 35, 54, '#FFD995') + R(x + c + 47, 368, 35, 54, '#FFD995') + L(f'M{x + c + 6} 386h76M{x + c + 6} 404h76M{x + c + 23} 368v54M{x + c + 64} 368v54', '#D7D9DF', 3) for c in (28, 154)) + R(x + 123, 356, 24, 70, '#7A4224')
    s += P(f'M{x + 58} 240L{x + 135} 208L{x + 212} 240Z', '#C9CEDA') + L(f'M{x + 52} 242L{x + 135} 207L{x + 218} 242', '#3E4A66', 9) + R(x + 108, 150, 54, 60, '#231F23') + P(f'M{x + 88} 128H{x + 182}L{x + 172} 176H{x + 162}V150H{x + 108}V176H{x + 98}Z', '#C9CEDA') + R(x + 84, 122, 102, 8, '#231F23') + P(f'M{x + 132} 122L{x + 135} 74L{x + 138} 122Z', '#231F23') + R(x + 113, 154, 44, 48, '#FFF3D2') + C(x + 135, 178, 19, '#FFF9E8') + f'<circle cx="{x + 135}" cy="178" r="19" fill="none" stroke="#231F23" stroke-width="1.800"/>'
    return s + ''.join(L(f'M{x + 135 + 12 * math.sin(a):.1f} {178 - 12 * math.cos(a):.1f}L{x + 135 + 16.5 * math.sin(a):.1f} {178 - 16.5 * math.cos(a):.1f}', '#231F23', 3 if i % 3 == 0 else 1.4) for i, a in ((i, i * math.tau / 12) for i in range(12))) + C(x + 135, 178, 1.6, '#231F23')
def crow(x, y):
    return f'<g class="crow10" transform="translate({x} {y})">' + P('M-28 -46Q-46 -42 -50 -38Q-44 -34 -32 -36Q-34 -18 -18 -4L-14 -2L4 0Q18 10 32 34Q36 18 26 -6Q18 -36 -4 -52Q-20 -60 -28 -46Z', '#0B0D13') + L('M-6 -34Q12 -20 20 4', '#2C3850', 2) + L('M-10 -2v9M-2 -1v9', '#0B0D13', 3) + C(-25, -44, 1.8, '#8FB4D8') + '</g>'
def foot():
    """Down in the town at dusk: the stone warehouse, the clock, and the one-car train going over the painted bridge."""
    q = random.Random(1007); s = '<defs><linearGradient id="dk10" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#14304A"/><stop offset=".45" stop-color="#2C6D9E"/><stop offset=".72" stop-color="#8FBFD6"/></linearGradient></defs>' + R(-400, 0, 2400, 700, 'url(#dk10)') + ''.join(C(f'{q.uniform(-400, 2000):.0f}', f'{q.uniform(0, 120):.0f}', f'{q.uniform(.7, 1.6):.1f}', '#E9F2F6', f'opacity="{q.uniform(.3, .8):.2f}"') for _ in range(50)) + P('M-400 420Q-60 300 300 380T900 350T1500 390T2000 340V700H-400Z', '#27506E')
    lit = lambda x, y: R(f'{x:.0f}', f'{y:.0f}', 6, 7, q.choice(('#FFD98A', '#FFC46B', '#FFEFC4')), 0, f'class="tw10" style="--d:{q.uniform(0, 6):.1f}s;--w:{q.uniform(3, 7):.1f}s"')
    for i in range(34):
        x = -400 + 2400 * i / 34; w = 72; h = q.uniform(20, 84); s += R(f'{x:.0f}', f'{430 - h:.0f}', w, 260, q.choice(('#22394F', '#1D3245', '#28425A'))) + P(f'M{x - 5:.0f} {430 - h:.0f}L{x + 36:.0f} {410 - h:.0f}L{x + 77:.0f} {430 - h:.0f}Z', '#182838') + ''.join(lit(x + q.uniform(8, 58), 430 - h + q.uniform(8, 50)) for _ in range(3))
    s += warehouse(q, 300) + clockhouse(1010) + R(-400, 560, 2400, 140, '#16202B')
    # poles and wires, and the crow
    s += ''.join(R(x - 5, 150, 10, 500, '#141A22') + R(x - 44, 176, 88, 6, '#141A22') + R(x - 34, 204, 68, 6, '#141A22') + R(x + 8, 222, 20, 32, '#1E2731', 4) for x in (216, 904, 1420)) + ''.join(L(f'M-484 {y}Q-134 {y + 40} {216 + d} {y}Q{560 + d} {y + 44} {904 + d} {y}Q{1162 + d} {y + 36} {1420 + d} {y}Q1760 {y + 40} 2100 {y}', '#141A22', 1.8) for y, d in ((176, -38), (176, 38), (204, -30), (204, 30))) + crow(934, 168)
    # the bridge, painted in triangles, rusty at the seams
    s += R(-400, 606, 2400, 100, '#8A4A2C')
    for i in range(34):
        x = -400 + i * 74; c = ('#D9743A', '#6E9B45', '#3F7FB0', '#D25A3A', '#D9A23E', '#4F9A8A'); s += P(f'M{x} 700L{x + 37} 618L{x + 74} 700Z', c[i % 6]) + P(f'M{x + 37} 618H{x + 111}L{x + 74} 700Z', c[(i * 5 + 2) % 6])
    s += ''.join(R(x, 612, 7, 90, '#5E3322', 0, 'opacity=".75"') for x in range(-400, 2000, 148)) + R(-400, 604, 2400, 14, '#6E3D28') + L('M-400 604H2000', '#C98A5C', 2.4)
    car = R(0, 392, 1000, 196, '#EDE3CC', 14) + R(0, 392, 1000, 20, '#C9BD9F', 10) + R(0, 516, 1000, 30, '#A93A32') + R(20, 588, 960, 10, '#30383C') + ''.join(C(x, 592, 15, '#1B2226') + C(x, 592, 6, '#5A666B') for x in (110, 170, 830, 890)) + ''.join(R(x, 424, 92, 78, '#FFDF9A', 6) + L(f'M{x + 46} 424V502', '#C9BD9F', 3) + L(f'M{x} 440H{x + 92}', '#E8B965', 2) for x in range(150, 780, 108)) + ''.join(R(x, 418, 62, 166, '#D8CCB0', 4) + R(x + 11, 430, 40, 70, '#FFDF9A', 4) for x in (62, 876)) + C(988, 566, 8, '#FFF3C4') + P('M988 566L1360 520V640Z', '#FFF3C4', 'opacity=".2"')
    x = 366 + 23; car += G(f'translate({x - 4} 502)', P('M-24 0Q-26 -26 -10 -30H8Q22 -26 22 0Z', '#A9BF94'), C(2, -42, 13, SKIN), P('M15 -47Q10 -60 -2 -59Q-17 -57 -16 -40Q-16 -16 -22 0H-8Q-4 -26 2 -44Q9 -43 15 -47Z', HAIR)) + G(f'translate({x + 32} 442) scale(.24)', '<g class="ha10">' + pouch('tr10') + '</g><g class="hb10">' + pouch('ts10', '#2F6B55', '#1D4839') + '</g>')
    rail = R(-400, 562, 2400, 5, '#E8E2D2') + R(-400, 582, 2400, 4, '#CFC8B6') + ''.join(R(x, 562, 5, 44, '#E8E2D2') for x in range(-400, 2000, 74))
    return f'<section class="foot10"><svg viewBox="0 0 1600 700" preserveAspectRatio="xMidYMax slice" role="img" aria-label="Dusk in the town. A small train with lit windows crosses a bridge painted in coloured triangles, past a stone warehouse and a wooden house whose clock has no hands. A crow sits on the wires. In one window sits a passenger with the charm hanging beside them.">{s}<g class="car10">{car}</g>{rail}</svg></section>'
def cover():
    q = random.Random(3); s = '<defs><linearGradient id="cv10" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2F8FE0"/><stop offset="1" stop-color="#BFE2F4"/></linearGradient></defs>' + R(0, 0, 900, 1200, 'url(#cv10)') + R(0, 1072, 900, 60, '#A9A58F') + R(0, 1118, 900, 90, '#5D8A37') + G('translate(-560 420) scale(1)', hall(), lamp(1000, 742)) + ''.join(L(f'M{q.uniform(0, 900):.0f} {q.uniform(1130, 1198):.0f}l{q.uniform(-4, 4):.0f} -12', '#8FBC4C', 3) for _ in range(160))
    s += tree(random.Random(12), ((910, 520, -2.7, 13, 40), (910, 520, 2.95, 13, 30), (910, 200, 2.8, 13, 24), (-10, 420, -.4, 11, 26), (-10, 100, .2, 12, 18), (500, -10, 1.2, 8, 16), (910, 60, 2.9, 12, 16)), lambda x, y: .06 if y > 640 and x > 330 else .25 if 255 < x < 345 and y < 560 else 1, size=22)
    return s + G('translate(118 400) rotate(5 200 0) scale(3)', '<path d="M22 104V200Q22 214 32 214H104Q112 214 112 204V104Z" fill="#17302B" opacity=".4"/>', L('M57 -160V4M63 -160V4', '#F4EEDF', 3), pouch('cvp10'))
def bake(root):
    """The hill keeps still, so it is one picture. Delete omamori/hill.jpg to have it painted again."""
    import subprocess, tempfile, pathlib
    out = pathlib.Path(root) / 'omamori' / 'hill.jpg'
    if out.exists(): return
    f = pathlib.Path(tempfile.mkdtemp()) / 'h.svg'; f.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" width="2560" height="1440">{ground()}</svg>'); subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '78', str(f), '--out', str(out)], check=True, capture_output=True)

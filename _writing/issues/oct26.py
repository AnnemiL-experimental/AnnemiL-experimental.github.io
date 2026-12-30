"""October 2026: the moment of a stimulation as the big bang, and everything after it cooling down.
glow/brain.jpg is their own data: 40 moments of the left hemisphere cut from the video of 6 October (8 x 5, 164 x 116 each)."""
import math, random
from things import P, L, R, C, G, lg

DOWN = 'x2="0" y2="1"'
E_ = lambda x, y, rx, ry, f, o=1: f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" opacity="{o}"/>'
HEAT = ((0, 'FFFDF0'), (.1, 'FFF3AE'), (.24, 'FFCB3A'), (.42, 'F88F1F'), (.6, 'DC4B1B'), (.76, '8E2422'), (.9, '4B1E2C'), (1, '2B2230'))
WARM = ((0, 'FFFDF0'), (.1, 'FFF3AE'), (.24, 'FFD04C'), (.42, 'FF9E3D'), (.6, 'F97B50'), (.76, 'E88C80'), (.9, 'D2A5A8'), (1, 'BDB4C4'))
def at(stops, t):
    for (a, p), (b, q) in zip(stops, stops[1:]):
        if t <= b:
            k = (t - a) / (b - a); return '#' + ''.join(f'{round(int(p[i:i+2], 16) * (1 - k) + int(q[i:i+2], 16) * k):02X}' for i in (0, 2, 4))
    return '#' + stops[-1][1]
def lum(c):
    v = [int(c[i:i+2], 16) / 255 for i in (1, 3, 5)]; v = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in v]; return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]
def heat(t):
    """Panel, the ink on it, and the lighter shade for words that stand in the dark by themselves."""
    bg = at(HEAT, t); return bg, '#160806' if (lum(bg) + .05) / .053 > 1.05 / (lum(bg) + .05) else '#FFF6E8', at(WARM, t)

# ── the ten silent days: the desk at night, eight brains still running on the laptop ──
def desk(fox):
    d = '<defs>' + lg('wl15', (0, '#17101C'), (1, '#2E1A26'), d=DOWN) + lg('tb15', (0, '#8A5A3E'), (.35, '#6C4030'), (1, '#3A2020'), d=DOWN) + lg('mt15', (0, '#2F8A5E'), (1, '#1C5C42')) + lg('ev15', (0, '#E8AE34'), (1, '#A96A1B')) + lg('st15', (0, '#EADFC8'), (.6, '#C9B999'), (1, '#8F7E66')) + lg('lp15', (0, '#38486E'), (1, '#1C2542'), d=DOWN) + lg('bt15', (0, '#C9CEDA'), (.3, '#FFFFFF'), (.7, '#DDE1EA'), (1, '#8F96AC'), d='x2="1" y2="0"') + '<radialGradient id="gw15"><stop offset="0" stop-color="#FFE9C8" stop-opacity=".62"/><stop offset=".45" stop-color="#F9A058" stop-opacity=".2"/><stop offset="1" stop-color="#F9A058" stop-opacity="0"/></radialGradient></defs>'
    wall = R(-200, 0, 2000, 470, 'url(#wl15)') + R(-200, 452, 2000, 330, 'url(#tb15)') + R(-200, 452, 2000, 5, '#B07A54')
    rnd = random.Random(15); grain = ''.join(L(f'M{x} {y}q{w / 2} {rnd.uniform(-5, 5):.0f} {w} 0', '#2B1514', 1.6, .28) for x, y, w in ((rnd.randrange(-200, 1600), rnd.randrange(480, 750), rnd.randrange(90, 380)) for _ in range(54)))
    # envelopes and the cutting mat, leaning on the wall
    mat = G('translate(168 176) rotate(7)', R(-54, 34, 190, 262, 'url(#ev15)', 4) + L('M-54 40L40 130L136 40', '#8E5716', 3) + G('translate(60 -8) rotate(-3)', R(0, 0, 196, 292, 'url(#mt15)', 7) + L(''.join(f'M{x} 12V280' for x in range(18, 190, 20)) + ''.join(f'M12 {y}H184' for y in range(20, 284, 20)), '#BFE6CF', 1.2, .5) + L('M12 12H184V280H12Z', '#DDF3E4', 2, .8)) + G('translate(214 78) rotate(5)', R(0, 0, 118, 212, '#F2EADB', 2) + R(10, 6, 118, 208, '#FFFAEE', 2) + L('M24 40H112M24 56H104M24 72H110M24 104H88', '#B9AD9C', 3)))
    box = E_(548, 468, 62, 12, '#1D0F12', .5) + P('M490 372Q490 346 548 346T606 372V452Q604 470 548 470T490 452Z', 'url(#st15)') + P('M488 378Q488 344 548 344T608 378Q606 398 548 398T488 378Z', '#F6EFDF') + L('M490 392Q500 410 548 410T606 392', '#9C8B72', 2.4)
    # the pen holder with a face
    pens = L('M676 300L650 170', '#2A2F3A', 9) + L('M690 300L694 152', '#C23A2C', 8) + L('M704 300L722 176', '#E9E2D2', 8) + L('M716 304L752 188', '#2F6FA8', 8) + P('M752 188L757 172L760 191Z', '#F0D9B0') + L('M694 152V136', '#EFD8AE', 4) + L('M664 300L632 204', '#5B4A3C', 7) + P('M632 204Q620 186 626 172Q638 182 639 201Z', '#E8E1D6')
    face = E_(696, 472, 72, 12, '#1D0F12', .5) + pens + P('M636 292L756 292L750 470L642 470Z', 'url(#st15)') + P('M636 292L756 292L752 304L640 304Z', '#6F604D') + L('M652 352Q666 342 684 353M708 353Q726 342 740 352', '#8B795F', 5) + P('M656 366Q668 356 682 367Q670 376 656 366ZM710 367Q724 356 736 366Q724 376 710 367Z', '#F6EEDC') + L('M656 367Q670 376 682 367M710 367Q724 376 736 366', '#6F5F4A', 3) + P('M690 350L686 398Q684 412 696 413Q710 412 707 398L702 350Z', '#F4EAD6') + L('M702 350L708 400Q708 412 696 413', '#927F64', 3.4) + P('M674 434Q686 425 696 430Q706 425 718 434Q706 446 696 446T674 434Z', '#B49D7E') + L('M674 434Q696 438 718 434', '#6F5F4A', 2.6)
    mesh = P('M1000 262L1094 262L1086 470L1008 470Z', '#8E97A4') + L(''.join(f'M{x} 266L{x + 60} 466M{x + 60} 266L{x} 466' for x in range(960, 1100, 14)), '#4A525F', 1.6, .8)
    mesh = '<clipPath id="ms15"><path d="M1000 262L1094 262L1086 470L1008 470Z"/></clipPath>' + E_(1047, 472, 56, 10, '#1D0F12', .5) + L('M1030 300L1016 158', '#D9B44A', 7) + L('M1052 300L1062 140', '#30303A', 8) + L('M1070 300L1098 176', '#3F8F72', 7) + f'<g clip-path="url(#ms15)">{mesh}</g>' + L('M1000 262L1094 262', '#C9D0DA', 6)
    # a bottle of meal replacement, empty
    label = ''.join(f'M{1346 + q % 3} {y}Q1392 {y + 13} {1438 - (y * 7) % 23} {y + 1}' for q, y in enumerate(range(560, 640, 9)))
    bottle = E_(1392, 676, 64, 13, '#170A0C', .55) + P('M1352 452H1432V470Q1434 482 1444 494Q1452 508 1450 528L1444 560V648Q1444 676 1392 676T1340 648V560L1334 528Q1332 508 1340 494Q1350 482 1352 470Z', 'url(#bt15)') + P('M1335 522Q1392 542 1449 522L1446 544Q1392 564 1338 544Z', '#2A4C9A') + L(label, '#4F6096', 3.2, .8) + P('M1340 640Q1392 658 1444 640V650Q1392 668 1340 650Z', '#2A4C9A') + P('M1346 466Q1392 482 1438 466V480Q1392 496 1346 480Z', '#2F5BC0') + P('M1354 432H1430V462Q1392 474 1354 462Z', '#E6E9F1') + L('M1354 446Q1392 458 1430 446', '#A9B0C4', 3) + E_(1392, 432, 38, 9, '#FFFFFF') + E_(1392, 432, 31, 6.500, '#8890A6') + G('translate(1520 690) rotate(-14)', E_(0, 6, 36, 11, '#170A0C', .5) + P('M-34-8V4Q0 16 34 4V-8Z', '#D5DAE6') + E_(0, -8, 34, 10, '#F8F9FD'))
    # the phone: once in a while it lights up
    phone = G('translate(300 604)', P('M10 0L246 0Q258 0 262 10L300 116Q304 128 290 128L22 128Q8 128 7 116L-2 12Q-3 0 10 0Z', '#0B0910') + P('M14 8L242 8L286 118L22 118Z', '#15121C') + f'<g class="ring15">{P("M14 8L242 8L286 118L22 118Z", "#B9C6DC")}{P("M34 44L236 44Q242 44 244 50L254 78Q256 86 248 86L44 86Q37 86 36 80L30 50Q29 44 34 44Z", "#F7F9FD")}{C(58, 65, 12, "#3E8FD0")}{L("M84 58H196M85 72H160", "#8996AC", 5)}{L("M112 24H168", "#5D6B84", 8)}</g>')
    lap = E_(800, 706, 330, 20, '#170A0C', .6) + R(528, 186, 544, 366, '#10131F', 16) + R(524, 182, 544, 366, 'url(#lp15)', 16) + R(540, 198, 512, 334, '#FFFFFF', 4) + '<foreignObject x="540" y="198" width="512" height="334"><div xmlns="http://www.w3.org/1999/xhtml" class="vid15"></div></foreignObject>' + P('M520 550H1072L1146 686Q1148 700 1132 700H460Q444 700 446 686Z', 'url(#lp15)') + P('M560 566H1032L1064 628H528Z', '#121829') + L(''.join(f'M{556 - i * 8} {580 + i * 13}H{1036 + i * 8}' for i in range(4)), '#5A6C99', 7, .55).replace('stroke-linecap="round"', 'stroke-dasharray="25 6"') + P('M720 640H872L884 682H708Z', '#26314F') + L('M446 690H1146', '#7C8DB8', 2.4, .8)
    cable = L('M448 640C380 600 330 566 296 520S170 494 40 520S-120 560 -200 540', '#0E0A10', 7)
    return f'<svg class="desk15" viewBox="0 0 1600 760" preserveAspectRatio="xMidYMax slice" role="img" aria-label="The desk at night: a laptop with eight brains on it, a pen holder with a face, an empty bottle, the little plush fox, and a phone that lights up.">{d}{wall}{grain}{mat}{box}{G('translate(64 0)', mesh)}{cable}<ellipse class="lit15" cx="800" cy="420" rx="860" ry="470" fill="url(#gw15)"/>{fox}{lap}{G("translate(-440 30)", face)}{phone}{bottle}</svg>'

# ── reeds, and somewhere among them an Insulindian phasmid ──
def reed(rnd, x, base, h, tone, w):
    k = rnd.uniform(-.06, .1); tx, ty = x + h * k, base - h; s = L(f'M{x:.0f} {base}Q{x + h * k * .3:.0f} {base - h * .6:.0f} {tx:.0f} {ty:.0f}', tone[0], w)
    for _ in range(rnd.choice((1, 2, 2))):
        q = rnd.uniform(.25, .7); px, py = x + h * k * q * q, base - h * q; dx = rnd.choice((-1, 1)) * rnd.uniform(40, 92) * w / 4; s += P(f'M{px:.0f} {py:.0f}Q{px + dx * .5:.0f} {py - 46:.0f} {px + dx:.0f} {py - rnd.uniform(6, 40):.0f}Q{px + dx * .5:.0f} {py - 30:.0f} {px:.0f} {py + 8:.0f}Z', tone[0])
    if rnd.random() < .72:
        lean = rnd.uniform(8, 26) * w / 4; n = 9
        s += ''.join(L(f'M{tx + lean * i / n * .5:.0f} {ty + 6 - i * 7 * w / 4:.0f}q{(12 - i) * w / 5 + lean * .3:.0f} {-2 + i * .5:.0f} {(17 - i * 1.300) * w / 4 + lean * .4:.0f} {(12 - i) * w / 4:.0f}M{tx + lean * i / n * .5:.0f} {ty + 6 - i * 7 * w / 4:.0f}q{-(9 - i * .8) * w / 5:.0f} {-3:.0f} {-(10 - i) * w / 4:.0f} {(11 - i) * w / 4:.0f}', tone[1], 2.6 * w / 4) for i in range(n))
    return s
def reeds():
    rnd = random.Random(1025); out = []
    for i, (n, lo, hi, w, base, tone) in enumerate(((80, 210, 330, 2.6, 640, ('#7A2F30', '#A8483A')), (64, 280, 440, 3.6, 700, ('#4C1C28', '#8A3430')), (34, 340, 560, 5.200, 780, ('#1C0C16', '#4A1A24')))):
        xs = sorted(rnd.uniform(-40, 1640) for _ in range(n)); clumps = [[], [], [], []]
        for x in xs:
            if i == 2 and 860 < x < 1240: continue
            clumps[rnd.randrange(4)].append(reed(rnd, x, base, rnd.uniform(lo, hi), tone, w))
        out.append(''.join(f'<g class="rd15" style="--d:{5.5 + rnd.random() * 3:.1f}s;--w:{-rnd.random() * 6:.1f}s;--a:{.5 + i * .35:.2f}deg">{"".join(c)}</g>' for c in clumps))
    leg = lambda x, y, kx, ky, fx, fy, a, c: f'<g class="lg15 {c}" style="--a:{a}deg;transform-origin:{x}px {y}px">{L(f"M{x} {y}L{kx} {ky}L{fx} {fy}", "#4C1C28", 4.6)}{L(f"M{fx} {fy}l{9 if fx > x else -9} 5", "#4C1C28", 4)}</g>'
    bug = (leg(2, 236, 22, 120, 34, 6, 38, 'a') + leg(-2, 236, -20, 126, -28, 22, -34, 'b') + leg(3, 330, 36, 250, 46, 470, -24, 'b') + leg(-3, 330, -34, 262, -44, 470, 22, 'a') + leg(3, 392, 26, 330, 30, 476, -20, 'a') + leg(-3, 392, -24, 336, -26, 476, 18, 'b')
           + P('M-5 214Q-7 300-6 380Q-5 440 0 470Q6 440 6 380Q7 300 5 214Z', '#4C1C28') + L('M-5 262H5M-6 322H6M-6 372H6M-5 414H5', '#8A3430', 2.6) + P('M-4 470Q-14 486-10 498M4 468Q12 484 10 496', 'none', '#4C1C28', 4)
           + f'<g class="hd15">{P("M-6 218Q-9 196 0 188Q9 196 6 218Z", "#4C1C28")}<g class="ey15">{C(-4.500, 199, 2.600, "#FFCB3A")}{C(4.500, 199, 2.600, "#FFCB3A")}</g>{L("M-2 190Q-14 130-6 62M2 190Q16 134 12 70", "#6E2A2E", 2.6)}</g>')
    water = P('M-40 612Q400 596 800 610T1640 604V800H-40Z', '#35131F') + ''.join(L(f'M{rnd.randrange(0, 1500)} {rnd.randrange(626, 700)}h{rnd.randrange(40, 190)}', '#E2602A', 2.4, round(rnd.uniform(.2, .6), 2)) for _ in range(34))
    return f'<div class="fen15"><i class="dots15"></i><svg viewBox="0 0 1600 760" preserveAspectRatio="xMidYMax slice" role="img" aria-label="Reeds in the last light.">{C(1010, 560, 120, "#FFB23A", .9)}{C(1010, 560, 86, "#FFE07A")}{water}{out[0]}{out[1]}<g class="ph15" tabindex="0" role="button" aria-label="One of these reeds is a stick insect."><rect x="960" y="170" width="190" height="560" fill="transparent"/><g class="wk15"><g transform="translate(1052 216)">{bug}</g></g></g>{out[2]}</svg></div>'

# ── the mountain ──
def ridge(rnd, y, amp, step, x0=-20, x1=1640):
    pts = []; x = x0; a, b, c = (rnd.uniform(0, 6) for _ in range(3))
    while x <= x1:
        pts.append((x, y - amp * (.55 * math.sin(x / 260 + a) + .3 * math.sin(x / 97 + b) + .15 * math.sin(x / 41 + c)) - abs(math.sin(x / 150 + b)) * amp * .7 + rnd.uniform(-amp, amp) * .05)); x += step
    return pts
line = lambda pts: 'M' + 'L'.join(f'{x:.0f} {y:.0f}' for x, y in pts)
SLOPE = lambda x: 640 - 150 * math.sin((x - 180) / 1500 * math.pi) + 24 * math.sin(x / 130)
def terrace(i, x): return SLOPE(x) + 26 + i * (30 + i * 4.2) + 9 * math.sin(x / 170 + i * 1.3) + 5 * math.sin(x / 61 + i)
def hut(x, y, s, flip=1):
    rnd = random.Random(int(x)); d = '#1B0E0E'
    straw = ''.join(L(f'M{u} {-84 + abs(u) * .16:.0f}L{u * 1.42 + rnd.uniform(-5, 5):.0f} {-14 + rnd.uniform(-6, 9):.0f}', rnd.choice(('#6B4428', '#8A5A30', '#54321F', '#A86F38')), rnd.uniform(3, 5.5)) for u in range(-84, 88, 4))
    return G(f'translate({x} {y}) scale({s * flip} {s})', E_(0, 62, 140, 12, '#0C0508', .6) + P('M-96-22H96L92 62H-92Z', '#5B3626') + P('M-96-22H96V-4Q0 10-96-4Z', '#2A1614') + L('M-60 16h26M24 34h30M-80 44h18M58 8h20', '#7A4A32', 3, .6) + P('M-22 62V-2H18V62Z', d) + P('M-22 62V-2H-4L-8 62Z', '#3C2218') + P('M46 8H74V30H46Z', d) + L('M55 8V30M65 8V30', '#5B3626', 2.6) + P('M-88-84Q0-96 88-84L128-10Q96 4 64-6T0-6T-64-6T-128-10Z', '#4A2C1C') + straw + L('M-90-85Q0-98 90-85', '#B87C40', 6))
def hill():
    rnd = random.Random(1003); s = '<defs>' + lg('sk15', (0, '#0C0A12'), (.4, '#241426'), (.62, '#6A2529'), (.74, '#C4491F'), d=DOWN) + lg('fl15', (0, '#3A1A1C'), (1, '#120A10'), d=DOWN) + '</defs>' + R(0, 0, 1600, 900, 'url(#sk15)')
    for y, amp, col, hi in ((430, 74, '#7D2C28', '#A83E28'), (486, 84, '#541F28', '#75292A'), (548, 70, '#361724', '#4E1E28')):
        pts = ridge(rnd, y, amp, 14); s += P(line(pts) + 'L1640 900H-20Z', col)
        for q in range(3, len(pts) - 6):
            x, v = pts[q]
            if v <= min(u for _, u in pts[q-3:q+4]) or (v < pts[q-1][1] and rnd.random() < .16):
                h = rnd.uniform(90, 230); w = h * rnd.uniform(.5, .9); spur = [(x + w * .16 * t + rnd.uniform(-7, 7), v + h * t) for t in (.25, .5, .75, 1)]
                right = [(a_, b_) for a_, b_ in pts[q+1:] if a_ < x + w * .8]
                s += P(line([(x, v)] + right + [(x + w, v + h * .72), (x + w * .62, v + h * .6), (x + w * .5, v + h * .95)] + spur[::-1]) + 'Z', '#1A0A14').replace('<path', '<path opacity=".2"')
                s += P(line([(x, v)] + spur + [(x - w * .2, v + h * .7), (x - w * .3, v + h * .42)]) + 'Z', hi).replace('<path', '<path opacity=".38"')
    s += P(line([(x, SLOPE(x)) for x in range(-20, 1641, 16)]) + 'L1640 900H-20Z', 'url(#fl15)')
    for i in range(7):
        top = [(x, terrace(i, x)) for x in range(-20, 1641, 20)]; low = [(x, y + 9 + i * 1.6) for x, y in top]
        s += P(line(top) + 'L' + 'L'.join(f'{x:.0f} {y:.0f}' for x, y in low[::-1]) + 'Z', '#0B0609')
        s += L(''.join(f'M{x:.0f} {terrace(i, x) - 1:.0f}l{rnd.uniform(-3, 3):.0f} {-rnd.uniform(4, 9 + i * 2.2):.0f}' for x in (rnd.uniform(0, 1600) for _ in range(190))), rnd.choice(('#5A2C1E', '#6E3A20')), 1.6 + i * .16, .8)
    trunk = P('M1296 604Q1304 520 1290 452L1302 452Q1316 520 1318 604Z', '#120A0E') + L('M1300 520Q1340 470 1392 452M1296 488Q1262 440 1224 430M1296 456Q1292 410 1312 372M1304 440Q1336 408 1346 380M1350 474Q1372 446 1372 424M1256 444Q1240 420 1242 402', '#120A0E', 6) + L('M1392 452q24-4 36-18M1346 380q8-16 22-22M1312 372q-4-18 6-30M1224 430q-18-2-30-14M1372 424q8-10 8-24M1242 402q-8-12-6-24', '#120A0E', 3)
    return s + trunk + hut(1190, 560, .82, -1) + hut(1010, 566, 1.12) + hut(850, 580, .7)
def embers():
    rnd = random.Random(3); out = []
    while len(out) < 230:
        i = rnd.randrange(7); x = rnd.uniform(10, 1590)
        if 740 < x < 1320 and terrace(i, x) < 646: continue
        if math.sin(x / 210 + i * 1.9) + rnd.uniform(-.5, .5) > .1: out.append((round(x), round(terrace(i, x) - rnd.uniform(0, 5)), i))
    return ' '.join(f'{a},{b},{c}' for a, b, c in out)

def cover(root):
    """The brain in dots, at 97 ms, over the snow. Reads the sheet the page itself uses."""
    import subprocess, tempfile, pathlib, struct
    t = pathlib.Path(tempfile.mkdtemp()); subprocess.run(['sips', '-s', 'format', 'bmp', str(root / 'glow/brain.jpg'), '--out', str(t / 'b.bmp')], check=True, capture_output=True)
    b = (t / 'b.bmp').read_bytes(); off, = struct.unpack_from('<I', b, 10); w, h = struct.unpack_from('<ii', b, 18); n = struct.unpack_from('<H', b, 28)[0] // 8; st = (w * n + 3) // 4 * 4; up = h > 0; h = abs(h)
    def px(x, y): o = off + (h - 1 - y if up else y) * st + x * n; return b[o + 2], b[o + 1], b[o]
    k = 18; rnd = random.Random(6); s = R(0, 0, 900, 1200, '#0B0910'); c = 10; X0, Y0, S = 40, 585, 5.62
    for j in range(121):
        for i in range(91):
            x, y = i * c + (j % 2) * c / 2, j * c; u, v = (x - X0) / S + 9, (y - Y0) / S + 8; p = (0, 0, 0)
            if 0 <= u < 164 and 0 <= v < 116: p = px(int(u) + k % 8 * 164, int(v) + k // 8 * 116)
            if max(p) > 60:
                hot = max(p) - min(p) > 60; r = 5.6 if hot else 2 + p[0] / 255 * 3.4; s += C(f'{x:g}', f'{y:g}', f'{r:.1f}', '#%02X%02X%02X' % (p if hot else tuple(int(z * .72 + a) for z, a in zip(p, (8, 4, 14)))))
            elif rnd.random() < .55:
                z = rnd.random() ** 3; d = math.hypot(x - 450, y - 880) / 900; q = at(((0, 'E8692A'), (.5, '7C3340'), (1, '5A5470')), min(1, d * 1.2)); s += C(f'{x:g}', f'{y:g}', f'{.7 + z * 3.4:.1f}', q, round(.35 + z * .65, 2))
    return s
def bake(root):
    """Delete glow/hill.jpg or glow/cover.jpg to have them painted again."""
    import subprocess, tempfile, pathlib
    for name, w, h, W, H, fn in (('hill.jpg', 1600, 900, 2400, 1350, hill), ('cover.jpg', 900, 1200, 900, 1200, lambda: cover(root))):
        if (root / 'glow' / name).exists(): continue
        f = pathlib.Path(tempfile.mkdtemp()) / 'x.svg'; f.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{W}" height="{H}">{fn()}</svg>'); subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '80', str(f), '--out', str(root / 'glow' / name)], check=True, capture_output=True)

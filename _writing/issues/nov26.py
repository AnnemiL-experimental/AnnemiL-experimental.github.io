"""November 2026: the building on Broadway behind its scaffolding, every window lit. Each post is a window.
The flat drawings below are cut into glass by glaze.swift. Delete a picture in assets/issues/glass/ to have it cut again."""
import json, math, pathlib, subprocess, tempfile
from things import P, L, R, C

# one colour in a drawing = one kind of glass: (colours it is cut from, size of a piece, how long, which way it leans, how loosely)
BLUES = ['#1B3FC4', '#2B5BE0', '#5F8CF2', '#DCE6FF', '#F4F6FF', '#1A2E9A', '#7F9BF5', '#B9C9FF', '#3A49C8', '#8E86E6']
GLASS = {
    '#0000FF': (BLUES, 27, 7, 90, 24),                                                             # the windows themselves
    '#0000EE': (['#122A8E', '#1B3FC4', '#23379F', '#2B5BE0', '#3A49C8', '#16246E'], 34, 5.4, 90, 26),   # the same, deeper
    '#FF8866': (['#FFB59A', '#F08A6A', '#FFD3C2', '#E9A0B4', '#F6E4EE'], 27, 5.5, 88, 22),                  # the warm side of a window
    '#FFFFFF': (['#FFFFFF', '#FFF9EA', '#FFF3D6'], 40, 1.8, 20, 60),
    '#FFEE00': (['#FFF6C8', '#FFE98A', '#FFDF62'], 60, 1.4, 0, 90),
    '#FFAA00': (['#FFC23D', '#FFB12B', '#FFD36B', '#F99A2C'], 62, 2.4, 6, 14),
    '#FF5500': (['#F4632A', '#FF7A3C', '#E84A24', '#FF9350'], 62, 3, 3, 10),
    '#DD0044': (['#D8274A', '#C71E4E', '#EC4A5E', '#B01A50'], 62, 3.2, -3, 10),
    '#880055': (['#7C2A6E', '#93347A', '#5E2566', '#A8487F'], 64, 3.2, 3, 10),
    '#330055': (['#38266B', '#2B2160', '#4A2E78', '#23204F'], 70, 3, -2, 10),
    '#003311': (['#14392B', '#1C4A33', '#0F2E2A', '#26563A'], 34, 1.4, 60, 90),                            # trees
    '#223344': (['#26344A', '#2E3E57', '#1E2B40', '#384A66'], 60, 3.4, 90, 12),                            # road
    '#445566': (['#6F7F9C', '#8493AE', '#5C6C8A', '#98A6BE'], 54, 2.4, 8, 30),
    '#DDDDDD': (['#E9ECF2', '#D3D9E4', '#F6F7FA'], 30, 2, 0, 30),
    '#FF0000': (['#FF3B30', '#FF5A48'], 26, 1, 0, 90),
    '#CC8833': (['#D9953F', '#E8AC55', '#C97F2C', '#F2C06E'], 26, 2.3, 14, 26),                            # Li 42
    '#EECC88': (['#F7DDA6', '#FBE9C3', '#EDC98A'], 26, 2.6, 28, 26),
    '#995522': (['#A9642A', '#B8733A', '#8F5120'], 26, 2, 70, 26),
    '#111111': (['#1A1C26', '#242735'], 40, 1.4, 0, 90),
    '#3377CC': (['#2F6FD0', '#4B8AE4', '#1F58B4', '#6BA2EE'], 22, 2.2, 30, 60),
    '#99BBEE': (['#A9C6F5', '#C8DAFA', '#8DB0EC'], 22, 2.4, 0, 40),
    '#117766': (['#1C8573', '#2A9C86', '#126657', '#46B39C'], 48, 2.6, 88, 20),                            # reeds, water
    '#88CCBB': (['#9AD6C6', '#BCE6DA', '#7CC4B2'], 54, 2.8, 0, 16),
    '#66AA33': (['#6FA83C', '#8ABF50', '#568C2E'], 30, 2, 80, 30),
    '#0A0B14': (['#12141F', '#171A28', '#0E1019'], 60, 2, 0, 20),                                         # the wall at night
    '#5A5F6E': (['#5F6678', '#4B5162', '#737A8C'], 60, 5, 0, 4),                                            # planks and poles
    '#774422': (['#7A4B2C', '#8C5A38', '#693D22'], 26, 2, 86, 16),                                        # the trench coat
    '#221144': (['#2A2140', '#352A50', '#1F1833'], 20, 2, 70, 50),                                        # hair
    '#FFCCAA': (['#FFD9BE', '#F7C6A4'], 30, 1.4, 0, 90),
}
W = lambda x, y, w, h, side=.24: R(x, y, w, h, '#0000FF') + (R(x, y, w * side, h, '#FF8866') if side else '')

def swallow(k):
    """One bird, flying up to the right: every long feather is a piece of glass of its own."""
    def feathers(x, y, start, step, n, r0, dr, wide):
        s = ''
        for i in range(n):
            t = math.radians(start + i * step); q = r0 - dr * i; c, z = math.cos(t), math.sin(t); m = q * .66
            s += P(f'M{x} {y}L{x + m * c - wide * z:.0f} {y + m * z + wide * c:.0f}Q{x + q * c - wide * .5 * z:.0f} {y + q * z + wide * .5 * c:.0f} {x + q * c:.0f} {y + q * z:.0f}Q{x + q * .9 * c + wide * z:.0f} {y + q * .9 * z - wide * c:.0f} {x + m * c + wide * z:.0f} {y + m * z - wide * c:.0f}Z', ('#FFFFFF', '#99BBEE')[i % 2])
        t0, t1 = math.radians(start - 4 * (1 if step > 0 else -1)), math.radians(start + (n - 1) * step); q = r0 * .5
        return s + P(f'M{x - 14} {y}L{x + q * 1.12 * math.cos(t0):.0f} {y + q * 1.12 * math.sin(t0):.0f}Q{x + q * 1.0 * math.cos((t0 + t1) / 2):.0f} {y + q * 1.0 * math.sin((t0 + t1) / 2):.0f} {x + q * .8 * math.cos(t1):.0f} {y + q * .8 * math.sin(t1):.0f}L{x + 40} {y}Z', '#3377CC')
    up = feathers(0, -20, -122, 12, 7, 330, 26, 30); down = feathers(-14, 24, 146, -12, 6, 290, 26, 28)
    tail = P('M-62 46Q-150 96 -236 206Q-128 150 -48 78Z', '#3377CC') + P('M-50 62Q-100 146 -128 262Q-62 172 -18 84Z', '#99BBEE')
    body = P('M-78 62Q-54 -8 28 -44Q82 -66 122 -48Q132 -18 98 10Q38 66 -78 62Z', '#3377CC') + P('M-60 62Q14 58 72 22Q100 4 112 -20Q86 -6 60 6Q-6 34 -60 62Z', '#FFFFFF') + P('M92 -8Q118 -10 126 -34Q112 -42 98 -34Z', '#FF5500')
    return f'<g transform="{k}">' + up + down + tail + body + P('M118 -48L160 -52L124 -30Z', '#FFAA00') + C(104, -40, 6, '#111111') + '</g>'
def swallows():
    return R(0, 0, 900, 1000, '#0000EE') + swallow('translate(600 320) rotate(-8) scale(.98)') + swallow('translate(236 770) scale(-.7 .7) rotate(-16)')

def sunset():
    s = R(0, 0, 2000, 800, '#330055') + P('M0 90Q500 60 1000 110T2000 80V500H0Z', '#880055') + P('M0 210Q420 160 900 214T2000 190V600H0Z', '#DD0044') + P('M200 262Q700 232 1120 276Q1500 306 1900 262L1700 330Q1200 350 900 318T200 262Z', '#880055') + P('M0 330Q600 300 1000 340T2000 320V600H0Z', '#FF5500') + P('M300 420Q700 380 1060 404T1700 410V560H300Z', '#FFAA00') + P('M820 486Q1000 400 1180 486Z', '#FFEE00')
    s += P('M0 250Q90 214 150 262Q230 236 270 306Q360 288 400 352Q490 346 520 404Q610 400 650 446Q740 444 790 482H0ZM2000 220Q1900 200 1850 262Q1770 250 1730 316Q1640 310 1600 372Q1520 366 1490 420Q1400 414 1360 456Q1290 452 1230 482H2000Z', '#003311') + R(0, 480, 2000, 320, '#223344')
    s += ''.join(P(f'M{a} 800L{b} 800L{c} 520L{d} 520Z', '#DDDDDD') for a, b, c, d in ((560, 604, 922, 916), (1396, 1440, 1084, 1078)))
    s += P('M0 640L880 482H930L240 800H0ZM2000 640L1120 482H1070L1760 800H2000Z', '#003311')
    def car(x, y, k, c, van=False):
        roof = 'M-78 -44L-58 -108H58L78 -44Z' if not van else 'M-84 -44V-150H84V-44Z'
        return f'<g transform="translate({x} {y}) scale({k})">' + P(roof, c) + P('M-60 -50L-46 -96H46L60 -50Z', '#111111') + R(-94, -46, 188, 62, c, 14) + R(-86, 10, 34, 26, '#111111') + R(52, 10, 34, 26, '#111111') + R(-90, -34, 40, 22, '#FF0000') + R(50, -34, 40, 22, '#FF0000') + '</g>'
    return s + car(966, 522, .3, '#445566') + car(1048, 530, .36, '#223344') + car(890, 590, .72, '#445566', True) + car(1130, 690, 1.24, '#DDDDDD')

def dog():
    """Li 42 in the air, the bone already in her mouth."""
    s = R(0, 0, 1400, 900, '#0000EE') + P('M0 762Q360 720 700 754T1400 736V900H0Z', '#117766')
    tail = P('M372 404Q300 372 236 300Q176 226 92 206Q96 262 130 300Q104 306 84 326Q122 372 178 384Q170 400 172 420Q250 452 380 452Z', '#EECC88') + P('M380 400Q306 366 250 300Q186 222 92 206Q160 250 212 318Q276 402 376 436Z', '#CC8833')
    far = P('M470 500Q440 590 350 646Q300 672 268 716Q286 744 330 728Q360 716 384 694Q500 640 560 552Z', '#995522') + P('M800 500Q880 580 976 590Q1022 584 1056 600Q1068 632 1026 644Q980 652 940 640Q838 622 752 548Z', '#995522')
    body = P('M352 420Q392 330 520 316Q640 326 742 306Q820 280 858 214L972 330Q968 440 916 494Q860 548 760 540Q660 520 580 532Q500 548 430 528Q340 490 352 420Z', '#CC8833')
    near = P('M362 430Q330 520 246 566Q180 584 130 640Q142 676 190 668Q222 660 250 640Q400 606 520 510Q540 440 470 400Q400 388 362 430Z', '#CC8833') + P('M770 440Q860 500 960 484Q1010 466 1052 476Q1076 502 1040 524Q1000 540 956 538Q850 560 746 520Z', '#CC8833')
    fringe = P('M470 524Q620 500 800 520Q770 560 730 552Q700 584 660 562Q620 588 580 562Q520 576 470 524Z', '#EECC88')
    ruff = P('M880 330Q960 372 996 372Q1000 420 968 446Q972 478 934 484Q924 520 880 508Q846 526 816 496Q790 490 786 462Q850 420 880 330Z', '#EECC88')
    head = P('M838 262Q842 178 916 146Q984 122 1034 160Q1056 178 1068 200Q1120 206 1172 222Q1198 234 1192 264Q1184 288 1140 290Q1090 292 1062 314L1050 330Q1096 344 1124 352Q1136 372 1108 386Q1050 400 1000 384Q920 384 872 344Q838 312 838 262Z', '#CC8833')
    ear = P('M900 166Q858 170 832 220Q800 282 806 336Q814 368 846 362Q892 346 922 290Q948 236 936 190Q924 166 900 166Z', '#995522')
    muzzle = P('M1068 200Q1120 206 1172 222Q1198 234 1192 264Q1184 288 1140 290Q1090 292 1056 318Q1026 296 1030 254Q1036 216 1068 200Z', '#EECC88')
    bone = '<g transform="translate(1118 326) rotate(-13)">' + ''.join(C(x, y, 28, '#FFFFFF') for x in (-6, 176) for y in (-18, 18)) + R(-60, -19, 236, 38, '#FFFFFF') + '</g>'
    jaw = P('M1040 350Q1090 352 1128 352Q1140 372 1108 386Q1050 400 1010 384Q1014 360 1040 350Z', '#EECC88')
    return s + tail + far + body + fringe + near + ruff + bone + head.replace('L1050 330Q1096 344 1124 352', 'L1030 356L1124 352') + jaw + ear + muzzle + P('M1160 216Q1200 218 1204 242Q1192 262 1164 252Q1150 232 1160 216Z', '#111111') + C(1022, 214, 13, '#111111')

def birds():
    """Their eight characters: do not cut the crane's legs to lengthen the duck's. Here somebody has."""
    s = R(0, 0, 1400, 900, '#88CCBB') + C(1080, 190, 104, '#FFAA00') + P('M0 640Q340 612 700 640T1400 626V900H0Z', '#117766')
    for x, h, t in ((64, 330, -14), (118, 400, 6), (170, 300, 22), (1260, 380, -18), (1318, 440, 4), (1366, 330, 16), (690, 230, -10), (736, 280, 10)): s += P(f'M{x - 13} 900Q{x - 8} {900 - h * .6:.0f} {x + t * 3} {900 - h}Q{x + 16 + t} {900 - h * .5:.0f} {x + 15} 900Z', '#66AA33')
    # the crane, on a duck's legs
    crane = P('M214 640Q250 520 392 500Q520 492 560 560Q540 660 420 690Q290 706 214 640Z', '#FFFFFF') + P('M214 640Q160 640 110 700Q160 716 214 700Q180 730 176 770Q250 744 292 688Z', '#111111') + P('M500 520Q540 450 508 372Q480 300 530 236Q556 206 590 222Q610 244 582 268Q540 306 562 366Q596 460 556 580Z', '#FFFFFF') + P('M512 300Q500 262 530 236L546 250Q528 280 548 330Q560 370 566 400L530 420Q524 380 512 340Z', '#111111') + P('M540 226Q560 204 588 220L576 236Z', '#FF0000') + P('M592 224L690 246L590 256Z', '#FFAA00') + C(572, 240, 6, '#111111') + P('M356 690H376V738H410V754H340V738H356ZM436 684H456V732H490V748H420V732H436Z', '#FF5500')
    # the duck, on a crane's
    legs = P('M952 470L966 470L978 640L962 838H1010V856H930V838H944L960 640ZM1030 470H1044L1042 640L1052 838H1100V856H1020V838H1034L1024 640Z', '#111111')
    duck = P('M840 392Q860 330 960 344Q1040 350 1076 326Q1130 420 1060 470Q960 510 880 466Q800 440 770 380Q800 396 840 392Z', '#995522') + P('M880 392Q960 366 1032 396Q990 450 916 440Q890 424 880 392Z', '#99BBEE') + P('M1040 340Q1036 286 1056 262Q1088 226 1134 246Q1166 268 1150 312Q1130 340 1114 372Q1070 400 1040 340Z', '#66AA33') + P('M1036 336Q1076 366 1124 344L1112 374Q1070 396 1040 366Z', '#FFFFFF') + P('M1150 268Q1200 276 1222 300Q1190 314 1148 304Z', '#FFAA00') + C(1112, 276, 8, '#111111')
    return s + crane + legs + duck

def dawn():
    """The scaffolding is gone. Sun at the end of the street, two people walking."""
    s = R(0, 0, 2000, 1125, '#FFAA00') + C(1000, 560, 520, '#FFEE00') + C(1000, 560, 190, '#FFFFFF')
    s += P('M0 0H640L860 420V640L0 980Z', '#223344') + P('M2000 0H1360L1140 420V640L2000 980Z', '#330055')
    def wall(flip):
        o = ''
        for i in range(5):
            a, b = [1 - (1 - t) ** 1.0 for t in (i / 5 + .035, (i + 1) / 5 - .035)]
            fx = lambda t: 860 * (1 - (1 - t) ** 1.55)
            for j in range(6):
                def y(x, k): top = -760 + (420 + 760) * x / 860; low = 980 - 340 * x / 860; return top + (low - top) * k
                p, q = (j + .13) / 6, (j + .87) / 6; x0, x1 = fx(a), fx(b); pts = [(x0, y(x0, p)), (x1, y(x1, p)), (x1, y(x1, q)), (x0, y(x0, q))]
                if flip: pts = [(2000 - x, z) for x, z in pts]
                o += P('M' + 'L'.join(f'{x:.0f} {z:.0f}' for x, z in pts) + 'Z', '#0000FF' if (i * 3 + j * 5 + flip) % 7 else '#FF8866')
        return o
    s += wall(0) + wall(1) + P('M0 980L860 640H1140L2000 980V1125H0Z', '#445566') + P('M620 1125L930 640H1070L1380 1125Z', '#FFAA00') + P('M860 1125L972 640H1028L1140 1125Z', '#FFEE00')
    # me: long curly dark hair, the brown trench coat, the green scarf; and somebody, hand in hand
    me = P('M864 1040L858 926H884L888 1040ZM902 1040L900 926H926L916 1040Z', '#111111') + P('M842 700Q890 676 940 700Q956 800 966 944Q896 966 822 944Q828 800 842 700Z', '#774422') + P('M848 640Q838 590 872 566Q900 550 926 570Q954 596 944 650Q962 700 938 742Q892 762 846 742Q824 700 848 640Z', '#221144') + P('M846 716Q892 742 942 714L946 742Q894 768 842 744ZM912 744L940 738L948 830L922 834Z', '#66AA33')
    you = P('M1032 1040L1024 910H1056L1058 1040ZM1080 1040V910H1112L1104 1040Z', '#111111') + P('M1012 676Q1070 648 1126 676Q1144 790 1138 916Q1070 934 1004 916Q998 790 1012 676Z', '#3377CC') + P('M1032 600Q1030 546 1070 542Q1110 546 1108 600Q1104 650 1070 654Q1036 650 1032 600Z', '#774422') + R(1052, 640, 36, 30, '#FFCCAA')
    arms = P('M936 716Q968 790 984 852L966 862Q940 800 922 760Z', '#774422') + P('M1016 690Q996 780 990 850L968 856Q976 770 996 706Z', '#3377CC') + C(978, 860, 13, '#FFCCAA')
    return s + me + you + arms

def letters(t):
    """The title, one character to a window."""
    s = ''
    for i, c in enumerate(t):
        x = i * 400; s += R(x, 0, 400, 500, '#0000EE') + R(x, 0, 60, 500, '#FF8866') + f'<text x="{x + 212}" y="362" font-family="Songti SC" font-weight="900" font-size="305" text-anchor="middle" fill="#FFFFFF" stroke="#FFFFFF" stroke-width="9">{c}</text>'
    return s
def panes(): return ''.join(W(i * 480, 0, 480, 600, (.26, .1, .34, 0)[i]) for i in range(4))
def cover(t):
    s = R(0, 0, 900, 1200, '#0A0B14'); n = 0; at = {(0, 2): 0, (1, 2): 1, (2, 2): 2, (0, 3): 3, (1, 3): 4, (1, 4): 5, (2, 4): 6}
    for j in range(5):
        for i in range(3):
            if j < 2 or (i, j) == (0, 4): continue                                                          # nobody home: the masthead and the count go here
            x, y = 34 + i * 288, -148 + j * 276; c = t[at[i, j]] if (i, j) in at else ''
            s += R(x, y, 256, 226, '#0000EE' if c else '#0000FF') + ('' if c else R(x, y, 54, 226, '#FF8866'))
            if c: s += f'<text x="{x + 128}" y="{y + 185}" font-family="Songti SC" font-weight="900" font-size="196" text-anchor="middle" fill="#FFFFFF" stroke="#FFFFFF" stroke-width="6">{c}</text>'
        s += R(0, -148 + j * 276 + 240, 900, 12, '#5A5F6E')
    return s + ''.join(R(x, 0, 9, 1200, '#5A5F6E') for x in (12, 301, 589, 879))

PICS = {'panes': (1920, 600, panes, 3.2, 3), 'swallows': (900, 1000, swallows, 3.4, 5), 'sunset': (2000, 800, sunset, 3.6, 8), 'li42': (1400, 900, dog, 3.4, 2), 'birds': (1400, 900, birds, 3.4, 4), 'dawn': (2000, 1125, dawn, 3.4, 6)}
def bake(root, title):
    (root / 'glass').mkdir(exist_ok=True); todo = {**PICS, 'title': (400 * len(title), 500, lambda: letters(title), 3.2, 7), 'cover': (900, 1200, lambda: cover(title), 3.2, 9)}
    todo = {k: x for k, x in todo.items() if not (root / f'glass/{k}.jpg').exists()}
    if not todo: return
    t = pathlib.Path(tempfile.mkdtemp()); run = lambda *a: subprocess.run([str(x) for x in a], check=True, capture_output=True)
    run('swiftc', '-O', pathlib.Path(__file__).parent / 'glaze.swift', '-o', t / 'glaze')
    def one(it):
        k, (w, h, fn, lead, seed) = it; f = 1.5
        (t / f'{k}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w * f:.0f}" height="{h * f:.0f}">{fn()}</svg>')
        (t / f'{k}.json').write_text(json.dumps([{'key': c, 'to': g[0], 'size': g[1] * f, 'long': g[2], 'turn': g[3], 'loose': g[4]} for c, g in GLASS.items()]))
        run('sips', '-s', 'format', 'png', t / f'{k}.svg', '--out', t / f'{k}.png'); run(t / 'glaze', t / f'{k}.png', t / f'{k}.json', t / f'{k}-g.png', lead * f / 1.5, seed)
        run('sips', '-Z', min(w, 2000), '-s', 'format', 'jpeg', '-s', 'formatOptions', '78', t / f'{k}-g.png', '--out', root / f'glass/{k}.jpg')
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(2) as ex: list(ex.map(one, todo.items()))

# ── the page ──
def scaffold(u, w=1200, h=640, cols=4, rows=2, c=''):
    """Poles, ledgers, braces and planks. Stretches with the wall; the lines keep their weight."""
    st = 'fill="none" vector-effect="non-scaling-stroke"'; X = [w * i / cols for i in range(cols + 1)]; Y = [h * j / rows for j in range(rows + 1)]
    pole = ''.join(f'M{x:.0f} 0V{h}' for x in X); led = ''.join(f'M0 {y + d:.0f}H{w}' for y in Y for d in (-h * .16, )); br = ''.join(f'M{X[i]:.0f} {Y[j + 1]:.0f}L{X[i + 1]:.0f} {Y[j]:.0f}' if (i + j) % 2 else f'M{X[i]:.0f} {Y[j]:.0f}L{X[i + 1]:.0f} {Y[j + 1]:.0f}' for j in range(rows) for i in range(cols) if (i * 2 + j) % 3 == 0)
    return f'<svg class="scaf16 {c}" viewBox="0 0 {w} {h}" preserveAspectRatio="none" aria-hidden="true"><path d="{br}" {st} stroke="#05060B" stroke-width="5"/><path d="{br}" {st} stroke="#6D7488" stroke-width="1.500"/><path d="{led}{pole}" {st} stroke="#05060B" stroke-width="8"/><path d="{led}{pole}" {st} stroke="#7C8498" stroke-width="2"/></svg>'

LAMP = '<svg class="lamp16" viewBox="0 0 300 700" aria-hidden="true"><path d="M250 700V210Q246 96 128 92" fill="none" stroke="#0A0B12" stroke-width="13"/><path d="M247 700V210Q243 99 128 95" fill="none" stroke="#5B6072" stroke-width="3"/><path d="M60 84Q96 66 140 82L138 102Q96 106 60 98Z" fill="#2A2C36"/><ellipse cx="94" cy="101" rx="34" ry="8" fill="#FFF3C4"/></svg>'

def wants(n, shots):
    """How many of the six bays of a floor a post needs."""
    return 6 if n > 700 else 4 if shots > 3 or n > 190 else 3 if shots > 1 or n > 48 else 2

def floors(cells):
    """Six bays to a floor, in order. What does not fill a floor is made up with windows nobody wrote on."""
    out, row, left = [], [], 6
    for i, (k, html) in enumerate(cells):
        mate = cells[i + 1][0] if i + 1 < len(cells) and 'class="pic16"' in cells[i + 1][1] or i + 1 < len(cells) and 'alarm16' in cells[i + 1][1] else 0   # a picture stays beside its post
        if k + mate > left and left < 6 or k > left:
            if left == 1 or (row and left == 2 and row[-1][0] < 3): row[-1] = (row[-1][0] + left, row[-1][1])
            elif left: row.append((left, None))
            out.append(row); row, left = [], 6
        row.append((k, html)); left -= k
        if not left: out.append(row); row, left = [], 6
    if row: out.append(row + ([(left, None)] if left else []))
    return out

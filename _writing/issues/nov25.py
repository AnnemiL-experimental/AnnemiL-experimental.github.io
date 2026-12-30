"""November 2025: the window lightning cracked in April, still not mended, and the bed under it."""
from sep25 import P, L, R, C, E, G
# the title, written with one finger: every stroke by hand, in a 100 x 100 box
INK = {
 '拖': '10,31 41,27|27,8 28,50 27,85 16,77|8,63 42,49|61,7 56,20 46,32|56,21 93,18|47,53 86,41 85,60 76,65|69,31 69,72|55,40 55,80 63,89 88,88 94,75',
 '了': '22,21 77,18 53,43|53,43 54,72 50,90 35,81',
 '大': '13,39 87,34|50,9 48,40 36,67 13,89|50,42 64,68 89,87',
 '半': '27,13 36,28|74,11 63,28|21,43 79,40|9,62 91,58|50,7 51,95',
 '年': '33,7 25,22 11,35|28,22 83,19|29,42 77,39|29,42 29,62|7,64 93,60|55,20 55,95',
 '没': '14,13 26,23|7,38 19,46|9,88 18,74 29,57|49,14 47,31 36,44|49,15 75,13 75,31 80,38 92,35|41,54 81,51 66,75 36,93|47,61 62,78 92,92',
 '修': '27,7 19,30 5,49|18,33 18,93|33,30 33,71|59,7 51,22 40,34|55,18 84,16 67,36 41,49|50,24 68,40 95,48|75,47 63,57 48,63|82,59 65,73 48,80|90,71 71,89 45,97',
 '窗': '47,3 54,12|12,20 8,34|12,20 89,18 82,31|38,26 32,36 19,43|61,25 70,34 83,38|52,37 43,48|23,51 23,95|23,51 79,48 79,95|49,53 43,64 32,72|44,61 66,59 55,77 33,88|42,68 58,79|23,92 79,91',
 '户': '45,5 56,16|24,29 79,26|79,26 77,52|24,53 77,51|24,29 23,59 18,79 6,95',
}
def stroke(pts):
    """Round a gentle bend a lot and a real corner a little, as a finger does."""
    import math
    q = [tuple(map(float, t.split(','))) for t in pts.split()]; d = f'M{q[0][0]:g} {q[0][1]:g}'
    for a, b, c in zip(q, q[1:], q[2:]):
        u, v = math.dist(a, b), math.dist(b, c); turn = abs(math.degrees(math.atan2((b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0]), (b[0] - a[0]) * (c[0] - b[0]) + (b[1] - a[1]) * (c[1] - b[1]))))
        k = min(u, v) * .5 if turn < 62 else min(6, u * .4, v * .4)
        d += f'L{b[0] - (b[0] - a[0]) / u * k:.1f} {b[1] - (b[1] - a[1]) / u * k:.1f}Q{b[0]:g} {b[1]:g} {b[0] + (c[0] - b[0]) / v * k:.1f} {b[1] + (c[1] - b[1]) / v * k:.1f}'
    return [d + f'L{q[-1][0]:g} {q[-1][1]:g}', round(sum(math.dist(a, b) for a, b in zip(q, q[1:])))]
def ink():
    import json
    return json.dumps({k: [stroke(x) for x in v.split('|')] for k, v in INK.items()}, ensure_ascii=False, separators=(',', ':'))
def written(t, x, y, s): return ''.join(f'<path transform="translate({x + i * s * .98:.1f} {y}) scale({s / 100:.3f})" d="{"".join(stroke(p)[0] for p in INK[c].split("|"))}"/>' for i, c in enumerate(t))
def bed(fox):
    """The same window over the bed, the draught coming off its cracks and in under the quilt."""
    import random; q = random.Random(8)
    snow = ''.join(f'<circle class="sno" style="--w:{-q.uniform(0, 7):.1f}s;--d:{q.uniform(5, 9):.1f}s" cx="{q.randint(330, 860)}" cy="40" r="{q.uniform(1.6, 4.2):.1f}" fill="#fff"/>' for _ in range(46))
    bare = lambda x, k: G(f'translate({x} 366) scale({k})', L('M0 0V-90M0 -60L-34 -120M0 -78L30 -140M-20 -96L-50 -118M16 -112L44 -124M-34 -120L-30 -158M30 -140L20 -176', '#191D27', 9), L('M-3 -60L-36 -122M27 -142L18 -178M-21 -98L-51 -120', '#E8EDF4', 3))
    out = ('<clipPath id="nw"><rect x="330" y="40" width="430" height="340"/></clipPath><g clip-path="url(#nw)">' + R(330, 40, 430, 340, '#3B3A4E') + E(620, 300, 330, 120, '#6A5A62', 'opacity=".6"') + P('M330 340Q540 322 760 338V380H330Z', '#CDD5E0') + P('M600 338V280L650 244L700 280V338Z', '#22242E') + R(636, 292, 20, 22, '#F2C877') + bare(560, 1) + bare(735, .8) + L('M420 366V210Q420 198 438 198', '#12161D', 7) + C(446, 202, 74, '#7FE0D0', 'opacity=".16"') + C(446, 202, 36, '#7FE0D0', 'opacity=".28"') + C(446, 202, 9, '#DFFFF7') + snow + '</g>')
    win = out + R(538, 40, 14, 340, '#B9B6AB') + R(330, 206, 430, 14, '#C4C1B5') + ''.join(L(d, '#fff', w) for d, w in (('M700 40Q628 118 610 206', 2.6), ('M604 236Q640 300 700 362', 2.4), ('M640 262Q676 312 722 346', 1.6))) + P('M308 18H782V402H308ZM330 40V380H760V40Z', '#A9A699', 'fill-rule="evenodd"') + R(294, 396, 502, 24, '#C4C1B5', 3) + P('M560 397Q620 374 690 388T756 397Z', '#EEF2F7') + R(612, 384, 0, 0, '#fff')
    gusts = ''.join(f'<path class="gust" style="--w:{-i * .55:.2f}s" d="{d}" fill="none" stroke="#E4EEF4" stroke-width="{4.6 - i * .4:.1f}" stroke-linecap="round" pathLength="100"/>' for i, d in enumerate(('M690 352C640 420 700 470 640 500C590 524 560 480 590 462C630 446 600 560 480 568', 'M620 262C560 340 640 420 560 470C500 506 470 560 440 584', 'M716 344C760 430 720 470 800 480C880 486 880 440 850 440C810 446 860 520 960 520', 'M612 200C520 300 560 420 500 470S430 540 420 590', 'M700 362C690 440 760 500 900 500S1100 540 1180 560')))
    plaid = ''.join(L(f'M{x} 400Q{x + 40} 560 {x + 10} 800', c, w, f'opacity="{o}"') for x, c, w, o in [(x, '#2E4668', 26, .45) for x in range(420, 1300, 118)] + [(x + 40, '#D9B36C', 4, .6) for x in range(420, 1300, 118)]) + ''.join(L(f'M300 {y}Q620 {y - 74} 900 {y - 30}T1330 {y}', c, w, f'opacity="{o}"') for y, c, w, o in [(y, '#2E4668', 22, .4) for y in range(560, 800, 78)] + [(y + 32, '#D9B36C', 4, .55) for y in range(560, 800, 78)])
    Q = 'M352 742C330 640 360 560 440 540C540 512 620 508 720 520C840 532 900 556 1010 548C1120 536 1230 552 1262 610C1284 660 1278 720 1270 752C1100 772 980 744 820 758S520 770 352 742Z'
    quilt = f'<clipPath id="nq"><path d="{Q}"/></clipPath>' + P(Q, '#54729A') + f'<g clip-path="url(#nq)">{plaid}' + P('M700 520Q760 600 740 760H800Q830 620 760 526ZM1010 548Q1040 640 1010 760H1070Q1090 640 1060 546Z', '#22364F', 'opacity=".28"') + P('M560 512Q620 600 610 760H650Q670 600 610 512Z', '#A9C0DE', 'opacity=".22"') + '</g>' + L('M354 738C334 640 362 562 442 542C480 531 520 524 560 520', '#E9EDF2', 20)
    cat = G('translate(800 482)', '<g class="brt">' + P('M-84 46Q-88 -14 -20 -30Q60 -36 84 46Z', '#F1EFEA') + P('M40 0Q74 10 84 46H30Q52 24 40 0Z', '#DAD6CE') + P('M-86 34Q-112 22 -104 -8Q-96 -34 -64 -32Q-34 -28 -36 4Q-42 36 -86 34Z', '#F6F4EF') + P('M-102 -14L-108 -46L-84 -32ZM-62 -32L-46 -52L-40 -16Z', '#1E1B1C') + P('M-98 -20Q-92 -34 -82 -32Q-80 -18 -90 -10Z', '#1E1B1C') + P('M-64 -32L-42 -26Q-40 -8 -54 -14Z', '#1E1B1C') + L('M-96 2q6 5 12 0M-70 2q6 5 12 0', '#1E1B1C', 2.6) + P('M-81 11h8l-4 5Z', '#2A2224') + E(-74, 24, 9, 5, '#1E1B1C') + L('M-92 14l-20 -3M-92 18l-19 4M-58 14l18 -3', '#C9C4BA', 1.4) + E(-52, 44, 20, 8, '#F6F4EF') + '</g>', '<g class="tl11">' + L('M74 40Q112 48 124 22', '#1E1B1C', 17) + '</g>')
    return ('<svg class="bed" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMax slice" aria-hidden="true">' + R(-500, 760, 2600, 300, '#2B313C') + R(-500, 748, 2600, 14, '#6B7480') + win
            + E(780, 846, 640, 30, '#1C2028', 'opacity=".6"') + R(166, 470, 34, 380, '#4A3529', 8) + R(166, 500, 150, 250, '#5C4536', 10) + R(180, 520, 122, 200, '#6B5140', 8) + R(1282, 610, 34, 240, '#4A3529', 8) + R(196, 742, 1100, 62, '#5C4536', 6) + R(196, 742, 1100, 10, '#76594A') + R(206, 662, 1080, 86, '#D5DADD', 22)
            + P('M214 672Q190 566 300 558Q440 550 470 600Q486 672 440 682Q300 700 214 672Z', '#F3F4F2') + P('M236 662Q300 640 420 664', 'none', 'stroke="#CBD2D6" stroke-width="5" stroke-linecap="round"') + P('M330 604Q356 556 420 566Q470 576 470 650H352Q318 640 330 604Z', '#181517') + L('M352 584Q400 568 440 600M344 610Q390 588 430 620', '#3A3235', 3) + fox + '<g class="lump">' + quilt + cat + '</g>'
            + '<g class="toes">' + ''.join(E(1276 + i * 12, 700 - (i == 0) * 5 + i * 2, 8 if i else 11, 10 if i else 14, '#E3B391') for i in range(5)) + '</g>' + gusts + '</svg>')
def cover():
    import random; q = random.Random(3)
    sn = ''.join(C(q.randint(20, 280), q.randint(20, 380), f'{q.uniform(1, 3.4):.1f}', '#fff', 'opacity=".85"') for _ in range(90))
    return ('<svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMid slice"><rect width="300" height="400" fill="#2E3444"/>' + P('M0 320Q150 306 300 318V400H0Z', '#D6DCE4') + L('M224 330V196Q224 184 240 184', '#14181F', 5) + C(246, 188, 46, '#7FE0D0', 'opacity=".25"') + C(246, 188, 10, '#D6FFF4') + sn + R(0, 0, 300, 400, '#C9D6DD', 0, 'opacity=".38"')
            + L('M150 100V400M0 238H300', '#F1EFE8', 13) + L('M236 100Q186 158 182 230', '#fff', 1.8) + L('M186 268Q216 326 262 372M210 296Q236 330 272 356', '#fff', 1.6) + '<g fill="none" stroke="#17202B" stroke-width="10.5" stroke-linecap="round" stroke-linejoin="round">' + written('拖了', 14, 146, 62) + written('大半年', 161, 154, 43) + written('没修', 12, 272, 64) + written('窗户', 162, 272, 62) + '</g></svg>')

"""February 2023: an elaborate machine that takes in any amount of fine writing and prints one sentence."""
import math, random
from sep25 import P, L, R, C, E, G
WALL, LOW, INK, TEAL, TEALD, TEALL, CREAM, RED, REDD, BRASS, BRASSD, GLASS, PINK = '#F3BFB0', '#E79C8C', '#3A1420', '#2F7F79', '#1F5C58', '#58A69D', '#FBF1DF', '#CF3B2E', '#98261F', '#DDA63F', '#A87526', '#E3F1EC', '#E8627A'
def T(x, y, t, size, f=INK, more=''): return f'<text x="{x}" y="{y}" font-family="\'Noto Serif TC\', \'Noto Serif SC\', serif" font-size="{size}" fill="{f}" lang="zh" {more}>{t}</text>'
def gear(x, y, r, n, f, d, cls=''):
    q = []
    for i in range(n):
        for a, k in ((-.5, .86), (-.3, 1), (.12, 1), (.32, .86)):
            t = (i + a) * 2 * math.pi / n; q.append(f'{r * k * math.cos(t):.1f} {r * k * math.sin(t):.1f}')
    holes = ''.join(C(r * .52 * math.cos(i * 2 * math.pi / 5), r * .52 * math.sin(i * 2 * math.pi / 5), r * .15, d) for i in range(5))
    return G(f'translate({x} {y})', f'<g class="{cls}">{P("M" + "L".join(q) + "Z", f)}{C(0, 0, r * .72, "none", f"stroke={chr(34)}{d}{chr(34)} stroke-width={chr(34)}2.4{chr(34)}")}{holes}{C(0, 0, r * .2, d)}{C(0, 0, r * .09, CREAM)}</g>')
def pipe(d, w=34, f=TEAL, hi=TEALL): return L(d, INK, w + 7, 'opacity=".16" transform="translate(5 8)"') + L(d, f, w) + L(d, hi, w * .2, f'transform="translate({-w * .2:.0f} {-w * .2:.0f})" opacity=".75"')
def flange(x, y, w=52, h=14, t=0): return G(f'translate({x} {y}) rotate({t})', R(-w / 2, -h / 2, w, h, BRASS, 4), R(-w / 2, 1, w, h / 2 - 1, BRASSD, 3, 'opacity=".55"'), C(-w / 2 + 8, 0, 2.6, INK), C(w / 2 - 8, 0, 2.6, INK))
def dial(x, y, r, a, cls='m6-needle'): return G(f'translate({x} {y})', C(3, 5, r + 6, INK, 'opacity=".2"'), C(0, 0, r + 6, BRASS), C(0, 0, r, CREAM), *(L(f'M{r * .74 * math.cos(t):.1f} {r * .74 * math.sin(t):.1f}L{r * .9 * math.cos(t):.1f} {r * .9 * math.sin(t):.1f}', INK, 2) for t in [math.pi * (.8 + i * .175) for i in range(9)]), f'<g class="{cls}" style="--a:{a}deg">{L(f"M0 {r * .18}V{-r * .72}", RED, 3.4)}</g>', C(0, 0, r * .12, INK))
def rivets(x, y, w, n, f=TEALD): return ''.join(C(x + w * i / (n - 1), y, 3.4, f) for i in range(n))
def slip(x, y, t=0, s=1): return G(f'translate({x} {y}) rotate({t}) scale({s})', R(-66, -24, 132, 48, '#000', 1, 'opacity=".16" transform="translate(3 5)"'), R(-66, -24, 132, 48, CREAM, 1), T(0, 10, '我想你了', 27, INK, 'text-anchor="middle" font-weight="600"'))
WORDS = ['字斟句酌', '隱晦', '託物寄情', '深意', '驕傲']   # out of the post of the 17th

def machine():
    rnd = random.Random(217); belt = 742
    s = R(-900, -600, 3400, 1240, WALL) + ''.join(R(x, -600, 46, 1240, '#F6C9BB') for x in range(-880, 2500, 124)) + R(-900, 560, 3400, 260, LOW) + R(-900, 552, 3400, 16, '#F8DACE') + ''.join(R(x, 590, 128, 188, '#DE8D7D', 4) + R(x + 9, 599, 110, 170, '#E9A494', 3) for x in range(-880, 2480, 150)) + R(-900, 806, 3400, 400, '#5A1F2F') + ''.join(P(f'M{x} 806h92l-34 60h-92Z', '#7A3040') + P(f'M{x + 24} 866h100l-52 90h-100Z', '#7A3040') for x in range(-900, 2500, 184)) + R(-900, 798, 3400, 12, '#F8DACE')
    # pipes at the back
    s += pipe('M250 452V640Q250 680 290 680H360', 40) + pipe('M600 640H640Q672 640 672 668V700H742', 30) + pipe('M812 356V316Q812 280 848 280H956Q992 280 992 316V430', 30) + pipe('M430 520V470Q430 436 466 436H690Q724 436 724 470V560H742', 18, BRASS, '#F2CF86') + flange(250, 470, 66) + flange(310, 680, 62, 14, 90) + flange(622, 640, 50, 14, 90) + flange(812, 344, 52) + flange(992, 418, 52)
    # the hopper and what goes in
    s += G('translate(250 0)', E(0, 236, 172, 34, REDD), E(0, 236, 156, 26, '#5E1414'))
    s += '<g class="m6-in">' + ''.join(f'<g class="m6-word" style="--w:{-i * 1.3:.1f}s;--x:{x}px;--r:{t}deg">{G(f"translate({250 + x} 214)", T(0, 0, w, 34, INK, "text-anchor=" + chr(34) + "middle" + chr(34) + " font-weight=" + chr(34) + "600" + chr(34)))}</g>' for i, (w, x, t) in enumerate(zip(WORDS, (-60, 48, 6, 74, -74), (-14, 9, -5, 16, 12)))) + '</g>'
    s += G('translate(250 0)', P('M-172 236Q0 304 172 236L64 436H-64Z', RED), P('M-172 236Q-120 262 -60 268L-32 436H-64Z', '#E8705F', 'opacity=".55"'), P('M60 268Q130 258 172 236L64 436H34Z', REDD, 'opacity=".6"'), R(-68, 430, 136, 24, BRASS, 5), L('M-172 236Q0 304 172 236', BRASS, 9), rivets(-54, 442, 108, 5, BRASSD))
    # gearbox
    s += R(336, 516, 270, 270, INK, 14, 'opacity=".18" transform="translate(8 10)"') + R(336, 516, 270, 270, TEAL, 14) + R(352, 532, 238, 168, TEALD, 8) + gear(424, 612, 62, 14, BRASS, BRASSD, 'm6-g1') + gear(526, 646, 44, 10, '#E9C46A', BRASSD, 'm6-g2') + gear(520, 566, 28, 8, CREAM, '#BBA98A', 'm6-g3') + R(352, 532, 238, 168, '#FFFFFF', 8, 'opacity=".08"') + P('M372 532H432L386 700H352V612Z', '#FFFFFF', 'opacity=".1"') + rivets(356, 772, 230, 8) + dial(404, 740, 20, 40) + dial(470, 740, 20, -30, 'm6-needle m6-late') + ''.join(C(520 + i * 24, 740, 7, c) for i, c in enumerate((RED, BRASS, TEALL))) + R(366, 786, 30, 20, INK) + R(546, 786, 30, 20, INK)
    # the balance: every word weighed
    s += G('translate(472 0)', R(-6, 372, 12, 146, BRASSD), P('M-34 516H34L22 498H-22Z', BRASS), G('translate(0 372)', '<g class="m6-beam">' + L('M-84 0H84', BRASS, 8) + ''.join(L(f'M{k} 0L{k - 28} 58M{k} 0L{k + 28} 58', BRASSD, 2.4) + P(f'M{k - 36} 58H{k + 36}Q{k + 26} 80 {k} 80T{k - 36} 58Z', BRASS) for k in (-84, 84)) + T(-84, 54, '字', 34, INK, 'text-anchor="middle" font-weight="600"') + ''.join(R(84 + a, 58 - h, 13, h, '#8C93A0', 2) for a, h in ((-20, 18), (-5, 26), (10, 14))) + '</g>', C(0, 0, 10, BRASS)))
    # the glass column
    s += R(742, 690, 140, 106, TEAL, 8) + rivets(756, 780, 112, 5) + dial(812, 736, 27, 80, 'm6-needle m6-late') + R(752, 356, 120, 340, GLASS, 26, 'opacity=".72"') + f'<g class="m6-level">{P("M760 470Q786 458 812 470T864 470V676Q864 688 846 688H778Q760 688 760 676Z", PINK)}{P("M760 470Q786 482 812 470T864 470V484Q838 496 812 484T760 484Z", "#F59AA8")}</g>' + ''.join(f'<g class="m6-bub" style="--w:{-i * .7:.1f}s">{C(776 + (i * 29) % 74, 672, 4 + i % 3 * 3, "#FFD3D8")}</g>' for i in range(7)) + L('M768 382V660', '#FFFFFF', 9, 'opacity=".7"') + R(742, 344, 140, 22, BRASS, 6) + R(742, 684, 140, 18, BRASS, 6)
    # the press
    s += R(918, 430, 268, 380, INK, 14, 'opacity=".18" transform="translate(9 8)"') + R(918, 430, 268, 98, RED, 14) + R(918, 498, 268, 30, REDD) + R(918, 520, 38, 286, RED) + R(1148, 520, 38, 286, RED) + L('M924 536V800M1154 536V800', '#E8705F', 6) + rivets(940, 450, 224, 7, REDD) + R(972, 462, 160, 34, CREAM, 4) + ''.join(R(984 + i * 24, 470, 16, 18, INK if i % 2 else PINK, 2) for i in range(6)) + f'<g class="m6-ram">{R(1032, 500, 40, 116, "#C9CED2")}{R(1040, 500, 8, 116, "#F1F4F4")}{R(976, 610, 152, 52, TEAL, 6)}{R(976, 646, 152, 24, INK, 3)}</g>' + C(1052, 430, 20, BRASS) + f'<g class="m6-puff">{"".join(C(1052 + a, 404 - b, r, "#FFFFFF", "opacity=" + chr(34) + ".85" + chr(34)) for a, b, r in ((-10, 0, 15), (12, 8, 20), (-4, 26, 24)))}</g>'
    # the belt
    s += R(880, belt, 540, 26, INK, 13) + f'<g class="m6-tread">{"".join(R(x, belt + 4, 22, 5, "#7A3040", 2) for x in range(886, 1370, 44))}</g>' + ''.join(gear(x, belt + 26, 24, 9, BRASS, BRASSD, 'm6-g3') for x in (930, 1090, 1250, 1390)) + ''.join(R(x, belt + 34, 14, 34, INK) for x in (1003, 1163, 1323))
    s += '<g class="m6-out">' + ''.join(f'<g class="m6-slip" style="--w:{-i * 2:.1f}s">{slip(1052, 720)}</g>' for i in range(3)) + '</g>'
    # front of the press over the slips, and the basket
    s += G('translate(-186 0)', P('M1500 690H1760L1730 806H1530Z', '#C98B4E') + ''.join(L(f'M{1506 + i * 4} {706 + i * 20}H{1754 - i * 5}', '#9A6330', 4) for i in range(5)) + ''.join(slip(1540 + rnd.uniform(0, 170), 676 - rnd.uniform(0, 34), rnd.uniform(-34, 34), .86) for _ in range(9)) + R(1494, 684, 272, 16, '#DBA264', 6))
    return f'<svg class="machine" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMax slice" role="img" aria-label="A machine: words fall into a red hopper, are weighed, geared, boiled and pressed, and every slip that comes out says the same four characters">{s}</svg>'

# ─── stations beside the posts, 420 x 300 ───
def V(k, *a, d=3, w=0, s=''): return f'<g class="v-{k}" style="--d:{d}s;--w:{w}s;{s}">{"".join(a)}</g>'
def bench(): return R(10, 262, 400, 14, BRASS, 5) + R(10, 270, 400, 6, BRASSD, 3) + R(40, 276, 16, 24, INK) + R(364, 276, 16, 24, INK)
def steam(x, y, w=0): return V('rise', L(f'M{x} {y}q-10 -16 0 -30t0 -30', '#FFFFFF', 7, 'opacity=".85"'), d=4, w=w, s='--x:4px;--y:-34px')
def cups():
    cup = lambda x, f, d: R(x, 176, 92, 86, f, 12) + P(f'M{x} 176h22v86h-10q-12 0 -12 -12Z', '#FFFFFF', 'opacity=".25"') + L(f'M{x + 92} 194q34 0 30 26t-32 24', f, 11) + E(x + 46, 178, 46, 9, d) + E(x + 46, 179, 38, 6, '#8E4A2A')
    clock = C(210, 66, 40, BRASS) + C(210, 66, 33, CREAM) + f'<g class="m6-hand">{L("M210 66V42", INK, 3.4)}</g>' + L('M210 66L224 74', RED, 4) + C(210, 66, 4, INK)
    return clock + steam(120, 164) + steam(278, 164, -2) + cup(74, TEAL, TEALD) + cup(232, RED, REDD) + bench()
def tanks():
    return bench() + pipe('M136 236H262', 16, BRASS, '#F2CF86') + R(60, 150, 84, 112, GLASS, 10, 'opacity=".85"') + V('bob', R(66, 226, 72, 30, TEALL, 5), d=6, s='--x:0px;--y:14px') + R(66, 248, 72, 10, TEALL, 5) + R(52, 142, 100, 12, BRASS, 5) + R(242, 34, 138, 228, GLASS, 16, 'opacity=".85"') + V('bob', P('M250 92Q280 80 311 92T372 92V254H250Z', PINK), d=6, s='--x:0px;--y:-14px') + R(250, 230, 122, 26, PINK, 9) + ''.join(V('rise', C(x, 220, r, '#FFD3D8'), d=3.4, w=-w, s='--x:0px;--y:-110px') for x, r, w in ((274, 7, 0), (312, 10, 1.2), (344, 6, 2.3))) + V('bob', *(P(f'M{x} {y}l5 12 12 2-9 9 2 12-10-6-10 6 2-12-9-9 12-2Z', '#FFF1B8') for x, y in ((284, 110), (336, 132), (306, 164))), d=3, s='--x:0px;--y:-10px') + R(232, 24, 158, 14, BRASS, 5) + L('M260 52V236', '#FFFFFF', 7, 'opacity=".7"')
def gauge():
    return bench() + P('M150 262L172 204H248L270 262Z', TEAL) + C(210, 128, 104, BRASS) + C(210, 128, 90, CREAM) + ''.join(L(f'M{210 + 66 * math.cos(t):.1f} {128 + 66 * math.sin(t):.1f}L{210 + 80 * math.cos(t):.1f} {128 + 80 * math.sin(t):.1f}', INK if i < 6 else RED, 4) for i, t in enumerate(math.pi * (1 + i / 8) for i in range(9))) + T(210, 184, '快樂就好', 27, RED, 'text-anchor="middle" font-weight="900"') + V('rock', L('M210 128L268 84', RED, 6), d=.9, s='--q:7deg;transform-origin:210px 128px') + C(210, 128, 10, INK)
def windows():
    fr = lambda x, inner, w: R(x, 40, 112, 170, BRASS, 8) + R(x + 9, 49, 94, 152, '#4A1E33', 4) + V('glow', R(x + 9, 49, 94, 152, '#FFDFA0', 4), inner, d=6, w=w)
    veil = P('M66 78Q38 110 34 190H98Q94 110 66 78Z', '#FFFFFF', 'opacity=".9"') + C(66, 84, 13, '#EBC3A2') + ''.join(C(66 + a, 72 + abs(a) * .3, 5, PINK) for a in (-12, -4, 4, 12))
    meet = R(166, 152, 34, 38, TEAL, 4) + L('M175 152v-9h16v9', TEALD, 4) + R(220, 146, 34, 44, RED, 4) + L('M229 146v-9h16v9', REDD, 4) + L('M200 134q10 -14 20 0', INK, 3.4)
    bed = R(308, 160, 90, 16, CREAM, 4) + R(308, 146, 26, 16, '#FFFFFF', 6) + R(306, 176, 5, 16, BRASSD) + R(394, 176, 5, 16, BRASSD) + R(346, 66, 40, 50, '#9CC9D9') + L('M366 66V116M346 91H386', CREAM, 3)
    return bench() + fr(10, veil, 0) + fr(154, meet, -2) + fr(298, bed, -4) + ''.join(R(x + 50, 210, 12, 52, INK) for x in (10, 154, 298))
def drawers():
    s = bench() + R(86, 14, 248, 248, TEAL, 10) + R(86, 14, 14, 248, TEALL, 8, 'opacity=".6"')
    inside = {(1, 0): G('translate(0 0)', R(-20, -26, 40, 32, '#FFFFFF', 2), R(-16, -22, 32, 20, '#9CC9D9'), P('M-16 -2L-4 -14L6 -4L12 -10L16 -2Z', '#5F8F6B')), (0, 2): G('', L('M0 4V-20', '#5F8F6B', 4), *(C(9 * math.cos(i * 1.26), -26 + 9 * math.sin(i * 1.26), 7, PINK) for i in range(5)), C(0, -26, 5, BRASS)), (2, 1): G('', R(-24, -22, 48, 26, '#F2CF86', 3), L('M8 -22V4', BRASSD, 2, 'stroke-dasharray="3 3"'), L('M-18 -14H2M-18 -6H-2', INK, 2.6))}
    for j in range(4):
        for i in range(3):
            x, y = 146 + i * 64, 50 + j * 58
            s += R(x - 28, y - 24, 56, 50, TEALD, 4)
            box = R(-27, -14, 54, 38, TEALL, 4) + R(-11, 2, 22, 9, CREAM, 2) + L('M-7 17H7', BRASS, 4)
            s += G(f'translate({x} {y})', V('bob', inside[i, j], d=2.4, w=-i, s='--x:0px;--y:-9px') + V('bob', box, d=2.4, w=-i, s='--x:0px;--y:8px')) if (i, j) in inside else G(f'translate({x} {y - 6})', box, V('blink', C(20, -7, 3.4, '#FFF1B8'), d=1.6 + (i * 3 + j) % 4 * .5, s='transform-box:fill-box;transform-origin:50% 50%'))
    return s
def bowl():
    stone = P('M262 262V104Q262 64 310 64T358 104V262Z', '#A9ACB0') + P('M262 262V104Q262 64 310 64Q282 78 282 110V262Z', '#C6C9CB') + ''.join(L(f'M{x} 116V{y}', '#7E8287', 4, 'stroke-dasharray="12 8"') for x, y in ((290, 226), (310, 240), (330, 210))) + E(310, 262, 66, 8, '#5F8F6B') + ''.join(L(f'M{x} 262q{k} -14 {k * 1.4:.0f} -24', '#5F8F6B', 4) for x, k in ((254, -5), (264, 4), (356, 5), (366, -4)))
    bird = V('rock', G('translate(330 46)', P('M-22 8Q-18 -16 6 -16Q22 -14 22 0Q20 18 -2 18Q-16 18 -34 8Z', '#5B7FA8'), P('M20 -6L34 0L20 4Z', BRASS), C(11, -6, 2.8, INK), L('M-2 18V24M6 17V24', INK, 2.4)), d=1.4, s='--q:7deg;transform-origin:330px 66px')
    return bench() + stone + bird + steam(110, 140) + steam(146, 146, -1.6) + P('M60 190Q70 134 128 134T196 190Z', '#FFFFFF') + ''.join(E(x, y, 6, 3.4, '#E9E1D0') for x, y in ((96, 164), (120, 152), (148, 166), (168, 178), (110, 180), (138, 184))) + P('M50 188H206Q202 246 158 254V262H98V254Q54 246 50 188Z', RED) + L('M52 200H204', CREAM, 5) + L('M172 178L236 96M184 184L250 106', '#8A5A34', 6)
STATIONS = {'t0201-2230': cups, 't0202-2149': tanks, 't0217-0520': gauge, 't0219-2117': windows, 't0226-2008': drawers, 't0227-1238': bowl}
def station(k): return f'<svg class="stn decor" viewBox="0 0 420 300" aria-hidden="true">{STATIONS[k]()}</svg>'
def heap():
    rnd = random.Random(9); s = ''
    for j in range(9):
        w = 180 + j * 92
        for _ in range(4 + j * 2): s += slip(800 + rnd.uniform(-w, w), 96 + j * 36 + rnd.uniform(-10, 10), rnd.uniform(-46, 46), rnd.uniform(.95, 1.25))
    return f'<svg class="heap6" viewBox="0 0 1600 400" preserveAspectRatio="xMidYMax slice" aria-hidden="true">{s}</svg>'
def cover():
    return machine().replace('class="machine" viewBox="0 0 1600 900"', 'viewBox="668 -330 930 1240"').replace('role="img" aria-label="A machine: words fall into a red hopper, are weighed, geared, boiled and pressed, and every slip that comes out says the same four characters"', 'aria-hidden="true"')

"""June and July 2022: a quiet castle, built in the head, for time to run through. One post to a room; the water goes down."""
import math, random
from sep25 import P, L, R, C, E, G
INK, SEA, FOAM, RED = '#2D3A40', '#5F9794', '#DDEDEA', '#C4492F'
A = lambda **k: ' '.join(f'{a.replace("_", "-")}="{v}"' for a, v in k.items())

# ─── the castle from outside ───
def slit(x, y, w, h, lit): return P(f'M{x} {y + h}V{y + w / 2}A{w / 2} {w / 2} 0 0 1 {x + w} {y + w / 2}V{y + h}Z', '#F2C879' if lit else '#4C5E63') + L(f'M{x - 1} {y + h}H{x + w + 1}', '#F3EDE0', 1.6)
def wall(x, y, w, h, q, tone=0, crown=True):
    a = ('url(#kw0)', 'url(#kw1)', 'url(#kw2)')[tone]; s = R(x, y, w, h, a)
    for _ in range(int(w * h / 420)):
        bx = x + q.uniform(2, max(3, w - 14)); by = y + 6 * q.randrange(1, max(2, int(h / 6))); s += L(f'M{bx:.0f} {by}h{min(q.uniform(5, 13), x + w - bx):.0f}', q.choice(('#8E9A98', '#FBF7EC', '#7D8B8B')), .9, f'opacity="{q.uniform(.25, .7):.2f}"')
    if crown: n = max(3, round(w / 11)); u = w / (n * 2 - 1); s += R(x - 3, y - 3, w + 6, 6, '#EFE8D8') + ''.join(R(f'{x + i * 2 * u:.1f}', y - 11, f'{u:.1f}', 9, '#E6DECB' if i < n * .6 else '#B9BDB4') for i in range(n))
    return s
def roof(x, y, w, h, q, flag=False):
    cx = x + w / 2; s = P(f'M{x - 6} {y}Q{cx - w * .2:.1f} {y - h * .35:.1f} {cx} {y - h}Q{cx + w * .2:.1f} {y - h * .35:.1f} {x + w + 6} {y}Q{cx} {y + 7} {x - 6} {y}Z', 'url(#krf)')
    for i in range(1, 7):
        t = i / 7; ww = (w / 2 + 5) * (1 - t) ** 1.35; s += L(f'M{cx - ww:.1f} {y - h * t:.1f}Q{cx} {y - h * t + 5:.1f} {cx + ww:.1f} {y - h * t:.1f}', '#2F4A52', 1, 'opacity=".5"')
    s += L(f'M{cx} {y - h}v-13', '#3C4C50', 1.8) + C(cx, y - h - 13, 2.2, '#D9B36A')
    if flag: s += f'<g class="pen7">{P(f"M{cx} {y - h - 12}Q{cx + 13} {y - h - 18} {cx + 25} {y - h - 9}Q{cx + 14} {y - h - 8} {cx} {y - h - 2}Z", RED)}</g>'
    return s
def tower(x, y, w, h, q, tone=0, rf=0, flag=False, lit=.35):
    s = wall(x, y, w, h, q, tone, not rf) + R(x - 2, y + h * .3, w + 4, 3.5, '#EFE8D8')
    if rf: s += R(x - 5, y - 2, w + 10, 8, '#E9E1CF') + ''.join(R(f'{x - 3 + i * (w + 6) / 7:.1f}', y + 6, 3, 5, '#A9B0AA') for i in range(7)) + roof(x, y, w, rf, q, flag)
    n = max(1, int(w // 26))
    for r in range(int(h // 46)):
        for i in range(n):
            if q.random() < .72: s += slit(round(x + w * (i + .5) / n - 3.5, 1), round(y + 20 + r * 46, 1), 7, 17, q.random() < lit)
    return s
def aqueduct(x, y, w, n, q, drop=70):
    u = w / n; d = f'M{x} {y}H{x + w}V{y + drop}'
    for i in range(n - 1, -1, -1): bx = x + i * u; d += f'H{bx + u * .82:.1f}V{y + 14 + u * .32:.1f}A{u * .32:.1f} {u * .32:.1f} 0 0 0 {bx + u * .18:.1f} {y + 14 + u * .32:.1f}V{y + drop}'
    return P(d + f'H{x}Z', 'url(#kw1)') + R(x, y - 4, w, 5, '#EFE8D8') + ''.join(L(f'M{x + q.uniform(0, w - 9):.0f} {y + q.choice((5, 10))}h8', '#8E9A98', .9, 'opacity=".6"') for _ in range(int(w / 9)))
def fall(d, w): return L(d, SEA, w, 'opacity=".9"') + f'<path class="run7" d="{d}" fill="none" stroke="{FOAM}" stroke-width="{w * .42:.1f}" stroke-dasharray="9 7 3 11" opacity=".9"/>'
def pine(x, y, h): return ''.join(P(f'M{x} {y - h + i * h * .2:.1f}L{x + h * (.09 + i * .042):.1f} {y - h * .62 + i * h * .2:.1f}H{x - h * (.09 + i * .042):.1f}Z', f) for i, f in enumerate(('#5C7F72', '#4F7367', '#46695E'))) + R(x - 1.3, y - h * .06, 2.6, h * .07, '#4C4A42')

def castle():
    q = random.Random(605); s = ''
    # behind
    s += tower(612, 300, 58, 420, q, 2, 96) + tower(1010, 330, 54, 400, q, 2, 88) + tower(486, 420, 46, 300, q, 2, 70) + tower(1118, 450, 44, 280, q, 2, 74)
    s += wall(560, 470, 560, 260, q, 1) + tower(706, 214, 74, 520, q, 1, 118) + tower(906, 246, 64, 480, q, 1, 104, True)
    # the keep, where it comes from
    s += tower(782, 168, 112, 570, q, 0) + tower(812, 96, 52, 78, q, 0, 92, True, .8) + L('M838 -9', '#fff')
    s += P('M822 214A16 16 0 0 1 854 214V232H822Z', '#2F4349') + R(814, 230, 48, 6, '#EFE8D8')
    s += aqueduct(640, 356, 200, 4, q, 86) + aqueduct(640, 520, 330, 6, q, 84) + tower(572, 330, 74, 400, q, 0) + tower(962, 420, 84, 320, q, 0, 0) + tower(980, 372, 46, 54, q, 0, 74)
    # courts in front, and stairs
    s += wall(440, 604, 330, 156, q, 0) + wall(850, 622, 340, 140, q, 0) + tower(404, 548, 62, 214, q, 0, 78) + tower(1160, 560, 62, 206, q, 0, 82) + tower(742, 600, 40, 164, q, 0, 58) + tower(840, 600, 40, 164, q, 0, 58)
    s += ''.join(R(880 + i * 13, 700 + i * 5, 200 - i * 13, 5, '#EFE8D8' if i % 2 else '#C9CDC3') for i in range(12)) + P('M780 764V684A31 31 0 0 1 842 684V764Z', '#2F4349') + ''.join(L(f'M{788 + i * 9} 660V764', '#5E7074', 1.6) for i in range(6)) + L('M781 700H841M781 730H841', '#5E7074', 1.6)
    # a wheel that turns under it
    s += G('translate(676 560)', '<g class="mill7">' + C(0, 0, 40, 'none', 'stroke="#7A5B44" stroke-width="5"') + C(0, 0, 31, 'none', 'stroke="#8F6C51" stroke-width="2.500"') + ''.join(L(f'M0 0L{42 * math.cos(a):.1f} {42 * math.sin(a):.1f}', '#7A5B44', 3) + L(f'M{34 * math.cos(a):.1f} {34 * math.sin(a):.1f}L{47 * math.cos(a + .12):.1f} {47 * math.sin(a + .12):.1f}', '#5D4433', 4.5) for a in (i * math.pi / 6 for i in range(12))) + C(0, 0, 6, '#4A372A') + '</g>')
    s += fall('M838 234V352', 9) + fall('M838 352H646', 6) + fall('M644 354V516', 9) + fall('M644 516H968', 6) + fall('M968 518V618', 9) + fall('M968 618H860', 5) + fall('M860 620Q858 700 862 766', 10)
    s += ''.join(pine(x, y, h) for x, y, h in ((380, 770, 70), (398, 774, 52), (352, 776, 46), (470, 768, 40), (1236, 772, 74), (1258, 778, 50), (1212, 776, 44), (1290, 782, 60), (320, 782, 58), (560, 770, 34), (1100, 772, 36)))
    birds = ''.join(L(f'M{x} {y}q{w * .5} {-w * .5} {w} 0q{w * .5} {-w * .5} {w} 0', '#4C5E63', 1.5) for x, y, w in ((560, 190, 9), (590, 176, 7), (1060, 208, 8), (1090, 224, 6), (1024, 190, 6)))
    return s + birds

def defs(u=''):
    lg = lambda i, a, b, c: f'<linearGradient id="{i}"><stop offset="0" stop-color="{a}"/><stop offset=".55" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></linearGradient>'
    return '<defs>' + lg('kw0', '#F1EADA', '#DDD6C5', '#A6AFA9') + lg('kw1', '#DAD9CD', '#C6CAC0', '#96A3A0') + lg('kw2', '#C9D1CB', '#B9C5C0', '#9DAEAB') + '<linearGradient id="krf"><stop offset="0" stop-color="#7FA0A2"/><stop offset=".5" stop-color="#567A80"/><stop offset="1" stop-color="#3A5860"/></linearGradient><linearGradient id="kmist" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E8EDE6" stop-opacity="0"/><stop offset=".5" stop-color="#EFF1E9" stop-opacity=".9"/><stop offset="1" stop-color="#E8EDE6" stop-opacity="0"/></linearGradient><linearGradient id="klake" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#A9C3BF"/><stop offset="1" stop-color="#6F9C99"/></linearGradient><linearGradient id="kfade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".5"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><mask id="krm"><rect x="-600" y="780" width="2800" height="260" fill="url(#kfade)"/></mask></defs>'

def view(box, ratio='xMidYMax slice', cls='keep7'):
    q = random.Random(4); hills = P('M-600 640Q-300 520 60 600T640 590T1200 580T1720 560T2200 620V800H-600Z', '#BFD0CA') + P('M-600 720Q-200 610 240 690T900 690T1500 660T2200 700V800H-600Z', '#A9BFB8')
    ripple = ''.join(L(f'M{q.uniform(-500, 2000):.0f} {y:.0f}h{q.uniform(30, 170):.0f}', '#EDF5F1', 1.6, f'opacity="{q.uniform(.2, .65):.2f}"') for y in (q.uniform(792, 1040) for _ in range(90)))
    c = castle()
    return (f'<svg class="{cls}" viewBox="{box}" preserveAspectRatio="{ratio}" aria-hidden="true">{defs()}{hills}<rect class="fog7" x="-700" y="520" width="3000" height="170" fill="url(#kmist)"/><g id="keep">{c}</g>'
            + P('M-600 782Q200 756 820 764T2200 780V1060H-600Z', 'url(#klake)') + '<g mask="url(#krm)"><g transform="matrix(1 0 0 -.55 0 1202)">' + c.replace('class="', 'class="r-') + '</g></g>' + ripple + '<rect class="fog7 two" x="-700" y="690" width="3000" height="130" fill="url(#kmist)"/></svg>')

# ─── what stands in the rooms. Every one is 420 wide, 300 high, feet at 300. ───
def doors():
    d = lambda x, f='#7C8C8C': P(f'M{x} 300V170A27 27 0 0 1 {x + 54} 170V300Z', '#E9E1CF') + P(f'M{x + 6} 300V171A21 21 0 0 1 {x + 48} 171V300Z', f) + ''.join(L(f'M{x + 6 + i * 10.5} {158 if 0 < i < 4 else 172}V300', '#65767A', 1.2) for i in range(1, 4)) + C(x + 41, 238, 2.8, '#D9B36A')
    odd = P('M262 300Q250 240 276 206Q262 160 306 148Q330 112 362 146Q404 150 392 198Q420 232 396 262Q404 288 398 300Z', '#E9E1CF') + P('M274 300Q264 246 288 210Q276 170 312 160Q332 130 356 158Q390 164 380 202Q404 232 382 262Q390 288 386 300Z', '#F2C879') + P('M274 300Q264 246 288 210Q276 170 312 160L322 154V300Z', '#C4492F') + C(311, 240, 3.2, '#F7E7C0')
    return ''.join(d(x) for x in (0, 62, 124, 186)) + odd
def jars():
    s = ''; q = random.Random(2)
    things = (lambda: C(0, -30, 11, '#F7E7B8') + C(5, -33, 9, '#CFE0DB'), lambda: R(-13, -24, 11, 15, '#C4492F', 2) + R(3, -24, 11, 15, '#567A80', 2) + L('M-9 -28q3 -5 0 -9M8 -28q3 -5 0 -9', '#fff', 1.4), lambda: P('M-17 -22Q0 -46 17 -22Z', '#567A80') + L('M0 -22V-10q0 4 5 3', INK, 1.8), lambda: L('M-15 -18H15M-12 -18V-9M12 -18V-9M-15 -25H15', '#7A5B44', 3), lambda: P('M-12 -9Q-15 -26 -3 -26L-2 -36L4 -30L10 -36L11 -26Q15 -18 9 -9Z', '#3B3F41') + L('M9 -10Q20 -12 16 -23', '#3B3F41', 3), lambda: ''.join(C(q.uniform(-13, 13), q.uniform(-40, -12), 1.7, '#F2C879') for _ in range(10)), lambda: P('M-16 -14L-2 -20L16 -14L2 -9Z', '#FBF7EC') + P('M-2 -20L1 -40L12 -17Z', '#EDE4D0'), lambda: L('M0 -9V-26', '#5C7F72', 2) + ''.join(C(6 * math.cos(a), -30 + 6 * math.sin(a), 4, '#E7A79B') for a in (i * 1.257 for i in range(5))) + C(0, -30, 3, '#F2C879'), lambda: P('M-15 -10V-24L0 -36L15 -24V-10Z', '#D9B36A') + R(-4, -20, 8, 10, '#7A5B44'), lambda: L('M-14 -12L0 -34L14 -12M-8 -20H8', '#567A80', 2.4), lambda: E(0, -14, 14, 5, '#5F9794') + P('M-7 -17H7L4 -12H-4Z', '#C4492F') + L('M0 -17V-28', INK, 1.5) + P('M0 -28L8 -19H0Z', '#fff'), lambda: L('M-13 -10q6 -9 0 -16t0 -14M0 -10q6 -9 0 -16t0 -14M13 -10q6 -9 0 -16t0 -14', '#8FB5B0', 2))
    for r, y in enumerate((96, 186, 276)):
        s += R(20, y, 380, 8, '#8F6C51', 1) + R(20, y + 8, 380, 4, '#6D503B')
        for i in range(5):
            k = (r * 5 + i) % 12; x = 62 + i * 74; h = (58, 66, 54)[(i + r) % 3]
            if (r, i) == (2, 3): s += G(f'translate({x + 6} {y})', R(-24, -58, 48, 58, '#EAF4F1', 9, 'opacity=".55"'), R(-19, -64, 38, 7, '#B98B5E', 2)); continue
            s += G(f'translate({x} {y})', R(-24, -h, 48, h, '#EAF4F1', 9, 'opacity=".72"'), G('', things[k]()), R(-20, -13, 40, 10, '#8FC0BB', 4, 'opacity=".55"'), L(f'M-17 {-h + 9}V-14', '#fff', 3, 'opacity=".9"'), R(-19, -h - 6, 38, 7, '#B98B5E', 2))
    return s + R(10, 60, 10, 240, '#6D503B') + R(400, 60, 10, 240, '#6D503B')
def window():
    q = random.Random(8); snow = ''.join(C(q.uniform(116, 304), q.uniform(40, 232), q.choice((1.5, 2.2, 3)), '#fff', f'class="sn7" style="--w:{q.uniform(0, 7):.1f}s"') for _ in range(38))
    paw = lambda x, y, t: G(f'translate({x} {y}) rotate({t})', E(0, 0, 4.4, 3.4, '#8FA3A6'), *(E(a, b, 1.7, 2.1, '#8FA3A6') for a, b in ((-4.4, -4), (-1.4, -6), (2, -6), (4.8, -3.6))))
    pane = 'M110 240V120A100 92 0 0 1 310 120V240Z'
    return P('M96 254V118A114 106 0 0 1 324 118V254Z', '#EDE6D6') + P(pane, '#8BA5AE') + f'<clipPath id="pn7"><path d="{pane}"/></clipPath><g clip-path="url(#pn7)">' + R(150, 116, 120, 130, '#6C868F') + ''.join(R(x, y, 14, 17, '#F2C879' if (x, y) == (228, 128) else '#4F6972') for x in (160, 182, 204, 228, 250) for y in (128, 158, 188)) + P('M110 240V222Q160 208 210 220T310 216V240Z', '#EEF3F1') + snow + '</g>' + L('M210 28V240M110 150H310', '#EDE6D6', 7) + R(84, 240, 252, 17, '#F4EEE1') + P('M84 242Q110 230 150 237T240 234T336 241V246H84Z', '#fff') + ''.join(paw(x, y, t) for x, y, t in ((120, 238, 80), (146, 233, 86), (172, 237, 84), (198, 232, 88), (224, 236, 84))) + R(100, 257, 220, 6, '#A6AFA9')
def table():
    chair = lambda x, k: G(f'translate({x} 300) scale(1.12 1.42)', *((L('M-17 0V-52M17 0V-52', '#7A5B44', 5), R(-20, -56, 40, 7, '#8F6C51', 2), L('M-17 -56V-128M17 -56V-128M-17 -120H17M-17 -100H17', '#7A5B44', 5)), (L('M-14 0L-9 -54M14 0L9 -54M-12 -20H12', '#567A80', 4.5), E(0, -56, 21, 6, '#6E9498')), (L('M-17 0V-52M17 0V-52', '#6D503B', 5), R(-21, -60, 42, 11, '#C4492F', 5), R(-19, -132, 38, 66, '#C4492F', 14), L('M-9 -120V-76M0 -122V-76M9 -120V-76', '#9C3522', 2)), (L('M-18 0Q0 -32 18 0M-15 -50V-12M15 -50V-12', '#4C4A42', 4), R(-20, -56, 40, 7, '#5D5A50', 3), P('M-18 -56Q-22 -122 0 -124Q22 -122 18 -56H10Q14 -112 0 -112Q-14 -112 -10 -56Z', '#5D5A50')))[k])
    things = L('M70 182V158', '#D9B36A', 4) + P('M66 158Q70 142 74 158Z', '#F2C879') + R(98, 164, 26, 18, '#FBF7EC', 3) + P('M124 168q10 4 0 10', 'none', 'stroke="#FBF7EC" stroke-width="3"') + R(146, 172, 50, 10, '#567A80', 1) + R(150, 162, 44, 10, '#C4492F', 1) + P('M222 182V146Q222 138 228 136V122H238V136Q244 138 244 146V182Z', '#5C7F72') + E(284, 178, 28, 5, '#fff') + C(276, 170, 8, '#D8763F') + C(292, 170, 8, '#D8763F') + C(284, 160, 8, '#E08A4E') + R(326, 152, 22, 30, '#8F6C51', 2) + R(329, 155, 16, 24, '#EAF4F1') + L('M364 182Q366 150 382 144', '#5C7F72', 2.5) + C(384, 141, 6, '#E7A79B')
    return chair(60, 0) + chair(148, 2) + chair(250, 1) + chair(346, 3) + R(16, 182, 392, 12, '#A27B5C', 2) + P('M16 194H408L398 214H26Z', '#F4EEE1') + L('M40 214V300M384 214V300', '#7A5B44', 9) + things
def coat():
    fl = lambda x, y, s, k: G(f'translate({x} {y}) scale({s})', f'<g class="fl7" style="--w:-{k * .37:.2f}s">' + P('M0 0Q-13 -9 -8 -24Q-5 -18 -2 -20Q-4 -36 8 -44Q6 -32 12 -26Q18 -12 8 0Z', '#D9632F') + P('M1 -1Q-5 -8 0 -18Q8 -12 7 -1Z', '#F7D27C') + '</g>')
    q = random.Random(3); rain = ''.join(L(f'M{x:.0f} {y:.0f}l-3 {ln:.0f}', '#8BA5AE', 1.4, f'opacity="{q.uniform(.35, .8):.2f}"') for x, y, ln in ((q.uniform(4, 416), q.uniform(0, 270), q.uniform(12, 28)) for _ in range(100)) if not 112 < x < 312 or y < 24)
    return rain + L('M210 300V52M172 300H248', '#6D503B', 8) + C(210, 46, 7, '#8F6C51') + P('M210 62Q168 66 152 88L128 196L148 202L160 150Q162 210 148 268Q210 280 272 268Q258 210 260 150L272 202L292 196L268 88Q252 66 210 62Z', '#6B7A82') + P('M210 62L188 70L206 120L210 270L214 120L232 70Z', '#54636B') + P('M188 70Q200 60 210 62L206 118ZM232 70Q220 60 210 62L214 118Z', '#8C9AA1') + C(204, 156, 3, '#2D3A40') + C(204, 188, 3, '#2D3A40') + C(204, 220, 3, '#2D3A40') + ''.join(fl(*a, i) for i, a in enumerate(((152, 270, .8), (176, 276, .95), (204, 278, .8), (232, 276, 1), (262, 270, .8), (136, 200, .62), (284, 198, .66), (266, 92, .5))))
def barrel():
    dog = G('translate(300 300)', P('M-4 0Q-12 -44 10 -66Q8 -96 34 -100L44 -114L52 -98Q68 -94 78 -82Q80 -72 66 -70L56 -68Q56 -30 60 0H44L40 -28L30 0H-4Z', '#8F6C51') + P('M34 -100Q24 -92 28 -74Q40 -78 42 -96Z', '#5D4433') + C(58, -86, 2.6, INK) + E(78, -82, 4, 3, INK) + L('M-2 -6Q-26 -8 -22 -30', '#8F6C51', 7))
    staves = ''.join(L(f'M{x} {104 + abs(x - 150) ** 2 / 420:.0f}Q{150 + (x - 150) * 1.22:.0f} 200 {x} {300 - abs(x - 150) ** 2 / 900:.0f}', '#5D4433', 1.6, 'opacity=".7"') for x in range(78, 226, 18))
    laurel = ''.join(E(0, 0, 11, 4.6, f, f'transform="translate({150 + r * math.cos(t):.1f} {196 + r * math.sin(t):.1f}) rotate({math.degrees(t) + 90 + k * (24 if r > 38 else -24):.0f})"') for r, f in ((44, '#6B7F4C'), (33, '#8FA765')) for k, ts in ((1, range(9)), (-1, range(9))) for t in [math.pi / 2 + k * (.35 + i * .3) for i in ts]) + P('M150 240l-15 24M150 240l13 26', 'none', 'stroke="#C4492F" stroke-width="6" stroke-linecap="round"') + C(150, 239, 7, RED)
    pens = ''.join(G(f'translate({x} 300) rotate({t})', P('M0 0L-4 -12V-74H4V-12Z', c), P('M0 0L-3 -9H3Z', INK)) for x, t, c in ((246, 78, '#C4492F'), (252, 96, '#567A80')))
    return P('M74 116Q52 204 76 290Q150 312 224 290Q248 204 226 116Q150 92 74 116Z', '#A27B5C') + staves + ''.join(L(f'M{a} {y}Q150 {y + 16} {300 - a} {y}', '#4C5E63', 8) for a, y in ((68, 146), (62, 232), (71, 276))) + E(150, 112, 76, 16, '#4A372A') + laurel + dog + pens
def ring():
    star = 'M0 -20L6 -7L20 -5L10 5L12 19L0 12L-12 19L-10 5L-20 -5L-6 -7Z'
    return C(186, 96, 82, '#FFF6DC', 'opacity=".5"') + C(186, 96, 66, 'none', 'stroke="#FFFDF4" stroke-width="17"') + C(186, 96, 75, 'none', 'stroke="#4C5E63" stroke-width="3"') + L('M186 171V236M186 236L146 300M186 236L226 300M186 236V296', '#3B4A4E', 5) + R(169, 66, 34, 62, '#23343A', 5) + R(172, 71, 28, 52, '#8FB5B0', 2) + C(186, 97, 6, 'none', 'stroke="#fff" stroke-width="2"') + G('translate(318 268)', E(0, 0, 62, 28, '#C4492F'), ''.join(P(f'M{62 * math.cos(a):.0f} {28 * math.sin(a):.0f}A62 28 0 0 1 {62 * math.cos(a + .5):.0f} {28 * math.sin(a + .5):.0f}L{30 * math.cos(a + .5):.0f} {11 * math.sin(a + .5):.0f}A30 11 0 0 0 {30 * math.cos(a):.0f} {11 * math.sin(a):.0f}Z', '#FBF7EC') for a in (i * 1.047 for i in range(6))), E(0, -2, 30, 11, '#8A9C98')) + G('translate(66 284) rotate(12)', P(star, '#E08A4E')) + G('translate(98 288)', P('M-16 8Q-18 -14 0 -16Q18 -14 16 8Z', '#EFD9C0'), L('M-9 7L-5 -13M0 8V-15M9 7L5 -13', '#C9A98A', 1.6))
def tooth():
    return E(200, 286, 112, 14, '#A6AFA9') + R(112, 246, 176, 40, '#DAD3C2', 3) + R(100, 238, 200, 11, '#EFE8D8', 2) + P('M136 92Q132 46 172 48Q198 56 202 56Q212 54 230 48Q272 46 268 94Q266 128 252 150Q250 210 236 238Q222 236 218 196Q212 168 202 168Q190 168 186 198Q180 238 166 238Q150 208 152 150Q138 126 136 92Z', '#FBF7EC') + P('M238 52Q272 50 268 94Q266 128 252 150Q250 210 236 238Q232 200 236 152Q252 104 238 52Z', '#D8D9CD') + P('M170 66Q188 76 202 70Q218 76 236 64Q222 88 202 84Q184 88 170 66Z', '#C9CDC3') + L('M128 128Q196 158 276 112', '#F0E3D0', 17) + L('M128 128Q196 158 276 112', '#D8C6AC', 17, 'stroke-dasharray="1 7" opacity=".6"') + P('M276 112L306 92L300 116L316 130L280 124Z', '#F0E3D0') + G('translate(334 268)', P('M-34 28Q-46 -8 -12 -18L-10 -30H14L16 -18Q48 -8 38 28Q0 38 -34 28Z', '#8FB5B0'), R(-14, -40, 32, 12, '#FBF7EC', 4), ''.join(R(x, y, 13, 13, '#DDEDEA', 3, f'transform="rotate({t} {x} {y})"') for x, y, t in ((-20, 2, 10), (0, 6, -14), (16, -2, 20)))) + ''.join(L(d, RED, 3) for d in ('M96 60L112 74M84 96H104M112 28L124 48', 'M306 60L292 74M302 30L286 48'))
def surf():
    q = random.Random(6); bricks = R(196, 70, 224, 230, '#A9AFA8') + ''.join(R(196 + (0 if r % 2 else -18) + c * 38 if 196 + (0 if r % 2 else -18) + c * 38 >= 196 else 196, 72 + r * 19, 35 if 196 + (0 if r % 2 else -18) + c * 38 >= 196 else 17, 16, q.choice(('#C3C4B9', '#B7BBB1', '#CDCCC0')), 1) for r in range(12) for c in range(6) if (0 if r % 2 else -18) + c * 38 < 188) + ''.join(R(196 + i * 40, 46, 24, 26, '#C3C4B9', 1) for i in range(6))
    wave = P('M-4 300Q30 292 34 232Q64 100 150 92Q206 94 214 142Q214 172 184 170Q196 150 172 138Q120 132 112 214Q118 270 196 272V300Z', '#5F9794') + P('M40 300Q50 270 54 232Q80 122 148 110Q90 146 92 220Q98 280 160 288V300Z', '#8FC0BB') + L('M150 92Q206 94 214 142Q214 172 184 170', '#F4FAF7', 9) + ''.join(C(x, y, r, '#F4FAF7') for x, y, r in ((214, 158, 8), (204, 174, 7), (188, 180, 5), (222, 142, 5), (198, 196, 3), (214, 190, 3))) + L('M50 292Q70 176 136 126M74 294Q82 206 116 158', '#DDEDEA', 2.4, 'opacity=".8"')
    board = G('translate(322 300) rotate(8)', P('M0 0Q-34 -34 -29 -120Q-22 -198 0 -224Q22 -198 29 -120Q34 -34 0 0Z', '#FBF7EC') + P('M-29 -120Q-28 -146 -22 -168L25 -146Q29 -128 29 -120L30 -92L-30 -110Z', RED) + L('M0 -8V-216', '#B98B5E', 2))
    return bricks + wave + board
def frame():
    post = lambda x: R(x - 4, 214, 8, 78, '#D9B36A', 2) + C(x, 208, 8, '#E9CB8A') + E(x, 296, 17, 5, '#B98B4E')
    return R(106, 14, 208, 158, '#D9B36A', 3) + R(114, 22, 192, 142, '#A97F3F', 2) + R(120, 28, 180, 130, '#E9CB8A', 1) + R(130, 38, 160, 110, '#F7F2E6') + P('M130 38H290L270 52H146V134L130 148Z', '#000', 'opacity=".06"') + P('M150 6H270L292 40H128Z', '#FFF6DC', 'opacity=".5"') + L('M176 4H244', '#4C5E63', 7) + post(70) + post(210) + post(350) + L('M70 218Q140 276 210 218Q280 276 350 218', '#9C3522', 9) + G('translate(396 300)', R(-22, -62, 40, 62, '#EAF4F1', 3, 'opacity=".8"'), R(-24, -68, 44, 8, '#4C5E63', 2), R(-10, -67, 16, 3, '#17232A'), ''.join(E(x, y, 7, 3, '#D9B36A') for x, y in ((-12, -6), (2, -5), (10, -9), (-6, -12), (6, -15), (-13, -16)))) + G('translate(18 300)', R(-16, -34, 40, 34, '#8FB5B0', 3), P('M-6 -34Q-6 -54 4 -58Q8 -46 16 -52Q18 -42 14 -34Z', '#fff'))
def pile():
    keys = ''.join(R(96 + i * 14, 258, 13, 26, '#FBF7EC', 1) for i in range(17)) + ''.join(R(105 + i * 14, 258, 8, 16, INK) for i in range(16) if i % 7 not in (2, 6))
    beads = ''.join(L(f'M150 {y}H262', '#6D503B', 2) + ''.join(E(156 + k * 9 + (28 if k > j else 0), y, 4.6, 6, c) for k in range(8)) for y, j, c in ((178, 3, RED), (194, 5, '#567A80'), (210, 2, '#D9B36A')))
    violin = G('translate(214 160) rotate(-82)', P('M0 0Q-26 -2 -24 -24Q-22 -36 -14 -40Q-22 -48 -18 -62Q-10 -76 0 -74Q10 -76 18 -62Q22 -48 14 -40Q22 -36 24 -24Q26 -2 0 0Z', '#A8552E'), R(-3.5, -122, 7, 74, '#3B2A20', 2), L('M-2 -118V-12M2 -118V-12', '#EFE8D8', .8), R(-8, -26, 16, 3, '#3B2A20'))
    medals = ''.join(L(f'M{x} {y}L{x + 6} {y + 26}L{x + 12} {y}', c, 5) + C(x + 6, y + 34, 10, '#D9B36A') + C(x + 6, y + 34, 6, '#F2D798') for x, y, c in ((330, 214, RED), (346, 220, '#567A80')))
    return R(84, 236, 258, 64, '#3B3F41', 4) + R(84, 228, 258, 10, '#54595B', 2) + R(92, 256, 242, 30, '#23282A') + keys + R(136, 166, 140, 60, '#8F6C51', 4) + R(144, 172, 124, 48, '#F4EEE1', 1) + beads + violin + G('translate(212 133) rotate(5)', *(R(-44 + i * 3, -14 * (i + 1), 88 - i * 7, 13, c, 2) for i, c in enumerate(('#567A80', '#E9E1CF', RED, '#7F9658', '#D9B36A', '#8FB5B0')))) + G('translate(220 49) rotate(-7)', P('M-17 0H17L13 -8H-13ZM-4 -8V-18H4V-8Z', '#B98B4E'), P('M-18 -46H18Q18 -20 0 -18Q-18 -20 -18 -46Z', '#D9B36A'), L('M-18 -42Q-30 -40 -26 -30Q-22 -24 -14 -26M18 -42Q30 -40 26 -30Q22 -24 14 -26', '#D9B36A', 4)) + medals
def skater():
    """Me, on the ice, at half past one."""
    H, S, SD, SK, J = '#1D181A', '#A9BF94', '#869C72', '#EBC3A2', '#3A4256'
    return ('<svg class="skate7" viewBox="0 0 190 220" aria-hidden="true">' + L('M92 128L64 158L26 162', J, 15) + P('M18 154L6 164L16 176L32 168Z', '#F4EEE1') + L('M3 170L14 184', '#8C9AA1', 4) + L('M96 126L118 160L108 200', J, 16) + P('M99 192H118L128 205H98Z', '#F4EEE1') + L('M92 213H132M104 206V212M122 206V212', '#8C9AA1', 3.5)
            + P('M84 130Q72 92 96 70Q118 60 130 76Q134 100 112 134Z', S) + L('M96 82Q70 92 44 76', S, 13) + C(38, 73, 6, SK) + L('M124 84Q146 96 160 78', S, 13) + C(164, 73, 6, SK) + L('M88 128L112 134', SD, 4) + P('M112 60L128 62L126 74L112 72Z', SK)
            + '<g class="hr7">' + P('M118 26Q96 24 96 48Q84 62 60 60Q74 70 88 68Q74 82 52 82Q82 94 104 72Q112 66 112 54Z', H) + '</g>' + E(124, 46, 15, 18, SK) + P('M110 52Q100 24 126 22Q144 24 142 40Q126 40 122 34Q122 50 110 60Z', H) + C(134, 47, 1.8, H) + L('M130 56q4 2 7 -1', '#A9624E', 1.8) + '</svg>')

ROOMS = {'t0604-2134': doors, 't0605-2315': jars, 't0615-0840': window, 't0616-0834': table, 't0627-2040': coat, 't0705-0655': barrel, 't0717-2141': ring, 't0722-0320': tooth, 't0727-1500': surf, 't0727-1538': frame, 't0728-2143': pile}
ICE = 't0706-0124'; DARK = 't0731-2020'
def art(pid): return f'<svg class="stand7" viewBox="-10 -40 440 342" aria-hidden="true">{ROOMS[pid]()}</svg>' if pid in ROOMS else ''
BOAT = '<div class="boat7" aria-hidden="true"><svg viewBox="-60 -86 120 110"><circle class="gl7" r="46" cy="-26" fill="url(#gl7)"/><defs><radialGradient id="gl7"><stop offset="0" stop-color="#FFE2A0" stop-opacity=".85"/><stop offset="1" stop-color="#FFE2A0" stop-opacity="0"/></radialGradient></defs><path d="M-42 -8L-20 14H20L42 -8L6 -4L0 -30L-6 -4Z" fill="#FBF7EC"/><path d="M0 -30L6 -4L42 -8L20 14H0Z" fill="#DAD3C2"/><path d="M-11 -12V-34H11V-12Z" fill="#FFD98A"/><path d="M-13 -34H13L6 -43H-6ZM-13 -12H13V-8H-13Z" fill="#C4492F"/><path d="M0 -14Q-6 -20 0 -29Q6 -20 0 -14Z" fill="#fff"/></svg></div>'
def lake():
    q = random.Random(31); rip = ''.join(L(f'M{q.uniform(-40, 1600):.0f} {y:.0f}h{q.uniform(24, 60) * (.6 + (y - 330) / 160):.0f}', '#F1F7F3', 1.8, f'opacity="{q.uniform(.25, .8):.2f}"') for y in (340 + 350 * q.random() ** 1.3 for _ in range(110)))
    reed = lambda x, y, h, t: L(f'M{x} {y}q{t * .3:.0f} {-h * .6:.0f} {t} {-h}', '#4F7367', 3) + E(x + t, y - h - 9, 3.4, 12, '#7A5B44', f'transform="rotate({t * .5} {x + t} {y - h})"') + L(f'M{x + 3} {y}q{t} {-h * .3:.0f} {t * 2.2:.0f} {-h * .62:.0f}M{x - 2} {y}q{-t * .6:.0f} {-h * .3:.0f} {-t * 1.4:.0f} {-h * .55:.0f}', '#6B8F7E', 2.6)
    heron = G('translate(1190 392)', L('M0 0L2 -46M9 0L7 -46', '#4C5E63', 2.4), P('M-26 -46Q-6 -66 14 -60Q22 -58 20 -84Q20 -98 32 -99L58 -92L36 -90Q30 -86 31 -72Q30 -46 8 -42Q-10 -40 -26 -46Z', '#EFF3EE'), P('M-30 -44Q-8 -62 10 -54Q2 -40 -30 -44Z', '#8FA6A8'), P('M30 -98Q18 -104 8 -98Q20 -98 28 -94Z', '#2D3A40'), P('M38 -97L60 -92L37 -91Z', '#D9B36A'), C(33, -95, 1.6, '#2D3A40'))
    return '<svg viewBox="0 0 1600 700" preserveAspectRatio="xMidYMid slice"><defs><linearGradient id="lk7" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BCD3CD"/><stop offset="1" stop-color="#6F9C99"/></linearGradient></defs>' + P('M-100 330Q260 210 560 290T1100 262T1700 300V400H-100Z', '#C6D6CD') + P('M-100 336Q340 280 700 322T1700 312V400H-100Z', '#A9BFB8') + R(-100, 332, 1800, 400, 'url(#lk7)') + rip + heron + ''.join(reed(*a) for a in ((90, 690, 150, 12), (128, 700, 190, 20), (60, 700, 120, -10), (170, 704, 130, 26), (1500, 700, 170, -16), (1462, 706, 120, -24), (1540, 700, 140, 10))) + '</svg>'
def write(root):
    """The cover for the shelf, baked: written only if it is missing."""
    import subprocess, tempfile, pathlib
    out = pathlib.Path(root) / 'castle' / 'cover.jpg'
    if out.exists(): return
    out.parent.mkdir(exist_ok=True); tmp = pathlib.Path(tempfile.mkdtemp()) / 'c.svg'; svg = view('430 -230 780 1040', cls='')
    i = svg.index('</defs>') + 7; svg = svg[:i] + '<defs><linearGradient id="csk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8FB3B1"/><stop offset=".55" stop-color="#D3DFD8"/><stop offset="1" stop-color="#F3E9D6"/></linearGradient></defs><rect x="0" y="-300" width="1700" height="960" fill="url(#csk)"/>' + svg[i:]
    tmp.write_text(svg.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" width="900" height="1200" ', 1))
    subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '84', str(tmp), '--out', str(out)], check=True, capture_output=True)

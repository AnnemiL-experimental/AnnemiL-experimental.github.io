"""May 2025. A lake, a rod, and one line that goes all the way down the page."""
import math, random
from sep25 import P, L, R, C, E, G

def crappie(k):
    # the speckled silver one in the blue tub; it faces right
    q = random.Random(4); body = 'M150 62Q128 24 78 22Q34 24 14 52Q6 60 14 70Q36 100 80 102Q128 100 150 62Z'
    spots = ''.join(E(f'{x:.0f}', f'{y:.0f}', f'{q.uniform(1.6, 4.4):.1f}', f'{q.uniform(1.4, 3):.1f}', '#2C3B33') for x, y in ((q.uniform(24, 118), 26 + abs(q.gauss(0, 26))) for _ in range(80)))
    return f'<svg class="fsh5" viewBox="-44 0 204 124"><defs><linearGradient id="cr{k}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5E7568"/><stop offset=".4" stop-color="#C9D3BC"/><stop offset=".75" stop-color="#EEF0E2"/><stop offset="1" stop-color="#B9C6BE"/></linearGradient><clipPath id="cb{k}"><path d="{body}"/></clipPath></defs>' + G('', '<g class="tl5">' + P('M22 60Q-6 44 -38 28Q-26 60 -38 96Q-6 80 22 66Z', '#93A596') + L('M14 60L-28 42M14 62L-30 62M14 65L-28 84', '#5E7568', 1.4) + '</g>') + P('M46 32Q58 2 104 6Q112 14 104 28Z', '#7E9384') + L('M58 26L66 9M70 23L78 6M82 23L90 5M94 25L99 8', '#4E6358', 1.6) + P('M52 96Q58 122 96 118Q104 108 100 98Z', '#8CA092') + L('M64 100L70 117M76 101L82 118M88 100L92 116', '#5E7568', 1.4) + P(body, f'url(#cr{k})') + f'<g clip-path="url(#cb{k})">{spots}</g>' + L('M118 34Q104 60 120 92', '#5E7568', 2) + P('M96 64Q78 60 70 74Q84 84 98 72Z', '#A9B7A6') + C(132, 54, 7.5, '#E6DFA8') + C(133, 54, 4.6, '#12191A') + C(134.500, 52.500, 1.4, '#FFF') + L('M151 63Q142 70 134 70', '#3C4C45', 2) + '</svg>'

def bass(k):
    body = 'M190 52Q170 26 110 24Q50 26 10 48Q4 54 10 60Q50 84 112 84Q168 82 190 52Z'
    q = random.Random(8); blot = ''.join(E(x, f'{53 + q.uniform(-3, 3):.0f}', q.randint(7, 11), f'{q.uniform(4, 7):.0f}', '#22332C') for x in range(20, 150, 13))
    return f'<svg class="fsh5" viewBox="-40 0 240 110"><defs><linearGradient id="ba{k}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#33483A"/><stop offset=".5" stop-color="#7C8F62"/><stop offset=".75" stop-color="#D9DDC2"/><stop offset="1" stop-color="#EFEDDD"/></linearGradient></defs><g class="tl5">' + P('M18 54Q-8 40 -34 24Q-24 54 -34 86Q-8 70 18 56Z', '#4F6650') + L('M8 54L-26 38M8 55L-24 55M8 56L-26 72', '#2C3F33', 1.4) + '</g>' + P('M60 30L72 8L104 12L108 26ZM40 36Q44 20 58 18L60 32Z', '#4F6650') + P('M56 80L64 100L84 96L86 82Z', '#6D8262') + P(body, f'url(#ba{k})') + blot + L('M146 32Q134 54 146 78', '#33483A', 2) + P('M132 62Q112 60 104 74Q122 82 134 70Z', '#8A9C72') + C(162, 44, 6.500, '#D8C36A') + C(163, 44, 4, '#12191A') + C(164.400, 42.600, 1.2, '#FFF') + L('M190 53Q172 62 156 61', '#2C3F33', 2.4) + '</svg>'

def shiner(k):
    return f'<svg class="fsh5" viewBox="-24 0 124 44"><g class="tl5">' + P('M8 22L-20 6Q-12 22 -20 38Z', '#A9C2CB') + '</g>' + P('M40 9L50 0L58 9ZM44 34L52 43L58 33Z', '#93AEB9') + P('M96 22Q80 6 50 7Q22 8 2 21Q22 36 50 36Q80 36 96 22Z', '#D7E5EA') + P('M94 19Q78 6 50 7Q22 8 2 21Q40 12 94 19Z', '#6E8E9C') + L('M8 22H72', '#FFFFFF', 2) + L('M76 13Q70 22 76 32', '#8CA7B2', 1.500) + C(83, 19, 3.6, '#F4F1DA') + C(83.600, 19, 2.2, '#12191A') + '</svg>'

def truck(i='t5'):
    star = lambda x, y, s, f: P(f'M{x} {y - s}l{s * .29:.1f} {s * .68:.1f}l{s * .72:.1f} {s * .08:.1f}l{-s * .55:.1f} {s * .5:.1f}l{s * .17:.1f} {s * .72:.1f}l{-s * .63:.1f} {-s * .38:.1f}l{-s * .63:.1f} {s * .38:.1f}l{s * .17:.1f} {-s * .72:.1f}l{-s * .55:.1f} {-s * .5:.1f}l{s * .72:.1f} {-s * .08:.1f}Z', f)
    wheel = lambda x: C(x, 108, 15, '#1B1D21') + C(x, 108, 9, '#C9CFD4') + C(x, 108, 3.4, '#5C6369') + L(f'M{x - 7} 108h14M{x} 101v14M{x - 5} 103l10 10M{x + 5} 103l-10 10', '#8B9399', 1.2)
    return f'<defs><linearGradient id="{i}"><stop offset="0" stop-color="#E977B8"/><stop offset=".45" stop-color="#F7C9E2"/><stop offset="1" stop-color="#FDF6FA"/></linearGradient></defs>' + R(8, 92, 460, 9, '#23262B') + P('M4 98V28Q4 18 14 16L62 10V98Z', '#2A3FA0') + P('M4 98V80H62V98Z', '#1F2F80') + P('M10 52V32Q11 26 18 25L40 22V52Z', '#BBD3E0') + L('M46 18V94M46 60H36', '#1A286C', 2) + R(0, 84, 12, 7, '#F6E9B4', 2) + R(70, 4, 398, 88, f'url(#{i})', 2) + L('M70 4H468V92H70Z', '#C25C97', 2) + star(94, 24, 9, '#FFF') + star(114, 46, 6, '#FFF') + star(92, 70, 12, '#FBE3EF') + star(442, 28, 8, '#F2A9CF') + star(428, 54, 6, '#F2A9CF') + star(448, 74, 10, '#F2A9CF') + '<text class="pr5" x="262" y="74" text-anchor="middle" font-size="62" fill="#D6338A" stroke="#7E1F55" stroke-width="1.4">Princess</text>' + P('M322 26L316 8L327 15L334 4L341 15L352 8L346 26Z', '#D6338A') + L('M322 30H346', '#D6338A', 3) + ''.join(map(wheel, (40, 104, 348, 386, 424)))

def lake():
    q = random.Random(21)
    wisp = '<g mask="url(#l5m)"><rect x="-10" y="0" width="1620" height="440" filter="url(#l5c)"/></g>'
    def wood(env, tones, n, lo, hi):
        """A far shore: crowns one behind another, light on top, dark at the waterline."""
        pts = []
        while len(pts) < n:
            x = q.uniform(-20, 1620); h = env(x)
            if h > 3: pts.append((x, 430 - h * q.uniform(.1, 1), q.uniform(lo, hi) * min(1, h / 26)))
        pts.sort(key=lambda t: t[1])
        top = {}; body = 'M-20 431' + ''.join(f'L{x} {431 - max(0, env(x)) * .8:.0f}' for x in range(-20, 1640, 14)) + 'V431Z'
        return P(body, tones[1]) + ''.join(E(f'{x:.0f}', f'{y:.0f}', f'{r_:.1f}', f'{r_ * .72:.1f}', tones[0] if (431 - y) > env(x) * .72 else tones[1] if (431 - y) > env(x) * .34 else tones[2]) for x, y, r_ in pts)
    hill = lambda a, b_, k: (lambda x: a + b_ * math.sin(x / 190 + k) + b_ * .5 * math.sin(x / 61 + k * 2) + 5 * math.sin(x / 17 + k))
    near = lambda x: 0 if x < 540 else min(1, (x - 540) / 260) * (44 + 15 * math.sin(x / 150) + 7 * math.sin(x / 43) + 4 * math.sin(x / 15))
    far = wood(hill(26, 6, 1), ['#7C9A7A', '#6A8A6C', '#5B7B62'], 620, 5, 10); mid = wood(near, ['#6A8F52', '#4B7347', '#365A3C'], 760, 6, 13)
    glint = ''.join(L(f'M{x} {y}h{w}', c, h, f'opacity="{o:.2f}"') for x, y, w, h, c, o in ((q.randint(-60, 1560), y, q.randint(50, 330), 1.4 + (y - 430) / 90, q.choice(['#EAF3F6', '#6D93AC', '#EAF3F6', '#4D7690']), q.uniform(.25, .75)) for y in (430 + int((i / 90) ** 1.7 * 330) for i in range(90))))
    reed = lambda x, y, h, b, f: P(f'M{x - 5} {y}Q{x - 3 + b * .2:.0f} {y - h * .6:.0f} {x + b} {y - h}Q{x + 5 + b * .3:.0f} {y - h * .5:.0f} {x + 5} {y}Z', f)
    clump = lambda x0, x1, n, y, s: ''.join(reed(q.randint(x0, x1), y + q.randint(0, 26), q.randint(90, 230) * s, q.randint(-50, 60), q.choice(['#4E7F3A', '#6BA048', '#3B6630', '#86B558'])) for _ in range(n))
    log = P('M-40 742Q180 700 420 738Q560 756 640 742L664 760Q560 792 400 780Q180 756 -40 806Z', '#8C7A66') + L('M-20 760Q180 722 420 756Q540 772 630 758M-20 784Q160 746 380 768', '#6B5B4A', 3) + L('M60 738Q200 716 330 732', '#B4A28C', 3) + E(652, 751, 12, 12, '#B4A28C') + E(652, 751, 6, 6, '#6B5B4A')
    # sitting on the log with your back half turned: black hair, sage hoodie, blue trousers
    me = G('translate(330 744)', P('M-34 -6Q-42 -92 -4 -104Q40 -106 46 -60L50 -4Z', '#A9BF94') + P('M-34 -10Q-20 10 30 4L96 0Q112 6 104 20L98 58H78L80 26L16 34Q-34 30 -34 -10Z', '#7F95BE') + P('M76 54H104Q122 58 122 68H76Z', '#F2EFE8') + P('M-6 -96Q-26 -106 -22 -132Q-18 -160 8 -160Q34 -158 32 -128Q32 -106 20 -98Z', '#E9C2A2') + P('M22 -140Q18 -112 10 -98Q8 -66 -8 -48Q-38 -50 -34 -92Q-32 -166 6 -168Q36 -168 34 -138Q30 -146 22 -140Z', '#1C191C') + P('M4 -84Q28 -80 40 -58L84 -44L80 -30L30 -40Q4 -56 4 -84Z', '#93AB7E') + C(86, -37, 8, '#E9C2A2'))
    rod = '<g class="rod5">' + L('M392 716Q580 560 800 470', '#23272C', 5) + L('M392 716L440 662', '#8A5A32', 9) + C(446, 660, 9, '#4C5358') + C(446, 660, 4, '#C9CFD4') + '</g>'
    tub = G('translate(120 706)', P('M-70 -34H70L58 40H-58Z', '#2E9BD6') + P('M-78 -44H78V-30H-78Z', '#56B8EA') + P('M-66 -44H66L60 -34H-60Z', '#1D6F86') + '<g class="flp5">' + P('M-20 -40Q-10 -66 18 -58L34 -72L32 -44Z', '#C9D3BC') + C(-10, -47, 2.4, '#12191A') + '</g>' + L('M-62 4H62', '#2587BC', 3))
    return f'<svg class="lake5" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><defs><linearGradient id="l5s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6E9CCB"/><stop offset="1" stop-color="#DCE9F0"/></linearGradient><linearGradient id="l5w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C6DAE4"/><stop offset=".4" stop-color="#86ABC2"/><stop offset="1" stop-color="#2F7185"/></linearGradient><filter id="l5c" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency=".0016 .011" numOctaves="5" seed="14"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  3.4 0 0 0 -1.55"/></filter><linearGradient id="l5f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF"/><stop offset=".7" stop-color="#FFF" stop-opacity=".8"/><stop offset="1" stop-color="#FFF" stop-opacity="0"/></linearGradient><mask id="l5m"><rect width="1620" height="440" x="-10" fill="url(#l5f)"/></mask></defs>{R(0, 0, 1600, 440, "url(#l5s)")}{wisp}{far}{mid}{R(0, 424, 1600, 476, "url(#l5w)")}<g transform="matrix(1 0 0 -.8 0 774)" opacity=".36">{far}{mid}</g>{glint}{clump(-10, 190, 34, 800, 1.1)}<g class="fore5">{P("M-40 770Q200 740 520 778Q650 800 700 900H-40Z", "#5C6B4A")}{P("M-40 806Q220 780 470 816Q560 836 590 900H-40Z", "#46543B")}{tub}{log}{me}{rod}{clump(-10, 90, 22, 900, .9)}{clump(520, 640, 20, 880, .62)}</g>{clump(1330, 1610, 60, 900, 1.15)}</svg>'

def bed():
    q = random.Random(30)
    rocks = ''.join(E(x, y, r_, f'{r_ * .55:.0f}', f) + E(f'{x - r_ * .2:.0f}', f'{y - r_ * .2:.0f}', f'{r_ * .6:.0f}', f'{r_ * .24:.0f}', '#FFFFFF', 'opacity=".09"') for x, y, r_, f in sorted(((q.randint(-10, 1610), q.randint(250, 400), q.randint(9, 46), q.choice(['#3C5A5C', '#4E6C66', '#62776A', '#2F4A50', '#74826E'])) for _ in range(190)), key=lambda t: t[1]))
    weed = ''.join(f'<g class="wd5" style="--w:-{q.uniform(0, 5):.1f}s">' + P(f'M{x} {y}Q{x - 22} {y - h * .4:.0f} {x + 6} {y - h * .7:.0f}T{x + 4} {y - h}Q{x + 26} {y - h * .6:.0f} {x + 10} {y - h * .35:.0f}T{x + 12} {y}Z', f) + '</g>' for x, y, h, f in ((q.choice([q.randint(0, 420), q.randint(1180, 1590)]), q.randint(270, 390), q.randint(90, 230), q.choice(['#2E6B52', '#3F8060', '#235748'])) for _ in range(26)))
    # the air hose from the tub, still blowing
    hose = L('M1040 330Q1100 260 1180 300Q1250 345 1170 362Q1080 366 1110 306Q1150 262 1230 300Q1300 340 1400 330Q1520 316 1640 350', '#CFE6E4', 9, 'opacity=".55"') + L('M1040 327Q1100 257 1180 297Q1250 342 1170 359', '#FFFFFF', 2, 'opacity=".7"')
    air = ''.join(f'<circle class="air5" style="--w:-{i * .53:.2f}s;--x:{q.randint(-26, 26)}px" cx="1038" cy="326" r="{q.randint(3, 9)}"/>' for i in range(12))
    return f'<svg class="flr5" viewBox="0 0 1600 400" preserveAspectRatio="xMidYMax slice" aria-hidden="true">{P("M-10 270Q300 226 640 258T1200 246T1610 262V410H-10Z", "#2A454B")}{weed}{rocks}{hose}{air}</svg>'

def hook():
    return '<svg viewBox="-20 0 60 74">' + C(0, 8, 6, '#C9CFD4') + C(0, 8, 2.6, '#17414C') + L('M0 13V48Q0 66 16 66Q32 64 31 46L25 53', '#DDE3E6', 4.500) + '</svg>'

def cover():
    fish = G('translate(24 190) scale(.62)', crappie('c')) + G('translate(188 186) scale(.5)', bass('c'))
    fish = fish.replace('<svg class="fsh5" viewBox="-44 0 204 124">', '<g>').replace('<svg class="fsh5" viewBox="-40 0 240 110">', '<g>').replace('</svg>', '</g>')
    return f'<svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><defs><linearGradient id="c5w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2E8C98"/><stop offset="1" stop-color="#0C3242"/></linearGradient></defs>{R(0, 0, 300, 400, "url(#c5w)")}{L("M150 0V262", "#E8F1F2", 1.500)}{fish}{G("translate(44 318) rotate(-4) scale(.46)", truck("t5c"))}{G("translate(150 262) scale(.78)", L("M0 0V48Q0 62 14 62Q28 60 27 44L21 51", "#E3E8EA", 5))}</svg>'

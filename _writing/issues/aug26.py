"""August 2026: the whole of the 25th, along one street. The last window is their own view (gallery 2026-08-25_2022)."""
import random
from things import P, L, R, C, G, lg, loaf, tabby

DOWN = 'x2="0" y2="1"'
W, GY = 7900, 740
SEG = dict(hospital=300, rolls=1330, books=2260, park=3180, cinema=5000, supper=6080, home=6980)

def grid(x, y, cols, rows, w, h, gx, gy, f, more=''):
    return ''.join(R(x + i * (w + gx), y + j * (h + gy), w, h, f, 1, more) for j in range(rows) for i in range(cols))

def person_free_bench(x, y): return G(f'translate({x} {y})', R(0, -46, 190, 9, '#8A5A34', 2), R(0, -30, 190, 9, '#9C6A40', 2), R(-6, -10, 202, 12, '#A87448', 3), L('M12 -44V44M178 -44V44M12 6H0V44M178 6H190V44', '#2D3A36', 6))

def tree(x, y, s, seed, f=('#3E7A36', '#5A9A46', '#7DB858', '#A3D06E')):
    q = random.Random(seed); blob = ''
    for k, col in enumerate(f):
        for _ in range((26, 30, 30, 22)[k]):
            a, r = q.uniform(-170, 170) * (1 - k * .13), q.uniform(-110, 100) * (1 - k * .1)
            if (a / 172) ** 2 + (r / 112) ** 2 > 1 - k * .22: continue
            blob += C(f'{a - k * 9:.0f}', f'{r - 330 - k * 16:.0f}', f'{q.uniform(44, 62) - k * 13:.0f}', col)
    return G(f'translate({x} {y}) scale({s})', P('M-24 0C-12 -90 -16 -170 -30 -250L-6 -230L-2 -300L14 -226L46 -262C22 -180 14 -90 28 0Z', '#5E4630'), P('M8 0C8 -90 4 -170 14 -226L46 -262C22 -180 14 -90 28 0Z', '#463322'), f'<g class="crown" style="--w:{-seed % 5}s">{blob}</g>')

def lamp(x): return G(f'translate({x} {GY})', L('M0 0V-300Q0 -330 34 -330', '#2C3A3C', 8), P('M22 -334H62L54 -316H30Z', '#2C3A3C'), R(-9, -26, 18, 26, '#2C3A3C', 2))

def pigeon(x, y, s=1, w=0, flip=1): return G(f'translate({x} {y}) scale({s * flip} {s})', f'<g class="peck" style="--w:{w}s">', L('M-4 -2V12M5 -2V12', '#C4594A', 2.4), P('M-30 -14C-18 -30 6 -30 14 -20C16 -8 6 2 -8 0C-18 0 -26 -6 -42 -8Z', '#8D97A3'), P('M-28 -14C-14 -22 0 -20 6 -14C0 -6 -14 -4 -30 -8Z', '#5F6A78'), P('M4 -20C6 -30 8 -38 16 -38C24 -36 22 -26 14 -14Z', '#4C7A78'), C(17, -37, 7, '#5F6A78'), C(19, -38, 1.6, '#E86A2A'), P('M23 -37L31 -34L23 -33Z', '#2B2B2B'), '</g>')

def hospital():
    x = SEG['hospital']
    slab = R(x, 90, 560, 650, '#E4E1D8') + R(x + 560, 230, 260, 510, '#CFCBBF') + R(x, 90, 560, 16, '#BDB8AA') + R(x + 560, 230, 260, 12, '#ABA698')
    win = grid(x + 30, 136, 9, 7, 44, 44, 14, 18, '#8FB4C6') + ''.join(P(f'M{x + 30 + i * 58} {180 + j * 62}l44 -44h-20l-24 24z', '#B9D5E0') for i in range(9) for j in range(7) if (i * 3 + j) % 4) + grid(x + 586, 270, 4, 5, 42, 40, 14, 22, '#7FA4B6')
    door = R(x + 150, 590, 270, 150, '#3E5A66') + ''.join(R(x + 158 + i * 65, 600, 58, 140, '#9CC3D2', 1) for i in range(4)) + P(f'M{x + 120} 590L{x + 140} 556H{x + 430}L{x + 450} 590Z', '#1F6FB2') + f'<text x="{x + 285}" y="582" text-anchor="middle" fill="#fff" font-size="25" font-weight="700" letter-spacing="3">HOSPITAL</text>' + R(x + 470, 118, 64, 64, '#1F6FB2', 6) + f'<text x="{x + 502}" y="167" text-anchor="middle" fill="#fff" font-size="48" font-weight="800">H</text>'
    van = G(f'translate({x + 690} {GY + 22})', P('M-130 -8V-112Q-130 -122 -120 -122H52L96 -76Q128 -72 130 -46V-8Z', '#F8F7F2'), P('M-130 -62H112Q128 -58 130 -46H-130Z', '#E3452F'), P('M46 -112L84 -74H46Z', '#8FB4C6'), R(-14, -110, 46, 34, '#8FB4C6', 3), R(-6, -138, 40, 15, '#D9DEE0', 4), '<g class="siren">', R(-6, -138, 20, 15, '#E3452F', 4), '</g>', C(-78, -6, 25, '#22272A'), C(-78, -6, 11, '#A9B1B5'), C(78, -6, 25, '#22272A'), C(78, -6, 11, '#A9B1B5'))
    return slab + win + door + van

def shop(x, w, top, wall, trim, awning, more):
    n = 9; k = (w + 40) / n
    stripes = ''.join(P(f'M{x - 20 + i * k:.0f} 410H{x - 20 + (i + 1) * k:.0f}L{x - 34 + (i + 1) * (k + 3):.0f} 474q{-k / 2:.0f} 22 {-k - 3:.0f} 0Z', awning[i % len(awning)]) for i in range(n))
    return R(x, top, w, GY - top, wall) + R(x - 8, top - 14, w + 16, 20, trim) + more + stripes

def rolls():
    x, w = SEG['rolls'], 640
    up = ''.join(R(x + 50 + i * 145, 170, 90, 130, '#7E3325', 2) + R(x + 57 + i * 145, 177, 76, 116, '#C8DCE0', 1) + L(f'M{x + 95 + i * 145} 177V293M{x + 57 + i * 145} 235H{x + 133 + i * 145}', '#7E3325', 5) for i in range(4)) + L(f'M{x + 20} 150H{x + w - 20}M{x + 20} 324H{x + w - 20}', '#8C3B2A', 5, .5)
    sign = R(x + 150, 332, 340, 74, '#FFF4DC', 4) + f'<text x="{x + 320}" y="389" text-anchor="middle" font-size="62" font-weight="900" letter-spacing="26" fill="#B7251B">肠粉</text>'
    glass = R(x + 24, 470, 400, 180, '#F9E6B8', 2) + R(x + 24, 650, 400, 90, '#8C3B2A') + R(x + 450, 480, 150, 260, '#5E2418', 2) + R(x + 464, 494, 122, 180, '#F2D79C', 2) + L(f'M{x + 578} 610v30', '#E8C98A', 6)
    tray = ''.join(G(f'translate({x + 64 + i * 122} {606})', R(-14, 6, 108, 38, '#AEB6BA', 4), R(-14, 6, 108, 8, '#D7DDE0', 4), *(P(f'M{j * 26 - 6} 6q0 -20 13 -20t13 20z', '#FFFDF6') + L(f'M{j * 26} -4q7 -8 14 0', '#D9CFB8', 2) for j in range(3)), *(C(8 + j * 17, -8, 2.4, '#6B9A3B') for j in range(4)), *(f'<path class="steam" style="--w:{-i * .7 - j * 1.1:.1f}s" d="M{12 + j * 28} -22q-16 -24 0 -46t0 -46" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" opacity=".55"/>' for j in range(3))) for i in range(3))
    plate = G(f'translate({x + 480} {GY})', L('M0 0V-66H110V0', '#7A5230', 7), R(-14, -74, 138, 10, '#A87448', 3), f'<ellipse cx="55" cy="-79" rx="46" ry="8" fill="#fff"/>', P('M22 -82q0 -14 33 -14t33 14z', '#F4EAD6'), P('M26 -84q28 -9 58 0l-5 5h-48z', '#6B3A1E'), L('M96 -84L126 -112', '#C9A36A', 4))
    return shop(x, w, 120, '#B5523A', '#7E3325', ('#D93A2B', '#FFF4DC'), up + sign + glass + tray) + plate

def books():
    x, w = SEG['books'], 700; q = random.Random(25)
    up = ''.join(P(f'M{x + 66 + i * 160} 318V210q45 -58 90 0V318Z', '#F0E7D2') + P(f'M{x + 74 + i * 160} 310V214q37 -46 74 0V310Z', '#9DBCC4') + L(f'M{x + 111 + i * 160} 190V310M{x + 74 + i * 160} 250h74', '#F0E7D2', 5) for i in range(4))
    sign = R(x + 30, 336, w - 60, 72, '#16352E', 3) + f'<text x="{x + w / 2}" y="391" text-anchor="middle" font-size="54" font-weight="800" letter-spacing="22" fill="#F3D27A">BOOKS</text>'
    glass = R(x + 26, 440, 480, 260, '#F4E2B4', 2) + R(x + 20, 700, 492, 40, '#16352E')
    rows = ''
    for y in (536, 624, 700):
        a = x + 36
        while a < x + 486:
            t, h = q.randint(9, 24), q.randint(46, 74)
            if not (y == 700 and x + 200 < a + t and a < x + 312): rows += R(a, y - h, t, h, q.choice(['#B7372A', '#25506B', '#E0A83A', '#4C7A56', '#E9DFC8', '#5B3B63', '#C46A3A', '#2B2B31', '#8FA8AC']), 1) + (R(a + 2, y - h + 9, t - 4, 4, '#F6EBD2', 0, ' opacity=".7"') if t > 13 else '')
            a += t + 1.5
        rows += R(x + 26, y, 480, 6, '#6B4A2C')
    star = G(f'translate({x + 256} 700)', P('M-46 0V-104H46V0Z', '#F7D51D'), R(-36, -92, 24, 76, 'none', 0, ' stroke="#1F6FB2" stroke-width="2.500"'), ''.join(R(-4 + (i % 2) * 22, -90 + (i // 2) * 16, 16, 8, '#C9302C', 1) for i in range(10)))
    door = R(x + 536, 440, 134, 300, '#16352E', 2) + R(x + 550, 456, 106, 200, '#F4E2B4', 2) + L(f'M{x + 645} 590v34', '#F3D27A', 6) + G(f'translate({x + 603} 530)', L('M-20 -34L0 -52L20 -34', '#6B4A2C', 2), R(-30, -34, 60, 32, '#fff', 3), '<text y="-11" text-anchor="middle" font-size="19" font-weight="700" fill="#16352E">OPEN</text>')
    cart = G(f'translate({x + 60} {GY + 40})', R(0, -84, 200, 62, '#8A5A34', 3), ''.join(R(9 + i * 15.5, -80 - (i * 7) % 14, 12, 50 + (i * 7) % 14, c_, 1) for i, c_ in enumerate(['#25506B', '#B7372A', '#E9DFC8', '#4C7A56', '#E0A83A', '#5B3B63'] * 2)), R(0, -38, 200, 16, '#6B4426', 3), C(30, -10, 12, '#22272A'), C(170, -10, 12, '#22272A'))
    return R(x, 140, w, GY - 140, '#38695B') + R(x - 10, 124, w + 20, 22, '#16352E') + up + sign + glass + rows + star + door + cart

def park():
    x = SEG['park']; q = random.Random(812)
    lawn = P(f'M{x} {GY}C{x + 260} {GY - 90} {x + 700} {GY - 66} {x + 980} {GY - 74}S{x + 1500} {GY - 60} {x + 1740} {GY}V{GY + 118}H{x}Z', '#8CC152') + P(f'M{x} {GY + 20}C{x + 420} {GY - 30} {x + 1100} {GY - 20} {x + 1740} {GY + 14}V{GY + 118}H{x}Z', '#A2D062')
    blades = ''.join(f'M{a:.0f} {c:.0f}l{q.uniform(-4, 4):.0f} -{q.uniform(9, 20):.0f}' for a, c in ((q.uniform(x + 60, x + 1680), q.uniform(GY - 30, GY + 112)) for _ in range(420)))
    flowers = ''.join(C(f'{q.uniform(x + 60, x + 1680):.0f}', f'{q.uniform(GY - 16, GY + 108):.0f}', 3.6, q.choice(['#fff', '#fff', '#FFE36B'])) for _ in range(90))
    bx = x + 800
    rug = P(f'M{bx - 200} {GY + 88}L{bx - 130} {GY + 14}H{bx + 270}L{bx + 236} {GY + 88}Z', '#E9584A') + ''.join(L(f'M{bx - 200 + t * 109} {GY + 88}L{bx - 130 + t * 100} {GY + 14}', '#FFF1E0', 6, .75) for t in (1, 2, 3)) + ''.join(L(f'M{bx - 200 + 70 * k:.0f} {GY + 88 - 74 * k:.0f}H{bx + 236 + 34 * k:.0f}', '#FFF1E0', 5, .7) for k in (.3, .65))
    book = G(f'translate({bx + 168} {GY + 36}) rotate(-8)', P('M-46 10L0 0L46 10V16L0 7L-46 16Z', '#D9B410'), P('M-44 8Q-24 -14 0 0Q24 -14 44 8Q22 -2 0 8Q-22 -2 -44 8Z', '#FFFDF4'), '<g class="leaf">' + P('M0 1Q20 -16 42 2Q22 -6 0 8Z', '#F1EAD6') + '</g>')
    bag = G(f'translate({bx + 215} {GY + 64})', L('M-22 -30q22 -34 44 0', '#2B3A55', 5), R(-34, -32, 68, 40, '#3C5176', 8), R(-20, -18, 40, 18, '#2B3A55', 4))
    shoe = lambda a: G(f'translate({bx - 236 + a} {GY + 84 - a * .3:.0f})', P('M-26 0V-14Q-24 -24 -12 -22L4 -13Q26 -12 28 -2V2H-26Z', '#F6F4EE'), R(-26, 0, 54, 5, '#C9C4B6', 2), L('M-6 -20l-5 8M2 -16l-5 8', '#8B8778', 2))
    back = tree(x + 210, GY - 22, .95, 3) + tree(x + 560, GY - 58, .72, 7, ('#4A8250', '#639C5C', '#82B46A', '#A5CB82')) + tree(x + 1190, GY - 58, .8, 9, ('#4A8250', '#639C5C', '#82B46A', '#A5CB82'))
    squirrel = G(f'translate({x + 1360} {GY + 40})', '<g class="hop">', P('M-10 0C-40 -6 -44 -46 -26 -58C-10 -66 0 -50 -12 -44C-24 -36 -18 -18 -4 -12Z', '#A8673A'), P('M-12 0C-16 -22 0 -36 12 -34C24 -32 26 -12 18 0Z', '#8C5230'), C(20, -40, 11, '#8C5230'), P('M14 -48L16 -60L23 -50Z', '#8C5230'), C(24, -42, 2, '#1B120C'), C(26, -22, 5, '#D9A35E'), '</g>')
    return back + lawn + L(blades, '#6FA53C', 2.2, .8) + flowers + rug + book + bag + shoe(0) + shoe(38) + person_free_bench(x + 330, GY + 6) + squirrel + pigeon(x + 1010 + 120, GY + 84, 1, 0) + pigeon(x + 1210, GY + 100, .9, -1.3, -1) + pigeon(x + 240, GY + 98, .95, -2.2) + tree(x + 1560, GY + 4, 1.22, 5)

def cinema():
    x, w = SEG['cinema'], 860
    wall = R(x, 60, w, GY - 60, '#6E2338') + ''.join(R(x + 40 + i * 78, 90, 34, 270, '#83304A', 0) for i in range(10)) + R(x - 10, 46, w + 20, 22, '#E6C06A')
    doors = R(x + 60, 520, 740, 220, '#2A0F18') + ''.join(R(x + 330 + i * 52, 540, 48, 200, '#C98F3C', 2) + R(x + 337 + i * 52, 550, 34, 130, '#F6D58C', 1) for i in range(4))
    booth = R(x + 584, 540, 120, 200, '#E6C06A', 6) + R(x + 598, 556, 92, 92, '#FFF1C7', 4) + f'<text x="{x + 644}" y="686" text-anchor="middle" font-size="22" font-weight="800" letter-spacing="2" fill="#6E2338">TICKETS</text>'
    frame = lambda a, body: R(a, 540, 104, 156, '#E6C06A', 2) + G(f'translate({a + 8} 548)', body)
    posters = frame(x + 84, R(0, 0, 88, 140, '#1E3A3A') + C(44, 52, 30, '#F3E3C0') + P('M12 140Q18 84 44 82T76 140Z', '#B73A3A') + P('M18 54Q16 16 46 18T72 56Q62 34 44 36T18 54Z', '#141414')) + frame(x + 204, R(0, 0, 88, 140, '#E9D9B2') + P('M0 100Q44 74 88 100V140H0Z', '#24506A') + C(60, 40, 16, '#D9432F') + L('M10 118q9 -6 18 0t18 0t18 0t18 0', '#E9D9B2', 3))
    return wall + doors + booth + posters

def bulbs():
    x = SEG['cinema']; pts = [(x + 24 + i * 32.5, 372) for i in range(26)] + [(x + 24 + i * 32.5, 508) for i in range(26)] + [(x + 14, 394 + i * 24) for i in range(5)] + [(x + 846, 394 + i * 24) for i in range(5)]
    board = P(f'M{x + 4} 360H{x + 856}V520H{x + 4}Z', '#C4342B') + R(x + 34, 386, 792, 108, '#FFF6E0', 2) + f'<text x="{x + 430}" y="475" text-anchor="middle" font-size="92" font-weight="900" letter-spacing="44" fill="#1A1416" font-family="Noto Serif SC, Songti SC, serif">阮玲玉</text>'
    return board + ''.join(f'<circle class="blb b{i % 3}" cx="{a:.0f}" cy="{c}" r="6.500" fill="#FFE08A"/>' for i, (a, c) in enumerate(pts))

def supper():
    x, w = SEG['supper'], 660; q = random.Random(7)
    tile = lambda a, c: G(f'translate({a} {c})', R(0, 0, 60, 60, '#1C6C8C'), P('M30 4L38 22L56 30L38 38L30 56L22 38L4 30L22 22Z', '#F3E3BC'), P('M30 16L35 25L44 30L35 35L30 44L25 35L16 30L25 25Z', '#D9532F'), ''.join(P(f'M{m} {n_}h12l-12 12z' if m == 0 and n_ == 0 else f'M{m} {n_}h-12l12 12z' if m and n_ == 0 else f'M{m} {n_}h12l-12 -12z' if m == 0 else f'M{m} {n_}h-12l12 -12z', '#E8B04A') for m in (0, 60) for n_ in (0, 60)))
    band = ''.join(tile(x + i * 60, 330) for i in range(11))
    arch = lambda a, b_, h, f: P(f'M{a} {GY - 60}V{h + 80}Q{a} {h + 40} {a + b_ / 2} {h}Q{a + b_} {h + 40} {a + b_} {h + 80}V{GY - 60}Z', f)
    up = ''.join(arch(x + 60 + i * 190, 140, 150, '#7A4A2B').replace(str(GY - 60), '300') + arch(x + 72 + i * 190, 116, 164, '#C8DCE0').replace(str(GY - 60), '290') for i in range(3))
    win = arch(x + 40, 330, 410, '#7A4A2B') + arch(x + 54, 302, 426, '#F9C877')
    bread = ''.join(G(f'translate({x + 116 + i * 84} {GY - 82})', C(0, -30, 36, '#C9823A'), C(0, -30, 27, '#E8AE62'), C(0, -30, 11, '#B87430'), *(C(round(17 * a), round(-30 + 17 * c), 2, '#8A5422') for a, c in ((1, 0), (.5, .87), (-.5, .87), (-1, 0), (-.5, -.87), (.5, -.87)))) for i in range(3))
    pot = G(f'translate({x + 206} {GY - 180})', P('M-30 28Q-46 -12 -12 -26H12Q46 -12 30 28Z', '#2456A6'), P('M-12 -26Q0 -44 12 -26Z', '#2456A6'), C(0, -40, 5, '#E8B04A'), L('M32 -4Q58 -4 54 -30', '#2456A6', 9), L('M-32 -10Q-60 -8 -34 18', '#2456A6', 7), P('M0 -16L6 -2L20 4L6 10L0 24L-6 10L-20 4L-6 -2Z', '#fff'), R(-80, 28, 170, 7, '#7A4A2B', 2))
    grill = G(f'translate({x + 470} {GY + 10})', R(-76, -96, 180, 40, '#2C2F33', 4), L('M-56 -56V0M84 -56V0', '#2C2F33', 8), R(-70, -92, 168, 8, '#FF7A33', 2), ''.join(G(f'translate({-58 + i * 34} -100) rotate(-7)', L('M0 26V-52', '#C9CDD0', 3), *(R(-9, -40 + j * 17, 18, 14, ('#8C4A2A', '#A85A32', '#E3B77A')[j % 3], 4) for j in range(4))) for i in range(5)), ''.join(f'<path class="steam" style="--w:{-i * .8:.1f}s" d="M{-40 + i * 36} -164q-20 -34 0 -62t0 -62" fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round" opacity=".42"/>' for i in range(4)))
    return R(x, 110, w, GY - 110, '#D9A566') + R(x - 8, 96, w + 16, 18, '#7A4A2B') + up + band + win + pot + bread + R(x + 30, GY - 60, 350, 60, '#B8843F') + grill

def home():
    x, q = SEG['home'], random.Random(2022)
    wx, wy, ww, wh = x + 330, 110, 520, 500
    sky = f'<svg x="{wx}" y="{wy}" width="{ww}" height="{wh}" viewBox="0 0 {ww} {wh}">' + R(0, 0, ww, wh, 'url(#anight)') + P(f'M0 0H{ww}V96L0 26Z', '#0F1D22', '', 0)
    for i in range(34):
        a, h = i * 13 + q.uniform(-3, 3), q.uniform(40, 96) + 58 * max(0, 1 - abs(i - 18) / 4) + 34 * max(0, 1 - abs(i - 5) / 4)
        if i > 31: h *= .5
        sky += R(round(a), round(wh - h), 17, round(h), '#0B0F16') + ''.join(C(round(a + q.uniform(2, 15)), round(wh - q.uniform(2, h - 4)), round(q.uniform(.9, 2.2), 1), q.choice(['#FFC56B', '#FFD99A', '#F7A64A', '#FFF0CC', '#FFC56B']), round(q.uniform(.5, 1), 2)) for _ in range(int(h / 4.2)))
        if i in (4, 5, 9, 17, 18, 19, 22, 23): sky += f'<circle class="red" style="--w:{-i * .3:.1f}s" cx="{a + 8:.0f}" cy="{wh - h - 3:.0f}" r="2.600" fill="#FF3B30"/>'
    sky += P(f'M94 {wh - 120}q14 -18 28 0z', '#C84BE0') + P(f'M196 {wh - 92}h26v8h-26z', '#4B5BFF') + R(236, wh - 160, 5, 34, '#FFE9B0') + ''.join(C(round(q.uniform(430, ww)), round(wh - q.uniform(3, 34)), 1.6, '#FFC56B', .8) for _ in range(40))
    sky += f'<g class="moon">{C(396, 196, 120, "url(#aglow)")}{C(396, 196, 21, "#FFFCEB")}</g></svg>'
    wall = R(x, 40, 920, 700, '#3A4254') + R(x, 730, 920, 170, '#2A2320') + ''.join(L(f'M{x} {760 + i * 34}H{x + 920}', '#1E1917', 2) for i in range(4))
    frame = R(wx - 14, wy - 14, ww + 28, wh + 28, 'none', 0, ' stroke="#1D2430" stroke-width="14"') + L(f'M{wx + ww * .36:.0f} {wy}V{wy + wh}', '#1D2430', 9) + R(wx - 26, wy + wh + 12, ww + 52, 14, '#566075', 2)
    beam = P(f'M{wx} {wy + wh}L{x + 120} 900H{x + 700}L{wx + ww} {wy + wh}Z', '#AFC2E8').replace('/>', ' opacity=".12"/>')
    bed = G(f'translate({x + 60} 850)', R(-30, -186, 26, 200, '#7A5A3E', 6), R(-10, -70, 640, 66, '#8A6A4C', 6), R(0, -112, 610, 50, '#E6E9F0', 16), P('M130 -120C240 -150 420 -146 612 -112V-50H130Z', '#5B78A8'), P('M130 -120C240 -150 420 -146 612 -112L612 -92C420 -126 240 -130 130 -100Z', '#D7DEEC'), R(14, -160, 128, 58, '#F6F7FA', 24), G('translate(286 -150) rotate(-4)', P('M-46 14H46L36 22H-36Z', '#AEB6C4'), P('M-40 12L-52 -44H34L42 12Z', '#CBD2DE'), P('M-36 8L-46 -39H30L37 8Z', '#EAF2FF'), L('M-34 -28H20M-32 -18H24M-31 -8H12', '#8FA3C4', 3)))
    cats = G(f'translate({wx + 86} {wy + wh - 72}) scale(.5)', P('M-60 170C-84 110 -72 40 -40 14L-44 -40L-14 -18Q8 -24 26 -18L54 -42L52 14C84 44 92 110 74 170Z', '#17181C'), L('M70 160Q130 164 132 120', '#17181C', 18), L('M52 14C84 44 92 110 76 164M26 -18L54 -42L52 14', '#8FA6D8', 4, .8), P('M-30 170C-34 140 30 140 34 170Z', '#E9ECF3')) + G(f'translate({wx + 214} {wy + wh - 60}) scale(.46)', P('M-60 146C-84 100 -72 40 -40 14L-44 -40L-14 -18Q8 -24 26 -18L54 -42L52 14C84 44 92 104 74 146Z', '#5B4634'), L('M-52 60q30 16 100 0M-58 92q40 16 120 0', '#3B2C20', 9), L('M52 14C84 44 92 104 76 142M26 -18L54 -42L52 14', '#A9B6D8', 4, .7))
    return wall + sky + beam + frame + cats + bed

def street():
    side = R(-1200, GY, W + 2400, 200, '#C9C3B5') + R(-1200, GY, W + 2400, 10, '#E1DCCF') + L(''.join(f'M{a} {GY + 10}l-60 160' for a in range(-1200, W + 1200, 150)) + f'M-1200 {GY + 62}H{W + 1200}', '#B0A998', 2)
    low = ''.join(R(a, t, w, GY - t, f) + grid(a + 22, t + 36, int((w - 30) // 58), max(1, int((GY - t - 120) // 84)), 34, 48, 24, 36, g) for a, t, w, f, g in ((-760, 600, 300, '#B9836A', '#D7E3E4'), (-450, 560, 330, '#D3B27C', '#E9F0EE'), (-110, 520, 400, '#9CA9A6', '#DCE8EA'), (1130, 300, 190, '#D3B27C', '#E9F0EE'), (1980, 260, 270, '#8E9FB0', '#DCE8EE'), (2970, 340, 200, '#C08A72', '#E4ECEA'), (4930, 420, 64, '#9CA9A6', '#DCE8EA'), (5870, 240, 200, '#A8897A', '#E7E4DC'), (6750, 300, 230, '#8794A0', '#DCE4EA')))
    hydrant = G(f'translate(2130 {GY + 30})', R(-13, -48, 26, 48, '#D9432F', 4), P('M-13 -48q13 -18 26 0z', '#B8311F'), R(-20, -36, 40, 10, '#B8311F', 3), R(-18, -4, 36, 8, '#B8311F', 2))
    return (f'<svg class="st" viewBox="-700 0 {W + 700} 900" aria-hidden="true">' + low + side + hospital() + rolls() + books() + park() + cinema() + supper() + hydrant + ''.join(map(lamp, (1230, 2110, 3080, 4960, 6020, 6880))) + '</svg>')

def lights():
    glow = ''.join(C(x + 42, GY - 312, 150, 'url(#alamp)') + C(x + 42, GY - 318, 9, '#FFF6D8') for x in (4960, 6020, 6880))
    win = grid(5892, 276, 3, 4, 34, 48, 24, 36, '#FFD887') + grid(6772, 336, 3, 3, 34, 48, 24, 36, '#FFD887')
    s = SEG['supper']; warm = P(f'M{s + 54} {GY - 60}V506Q{s + 54} 466 {s + 205} 426Q{s + 356} 466 {s + 356} 506V{GY - 60}Z', '#FFB84F').replace('/>', ' opacity=".2"/>') + C(s + 206, GY + 10, 320, 'url(#alamp)')
    defs = f'<defs>{lg("anight", (0, "#0A1622"), (.4, "#0B1430"), (1, "#0C0F18"), d=DOWN)}<radialGradient id="aglow"><stop offset="0" stop-color="#FFE9A8" stop-opacity=".95"/><stop offset=".22" stop-color="#FFD877" stop-opacity=".5"/><stop offset=".55" stop-color="#E7B95A" stop-opacity=".13"/><stop offset="1" stop-color="#E7B95A" stop-opacity="0"/></radialGradient><radialGradient id="alamp"><stop offset="0" stop-color="#FFE2A0" stop-opacity=".75"/><stop offset="1" stop-color="#FFE2A0" stop-opacity="0"/></radialGradient></defs>'
    return f'<svg class="lt" viewBox="-700 0 {W + 700} 900" aria-hidden="true">{defs}<g class="eve">{win}{glow}{warm}</g>{bulbs()}{home()}</svg>'

def far():
    q = random.Random(88); back = front = lit = ''
    for i in range(110):
        x, h, w = i * 30, q.uniform(120, 300) + 210 * max(0, 1 - abs(i - 34) / 7) + 180 * max(0, 1 - abs(i - 74) / 6), q.uniform(24, 44)
        back += R(round(x), round(620 - h), round(w), round(h + 160), '#fff', 0, ' opacity=".55"')
        lit += ''.join(R(round(x + 5 + q.randrange(4) * 7), round(620 - h + 12 + q.randrange(max(1, int(h // 12))) * 12), 3.4, 5, '#FFD27A') for _ in range(9))
    for i in range(90):
        x, h = i * 38, q.uniform(50, 160); front += R(round(x), round(620 - h), 40, round(h + 160), '#fff')
        lit += ''.join(R(round(x + 6 + q.randrange(4) * 8), round(620 - h + 10 + q.randrange(max(1, int(h // 13))) * 13), 4, 6, '#FFC56B') for _ in range(6))
    return f'<svg class="far" viewBox="0 0 3300 900" aria-hidden="true"><g class="bk2">{back}</g><g class="fr2">{front}</g><g class="eve">{lit}</g></svg>'

def shadow():
    """Whoever is out walking: only the shadow is seen, long in the morning, short at noon, long again; on the lawn it lies down."""
    leg = lambda k: f'<path class="lg{k}" d="M-9 -92L-7 0H9L9 -92Z"/>'
    return (f'<svg class="me" viewBox="-150 -260 300 270" aria-hidden="true"><g>{leg(1)}{leg(2)}<path d="M-26 -168Q-24 -190 0 -192T26 -168L22 -86H-22Z"/><path d="M-24 -176L-40 -112L-30 -108L-14 -160ZM24 -176L38 -116L28 -110L14 -160Z"/><path d="M-21 -214Q-22 -240 0 -240T21 -214Q22 -200 24 -186H-24Q-22 -200 -21 -214Z"/><path d="M20 -150L46 -120L40 -88H18Z"/></g></svg>')

def shade():
    """Reading under a tree: leaf shade that moves a little, behind everything."""
    q = random.Random(31)
    spots = lambda n: ''.join(f'<ellipse cx="{q.uniform(-100, 1700):.0f}" cy="{q.uniform(-60, 1060):.0f}" rx="{q.uniform(34, 92):.0f}" ry="{q.uniform(22, 50):.0f}" transform="rotate({q.uniform(-60, 60):.0f} 800 500)"/>' for _ in range(n))
    return f'<svg class="shade" viewBox="0 0 1600 1000" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><g class="s1" fill="#5C8F3C">{spots(48)}</g><g class="s2" fill="#4A7D38">{spots(40)}</g></svg>'

def cover():
    q = random.Random(4)
    blades = ''.join(f'M{q.uniform(0, 300):.0f} {q.uniform(300, 400):.0f}l{q.uniform(-2, 2):.0f} -{q.uniform(5, 11):.0f}' for _ in range(150))
    return ('<svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMax slice">' + R(0, 0, 300, 400, '#BFE3EF') + ''.join(R(i * 24, 250 - h, 26, 120, '#9FC9DA') for i, h in enumerate((40, 74, 52, 96, 60, 30, 84, 120, 66, 48, 92, 58, 36))) + C(246, 60, 24, '#FFE36B') + G('translate(46 306) scale(.62)', tree(0, 0, 1, 3)) + P('M0 290Q150 262 300 288V400H0Z', '#8CC152') + L(blades, '#5F9634', 1.4)
            + P('M92 372L118 322H262L250 372Z', '#E9584A') + L('M128 372L150 322M168 372L186 322M208 372L222 322M99 358H254M109 340H258', '#FFF1E0', 3, .75) + G('translate(204 344) scale(.62)', P('M-46 10L0 0L46 10V16L0 7L-46 16Z', '#D9B410'), P('M-44 8Q-24 -14 0 0Q24 -14 44 8Q22 -2 0 8Q-22 -2 -44 8Z', '#FFFDF4')) + '</svg>')

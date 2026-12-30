"""January and February 2022: a plate that was dropped. One piece to a post; at the end it is put together again, with a piece missing."""
import math, random
from sep25 import P, L, R, C, E, G
B1, B2, B3, B4, B5, WHITE, ROSE, ROSE2 = '#1C3F8F', '#3D66B5', '#7397D0', '#B4C8E6', '#DCE6F3', '#F8F7F0', '#C8372D', '#8E1F22'

def rose(x, y, r, q):
    s = C(x, y, r, ROSE); t = q.uniform(0, 6.3)
    for k, rr in ((5, .98), (4, .66), (3, .36)):
        for i in range(k):
            a = t + i * math.tau / k + rr; s += P(f'M{x + r * rr * math.cos(a):.1f} {y + r * rr * math.sin(a):.1f}A{r * rr:.1f} {r * rr:.1f} 0 0 1 {x + r * rr * math.cos(a + 1.5):.1f} {y + r * rr * math.sin(a + 1.5):.1f}Q{x + r * rr * .72 * math.cos(a + .8):.1f} {y + r * rr * .72 * math.sin(a + .8):.1f} {x + r * rr * math.cos(a):.1f} {y + r * rr * math.sin(a):.1f}Z', ('#E1604F', '#A82A27', '#E98270')[i % 3])
    return s + C(x, y, r * .13, ROSE2)
def leaf(x, y, a, n, f=B2): return G(f'translate({x:.1f} {y:.1f}) rotate({a:.0f})', P(f'M0 0Q{n * .4:.1f} {-n * .42:.1f} {n} 0Q{n * .4:.1f} {n * .42:.1f} 0 0Z', f), L(f'M{n * .1:.1f} 0H{n * .85:.1f}', WHITE, 1.2, 'opacity=".7"') + ''.join(L(f'M{n * t:.1f} 0l{n * .13:.1f} {k * n * .13:.1f}', WHITE, .8, 'opacity=".6"') for t in (.3, .5) for k in (-1, 1)))

def plate():
    """1000 by 1000: a window open on the morning, everywhere they slept that year, a hedge of wild roses round the rim."""
    q = random.Random(214); s = C(500, 500, 492, WHITE) + C(500, 500, 484, 'none', f'stroke="{B1}" stroke-width="9"') + C(500, 500, 472, 'none', f'stroke="{B1}" stroke-width="2"') + C(500, 500, 330, 'none', f'stroke="{B1}" stroke-width="3"') + C(500, 500, 341, 'none', f'stroke="{B3}" stroke-width="7" stroke-dasharray="3 9"')
    # the hedge
    vine = lambda a: 402 + 26 * math.sin(a * 9); pt = lambda a, o=0: (500 + (vine(a) + o) * math.cos(a), 500 + (vine(a) + o) * math.sin(a))
    s += L('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in (pt(i * math.tau / 240) for i in range(240))) + 'Z', B1, 4)
    for i in range(108):
        a = i * math.tau / 108; k = -1 if i % 2 else 1; x, y = pt(a); s += leaf(x, y, math.degrees(a) + (28 if k > 0 else 152) + q.uniform(-18, 18), q.uniform(25, 40), q.choice((B1, B2, B2, B3)))
        if i % 3 == 1: x, y = pt(a + .02, k * 7); s += L(f'M{x:.0f} {y:.0f}l{q.uniform(-7, 7):.0f} {q.uniform(-7, 7):.0f}', B1, 2.4)
    for i in range(27):
        a = i * math.tau / 27 + .06; x, y = pt(a, 24 if i % 2 else -22); s += rose(x, y, q.uniform(14, 21) if i % 3 else 11, q)
    # through the window
    s += '<clipPath id="wp9"><circle cx="500" cy="500" r="326"/></clipPath><g clip-path="url(#wp9)">' + R(170, 170, 660, 660, B5) + P('M170 170H830V300Q500 250 170 320Z', B4)
    s += ''.join(P(f'M560 380L{560 + 520 * math.cos(a):.0f} {380 + 520 * math.sin(a):.0f}L{560 + 520 * math.cos(a + .1):.0f} {380 + 520 * math.sin(a + .1):.0f}Z', '#fff', 'opacity=".75"') for a in (i * math.tau / 26 for i in range(26))) + C(560, 380, 62, WHITE) + C(560, 380, 62, 'none', f'stroke="{B3}" stroke-width="3"') + C(560, 380, 50, '#F4C96B')
    # hills, the town, the cathedral before the fire
    s += P('M170 470Q270 400 380 448T620 440T840 410V560H170Z', B4) + P('M170 500Q300 446 420 486T700 470T840 478V580H170Z', B3)
    for x in range(232, 420, 17): h = q.uniform(20, 46); s += R(x, f'{500 - h:.0f}', 15, f'{h + 14:.0f}', q.choice((B2, B1, B3))) + ''.join(R(x + 3 + c * 6, f'{506 - h + r * 9:.0f}', 3, 4, WHITE) for r in range(int(h // 10)) for c in range(2))
    s += G('translate(650 508)', R(-52, -66, 104, 66, B2), R(-52, -112, 30, 112, B1), R(22, -112, 30, 112, B1), P('M-5 -66L0 -156L5 -66Z', B1), P('M-22 -66L0 -92L22 -66Z', B2), C(0, -40, 13, WHITE), C(0, -40, 13, 'none', f'stroke="{B1}" stroke-width="2.500"'), L('M0 -53V-27M-13 -40H13M-9 -49L9 -31M9 -49L-9 -31', B1, 1.4), *(L(f'M{x} -100V-74', B4, 4) for x in (-43, -31, 31, 43)), *(P(f'M{x} 0V-14a6 6 0 0 1 12 0V0Z', WHITE) for x in (-42, -6, 30)))
    # the sea, a train beside it all the way from Hakodate
    s += P('M170 520Q500 502 840 520V700H170Z', B2) + ''.join(L(f'M{q.uniform(180, 780):.0f} {y:.0f}q12 -5 24 0t24 0', WHITE, 1.8, f'opacity="{q.uniform(.4, .9):.2f}"') for y in (q.uniform(530, 625) for _ in range(42)))
    s += P('M430 566H476L468 580H438Z', B1) + L('M452 566V534', B1, 2.4) + P('M454 536L474 562H454Z', WHITE) + R(150, 612, 700, 9, B1) + ''.join(P(f'M{x} 621H{x + 58}V676H{x + 48}V650a19 19 0 0 0 -38 0V676H{x}Z', B1) for x in range(150, 850, 58))
    s += P('M210 610V578Q210 570 220 570H470Q520 572 548 604L550 610Z', WHITE, f'stroke="{B1}" stroke-width="3"') + R(212, 594, 332, 5, ROSE) + ''.join(R(x, 578, 15, 10, B1, 2) for x in range(226, 480, 24)) + P('M494 578Q512 582 524 594H494Z', B1) + ''.join(L(f'M{x} 572V610', B1, 1.6) for x in (306, 402))
    # an overpass, a bench, someone asleep on it
    s += P('M170 676H840V840H170Z', B5) + ''.join(L(f'M{x} 676L{500 + (x - 500) * 1.8:.0f} 840', B4, 2) for x in range(200, 840, 40)) + L('M170 700H840M170 724H840', B4, 2)
    s += G('translate(352 742)', L('M-84 0V34M84 0V34', B1, 6), R(-98, -6, 196, 8, B1, 2), R(-98, -40, 196, 7, B1, 2), R(-98, -25, 196, 7, B1, 2), L('M-90 -40V0M90 -40V0', B1, 5), P('M-74 -8Q-72 -30 -36 -32Q18 -38 50 -22L84 -12V-6H-74Z', '#8FA06F'), P('M-52 -30Q-68 -44 -82 -30Q-92 -18 -86 -8H-60Z', '#1D181A'), E(-70, -17, 10, 9, '#EBC3A2'), L('M-75 -16q3 3 6 0', '#1D181A', 1.6), R(-104, -18, 20, 14, ROSE, 3), L('M52 -14L78 -9', B1, 8))
    s += L('M596 806V660', B1, 5) + P('M578 660H614L606 636H586Z', B1) + R(588, 642, 16, 15, '#F4C96B') + G('translate(470 796)', P('M-14 0L-18 -36H18L14 0Z', WHITE, f'stroke="{B1}" stroke-width="2.500"'), P('M-13 -4L-16 -24H16L13 -4Z', '#D9B08A'), *(C(x, y, 2.8, B1) for x, y in ((-8, -7), (-1, -6), (6, -8), (2, -12), (-5, -13))), L('M4 -36L11 -58', ROSE, 4), E(0, -36, 18, 4, B4))
    # the frame of the window, thrown open, and flowers in the sun where someone would stand
    s += P('M170 160H258V840H170Z', B1) + P('M742 160H840V840H742Z', B1) + P('M186 210L246 240V700L186 740Z', B4) + P('M754 240L814 210V740L754 700Z', B4) + L('M216 226V720M186 400L246 408M186 560L246 556M784 226V720M754 408L814 400M754 556L814 560', B1, 6)
    s += R(160, 696, 0, 0, B1) + G('translate(668 742)', *(L(f'M0 34L{x} {y}', B1, 3) for x, y in ((-40, -40), (-16, -58), (12, -54), (38, -36), (0, -34))), *(leaf(x, y, a, 26) for x, y, a in ((-20, -8, 200), (18, -6, -20), (-8, -22, 240), (12, -24, -60))), rose(-40, -44, 19, q), rose(-10, -62, 21, q), rose(24, -56, 18, q), rose(44, -34, 16, q), rose(4, -34, 20, q), P('M-26 0L0 58L26 0Q0 12 -26 0Z', WHITE, f'stroke="{B1}" stroke-width="3"'), P('M-12 24Q0 30 12 24L10 32Q0 38 -10 32Z', ROSE))
    return s + '</g>' + C(500, 500, 326, 'none', f'stroke="{B1}" stroke-width="6"')

def pieces(n=21, seed=9):
    """Broken once, always the same way: the cells of a scatter of points, with the edges chipped so that neighbours still fit."""
    q = random.Random(seed); pts = [(500 + 40, 500 - 30)] + [(500 + 215 * math.cos(a + q.uniform(-.2, .2)) * q.uniform(.75, 1.15), 500 + 215 * math.sin(a) * q.uniform(.75, 1.15)) for a in (i * math.tau / 7 + .3 for i in range(7))] + [(500 + 420 * math.cos(a + q.uniform(-.09, .09)), 500 + 420 * math.sin(a + q.uniform(-.09, .09))) for a in (i * math.tau / 13 for i in range(13))]
    assert len(pts) == n; out = []
    disc = [(500 + 492 * math.cos(i * math.tau / 120), 500 + 492 * math.sin(i * math.tau / 120)) for i in range(120)]
    for i, (px, py) in enumerate(pts):
        poly = disc
        for j, (ox, oy) in enumerate(pts):
            if i == j: continue
            mx, my, nx, ny = (px + ox) / 2, (py + oy) / 2, ox - px, oy - py; f = lambda p: (p[0] - mx) * nx + (p[1] - my) * ny; new = []
            for a, z in zip(poly, poly[1:] + poly[:1]):
                fa, fz = f(a), f(z)
                if fa <= 0: new.append(a)
                if fa * fz < 0: t = fa / (fa - fz); new.append((a[0] + (z[0] - a[0]) * t, a[1] + (z[1] - a[1]) * t))
            poly = new
        rough = []
        for a, z in zip(poly, poly[1:] + poly[:1]):
            rough.append(a); d = math.dist(a, z)
            if d > 40:
                k = int(d // 30); lo, hi = sorted((a, z)); r = random.Random(f'{lo[0]:.0f},{lo[1]:.0f},{hi[0]:.0f},{hi[1]:.0f}'); off = [r.uniform(-6.5, 6.5) for _ in range(k)]; ux, uy = (hi[0] - lo[0]) / d, (hi[1] - lo[1]) / d
                mid = [(lo[0] + ux * d * (m + 1) / (k + 1) - uy * off[m], lo[1] + uy * d * (m + 1) / (k + 1) + ux * off[m]) for m in range(k)]; rough += mid if a == lo else mid[::-1]
        out.append(rough)
    return out
ALL = pieces()
centre = lambda p: ((min(x for x, _ in p) + max(x for x, _ in p)) / 2, (min(y for _, y in p) + max(y for _, y in p)) / 2)
def inside(p, x, y):
    c = False
    for (a, b), (d, e) in zip(p, p[1:] + p[:1]):
        if (b > y) != (e > y) and x < (d - a) * (y - b) / (e - b) + a: c = not c
    return c
GONE = next(i for i, p in enumerate(ALL) if inside(p, 660, 640))
def piece(i, cls='', style=''):
    """One shard, sized in per cent of --w, the width of the whole plate."""
    p = ALL[i]; x0, x1 = min(x for x, _ in p), max(x for x, _ in p); y0, y1 = min(y for _, y in p), max(y for _, y in p); w, h = x1 - x0, y1 - y0
    poly = ','.join(f'{(x - x0) / w * 100:.2f}% {(y - y0) / h * 100:.2f}%' for x, y in p)
    return f'<i class="bit9 {cls}" style="--bw:{w / 1000:.4f};--bh:{h / 1000:.4f};--bx:{x0 / 1000:.4f};--by:{y0 / 1000:.4f};--cut:polygon({poly});{style}"><u></u><s></s></i>'
def heap(skip=()):
    q = random.Random(28); out = ''; order = [i for i in range(len(ALL)) if i not in skip]
    for i in order:
        cx, cy = centre(ALL[i]); a = math.atan2(cy - 500, cx - 500) + q.uniform(-.25, .25); d = math.hypot(cx - 500, cy - 500) / 500
        out += piece(i, '', f'--dx:{math.cos(a) * (.5 + d * .62) - (cx - 500) / 1000 * .6:.3f};--dy:{math.sin(a) * (.26 + d * .3) - (cy - 500) / 1000 * .35:.3f};--r:{q.uniform(-70, 70):.0f}deg')
    return out
def write(root):
    """The plate and the cover, baked: written only if missing."""
    import subprocess, tempfile, pathlib
    out = pathlib.Path(root) / 'plate'; out.mkdir(exist_ok=True); tmp = pathlib.Path(tempfile.mkdtemp())
    def bake(name, svg, w, h):
        if (out / name).exists(): return
        f = tmp / (name + '.svg'); f.write_text(svg); subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '84', str(f), '--out', str(out / name)], check=True, capture_output=True)
    pl = plate(); bake('plate.jpg', f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" width="1500" height="1500"><rect width="1000" height="1000" fill="#F8F7F0"/>{pl}</svg>', 1500, 1500)
    q = random.Random(5); bits = ''
    for i, p in enumerate(ALL):
        if i == GONE: continue
        cx, cy = centre(p); d = 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in p) + 'Z'; far = max(0, math.hypot(cx - 500, cy - 500) - 120) / 380; dx, dy, r = (cx - 500) * .13 * (1 + far), (cy - 500) * .13 * (1 + far), q.uniform(-9, 9) * far
        bits += f'<clipPath id="kc{i}"><path d="{d}"/></clipPath><g transform="translate({dx:.0f} {dy:.0f}) rotate({r:.1f} {cx:.0f} {cy:.0f})"><path d="{d}" transform="translate(9 13)" fill="#5E1A16" opacity=".5"/><path d="{d}" transform="translate(3 6)" fill="#D8CDB9"/><g clip-path="url(#kc{i})">{pl.replace("wp9", f"wp9{i}")}</g></g>'
    bake('cover.jpg', f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-270 -660 1260 1680" width="900" height="1200"><rect x="-280" y="-670" width="1290" height="1720" fill="#A63D2F"/>{bits}</svg>', 900, 1200)

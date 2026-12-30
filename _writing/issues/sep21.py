"""September 2021: one clump of wild fire on a cold plain. The page itself is drawn by blaze.js; this is the cover."""
import math, random
from sep25 import P, L, R, C, E, G
def cover():
    q = random.Random(907); s = '<defs><linearGradient id="n10" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0E1B24"/><stop offset=".62" stop-color="#27404A"/><stop offset="1" stop-color="#101410"/></linearGradient><radialGradient id="h10"><stop offset="0" stop-color="#FF9A3C" stop-opacity=".75"/><stop offset=".45" stop-color="#D9541E" stop-opacity=".28"/><stop offset="1" stop-color="#D9541E" stop-opacity="0"/></radialGradient></defs>' + R(0, 0, 900, 1200, 'url(#n10)')
    s += ''.join(C(q.uniform(0, 900), q.uniform(420, 700), q.uniform(.8, 2), '#DDE8E6', f'opacity="{q.uniform(.2, .7):.2f}"') for _ in range(50)) + P('M0 830Q200 800 420 822T900 806V1200H0Z', '#182A2C')
    s += E(470, 940, 430, 330, 'url(#h10)')
    def grass(y, h, n, warm):
        o = ''
        for _ in range(n):
            x = q.uniform(-30, 910); d = abs(x - 440); k = max(0, 1 - d / 330) * warm; c = q.choice(('#E9A04A', '#C9752F', '#F3C173')) if q.random() < k else q.choice(('#33483F', '#415548', '#2A3B36', '#55644C')); hh = h * q.uniform(.6, 1.15); w = hh * q.uniform(.35, .75)
            o += f'<path d="M{x:.0f} {y + q.uniform(-10, 14):.0f}q{w * .15:.0f} {-hh * .7:.0f} {w:.0f} {-hh:.0f}q{-w * .6:.0f} {hh * .35:.0f} {-w + 5:.0f} {hh:.0f}Z" fill="{c}"/>'
        return o
    s += grass(900, 110, 150, .7) + grass(965, 130, 150, .9)
    def tongue(x, y, w, h, lean, f, o): return P(f'M{x - w:.0f} {y}C{x - w * 1.25:.0f} {y - h * .38:.0f} {x - w * .1 + lean * .2:.0f} {y - h * .42:.0f} {x + lean * .55:.0f} {y - h * .74:.0f}Q{x + lean * .72:.0f} {y - h * .9:.0f} {x + lean:.0f} {y - h}Q{x + lean * .92:.0f} {y - h * .72:.0f} {x + w * .75 + lean * .42:.0f} {y - h * .5:.0f}C{x + w * 1.35 + lean * .1:.0f} {y - h * .3:.0f} {x + w * 1.1:.0f} {y - h * .08:.0f} {x + w:.0f} {y}Z', f, f'opacity="{o}"')
    for c, k, o in (('#A8301A', 1.12, .75), ('#DE5A1E', .94, .85), ('#F79A2E', .72, .92), ('#FFD36B', .47, .95), ('#FFF3C4', .24, .95)):
        for x, w, h, lean in ((392, 46, 210, 190), (520, 50, 230, 215), (450, 72, 370, 250), (338, 30, 120, 110), (580, 30, 130, 130)): s += tongue(x, 1000, w * k, h * (k * .75 + .25), lean * (k * .7 + .3), c, o)
    s += ''.join(C(560 + t * 300 + q.uniform(-30, 30), 760 - t * 260 + q.uniform(-60, 60), q.uniform(1.5, 4.5) * (1.2 - t), '#FFB454') for t in (q.random() for _ in range(34)))
    return s + grass(1040, 150, 120, .5) + grass(1130, 180, 150, .2) + grass(1230, 200, 150, 0)
def bake(root, folder, svg):
    import subprocess, tempfile, pathlib
    out = pathlib.Path(root) / folder; out.mkdir(exist_ok=True); out = out / 'cover.jpg'
    if out.exists(): return
    f = pathlib.Path(tempfile.mkdtemp()) / 'c.svg'; f.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 1200" width="900" height="1200">{svg}</svg>'); subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '84', str(f), '--out', str(out)], check=True, capture_output=True)

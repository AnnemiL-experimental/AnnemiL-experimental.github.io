"""February 2026: the jeweller's saw, the mallet and the file (after gallery 2026-02-07_1253_1), and one vertebra for each day with that day's flowers."""
import math
def P(d, f, more=''): return f'<path d="{d}" fill="{f}" {more}/>'
def L(d, s, w=2, more=''): return f'<path d="{d}" fill="none" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {more}/>'
def G(t, *a, c=''): return f'<g{f" class={chr(34)}{c}{chr(34)}" if c else ""}{f" transform={chr(34)}{t}{chr(34)}" if t else ""}>{"".join(a)}</g>'

BONE = 'M61 9C80 1 118 0 141 14C160 30 158 68 139 90C150 104 170 116 187 124C194 132 184 138 174 134C158 128 144 122 131 118L128 134C120 138 114 130 114 121C104 128 96 146 90 168C86 180 74 180 73 170L75 118C70 112 66 108 62 108L46 116C40 112 46 102 55 95L7 90C-2 84 2 78 12 80L55 82C44 58 44 24 61 9ZM77 82Q96 73 115 82Q119 98 97 109Q74 98 77 82Z'
def phal():
    """One white moth orchid, about 200 across, after their own pencil drawing (gallery 2026-02-17_1720): two round petals, three narrower sepals, a small yellow throat."""
    vein = lambda *d: ''.join(L(x, '#B9B4C4', .9, 'opacity=".6"') for x in d); edge = 'stroke="#8D8798" stroke-width="1.3" stroke-linejoin="round"'
    sepal = P('M0 -4C-28 -28 -35 -80 0 -97C35 -80 28 -28 0 -4Z', 'url(#phs)', edge) + vein('M0 -14V-84', 'M-4 -18Q-17 -50 -9 -80', 'M4 -18Q17 -50 9 -80')
    petal = P('M2 -2C8 -50 48 -84 84 -66C114 -50 114 -2 90 18C62 38 18 28 2 -2Z', 'url(#php)', edge) + vein('M12 -6Q50 -26 98 -28', 'M12 -10Q40 -44 78 -58', 'M12 -2Q50 0 92 6', 'M14 2Q44 18 74 20', 'M11 -13Q26 -46 54 -66')
    part = lambda t, w, k: G(t, k)
    lobe = P('M-3 8C-14 -6 -35 0 -31 18C-28 33 -12 32 -3 18Z', '#FFFFFF', edge) + L('M-9 12Q-18 8 -25 14M-9 16Q-17 16 -22 22', '#D8574A', 1.3)
    lip = lobe + G('scale(-1 1)', lobe) + P('M-9 16C-14 30 -24 38 -13 48Q-4 54 0 63Q4 54 13 48C24 38 14 30 9 16Z', '#FFFFFF', edge) + L('M-2 60Q-9 72 -17 65M2 60Q9 72 17 65', '#A49EAE', 1.5) + P('M-9 13Q0 3 9 13Q10 25 0 29Q-10 25 -9 13Z', '#F2C443') + ''.join(f'<circle cx="{x}" cy="{y}" r="1.2" fill="#C8432E"/>' for x, y in ((-4, 15), (3, 14), (0, 19), (-4, 23), (4, 22))) + P('M-8 -7Q0 -19 8 -7L6 8Q0 14 -6 8Z', '#FFFFFF', edge) + L('M-3 4Q0 7 3 4', '#B79AC0', 1.4)
    return part('rotate(127) scale(.9)', 0, sepal) + part('rotate(-127) scale(.9)', .08, sepal) + part('', .16, sepal) + part('', .3, petal) + part('scale(-1 1)', .38, petal) + part('', .55, lip)
PHG = ('<radialGradient id="php" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="112"><stop offset="0" stop-color="#E4E6CF"/><stop offset=".26" stop-color="#F6F5F1"/><stop offset=".72" stop-color="#FFFFFF"/><stop offset="1" stop-color="#EEEBF3"/></radialGradient>'
       '<linearGradient id="phs" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#D3D3CB"/><stop offset=".5" stop-color="#F3F1F3"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient>')

def defs():
    return ('<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><linearGradient id="brs" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F0DB9C"/><stop offset=".45" stop-color="#CDA453"/><stop offset=".7" stop-color="#E6C67C"/><stop offset="1" stop-color="#94692A"/></linearGradient>'
            f'{PHG}<symbol id="phal" viewBox="-116 -104 232 184" overflow="visible">{phal()}</symbol><symbol id="bone" viewBox="-4 -4 200 190" overflow="visible"><path d="{BONE}" fill-rule="evenodd"/></symbol></defs></svg>')

# where each new flower opens: x, y, size, lean
SPRAY = ((98, -2, .52, 0), (50, -40, .47, -16), (146, -48, .47, 14), (94, -86, .46, -4), (158, -112, .43, 18), (54, -128, .43, -16), (114, -156, .41, 6), (66, -192, .36, -14), (118, -212, .33, 6))
def spray(k, fresh=0, ref='phal'):
    """The first k flowers of one stem, a bud or two above them; the last `fresh` open as the day is reached."""
    axis = lambda y: 100 + 12 * math.sin(y / 52); top = SPRAY[k - 1][1] - (0 if k == len(SPRAY) else 40); n = 14
    stem = L('M' + 'L'.join(f'{axis(y):.1f} {y:.1f}' for y in (12 + (top - 12) * i / n for i in range(n + 1))), '#6F8A4E', 3.4)
    for x, y, *_ in SPRAY[1:k]: stem += L(f'M{axis(y + 26):.1f} {y + 26}Q{(axis(y) + x) / 2:.1f} {y + 20} {x} {y}', '#6F8A4E', 2.4)
    buds = '' if k == len(SPRAY) else ''.join(G(f'translate({axis(y):.1f} {y:.1f}) rotate({t})', P('M0 6C-10 0 -10 -16 0 -22C10 -16 10 0 0 6Z', '#EEF0E0', 'stroke="#8D8798" stroke-width="1.2"'), L('M0 3V-17', '#B9C29A', 1.2)) for y, t in ((top, 10), (top + 16, -58)))
    return stem + buds + ''.join(f'<g transform="translate({x} {y}) rotate({t}) scale({z})"><g class="{"pt" if i >= k - fresh else "op"}" style="--w:{(i - k + fresh) * .25 + .2:.2f}s"><use href="#{ref}" x="-116" y="-104" width="232" height="184"/></g></g>' for i, (x, y, z, t) in enumerate(SPRAY[:k]))
def bone(day, days):
    """One vertebra a day; the orchid on it has more flowers every time you look."""
    count = lambda d: 1 + round(d * (len(SPRAY) - 1) / (days - 1)); k = count(day); fresh = k - count(day - 1) if day else 1; top = min(y - 104 * z for _, y, z, _ in SPRAY[:k]) - (26 if k < len(SPRAY) else 4)
    return f'<svg class="bone" viewBox="-24 {top:.0f} 240 {190 - top:.0f}" aria-hidden="true"><use class="bn" href="#bone" x="-4" y="-4" width="200" height="190"/>{spray(k, fresh)}</svg>'
def worn():
    """The whole stem, on its own, for the canvas."""
    own = lambda t: t.replace('#php', '#phq').replace('#phs', '#pht').replace('"php"', '"phq"').replace('"phs"', '"pht"')
    return f'<svg class="phal" viewBox="-24 -262 240 300" aria-hidden="true"><defs>{own(PHG)}<symbol id="phal2" viewBox="-116 -104 232 184" overflow="visible">{own(phal())}</symbol></defs>{spray(len(SPRAY), 0, "phal2")}</svg>'

def saw():
    bar = lambda d: L(d, '#4B463F', 17) + L(d, '#C9C2B4', 14) + L(d, '#F4F0E6', 3.5, 'transform="translate(-2.500 -2.500)" opacity=".85"')
    clamp = lambda y: f'<rect x="-13" y="{y - 13}" width="34" height="26" rx="4" fill="#A9A294" stroke="#4B463F" stroke-width="1.500"/><circle cx="14" cy="{y}" r="8" fill="#D9D3C6" stroke="#4B463F" stroke-width="1.500"/><path d="M9 {y}h10" stroke="#5B554B" stroke-width="2"/>'
    return ('<svg class="saw" viewBox="-60 -190 360 560" aria-hidden="true">' + bar('M8 -150H196Q216 -150 216 -130V150') + bar('M8 150H232') + '<rect x="196" y="128" width="40" height="44" rx="7" fill="#B8B1A3" stroke="#4B463F" stroke-width="1.500"/><path d="M236 150h22M258 138v24" stroke="#8D8677" stroke-width="7" stroke-linecap="round"/>'
            + L('M0 -150V150', '#26231F', 2.6) + L('M1.500 -140V140', '#EDE8DC', 1, 'stroke-dasharray="1 3"') + clamp(-150) + clamp(150)
            + '<rect x="-10" y="164" width="20" height="26" rx="3" fill="#C9AD6C" stroke="#4B463F" stroke-width="1.500"/>' + P('M-11 190H11Q25 232 21 288Q18 344 0 350Q-18 344 -21 288Q-25 232 -11 190Z', '#17161A') + L('M-10 208Q-17 246 -13 300', '#6C6A74', 4, 'opacity=".7"') + '</svg>')

def tools():
    grain = ''.join(L(f'M{-14 + i * 7} 60q{(-1) ** i * 4} 120 {(-1) ** i * -2} 330', '#6E3F1C', 1.4, 'opacity=".5"') for i in range(5))
    mallet = G('', P('M-20 40H20L25 420H-25Z', '#B9793C'), grain, P('M-25 330H25V420H-25Z', '#2E5A48'), P('M-88 -36H88V44H-88Z', '#CDB083'), P('M-88 -36H88V-18H-88Z', '#E5CFA6'), ''.join(f'<circle cx="{x}" cy="8" r="6" fill="#5C4526"/>' for x in (-46, 0, 46)), P('M-88 -42Q-116 -30 -112 4T-88 50Q-74 40 -76 4T-88 -42Z', '#DDE6DC'), P('M88 -42Q104 -30 103 4T88 50Q78 30 78 4T88 -42Z', '#C7D2C6'))
    teeth = ''.join(f'M{-17 + (i % 2)} {y}l34 -10' for i, y in enumerate(range(14, 330, 6)))
    file_ = G('', P('M-11 0Q0 -8 11 0L20 330L9 350L7 440Q0 450 -7 440L-9 350L-20 330Z', '#6F747A'), L(teeth, '#3E4247', 1.2, 'opacity=".7"'), L('M-8 8L-15 326', '#C4C9CE', 2.4, 'opacity=".8"'))
    return f'<svg class="tl t-mal" viewBox="-130 -60 260 500" aria-hidden="true">{mallet}</svg><svg class="tl t-file" viewBox="-30 -14 60 470" aria-hidden="true">{file_}</svg>'

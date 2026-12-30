"""February 2026: the jeweller's saw, the mallet and the file (after gallery 2026-02-07_1253_1), and one vertebra for each day with that day's flowers."""
import math
def P(d, f, more=''): return f'<path d="{d}" fill="{f}" {more}/>'
def L(d, s, w=2, more=''): return f'<path d="{d}" fill="none" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {more}/>'
def G(t, *a, c=''): return f'<g{f" class={chr(34)}{c}{chr(34)}" if c else ""}{f" transform={chr(34)}{t}{chr(34)}" if t else ""}>{"".join(a)}</g>'

BONE = 'M61 9C80 1 118 0 141 14C160 30 158 68 139 90C150 104 170 116 187 124C194 132 184 138 174 134C158 128 144 122 131 118L128 134C120 138 114 130 114 121C104 128 96 146 90 168C86 180 74 180 73 170L75 118C70 112 66 108 62 108L46 116C40 112 46 102 55 95L7 90C-2 84 2 78 12 80L55 82C44 58 44 24 61 9ZM77 82Q96 73 115 82Q119 98 97 109Q74 98 77 82Z'
FLOWER = 'M0 -4C-13 -14 -10 -32 0 -34C10 -32 13 -14 0 -4ZM-3 -3C-10 -20 -30 -22 -34 -8C-34 6 -16 10 -3 1ZM3 -3C10 -20 30 -22 34 -8C34 6 16 10 3 1ZM-3 1C-20 4 -24 20 -16 26C-6 28 -1 14 0 4ZM3 1C20 4 24 20 16 26C6 28 1 14 0 4Z'
SPOTS = ((100, -18, 1, 0), (52, -34, .82, -24), (142, -44, .86, 20), (92, -72, .9, -8), (46, -94, .74, -30), (134, -104, .76, 24), (88, -128, .7, 4))

def defs():
    return ('<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><linearGradient id="brs" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F0DB9C"/><stop offset=".45" stop-color="#CDA453"/><stop offset=".7" stop-color="#E6C67C"/><stop offset="1" stop-color="#94692A"/></linearGradient>'
            '<linearGradient id="cop" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#EE9A48"/><stop offset=".4" stop-color="#B2405A"/><stop offset=".72" stop-color="#4B3A6A"/><stop offset="1" stop-color="#2C6A6C"/></linearGradient>'
            f'<symbol id="bone" viewBox="-4 -4 200 190" overflow="visible"><path d="{BONE}" fill-rule="evenodd"/></symbol><symbol id="orch" viewBox="-36 -36 72 72" overflow="visible"><path d="{FLOWER}"/><circle r="3.500" class="eye"/></symbol></defs></svg>')

def bone(n):
    """n: how many things were posted that day; that many flowers, up to seven."""
    fl = ''.join(f'<g class="fl" style="--w:{i * .12:.2f}s" transform="translate({x} {y}) rotate({t}) scale({s})"><use href="#orch" x="-36" y="-36" width="72" height="72"/></g>' for i, (x, y, s, t) in enumerate(SPOTS[:n]))
    stem = ''.join(L(f'M98 10Q{(98 + x) / 2 + 8:.0f} {y * .4:.0f} {x} {y}', '#5F5A52', 2.2) for x, y, *_ in SPOTS[1:n])
    return f'<svg class="bone" viewBox="-20 -176 232 366" aria-hidden="true">{stem}<use class="bn" href="#bone" x="-4" y="-4" width="200" height="190"/>{fl}</svg>'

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

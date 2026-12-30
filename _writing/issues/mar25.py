"""March 2025. The window at the far end of the third corridor, and the walk back from it. The walk itself is drawn in issue.js (i-hall); this is only the cover."""
from sep25 import P, L, R, C, E, G

def cover():
    # two panes, a wire lattice between the sheets of glass, nothing outside
    mesh = L(''.join(f'M{x} -10l420 420M{x} -10l-420 420' for x in range(-400, 800, 34)), '#FFFFFF', 1.5, 'opacity=".5"')
    sky = '<defs><linearGradient id="c3sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5E9AD0"/><stop offset="1" stop-color="#DCEBF1"/></linearGradient><clipPath id="c3w"><rect x="26" y="96" width="248" height="236"/></clipPath></defs>'
    t = lambda x, y, s: f'<text x="{x}" y="{y}" font-size="56" text-anchor="middle" fill="#FFFFFF">{s}</text>'
    return f'<svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{sky}{R(0, 0, 300, 400, "#E2A5A0")}{R(0, 344, 300, 56, "#C98381")}{R(0, 340, 300, 7, "#F2D8CF")}<g clip-path="url(#c3w)">{R(26, 96, 248, 236, "url(#c3sky)")}<g class="c3" lang="zh">{t(88, 200, "难怪")}{t(88, 268, "天空")}{t(212, 200, "要叫")}{t(212, 268, "天空")}</g>{mesh}</g>{L("M26 96H274V332H26ZM150 96V332", "#F4F1EC", 9)}{L("M31 101H269V327H31M145 101V327M155 101V327", "#A9B0B3", 1.2)}{R(14, 334, 272, 10, "#F4F1EC")}</svg>'

"""Shorthand for writing SVG shapes, shared by decor.py and scenes.py."""

K = 'currentColor'
def c(x, y, r, f, o=1): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}"' + (f' opacity="{o}"' if o != 1 else '') + '/>'
def e(x, y, a, b, f, t=0): return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{f}"' + (f' transform="rotate({t} {x} {y})"' if t else '') + '/>'
def r(x, y, w, h, f, q=0, t=0): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{q}" fill="{f}"' + (f' transform="rotate({t} {x + w / 2} {y + h / 2})"' if t else '') + '/>'
def p(d, f): return f'<path d="{d}" fill="{f}"/>'
def l(d, s=K, w=3): return f'<path d="{d}" fill="none" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def g(t, *a): return f'<g transform="{t}">{"".join(a)}</g>'
def swing(x, y, *a): return f'<g class="v-swing" style="transform-origin:{x}px {y}px">{"".join(a)}</g>'
steam = lambda x, y, s='#fff': '<g class="v-steam">' + l(f'M{x} {y}q-6 -8 0 -15t0 -15M{x + 14} {y - 2}q-6 -8 0 -15t0 -15', s, 3) + '</g>'

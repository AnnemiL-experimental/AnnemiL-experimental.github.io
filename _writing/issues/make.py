#!/usr/bin/env python3
"""The wall of Marginalia: one issue per season, drawn from what was written in it.
Run by _writing/build.py. Styles, script and pictures are in assets/issues/."""
import datetime as dt, hashlib, math, random, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.dont_write_bytecode = True
ART = ROOT / 'assets' / 'issues'
OUT = ROOT / 'marginalia'
sys.path.insert(0, str(ROOT / '_writing'))
import build as b

FONT = 'https://fonts.googleapis.com/css2?'
SEASON = {1: 'Winter', 2: 'Winter', 3: 'Spring', 4: 'Spring', 5: 'Spring', 6: 'Summer', 7: 'Summer', 8: 'Summer', 9: 'Autumn', 10: 'Autumn', 11: 'Autumn', 12: 'Winter'}

old = [p for f in sorted((b.HERE / 'old').glob('*.md')) for p in b.read_old(f, False)]
old.sort(key=lambda p: (p.date, p.clock))
ids = {}
for p in old:
    stem = f'{p.date:%m%d}' + (f'-{p.clock.replace(":", "")}' if p.clock else '')
    n = ids[(p.date.year, stem)] = ids.get((p.date.year, stem), 0) + 1
    p.id = f't{stem}' + (f'-{n}' if n > 1 else '')

essays = [b.Post(f) for f in sorted(b.HERE.glob('*.md')) if f.name != 'README.md']
undated = [p for p in essays if p.when]
for p in essays:
    p.clock, p.id = '', p.slug
everything = sorted(old + [p for p in essays if not p.when], key=lambda p: (p.date, p.clock or '00'))

def season(year, name):
    return [p for p in everything if SEASON[p.date.month] == name and p.date.year + (p.date.month == 12) == year]

def said(p):
    return p.html.replace('data-lightbox="post"', f'data-lightbox="{p.id}"')

def when(p):
    if not p.clock:
        t = f'<h2 class="ttl" lang="{p.lang}">{b.esc(p.title)}</h2>' if p.title else ''
        return t + f'<a class="when" href="/marginalia/{p.slug}/"><time datetime="{p.date}">{p.date.day} {b.MONTHS[p.date.month-1].title()}</time></a>'
    return f'<a class="when" href="#{p.id}"><time datetime="{p.date}T{p.clock}">{p.date.day} {b.MONTHS[p.date.month-1].title()} {p.clock}</time></a>' + (f'<span class="place">{b.esc(p.place)}</span>' if p.place else '')

# ─── drawings ───
LEAF = 'M0-104 L10-80 24-86 19-58 17-40 Q18-34 24-39 L38-54 43-74 54-66 88-70 78-50 92-38 66-24 46-14 Q41-9 48-8 L64-4 82 6 62 14 48 28 26 20 Q8 18 3 26 L5 60 Q8 82 18 100 L12 103 Q1 84 -1 60 L-3 26 Q-8 18 -26 20 L-48 28 -62 14 -82 6 -64-4 -48-8 Q-41-9 -46-14 L-66-24 -92-38 -78-50 -88-70 -54-66 -43-74 -38-54 -24-39 Q-18-34 -17-40 L-19-58 -24-86 -10-80Z'
VEIN = 'M0 24V-84M0 22L62-52M0 22L-62-52M0 23L56 6M0 23L-56 6'
LEAVES = [('#B4301F', '#741A12'), ('#D56A27', '#8E3D12'), ('#E2A03A', '#A4641A'), ('#EBCB92', '#B58A4E'), ('#6A1F2B', '#3D0F18')]

def leaf(x, y, s, r, c):
    f, v = LEAVES[c]
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({r:.0f}) scale({s:.2f})"><path d="{LEAF}" fill="{f}"/><path d="{VEIN}" stroke="{v}" stroke-width="2.4" fill="none"/></g>'

def pile(w, h, n, seed, small=.42, big=.8, rise=.42):
    r = random.Random(seed)
    got = sorted(((r.uniform(0, w), h - abs(r.gauss(0, h * rise)), r.uniform(small, big), r.uniform(0, 360), r.choice([0, 0, 1, 1, 1, 2, 2, 3, 3, 4])) for _ in range(n)), key=lambda t: t[1])
    return ''.join(leaf(*g) for g in got)

def watch(cls='', label='A wristwatch with a green leather strap, still running'):
    """Drawn from their photo (2025-10-29_2220.jpg). Hands are turned by issue.js."""
    marks = ''.join(f'<path d="M0-43V-34" transform="rotate({i*30})"/>' for i in range(12) if i % 6)
    xii = '<path d="M-5.2-43.5L-1.4-32.5M-1.4-43.5L-5.2-32.5M1.4-43.5V-32.5M4.6-43.5V-32.5"/>'
    vi = '<path d="M-4.6 32.5L-2.4 43.5L-.2 32.5M3.4 32.5V43.5"/>'
    top = 'M-24-50L-21-160Q-20-166-15-166H15Q20-166 21-160L24-50Z'
    low = 'M-24 50L-20 148Q-18 162 0 170Q18 162 20 148L24 50Z'
    lug = ''.join(f'<path d="M{x*21}-47L{x*23}-66Q{x*26}-69 {x*29}-66L{x*33}-40ZM{x*21} 47L{x*23} 66Q{x*26} 69 {x*29} 66L{x*33} 40Z"/>' for x in (-1, 1))
    return (f'<svg class="watch {cls}" viewBox="-62 -180 124 356" role="img" aria-label="{label}"><defs>'
            '<linearGradient id="w-hide"><stop offset="0" stop-color="#4C5E2B"/><stop offset=".2" stop-color="#6F8443"/><stop offset=".45" stop-color="#8A9E5C"/><stop offset=".8" stop-color="#6A7F3F"/><stop offset="1" stop-color="#475828"/></linearGradient>'
            '<linearGradient id="w-steel" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F1F2F0"/><stop offset=".45" stop-color="#AEB2B0"/><stop offset=".75" stop-color="#5E6462"/><stop offset="1" stop-color="#C9CCCA"/></linearGradient>'
            '<linearGradient id="w-face" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#CFCBB0"/><stop offset=".32" stop-color="#DDD9C0"/><stop offset=".5" stop-color="#F0EDDA"/><stop offset=".68" stop-color="#D8D4BA"/><stop offset="1" stop-color="#C6C2A5"/></linearGradient></defs>'
            f'<path d="{top}{low}" fill="url(#w-hide)" stroke="#3B4A20" stroke-width="1"/>'
            '<path d="M-18.6-60L-16.4-156M18.6-60L16.4-156M-18.6 60L-15.4 146Q-13 156 0 163Q13 156 15.4 146L18.6 60" fill="none" stroke="#2F3C19" stroke-width="1.4" stroke-dasharray="3.6 2.2"/>'
            '<g fill="#2F3C19">' + ''.join(f'<ellipse cy="{y}" rx="1.7" ry="2.1"/>' for y in (100, 111, 122, 133, 144)) + '</g>'
            '<rect x="-23.5" y="-146" width="47" height="8" rx="2" fill="#6F8443" stroke="#3B4A20"/>'
            '<rect x="-24" y="-177" width="48" height="17" rx="3.5" fill="none" stroke="#A3A8A6" stroke-width="3.4"/><path d="M0-162V-178" stroke="#7D8482" stroke-width="2.6" stroke-linecap="round"/>'
            f'<g fill="url(#w-steel)" stroke="#5E6462" stroke-width=".8">{lug}<rect x="52" y="-5.5" width="8" height="11" rx="1.8"/></g><path d="M54-3H60M54 0H60M54 3H60" stroke="#5E6462" stroke-width=".8"/>'
            '<circle r="53" fill="url(#w-steel)" stroke="#5E6462" stroke-width=".8"/><circle r="48.5" fill="url(#w-face)" stroke="#7D8482" stroke-width="1.2"/>'
            f'<g fill="none" stroke="#22241C" stroke-width="1.5">{marks}{xii}{vi}</g>'
            '<g fill="#22241C" text-anchor="middle" font-family="Bricolage Grotesque, Arial, sans-serif" aria-hidden="true"><text y="-17" font-size="6.6" font-weight="700" textLength="17" lengthAdjust="spacingAndGlyphs">CASIO</text><text y="23" font-size="3.5" textLength="22" lengthAdjust="spacingAndGlyphs">WATER RESIST</text></g>'
            '<g class="h"><path d="M-1.6 0L-1.5-20L0-23.5L1.5-20L1.6 0Z" fill="#4A4B42"/></g>'
            '<g class="m"><path d="M-1.3 0L-1-31L0-34.5L1-31L1.3 0Z" fill="#4A4B42"/></g>'
            '<g class="s"><path d="M0 9V-34" stroke="#5B5C50" stroke-width=".8"/><path d="M0 9V3" stroke="#5B5C50" stroke-width="1.8"/></g><circle r="2.9" fill="#77786A" stroke="#4A4B42" stroke-width=".7"/></svg>')

def dial(clock):
    h, m = map(int, clock.split(':'))
    return (f'<svg class="dial" viewBox="-24 -24 48 48" aria-hidden="true"><circle r="22"/><path d="M0-19V-22M19 0H22M0 19V22M-19 0H-22"/>'
            f'<path class="dh" d="M0 0V-10" transform="rotate({h%12*30+m/2})"/><path class="dm" d="M0 0V-16" transform="rotate({m*6})"/></svg>')

def chains():
    """Two thin necklaces, knotted together."""
    out = []
    for k, (a, c, ph, col) in enumerate([(3, 5, .4, '#8C8F8A'), (4, 3, 1.9, '#B39A52')]):
        pts = []
        for i in range(400):
            t = i / 399 * math.tau
            pts.append((62 * math.sin(a * t + ph) + 26 * math.sin(7 * t) * math.cos(t + k), 40 * math.sin(c * t) + 16 * math.cos(6 * t + ph)))
        out.append(f'<path d="M{"L".join(f"{x:.1f} {y:.1f}" for x, y in pts)}Z" fill="none" stroke="{col}" stroke-width="2" stroke-dasharray="2.6 1.3"/>')
    return ''.join(out)

def bag(title):
    things = (f'<g transform="translate(376 336) rotate(-10) scale(1.12)">{chains()}</g>'
              '<g fill="none" stroke="#9EA4A3" stroke-width="5"><ellipse cx="392" cy="196" rx="64" ry="50" transform="rotate(14 392 196)"/></g>'
              '<g fill="none" stroke="#B39A52" stroke-width="3.4"><circle cx="296" cy="212" r="15"/></g><path d="M290 196l6-8 7 8-6 6z" fill="#DCE6EA" stroke="#7D878B"/>'
              '<g stroke="#7D878B" fill="none" stroke-width="1.8"><path d="M452 420q10-15 14 2"/><path d="M480 384q10-15 14 2"/></g><circle cx="466" cy="430" r="6" fill="#2B57D9"/><circle cx="494" cy="394" r="6" fill="#2B57D9"/>'
              '<path d="M262 408a10 10 0 1 0 4-5" fill="none" stroke="#7D878B" stroke-width="2.4"/><circle cx="262" cy="407" r="2.6" fill="#7D878B"/>')
    return ('<div class="bag"><svg class="bag-things" viewBox="0 0 560 620" aria-hidden="true">'
            '<defs><linearGradient id="film" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".34"/><stop offset=".35" stop-color="#fff" stop-opacity=".06"/><stop offset=".6" stop-color="#fff" stop-opacity=".18"/><stop offset="1" stop-color="#fff" stop-opacity=".1"/></linearGradient></defs>'
            '<path d="M22 34L538 20 546 596 16 606Z" fill="#EEF2F1" stroke="#98A4A6" stroke-width="1.6"/>' + things + '</svg>' + watch('bag-watch') +
            '<svg class="bag-film" viewBox="0 0 560 620" aria-hidden="true">'
            '<path d="M58 96L496 82 508 566 50 574Z" fill="url(#film)" stroke="#A9B4B6" stroke-width="1.4"/>'
            '<path d="M22 34L538 20 546 596 16 606Z" fill="url(#film)"/>'
            '<path d="M21 52L538 38M21 60L538 46" stroke="#2F6FB5" stroke-width="2.4" opacity=".75"/>'
            '<path d="M60 116L495 102M60 122L495 108" stroke="#2F6FB5" stroke-width="1.6" opacity=".5"/>'
            '<g fill="none" stroke="#fff" stroke-linecap="round" opacity=".9"><path d="M66 150Q120 260 82 380" stroke-width="7"/><path d="M470 150Q440 230 486 330" stroke-width="4"/><path d="M96 560Q200 520 330 556" stroke-width="3"/><path d="M500 420Q470 480 505 540" stroke-width="5"/></g></svg>'
            f'<h1 class="tag"><small>2023.4.7</small>{title}</h1></div>')

# flowers for the bed sheet: a tile that repeats
def bloom(x, y, s, r, kind, cols):
    g = []
    if kind == 'peony':
        for ring, (n, rad, w) in enumerate([(9, 30, 19), (8, 21, 16), (6, 12, 12)]):
            for i in range(n):
                g.append(f'<ellipse cx="0" cy="-{rad}" rx="{w}" ry="{w*1.12:.0f}" fill="{cols[ring]}" transform="rotate({i*360/n+ring*17:.0f})" stroke="{cols[3]}" stroke-width="1.4"/>')
        g.append(f'<circle r="8" fill="{cols[4]}"/>')
    elif kind == 'daisy':
        g += [f'<path d="M0 0C-10-14-9-34 0-38C9-34 10-14 0 0" fill="{cols[0]}" transform="rotate({i*30})" stroke="{cols[3]}" stroke-width="1"/>' for i in range(12)]
        g.append(f'<circle r="11" fill="{cols[4]}"/><circle r="6" fill="{cols[2]}"/>')
    else:
        g += [f'<path d="M0 0C-20-8-20-32-6-34L0-28 6-34C20-32 20-8 0 0" fill="{cols[0]}" transform="rotate({i*72})"/>' for i in range(5)]
        g.append(f'<circle r="7" fill="{cols[4]}"/>')
    return f'<g transform="translate({x} {y}) rotate({r}) scale({s})">{"".join(g)}</g>'

def sheet_svg():
    RED = ['#D81E3A', '#EF4458', '#FF7B83', '#A30F28', '#FFD23F']; ORG = ['#F47A1F', '#FF9A3D', '#FFC067', '#C4530B', '#7A2A08']
    BLU = ['#2F5BD8', '#4F7BF0', '#1E3FA6', '#1E3FA6', '#FFD23F']; YEL = ['#FFC91F', '#FFDD5E', '#E88A00', '#DB9A00', '#A8480C']
    VIO = ['#8A3FC0', '#A964D8', '#C893EB', '#612590', '#FFD23F']; MAG = ['#E0288E', '#F25AAE', '#FF97CB', '#A8125F', '#FFE27A']
    T = 420
    flowers = [(96, 92, 1.25, 0, 'peony', RED), (306, 74, .95, 20, 'daisy', YEL), (212, 214, 1.05, 40, 'peony', MAG), (58, 292, 1, 10, 'daisy', BLU), (358, 262, 1.1, 15, 'peony', ORG),
               (196, 372, .95, 0, 'daisy', VIO), (330, 398, .7, 30, 'small', RED), (196, 40, .62, 12, 'small', BLU), (396, 160, .6, 50, 'small', VIO), (118, 196, .55, 5, 'small', YEL), (14, 190, .6, 30, 'small', ORG), (268, 306, .5, 60, 'small', BLU), (106, 392, .66, 8, 'small', MAG)]
    leaves = [(150, 140, 30), (40, 150, 200), (250, 130, 80), (160, 270, 150), (280, 240, 310), (410, 330, 60), (100, 330, 20), (250, 390, 110), (290, 340, 200), (20, 240, 330), (360, 130, 10), (150, 20, 290), (400, 30, 40), (30, 30, 120)]
    g = []
    for dx in (-T, 0, T):
        for dy in (-T, 0, T):
            for x, y, r in leaves:
                if -60 < x + dx < T + 60 and -60 < y + dy < T + 60:
                    g.append(f'<g transform="translate({x+dx} {y+dy}) rotate({r})"><path d="M0 0C14-16 16-40 0-58C-16-40-14-16 0 0" fill="#1F9A5B"/><path d="M0 0V-50" stroke="#0E6B3B" stroke-width="2"/></g>')
    for dx in (-T, 0, T):
        for dy in (-T, 0, T):
            for f in flowers:
                if -75 < f[0] + dx < T + 75 and -75 < f[1] + dy < T + 75:
                    g.append(bloom(f[0] + dx, f[1] + dy, *f[2:]))
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{T}" height="{T}" viewBox="0 0 {T} {T}"><rect width="{T}" height="{T}" fill="#FFB3C6"/>{"".join(g)}</svg>'

# ─── the issues ───
ISSUES = [  # year, season, slug, theme, ground, ink, accent
    (2021, 'Winter', '2021-winter', '一篮茶叶', '#A9BAC0', '#16262C', '#4F7A3A'), (2021, 'Spring', '2021-spring', '见信如晤', '#F3EFE3', '#1D3A78', '#D8372B'),
    (2021, 'Summer', '2021-summer', '下雨了，该跳tango了', '#2E3338', '#F2F4F5', '#E3192F'), (2021, 'Autumn', '2021-autumn', '世纪末烟火', '#12233F', '#FFE3A6', '#C98645'),
    (2022, 'Winter', '', '非常精彩的一年', '#E9EDF2', '#20395C', '#C33A32'), (2022, 'Spring', '2022-spring', '国际小狗日', '#BFE0EE', '#5A3217', '#E5432D'),
    (2022, 'Summer', '2022-summer', '红橙蓝白', '#F2542D', '#FFFFFF', '#1D5FD1'), (2022, 'Autumn', '', '做梦梦见', '#FBFBF7', '#2B49A0', '#D7263D'),
    (2023, 'Winter', '2023-winter', '北方一片苍茫', '#E6ECEE', '#3B4A50', '#8FAE6B'), (2023, 'Spring', '2023-spring', '表还在走', '#CFD8D9', '#1C2327', '#1F3FD0'),
    (2023, 'Summer', '2023-summer', '画杯子', '#E9C46A', '#3A2413', '#1B3C8C'), (2023, 'Autumn', '2023-autumn', '挂机的海鸥', '#8E9AA3', '#FFFFFF', '#F6C945'),
    (2024, 'Winter', '2024-winter', '第一日', '#14161A', '#F4CF2E', '#2F55E0'), (2024, 'Spring', '2024-spring', '掌管揉面的神', '#B92D1C', '#FFF3DF', '#F7C548'),
    (2024, 'Summer', '2024-summer', '美国秦岭', '#0E6B45', '#FFFFFF', '#FFD23F'), (2024, 'Autumn', '2024-autumn', '阿贝贝', '#FFB3C6', '#D81E3A', '#1F9A5B'),
    (2025, 'Winter', '2025-winter', '睡莲', '#7E93B8', '#FBE9EE', '#4E7F68'), (2025, 'Spring', '2025-spring', '忘记了怎么走', '#F5F7F2', '#3A4148', '#E88A9A'),
    (2025, 'Summer', '', '风声小了很多', '#DDE6D8', '#3E5A46', '#E07B39'), (2025, 'Autumn', '2025-autumn', '同一个月亮', '#3A2015', '#F3E3C4', '#D56A27'),
    (2026, 'Winter', '2026-winter', '猫一直响', '#F7D774', '#17171A', '#F08A24'),
]
DRAWN = [i for i in ISSUES if i[2]]

WENKAI = '<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/lxgw-wenkai-webfont@1.7.0/lxgwwenkai-regular.css">\n'

def v(name):
    return f'/assets/issues/{name}?v={hashlib.sha256((ART / name).read_bytes()).hexdigest()[:8]}'

def page(slug, title, body, fonts, cls):
    path = '' if slug == 'index' else f'{slug}/'
    url = f'{b.SITE}/marginalia/{path}'
    title = title if slug == 'index' else f'{title} — Annemi Li'
    about = 'Annemi Li — Marginalia, one issue for every season.' if slug == 'index' else f'Annemi Li — Marginalia, {slug[5:]} {slug[:4]}.'
    for f in ('dog.svg', 'tail.svg', 'moon.jpg'):
        body = body.replace(f'src="{f}"', f'src="{v(f)}"')
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<!-- Written by _writing/issues/make.py: edit that, not this file. -->
<title>{title}</title>
<meta name="description" content="{about}">
<link rel="canonical" href="{url}">
<link rel="alternate" type="application/rss+xml" title="Annemi Li — Marginalia" href="/marginalia/feed.xml">
<meta property="og:type" content="website"><meta property="og:title" content="{title}"><meta property="og:description" content="{about}"><meta property="og:url" content="{url}"><meta property="og:image" content="{b.SITE}/assets/og.png">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONT}{fonts}&display=swap">
{WENKAI if cls == "i-bed" else ""}<link rel="stylesheet" href="{v("base.css")}"><link rel="stylesheet" href="{v(slug + ".css")}">
</head>
<body class="{cls}">
{body}
<script src="{v("issue.js")}"></script>
</body>
</html>
'''
    f = OUT / path / 'index.html'
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(html, encoding='utf-8')

def bar(year, name):
    return f'<header class="bar"><a class="mast" href="/marginalia/">Marginalia</a><span>{name} {year}</span></header>'

def turn(slug):
    i = [d[2] for d in DRAWN].index(slug)
    out = ''
    for j, word in ((i - 1, 'Before'), (i + 1, 'After')):
        if 0 <= j < len(DRAWN):
            d = DRAWN[j]
            out += f'<a class="{word.lower()}" href="/marginalia/{d[2]}/"><span>{d[1]} {d[0]}</span><b lang="zh">{d[3]}</b></a>'
    return f'<nav class="turn" aria-label="Other issues">{out}<a class="all" href="/marginalia/">All issues</a></nav>'

def months(items):
    out, seen = [], None
    for p in items:
        if p.date.month != seen:
            seen = p.date.month
            out.append(('month', seen))
        out.append(('post', p))
    return out

# 2023 spring
items = season(2023, 'Spring'); rows = []; last = None
for p in items:
    gap = (p.date - last).days if last else 0
    if gap > 1:
        rows.append(f'<div class="gap" style="--d:{min(gap, 14)}"><span>{gap} days</span></div>')
    last = p.date
    rows.append(f'<article class="post k-{p.kind}" id="{p.id}">{dial(p.clock)}<p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></article>')
page('2023-spring', '表还在走 — Marginalia', bar(2023, 'Spring') + f'''
<div class="corner" aria-hidden="true">{watch('mini')}</div>
<main>
<section class="hero">{bag('表还在走')}
<blockquote class="epi" lang="zh-Hant"><p>多奇怪，<br>人不走了，<br>錶還在走。</p><a href="#t0407-1319">7 Apr 2023</a></blockquote></section>
<section class="posts">{"".join(rows)}</section>
{turn('2023-spring')}
</main>''', 'family=Long+Cang&family=Noto+Sans+SC:wght@300;400;500&family=Bricolage+Grotesque:wght@400;600;800', 'i-watch')

# 2025 autumn: the page browns from butter to coffee as the season goes on
def mix(a, c, t):
    return '#' + ''.join(f'{round(int(a[i:i+2],16)*(1-t)+int(c[i:i+2],16)*t):02X}' for i in (1, 3, 5))
def roast(t):
    if t < .674:
        stops = [(0, '#F5E7CB'), (.3, '#EBC78E'), (.674, '#D2914C')]
    else:
        stops = [(.674, '#74401F'), (1, '#2E190F')]
    for (a, x), (c, y) in zip(stops, stops[1:]):
        if t <= c:
            return mix(x, y, (t - a) / (c - a))
    return stops[-1][1]
items = season(2025, 'Autumn'); MOON = re.search(r'<p>让我们再次陈述.*?</p>', next(p for p in items if p.id == 't1006-0145').html, re.S)[0]; rows = []; r = random.Random(11)
for what, p in months(items):
    if what == 'month':
        ties = ''.join(f'<rect x="{i*44+6}" y="8" width="17" height="64" fill="#4A2C1C"/>' for i in range(32))
        lv = ''.join(leaf(r.uniform(10, 1390), r.uniform(12, 72), r.uniform(.13, .24), r.uniform(0, 360), r.randrange(5)) for _ in range(46))
        name = {9: 'September', 10: 'October', 11: 'November'}[p]
        rows.append(f'<div class="rail" id="m{p}"><svg viewBox="0 0 1400 80" preserveAspectRatio="xMinYMid slice" aria-hidden="true">{ties}<path d="M0 22H1400M0 58H1400" stroke="#9A8E84" stroke-width="5"/>{lv}</svg><h2>{name}</h2></div>')
        continue
    t = (p.date - dt.date(2025, 9, 1)).days / 90
    dark = ' dark' if t >= .674 else ''
    moon = ' moonlit' if re.search(r'月亮|满月|moon', re.sub(r'gallery/\S+', '', p.html), re.I) else ''
    rows.append(f'<article class="post k-{p.kind}{dark}{moon}" id="{p.id}" style="--bg:{roast(t)}"><div class="said" lang="{p.lang}">{said(p)}</div><p class="meta">{when(p)}</p></article>')
page('2025-autumn', '同一个月亮 — Marginalia', bar(2025, 'Autumn') + f'''
<div class="sky" aria-hidden="true"><img class="moon" src="moon.jpg" alt=""><canvas class="fall"></canvas></div>
<main>
<section class="hero"><h1 lang="zh">同一个月亮</h1>
<blockquote class="epi" lang="zh">{MOON}<a href="#t1006-0145">6 Oct 2025</a></blockquote></section>
<nav class="jump" aria-label="Months"><a href="#m9">Sep</a><a href="#m10">Oct</a><a href="#m11">Nov</a></nav>
<section class="posts">{"".join(rows)}</section>
<section class="ground"><a class="slow" href="#t1030-0436" lang="zh">{watch('mini', 'The same watch, more than an hour slow')}<span>戴睿的表还在走<br>虽然已经走慢了一个多小时了<br>但是还在走</span></a>
<svg viewBox="0 0 1600 300" preserveAspectRatio="xMidYMax slice" aria-hidden="true">{pile(1600, 300, 190, 5)}</svg></section>
{turn('2025-autumn')}
</main>''', 'family=Noto+Serif+SC:wght@400;600;900&family=Bricolage+Grotesque:wght@400;600;800', 'i-moon')

# 2024 autumn: their words on the half with the sheet, everyone else's on the bare half
(ART / 'sheet.svg').write_text(sheet_svg(), encoding='utf-8')
items = season(2024, 'Autumn'); rows = []
for what, p in months(items):
    if what == 'month':
        rows.append(f'<h2 class="mon" id="m{p}">{ {9: "September", 10: "October", 11: "November"}[p] }</h2>')
        continue
    whole = said(p).rstrip()
    m = re.search(r'(?:\n?<p(?: class="gap")?>(?:朋友|我|我妈|肖肖)[^<：]{0,6}：(?:(?!</p>).)*</p>)+\s*$', whole, re.S)
    mine, talk = (whole[:m.start()], m[0]) if m and m.start() > 0 else (whole, '')
    assert (mine + talk) == whole
    rows.append(f'<article class="post k-{p.kind}" id="{p.id}"><div class="mine"><div class="said" lang="{p.lang}">{mine}</div><p class="meta">{when(p)}</p></div>' + (f'<div class="talk said" lang="zh">{talk}</div>' if talk else '') + '</article>')
page('2024-autumn', '阿贝贝 — Marginalia', '<div class="bed" aria-hidden="true"><div class="sheet"></div></div>' + bar(2024, 'Autumn') + f'''
<main>
<section class="hero"><h1 lang="zh"><span>阿</span><span>贝</span><span>贝</span></h1>
<blockquote class="epi" lang="zh"><p>原来阿贝贝是这个意思。</p><a href="#t1121-0138">21 Nov 2024</a></blockquote></section>
<section class="posts">{"".join(rows)}</section>
{turn('2024-autumn')}
</main>''', 'family=ZCOOL+KuaiLe&family=Bricolage+Grotesque:wght@400;600;800', 'i-bed')

# ─── 2021 winter: a basket of tea nobody signed for ───
def tea(x, y, rnd, s=1):
    a, k = rnd.uniform(0, 360), rnd.uniform(.75, 1.3) * s
    c = rnd.choice(['#2F4A2A', '#3F6135', '#56773C', '#24371F', '#6E8A45', '#4B4A26'])
    return f'<path d="M-13 3Q-7-7 1-2T13-4" transform="translate({x:.1f} {y:.1f}) rotate({a:.0f}) scale({k:.2f})" fill="none" stroke="{c}" stroke-width="{rnd.uniform(3, 5.4):.1f}" stroke-linecap="round"/>'

def basket():
    rnd = random.Random(4)
    weave = ''
    for row in range(11):
        for col in range(-1, 26):
            x, y = col * 22 + (row % 2) * 11 - 20, 214 + row * 17
            weave += f'<rect x="{x}" y="{y}" width="26" height="15" rx="7.5" fill="{"#C79A5B" if (row + col) % 2 else "#B78546"}" stroke="#7C5527" stroke-width="1"/>'
    heap = ''
    pts = []
    for _ in range(620):
        t, q = rnd.uniform(0, math.tau), math.sqrt(rnd.random())
        x = 260 + 196 * q * math.cos(t)
        y = 205 + 30 * q * math.sin(t) - 92 * (1 - q * q) * rnd.uniform(.35, 1)
        pts.append((y, x))
    heap = ''.join(tea(x, y, rnd) for y, x in sorted(pts))
    spill = ''.join(tea(rnd.uniform(20, 500), rnd.uniform(404, 424), rnd, .9) for _ in range(15))
    return ('<svg class="basket" viewBox="0 0 520 440" role="img" aria-label="A basket heaped with tea leaves"><defs><linearGradient id="bsh"><stop offset="0" stop-color="#3A2510" stop-opacity="0"/><stop offset="1" stop-color="#3A2510" stop-opacity=".5"/></linearGradient><clipPath id="bk"><path d="M52 204Q260 262 468 204L424 372Q412 404 372 408H148Q108 404 96 372Z"/></clipPath></defs>'
            '<path d="M74 200C70-46 450-46 446 200" fill="none" stroke="#7C5527" stroke-width="19"/><path d="M74 200C70-46 450-46 446 200" fill="none" stroke="#C79A5B" stroke-width="14" stroke-dasharray="17 3.4"/>'
            '<ellipse cx="260" cy="204" rx="210" ry="37" fill="#4A3418"/>' + heap +
            f'<g clip-path="url(#bk)"><rect x="40" y="190" width="440" height="230" fill="#7C5527"/>{weave}<path d="M250 180H490V420H250Z" fill="url(#bsh)"/></g>'
            '<path d="M50 203Q260 263 470 203" fill="none" stroke="#7C5527" stroke-width="17" stroke-linecap="round"/><path d="M50 203Q260 263 470 203" fill="none" stroke="#D9AE6E" stroke-width="12" stroke-linecap="round" stroke-dasharray="13 3"/>' + spill + '</svg>')

def tart():
    n = 22
    flute = ''.join(f'<path d="M{40+i*10.9:.0f} 74L{58+i*9.3:.0f} 138H{67+i*9.3:.0f}L{51+i*10.9:.0f} 74Z" fill="{"#D79A4A" if i % 2 else "#EBB565"}"/>' for i in range(n))
    rnd = random.Random(8)
    spots = ''.join(f'<ellipse cx="{160+rnd.gauss(0,46):.0f}" cy="{70+rnd.gauss(0,11):.0f}" rx="{rnd.uniform(4,17):.0f}" ry="{rnd.uniform(2,6):.0f}" fill="#7A3A12" opacity="{rnd.uniform(.35,.85):.2f}"/>' for _ in range(17))
    return f'<svg class="tart" viewBox="0 0 320 156" role="img" aria-label="An egg tart"><path d="M58 138Q160 158 263 138" fill="#B97A30"/>{flute}<ellipse cx="160" cy="72" rx="124" ry="36" fill="#EBB565" stroke="#C98B3B" stroke-width="3"/><ellipse cx="160" cy="71" rx="108" ry="28" fill="#F8CE45"/>{spots}<path d="M82 62Q120 48 168 49" stroke="#FFF3B8" stroke-width="5" stroke-linecap="round" fill="none"/></svg>'

items = season(2021, 'Winter'); rnd = random.Random(21); rows = []
for p in items:
    crumbs = ''.join(tea(rnd.uniform(14, 150), rnd.uniform(14, 46), rnd, .8) for _ in range(rnd.randint(2, 6)))
    size = 'essay' if not p.clock else 'long' if len(b.plain(p.html)) > 130 else 'short'
    rows.append(f'<article class="post k-{p.kind} {size}" id="{p.id}"><svg class="crumbs" viewBox="0 0 164 60" aria-hidden="true">{crumbs}</svg><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></article>')
page('2021-winter', '一篮茶叶 — Marginalia', bar(2021, 'Winter') + f"""
<div class="pane" aria-hidden="true"></div>
<main>
<section class="hero"><div class="parcel">{basket()}
<div class="slip" lang="zh"><p><span>品名</span><strong>一篮茶叶</strong></p><p><span>签收</span><i></i></p></div></div>
<blockquote class="epi" lang="zh-Hant"><p>我最壯麗的時光也就是一籃茶葉而已。</p><a href="#yuxiang-rousi">3 Feb 2021</a></blockquote></section>
<section class="posts">{"".join(rows)}</section>
<div class="last">{tart()}</div>
{turn('2021-winter')}
</main>""", 'family=Zhi+Mang+Xing&family=Noto+Serif+SC:wght@300;400;600&family=Noto+Serif+TC:wght@300;400;600&family=Bricolage+Grotesque:wght@400;600;800', 'i-tea')

# ─── 2024 winter: days counted again from 19 January ───
def tweedia(x, y, s, r):
    pet = ''.join(f'<path d="M0-3C-9-10-9-22 0-27C9-22 9-10 0-3" fill="#7DB6EE" stroke="#4C86C8" stroke-width="1" transform="rotate({i*72})"/>' for i in range(5))
    return f'<g transform="translate({x} {y}) rotate({r}) scale({s})">{pet}<circle r="4.6" fill="#DCEBFA"/><circle r="2" fill="#3E6FAE"/></g>'
def orchid(x, y, s, r):
    pet = ''.join(f'<path d="M0 0C-{w}-{h*.35:.0f}-{w}-{h*.9:.0f} 0-{h}C{w}-{h*.9:.0f} {w}-{h*.35:.0f} 0 0" fill="{c}" stroke="#C99E12" stroke-width="1" transform="rotate({a})"/>' for a, w, h, c in [(0, 17, 40, '#F0C825'), (128, 16, 38, '#F0C825'), (232, 16, 38, '#F0C825'), (68, 30, 41, '#F9DD4A'), (292, 30, 41, '#F9DD4A')])
    return f'<g transform="translate({x} {y}) rotate({r}) scale({s})">{pet}<path d="M0-3C-13 2-11 17 0 21C11 17 13 2 0-3" fill="#C3224B"/><path d="M-5 3Q0 8 5 3" stroke="#F7B8C4" stroke-width="2" fill="none"/><circle cy="-3" r="4" fill="#FFF3C0"/></g>'
def blade(x, y, s, r):
    return f'<path transform="translate({x} {y}) rotate({r}) scale({s})" d="M0 0C-11-20-9-52 3-74C12-50 12-20 0 0" fill="#2748C9" stroke="#101A4A" stroke-width="1.2"/>'
def bud(x, y, r):
    return f'<g transform="translate({x} {y}) rotate({r})"><path d="M0 0C-8-6-8-18 0-26C8-18 8-6 0 0" fill="#2B313B" stroke="#4A5362" stroke-width="1.2"/></g>'

FIRST = dt.date(2024, 1, 19)
items = season(2024, 'Winter'); rnd = random.Random(19); rows = []
for p in items:
    n = (p.date - FIRST).days
    side = rnd.choice([-1, 1])
    if n < 0:
        art_, cls = bud(60 + side * 22, 34, side * 40) + f'<path d="M60 74Q{60+side*4} 46 {60+side*22} 34" stroke="#4A5362" stroke-width="2" fill="none"/>', 'before'
        day = f'<span class="day" aria-label="{-n} days before">−{-n}</span>'
    else:
        stem = f'<path d="M60 92Q{60+side*3} 58 {60+side*20} 44" stroke="#5E8A3C" stroke-width="3" fill="none"/>'
        kind = rnd.random()
        art_ = stem + ''.join(blade(60, 88, .62, side * -1 * a) for a in (34, 62)) + (orchid(60 + side * 20, 42, .78, side * 12) if kind < .42 else tweedia(60 + side * 20, 40, .95, 10) + tweedia(60 + side * 40, 62, .6, 40) + tweedia(60 + side * 4, 22, .5, 0))
        cls, day = 'after', f'<span class="day">{n + 1}</span>'
        if not p.clock:
            art_, cls = '', 'after first'
    rows.append(f'<article class="post k-{p.kind} {cls}" id="{p.id}"><div class="stem" aria-hidden="true"><svg viewBox="0 0 120 120">{art_}</svg></div>{day}<div class="text"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></div></article>')
page('2024-winter', '第一日 — Marginalia', bar(2024, 'Winter') + f"""
<main>
<section class="hero"><img src="/gallery/marginalia/2023/2023-04-07_0542_1.jpg" alt="手里一束蓝黑色与黄色的花"><h1 lang="zh">第一日</h1>
<blockquote class="epi" lang="zh"><p>那么今天这个死生之日，就成为我为你的第一日。</p><a href="#first-day">19 Jan 2024</a></blockquote></section>
<section class="posts">{"".join(rows)}</section>
{turn('2024-winter')}
</main>""", 'family=Noto+Serif+SC:wght@200;300;400;600&family=Bricolage+Grotesque:wght@400;600;800', 'i-first')

# ─── 2025 spring: a mouse in a pencil maze that rubs itself out ───
items = season(2025, 'Spring'); rows = []
for what, p in months(items):
    if what == 'month':
        rows.append(f'<h2 class="mon" id="m{p}">{ {3: "March", 4: "April", 5: "May"}[p] }</h2>')
        continue
    rows.append(f'<article class="post k-{p.kind}{"" if p.clock else " essay"}" id="{p.id}"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></article>')
cm = ''.join(f'<path d="M0 {i*8}H{26 if i % 10 == 0 else 18 if i % 5 == 0 else 11}"/>' for i in range(81))
nums = ''.join(f'<text x="31" y="{i*80+5}">{i}</text>' for i in range(9))
page('2025-spring', '忘记了怎么走 — Marginalia', bar(2025, 'Spring') + f"""
<div class="ruler" aria-hidden="true"><i class="stack"></i><svg viewBox="0 -10 56 660"><g stroke="#3A4148" stroke-width="1.3">{cm}</g><g font-size="15" fill="#3A4148">{nums}</g></svg></div>
<main>
<section class="hero"><canvas class="maze" role="img" aria-label="A white mouse wandering in a pencil maze; its trail fades behind it"></canvas>
<div class="hole"><h1 lang="zh">忘记了<br>怎么走</h1></div></section>
<blockquote class="epi" lang="zh"><p>从零到一百，你只用走最简单的一步就好了，但你还是想不起来怎么走。</p><a href="#derivation">11 Apr 2025</a></blockquote>
<section class="posts">{"".join(rows)}</section>
{turn('2025-spring')}
</main>""", 'family=Liu+Jian+Mao+Cao&family=STIX+Two+Text:wght@400;600&family=Noto+Serif+SC:wght@400;600&family=Bricolage+Grotesque:wght@400;600;800', 'i-maze')

# ─── 2024 spring: a temple of rolling pins, and one noodle pulled down the page ───
def temple():
    def pin(x):
        return (f'<g transform="translate({x} 38) scale(1 .93)"><path d="M-9 262Q-13 238 0 236Q13 238 9 262ZM-9 560Q-13 584 0 586Q13 584 9 560Z" fill="#A8692F"/>'
                '<path d="M-24 266Q-25 260-19 260H19Q25 260 24 266Q30 410 27 556Q26 562 20 562H-20Q-26 562-27 556Q-30 410-24 266Z" fill="#DDA562"/>'
                '<path d="M8 260H19Q25 260 24 266Q30 410 27 556Q26 562 20 562H12Q17 410 8 260Z" fill="#B97A3C"/>'
                '<path d="M-14 272Q-18 410-15 550M-4 268Q-6 330-4 400M-3 440Q-4 500-2 556" fill="none" stroke="#C48A48" stroke-width="2"/></g>')
    def tomato(x, y, s):
        return f'<g transform="translate({x} {y}) scale({s})"><path d="M-36 0C-38-34-14-40 0-36C14-40 38-34 36 0C34 24 16 30 0 30S-34 24-36 0Z" fill="#E5402A"/><path d="M-26-6Q-26-24-12-28" stroke="#FF9A80" stroke-width="5" stroke-linecap="round" fill="none"/><path d="M0-34L-20-26-8-32-12-46 0-37 10-47 8-32 21-26Z" fill="#4F8A35"/></g>'
    def egg(x, y, s, a):
        return f'<g transform="translate({x} {y}) rotate({a}) scale({s})"><path d="M0-32C17-32 25-6 25 7A25 23 0 0 1-25 7C-25-6-17-32 0-32Z" fill="#F0C9A0"/><path d="M-13 4Q-12-14-3-21" stroke="#FFF0DC" stroke-width="5" stroke-linecap="round" fill="none"/></g>'
    def scallion(f):
        return f'<g transform="translate(500 0) scale({f} 1) translate(-500 0)"><path d="M138 178Q220 176 292 166" stroke="#4F8A35" stroke-width="9" stroke-linecap="round" fill="none"/><path d="M160 176Q230 160 262 146M190 175Q240 170 290 156" stroke="#6BA843" stroke-width="6" stroke-linecap="round" fill="none"/><path d="M288 167Q306 160 322 164" stroke="#FBF7EA" stroke-width="13" stroke-linecap="round"/></g>'
    rays = ''.join(f'<path d="M0-66V-{98 if i % 2 else 84}" transform="translate(500 146) rotate({a})"/>' for i, a in enumerate(range(-78, 79, 13)))
    keys = ''.join(f'<path d="M{x} 247V236H{x+18}V243H{x+8}"/>' for x in range(74, 920, 27))
    rnd = random.Random(310)
    flour = ''.join(f'<circle cx="{rnd.gauss(500, 330):.0f}" cy="{rnd.uniform(586, 668):.0f}" r="{rnd.uniform(.8, 3.4):.1f}"/>' for _ in range(210))
    return ('<svg class="temple" viewBox="0 -8 1000 690" role="img" aria-label="A Greek temple whose columns are rolling pins, with dough in the pediment">'
            '<path d="M500-4L970 190H30Z" fill="#FFF3DF"/><path d="M500 24L886 182H114Z" fill="#7E1A10"/>'
            f'<g stroke="#F7C548" stroke-width="5" stroke-linecap="round" clip-path="url(#none)">{rays}</g>' + scallion(1) + scallion(-1) +
            tomato(372, 148, .82) + tomato(636, 148, .82) + egg(322, 158, .62, -14) + egg(684, 158, .62, 12) +
            '<path d="M404 182C398 120 440 80 500 82C566 80 604 122 596 182Z" fill="#FBE9C8"/><path d="M430 150Q446 108 492 102M560 174Q580 150 568 124M470 176Q500 160 540 168" fill="none" stroke="#E3C48F" stroke-width="5" stroke-linecap="round"/>'
            '<path d="M46 190H954V230H46Z" fill="#FFF3DF"/><path d="M62 230H938V256H62Z" fill="#F3DDB6"/>'
            f'<g fill="none" stroke="#B92D1C" stroke-width="2.6">{keys}</g>' + ''.join(pin(x) for x in (104, 262, 420, 580, 738, 896)) +
            '<path d="M52 584H948V608H52Z" fill="#FFF3DF"/><path d="M26 608H974V634H26Z" fill="#F3DDB6"/><path d="M0 634H1000V662H0Z" fill="#E8CB98"/>'
            f'<g fill="#fff">{flour}</g></svg>').replace(' clip-path="url(#none)"', '')

def bowl():
    rnd = random.Random(31); bits = []
    for i in range(46):
        t, q = rnd.uniform(0, math.tau), math.sqrt(rnd.random())
        x, y = 300 + 205 * q * math.cos(t), 118 + 48 * q * math.sin(t) - 26 * (1 - q)
        k = i % 5
        if k < 2:
            art_ = f'<path d="M-34 6C-38-14-14-26 4-20C28-26 40-6 32 8C24 22-20 24-34 6Z" fill="{rnd.choice(["#F6C64C", "#F9D56E", "#EFB53A"])}"/><path d="M-18-4Q-4-14 12-8" stroke="#FFEBAE" stroke-width="4" stroke-linecap="round" fill="none"/>'
        elif k < 4:
            art_ = f'<path d="M-32 8Q-24-22 8-20Q34-14 32 10Q4 22-32 8Z" fill="{rnd.choice(["#D93620", "#E84A2E", "#C22B18"])}"/><path d="M-18 0Q-8-12 10-11" stroke="#FF9C80" stroke-width="4" stroke-linecap="round" fill="none"/>'
        else:
            art_ = '<path d="M-44 6Q-10-22 14 0T50-4" fill="none" stroke="#E0C08A" stroke-width="19"/><path d="M-44 6Q-10-22 14 0T50-4" fill="none" stroke="#FFF3DA" stroke-width="15"/>'
        bits.append((y, f'<g transform="translate({x:.0f} {y:.0f}) rotate({rnd.uniform(-35, 35):.0f}) scale({rnd.uniform(.8, 1.15):.2f})">{art_}</g>'))
    green = ''.join(f'<ellipse cx="{300 + rnd.gauss(0, 66):.0f}" cy="{92 + rnd.gauss(0, 20):.0f}" rx="9" ry="6.5" fill="none" stroke="{rnd.choice(["#3F8A2E", "#6DB544", "#A9D47A"])}" stroke-width="5" transform="rotate({rnd.uniform(-20, 20):.0f} 300 92)"/>' for _ in range(24))
    return ('<svg class="bowl" viewBox="0 0 600 340" role="img" aria-label="A bowl of hand-pulled noodles with tomato and egg">'
            '<path d="M44 122Q60 262 206 318H394Q540 262 556 122Z" fill="#FBF7EE"/><path d="M400 318Q540 262 556 122H470Q470 250 330 318Z" fill="#E4DCCB"/><path d="M204 316H396V332H204Z" fill="#D8CDB6"/>'
            '<ellipse cx="300" cy="122" rx="258" ry="78" fill="#FBF7EE"/><ellipse cx="300" cy="122" rx="236" ry="64" fill="#A6321C"/>' + ''.join(a for _, a in sorted(bits)) + green +
            '<path d="M356 196L596 30M378 204L600 52" stroke="#F3B6C4" stroke-width="10" stroke-linecap="round"/></svg>')

items = season(2024, 'Spring'); rows = []
for i, p in enumerate(items):
    slab = ' slab' if len(b.plain(p.html)) > 150 else ''
    rows.append(f'<article class="post k-{p.kind} {"r" if i % 2 else "l"}{slab}" id="{p.id}"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></article>')
page('2024-spring', '掌管揉面的神 — Marginalia', bar(2024, 'Spring') + f"""
<main>
<section class="hero">{temple()}<h1 lang="zh">掌管揉面的神</h1></section>
<section class="run"><svg class="noodle" aria-hidden="true"><path class="n1"/><path class="n2"/><path class="n3"/></svg>
<blockquote class="epi" lang="zh"><p>我就是古希腊掌管揉面的神</p><a href="#t0310-0031">10 Mar 2024</a></blockquote>
<div class="posts">{"".join(rows)}</div>{bowl()}</section>
{turn('2024-spring')}
</main>""", 'family=ZCOOL+XiaoWei&family=Noto+Sans+SC:wght@400;500;700&family=Bricolage+Grotesque:wght@400;600;800', 'i-dough')

# ─── 2024 summer: every post is a road sign, and the page drives from morning into the night ───
def ridge(w, h, base, amp, seed, step=12):
    rnd = random.Random(seed); waves = [(rnd.uniform(.6, 1.4) * amp / k ** 1.1, k * rnd.uniform(.9, 1.3), rnd.uniform(0, 7)) for k in (1, 2, 3, 5, 8, 13, 21)]
    pts = [(x, base - sum(a * abs(math.sin(x / w * math.pi * 3 * k + f)) for a, k, f in waves) * .5) for x in range(0, w + step, step)]
    return f'M0 {h}L' + 'L'.join(f'{x} {y:.0f}' for x, y in pts) + f'L{w} {h}Z'
RIDGES = [('#A8C3BC', 330, 250, 5), ('#7BA396', 400, 220, 11), ('#4B7F69', 480, 190, 23), ('#25583F', 560, 130, 42)]
def ridges(w=3000):
    return ''.join(f'<svg class="ridge r{i}" viewBox="0 0 {w} 600" preserveAspectRatio="none" aria-hidden="true"><path d="{ridge(w, 600, base, amp, seed)}" fill="{c}"/></svg>' for i, (c, base, amp, seed) in enumerate(RIDGES))
CAR = ('<svg class="car" viewBox="0 0 260 92" aria-hidden="true"><path class="beam" d="M236 50L560 18V96L236 62Z" fill="#FFF1B0"/>'
       '<path d="M10 66Q6 44 28 40L62 36Q84 10 112 9H150Q176 10 200 37L230 43Q250 48 248 66L244 72H14Z" fill="#F4F4F0"/><path d="M72 36Q90 16 112 15H126V37ZM133 15H149Q170 16 188 37H133Z" fill="#2B3B46"/>'
       '<path d="M12 58H247" stroke="#C9CCC8" stroke-width="2"/><path d="M8 48H18V57H8Z" fill="#D3302B"/><path d="M236 49H249V57H238Z" fill="#FFE07A"/>'
       '<g fill="#1B1F22"><circle cx="62" cy="71" r="17"/><circle cx="198" cy="71" r="17"/></g><g fill="#AEB4B6"><circle cx="62" cy="71" r="8"/><circle cx="198" cy="71" r="8"/></g></svg>')
ARROW = '<svg viewBox="0 0 40 46" aria-hidden="true"><path d="M20 46L2 24H14V2H26V24H38Z" fill="#fff"/></svg>'
items = season(2024, 'Summer'); rnd = random.Random(12); rows = []
for i, p in enumerate(items):
    n = len(b.plain(p.html)); pic = '<img' in p.html
    kind = 'brown' if p.kind == '游记' else 'yellow' if n < 42 and not pic else 'green'
    rows.append(f'<article class="post {kind} s{i % 4}{" wide" if n > 260 else ""}" id="{p.id}"><p class="meta">{when(p)}</p><div class="plate"><div class="said" lang="{p.lang}">{said(p)}</div></div></article>')
page('2024-summer', '美国秦岭 — Marginalia', f'<div class="scene" aria-hidden="true"><i class="dusk"></i><i class="night"></i>{ridges()}<i class="dark"></i><div class="road"><i></i></div>{CAR}</div>' + bar(2024, 'Summer') + f"""
<main>
<section class="hero"><div class="gantry"><div class="plate big"><h1 lang="zh">美国秦岭</h1><p class="arrows">{ARROW}{ARROW}</p></div>
<blockquote class="epi post green" lang="zh"><p class="meta"><a class="when" href="#t0624-1910">24 Jun 2024</a></p><div class="plate"><p>宾州高速又名美国秦岭，<br>匹兹堡又名美国重庆。</p></div></blockquote></div></section>
<section class="posts">{"".join(rows)}</section>
{turn('2024-summer')}
</main>""", 'family=Overpass:wght@400;700;800&family=Noto+Sans+SC:wght@400;500;700;900&family=Bricolage+Grotesque:wght@400;600;800', 'i-road')

# ─── 2025 winter: one painting too long for the window ───
items = season(2025, 'Winter'); rows = []
for what, p in months(items):
    if what == 'month':
        rows.append(f'<div class="band" id="m{p}"><canvas data-lilies data-from="{ {12: 0, 1: .3, 2: .62}[p] }" aria-hidden="true"></canvas><h2>{ {12: "December", 1: "January", 2: "February"}[p] }</h2></div>')
        continue
    n = len(b.plain(p.html)); size = 'essay' if not p.clock else 'long' if n > 420 else 'mid' if n > 130 else 'short'
    rows.append(f'<article class="post k-{p.kind} {size}" id="{p.id}"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></article>')
page('2025-winter', '睡莲 — Marginalia', bar(2025, 'Winter') + f"""
<main>
<section class="walk"><div class="room"><div class="strip"><div class="entry"><h1 lang="zh">睡莲</h1>
<blockquote class="epi" lang="zh-Hant"><p>我感嘆這世界上到底有多少幅睡蓮啊！怎麼感覺比向日葵還多。</p><a href="#eleventh-year">24 Feb 2025</a></blockquote></div>
<canvas class="lilies" data-lilies role="img" aria-label="A very long painting of a lily pond, too wide to see at once"></canvas></div><i class="floor"></i></div></section>
<section class="posts">{"".join(rows)}</section>
{turn('2025-winter')}
</main>""", 'family=Noto+Serif+SC:wght@300;400;600&family=Noto+Serif+TC:wght@300;400;600&family=Noto+Sans+SC:wght@400;500&family=Bricolage+Grotesque:wght@400;600;800', 'i-lily')

# the wall
def small_maze(w=11, h=12, seed=7):
    rnd = random.Random(seed); hole = {(x, y) for x in range(1, 10) for y in range(3, 8)}
    seen, stack, open_ = {(0, 0)}, [(0, 0)], set()
    while stack:
        x, y = stack[-1]
        near = [(x+a, y+c) for a, c in ((1,0),(-1,0),(0,1),(0,-1)) if 0 <= x+a < w and 0 <= y+c < h and (x+a, y+c) not in seen | hole]
        if not near:
            stack.pop(); continue
        n = rnd.choice(near); seen.add(n); stack.append(n); open_.add(frozenset(((x, y), n)))
    d = ''
    for x in range(w + 1):
        for y in range(h + 1):
            for u, v, line in (((x-1, y), (x, y), f'M{x} {y}V{y+1}'), ((x, y-1), (x, y), f'M{x} {y}H{x+1}')):
                iu, iv = (u in seen), (v in seen)
                if (iu or iv) and frozenset((u, v)) not in open_:
                    d += line
    return f'<svg class="c-maze" viewBox="-.4 -.4 {w+.8} {h+.8}" aria-hidden="true"><path d="{d}" fill="none" stroke="#3A4148" stroke-width=".09" stroke-linecap="round"/><g transform="translate(7.5 9.5) rotate(90) scale(.021)"><path d="M0 14C-4 34 16 36 10 54" stroke="#E88A9A" stroke-width="4" fill="none"/><ellipse rx="11" ry="18" fill="#fff" stroke="#3A4148" stroke-width="2.4"/><circle cx="-8" cy="-14" r="6" fill="#E88A9A" stroke="#3A4148" stroke-width="2"/><circle cx="8" cy="-14" r="6" fill="#E88A9A" stroke="#3A4148" stroke-width="2"/></g></svg>'

# ─── 2022 spring: Li 42, painted from their own photo (gallery 2023-04-10_0632_2.jpg) ───
def dog(cls=''):
    return f'<div class="dog {cls}"><div class="tail"><img src="tail.svg" alt=""><img src="tail.svg" alt=""><img src="tail.svg" alt=""></div><img class="body" src="dog.svg" alt="Li 42, a big golden retriever, sitting up straight and looking at you out of the corner of her eye"></div>'

LID = ('<svg class="lid" viewBox="0 0 260 260" role="img" aria-label="The lid of a yogurt cup, half licked clean"><path d="M206 60L250 18Q262 40 236 92Z" fill="#E59DAD"/><circle cx="126" cy="136" r="112" fill="#F3B9C4"/><circle cx="126" cy="136" r="112" fill="none" stroke="#D98799" stroke-width="5"/><circle cx="126" cy="136" r="98" fill="none" stroke="#E59DAD" stroke-width="2"/>'
       '<path d="M44 108C54 58 118 36 166 56C212 76 226 128 206 168C196 190 180 170 184 146C188 122 168 116 158 136C148 160 154 186 136 190C116 194 126 156 118 140C108 122 90 134 88 156C86 176 66 180 54 160C44 144 40 124 44 108Z" fill="#fff"/><path d="M66 104C78 76 116 62 148 68" stroke="#E8EEF0" stroke-width="9" stroke-linecap="round" fill="none"/></svg>')

items = season(2022, 'Spring'); rows = []
for what, p in months(items):
    if what == 'month':
        rows.append(f'<h2 class="mon" id="m{p}">{ {3: "March", 4: "April", 5: "May"}[p] }</h2>')
        continue
    n = len(b.plain(p.html))
    rows.append(f'<article class="post k-{p.kind} {"story" if p.id == "t0324-0256" else "short" if n < 34 else ""}" id="{p.id}"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></article>')
page('2022-spring', '国际小狗日 — Marginalia', bar(2022, 'Spring') + f"""
<main>
<section class="hero"><h1 lang="zh"><span>国际</span><span>小狗日</span></h1>{dog()}</section>
<div class="walk"><div class="prints" aria-hidden="true"></div>
<blockquote class="epi" lang="zh"><p>虽然我还在原地，但是小狗应该开开心心地摇着尾巴活下去。</p><a href="#t0324-0256">24 Mar 2022</a></blockquote>
<section class="posts">{"".join(rows)}</section></div>
<section class="home">{LID}{dog("spin")}</section>
{turn('2022-spring')}
</main>""", 'family=ZCOOL+QingKe+HuangYou&family=Noto+Sans+SC:wght@400;500;700&family=Bricolage+Grotesque:wght@400;600;800', 'i-dog')

# ─── 2021 summer: two people dancing on wet asphalt ───
def dancers(uid='d'):
    """One person, barefoot, up on the toes, and the same in the water. Nobody else."""
    skin, dark, deep = '#F8E6DC', '#DDB5A6', '#B07A6C'
    back = (f'<g transform="translate(752 318) rotate(-24)"><path d="M-70-560C-80-470-66-420-62-400C-70-370-62-330-56-300C-60-200-42-110-34-50C-40 0-62 40-60 90C-58 130-46 160-37 185C-31 210-17 226-5 224C7 222 10 206 12 188C22 160 26 130 22 100C22 70 34 50 46 30C60 10 56-20 44-44C36-90 44-150 70-230C88-300 66-360 72-400C80-460 100-520 110-560Z" fill="#EACFC3"/>'
            f'<path d="M72-400C66-360 88-300 70-230C44-150 36-90 44-44C56-20 60 10 46 30C34 50 22 70 22 100C26 130 22 160 12 188C10 206 7 222-5 224C2 190 4 150-2 110C-4 60 18 20 14-40C8-110 20-190 36-260C44-320 28-380 40-560H110C100-520 80-460 72-400Z" fill="{deep}" opacity=".62"/>'
            f'<path d="M-22 222Q-16 206-18 192M-9 224Q-3 210-5 198" stroke="{deep}" stroke-width="4" stroke-linecap="round" fill="none"/><path d="M6-8Q18-2 14 14" stroke="{deep}" stroke-width="5" stroke-linecap="round" fill="none"/></g>')
    front = (f'<path d="M440-400C425-250 430-150 432-90C424-60 428-30 440 0C436 90 452 190 458 262C452 310 420 350 409 410C403 440 402 464 392 484C374 494 346 500 339 514C335 526 346 530 360 530H452C470 527 475 508 474 490C478 455 500 430 520 408C548 402 566 380 560 350C552 322 532 300 528 262C530 190 566 120 572 40C576-20 556-60 560-100C572-200 590-300 600-400Z" fill="{skin}"/>'
             f'<path d="M600-400C590-300 572-200 560-100C556-60 576-20 572 40C566 120 530 190 528 262C532 300 552 322 560 350C566 380 548 402 520 408C500 430 478 455 474 490C475 508 470 527 452 530H400C430 522 440 500 444 470C450 425 480 390 502 366C512 340 500 300 500 256C500 180 524 110 526 40C528-20 512-60 520-120L548-400Z" fill="{dark}"/>'
             f'<path d="M524 398C546 396 558 376 553 352" stroke="#FFFAF6" stroke-width="7" stroke-linecap="round" fill="none"/><path d="M482 318Q498 312 502 330" stroke="{deep}" stroke-width="6" stroke-linecap="round" fill="none"/>'
             f'<path d="M340 513Q350 504 363 505L361 516Q350 518 340 517Z" fill="#F3B9B4"/><path d="M392 486Q404 492 408 504M382 528Q392 518 408 516" stroke="{deep}" stroke-width="4.5" stroke-linecap="round" fill="none"/><path d="M444-52Q466-34 486-50M452 40C450 110 462 180 468 240" stroke="#FFFAF6" stroke-width="7" stroke-linecap="round" fill="none"/>')
    g = f'<g transform="translate(122 105.2) scale(.8)">{back}{front}</g>'
    # The one step between the two feet, drawn on the water.
    step = ('<g fill="none"><path d="M797 529C774 580 652 588 588 558C536 533 498 542 470 568C440 595 374 588 366 552" stroke="#E3192F" stroke-width="5" stroke-linecap="round"/><g class="ring" stroke="#C9D6DE" stroke-width="2.5"><ellipse cx="440" cy="529" rx="62" ry="13"/><ellipse cx="440" cy="529" rx="104" ry="23" opacity=".55"/><ellipse cx="440" cy="529" rx="150" ry="34" opacity=".25"/><ellipse cx="797" cy="526" rx="34" ry="8"/><ellipse cx="797" cy="526" rx="64" ry="15" opacity=".5"/></g></g>'
            '<g fill="#DCE7EE"><path d="M838 488q9 10 2 17q-9 3-10-6zM862 462q8 9 2 15q-8 3-9-5zM872 500q7 7 2 12q-7 2-8-4zM376 498q-8 6-4 12q6 4 9-3zM352 476q-7 6-3 11q6 3 8-3z"/></g>')
    return (f'<svg class="dance" viewBox="230 -40 800 1000" preserveAspectRatio="xMidYMin meet" role="img" aria-label="Someone dancing the tango alone in the rain, seen from the knees down: bare legs, bare feet up on the toes, one step apart on wet asphalt"><defs><g id="{uid}">{g}</g>'
            f'<linearGradient id="{uid}m" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><mask id="{uid}k"><rect x="0" y="526" width="1200" height="430" fill="url(#{uid}m)"/></mask>'
            f'<filter id="{uid}w" x="0" y="0" width="1" height="1"><feTurbulence type="turbulence" baseFrequency=".004 .035" numOctaves="2" seed="7"/><feDisplacementMap in="SourceGraphic" scale="34" xChannelSelector="R" yChannelSelector="G"/></filter></defs>'
            f'<g mask="url(#{uid}k)"><g filter="url(#{uid}w)" opacity=".6"><use href="#{uid}" transform="translate(0 1056) scale(1 -1)"/></g></g>{step}'
            f'<use href="#{uid}"/></svg>')

def swish(rnd):
    """The line a toe draws in a puddle."""
    k, f = rnd.randrange(3), rnd.choice([-1, 1])
    d = ['M20 150C60 30 230 0 330 70C400 122 330 190 250 160C190 136 230 80 300 96', 'M10 60C120 190 300 190 390 40', 'M30 30C10 150 170 200 260 130C330 74 250 20 200 66C150 114 260 190 390 150'][k]
    lines = ''.join(f'<path pathLength="1" d="{d}" transform="translate({i*7} {i*8})" stroke="{c}" stroke-width="{w}"/>' for i, (c, w) in enumerate((('#E3192F', 7), ('#8FA1AD', 2), ('#66757F', 1.5))))
    return f'<svg class="swish" viewBox="-10 -10 430 220" aria-hidden="true" style="--f:{f}"><g fill="none" stroke-linecap="round">{lines}</g></svg>'

items = season(2021, 'Summer'); rnd = random.Random(812); rows = []
for n, p in enumerate(items):
    q = len(b.plain(p.html)); size = 'long' if q > 230 else 'short' if q < 46 else 'mid'
    rad = ' '.join(f'{rnd.uniform(3, 6.5):.1f}rem' for _ in range(4)) + ' / ' + ' '.join(f'{rnd.uniform(2.4, 5):.1f}rem' for _ in range(4))
    if p.id == 't0812-1735':
        rows.append(f'<article class="post tango" id="{p.id}"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></article>')
        continue
    rows.append(f'<article class="post k-{p.kind} {size} s{n % 4}" id="{p.id}">{swish(rnd) if size != "long" else ""}<div class="puddle" style="--r:{rad}"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></div></article>')
DANCE = next(p for p in items if p.id == 't0723-0426')
page('2021-summer', '下雨了，该跳tango了 — Marginalia', '<canvas class="rain" aria-hidden="true"></canvas>' + bar(2021, 'Summer') + f"""
<main>
<section class="hero">{dancers()}<h1 lang="zh">下雨了，<br>该跳<br><i lang="es">tango</i>了</h1></section>
<blockquote class="epi" lang="zh-Hant">{DANCE.html}<a href="#t0723-0426">23 Jul 2021</a></blockquote>
<section class="posts">{"".join(rows)}</section>
{turn('2021-summer')}
</main>""", 'family=Playfair+Display:ital,wght@1,900&family=Noto+Serif+SC:wght@400;500;900&family=Noto+Serif+TC:wght@400;500&family=Bricolage+Grotesque:wght@400;600;800', 'i-rain')

# ─── 2023 summer: paper cups drawn on with markers; each drawing belongs to a post ───
DOODLES = {  # id: (label, marker drawing in a 120 x 100 box)
    't0817-1929': ('A penguin walking away from the others', '<path d="M52 24C40 28 37 52 41 74Q58 84 74 73C79 50 74 27 62 23Q56 21 52 24Z" fill="#17130F"/><path d="M50 40Q46 58 52 74Q62 78 66 70Q70 50 62 38Q55 34 50 40Z" fill="#fff" stroke="none"/><path d="M40 46L30 64M75 45L87 60M50 80L45 86M64 80L67 86"/><path d="M62 28L76 31L63 34Z" fill="#F08A24"/><path d="M8 88H112M94 84L103 70L112 84"/>'),
    't0608-1204': ('A cake that has fallen over', '<path d="M18 82Q14 58 34 52Q50 40 72 52Q96 50 104 70Q112 84 92 86H30Q20 88 18 82Z" fill="#FFF3D6"/><path d="M34 52Q28 70 40 72Q48 62 56 74Q66 84 72 68Q84 78 96 66" /><circle cx="52" cy="38" r="8" fill="#F6B21B"/><circle cx="82" cy="42" r="7" fill="#F6B21B"/><path d="M12 90H112M22 34L30 42M100 30L94 40M64 18V28"/>'),
    't0613-1830': ('A lidded tea bowl', '<path d="M30 46Q32 78 52 80H68Q88 78 90 46Z" fill="#fff"/><path d="M26 44Q60 26 94 44Q60 54 26 44Z" fill="#fff"/><path d="M52 30Q60 24 68 30M34 88Q60 96 86 88Q90 82 86 80H34Q30 82 34 88Z" fill="#fff"/><path d="M44 58Q50 52 52 62Q58 70 64 58Q70 54 74 64" stroke="#1F4FB0"/><path d="M48 16Q44 10 50 4M66 18Q62 10 68 4" stroke="#7B8A6A"/>'),
    't0604-1152': ('A copper hot pot', '<path d="M18 56H102Q100 80 78 82H42Q20 80 18 56Z" fill="#D9822B"/><path d="M50 54L54 16H66L70 54Z" fill="#D9822B"/><path d="M46 82L42 94H78L74 82M12 60Q6 56 14 52M108 60Q114 56 106 52M54 10Q50 4 56 0M66 10Q62 4 68 0"/><path d="M26 54Q32 46 38 54M80 54Q88 46 94 54" stroke="#C8322B"/>'),
    't0714-1217': ('A cat looking at spilled cat food', '<path d="M22 70Q16 40 28 26L36 36H50L58 26Q68 42 62 60Q74 66 70 86H26Q18 84 22 70Z" fill="#EE9A3A"/><path d="M35 48V52M51 48V52M43 55L40 58M43 55L46 58"/><path d="M70 82Q88 84 86 66"/><g fill="#7A4A22" stroke-width="2"><circle cx="82" cy="90" r="3"/><circle cx="92" cy="86" r="3"/><circle cx="100" cy="92" r="3"/><circle cx="108" cy="86" r="3"/><circle cx="96" cy="78" r="3"/></g>'),
    't0716-2121': ('A big beer and a tiny teacup', '<path d="M58 14H98L92 88H64Z" fill="#F6B21B"/><path d="M56 14Q54 2 68 6Q78-2 86 6Q102 2 100 16Q92 26 84 18Q74 28 68 18Q60 24 56 14Z" fill="#fff"/><path d="M16 68H42Q42 88 34 88H24Q16 88 16 68Z" fill="#fff"/><path d="M42 72Q50 74 41 82M20 42L30 48L20 54M34 42H44"/>'),
    't0625-1619': ('A curly person in sunglasses who does not want to study', '<path d="M34 40Q24 34 32 26Q30 14 42 16Q48 4 58 12Q70 4 76 14Q90 14 86 28Q94 36 84 42Z" fill="#5A3217"/><path d="M36 34Q34 60 60 62Q84 60 82 34Q60 24 36 34Z" fill="#FBE0C4"/><path d="M38 38H56Q56 50 47 50T38 38ZM62 38H80Q80 50 71 50T62 38ZM56 40H62" fill="#17130F"/><path d="M52 56H66"/><path d="M26 94Q28 66 60 66Q92 66 94 94Z" fill="#2F6FDE"/>'),
    't0625-0704': ('Ice cream melting in a shopping bag', '<path d="M26 40H94L88 94H32Z" fill="#fff"/><path d="M44 40Q44 16 60 16Q76 16 76 40"/><path d="M46 58Q46 46 60 46Q74 46 74 58Q80 66 72 70Q70 84 66 72Q58 78 54 70Q48 82 46 70Q40 64 46 58Z" fill="#F29BB4"/><path d="M40 94Q36 104 48 102H80Q90 100 82 94" fill="#F29BB4"/>'),
    't0807-1600': ('A paper crown and a grape cake', '<path d="M26 60H94V86H26Z" fill="#FFF3D6"/><path d="M26 68Q36 76 44 68T62 68T80 68T94 66" /><g fill="#9BC53D"><circle cx="38" cy="52" r="8"/><circle cx="54" cy="50" r="8"/><circle cx="70" cy="50" r="8"/><circle cx="84" cy="53" r="8"/></g><path d="M34 34L30 8L46 22L60 4L74 22L90 8L86 34Z" fill="#F6B21B"/><path d="M18 88H102"/>'),
    't0627-1524': ('A dish with two horses', '<ellipse cx="60" cy="50" rx="52" ry="42" fill="#fff"/><ellipse cx="60" cy="50" rx="42" ry="33" stroke="#1F4FB0"/><path d="M30 64L34 50Q30 40 38 34L44 38Q50 46 62 44Q70 46 68 64M40 52V66M60 54V66M68 48Q76 50 74 58" stroke="#1F4FB0"/><path d="M62 36Q64 26 72 24L78 29Q82 36 90 36Q94 44 90 54M72 36V44M84 44V56" stroke="#1F4FB0"/>'),
    't0603-1814': ('An aeroplane', '<path d="M12 60Q8 50 22 50H78Q104 50 108 60Q104 68 80 68H30Q16 70 12 60Z" fill="#fff"/><path d="M16 52L8 30H20L34 50M54 58L40 88H52L78 60M56 50L48 34H56L74 50" fill="#E5432D"/><path d="M90 56H100M38 58H40M46 58H48M70 58H72M78 58H80"/>'),
    't0729-1627': ('A birthday cake with one rose and one candle', '<path d="M24 50Q60 40 96 50V84Q60 96 24 84Z" fill="#fff"/><path d="M24 50Q60 62 96 50M74 46V16"/><path d="M74 14Q68 8 74 0Q80 8 74 14Z" fill="#F08A24"/><path d="M46 44Q32 40 38 30Q42 18 54 24Q66 26 60 38Q56 48 46 44Z" fill="#B9705E"/><path d="M44 36Q46 28 52 32Q54 38 48 38"/>'),
    't0709-2259': ('Someone being hugged around the waist', '<path d="M46 34Q32 30 38 18Q44 6 56 12Q66 20 58 32Q54 38 46 34Z" fill="#fff"/><path d="M36 22Q36 6 52 6Q64 10 60 24Q52 16 36 22Z" fill="#17130F"/><path d="M34 94Q32 46 50 42Q64 42 66 94Z" fill="#2F9E62"/><path d="M78 54Q68 50 72 40Q80 32 88 38Q96 46 88 54Z" fill="#fff"/><path d="M70 40Q74 28 88 32Q96 40 92 52Q88 40 70 40Z" fill="#5A3217"/><path d="M70 94Q70 60 82 58Q96 60 96 94Z" fill="#F29BB4"/><path d="M78 66Q60 78 36 68" stroke-width="9" stroke="#17130F"/><path d="M78 66Q60 78 36 68" stroke-width="4" stroke="#F29BB4"/>'),
    't0715-1235': ('Many dishes and an empty rice bowl', '<path d="M34 52H86Q84 80 68 82H52Q36 80 34 52Z" fill="#fff"/><path d="M50 82L48 90H72L70 82M80 48L108 22M88 50L112 30"/><ellipse cx="60" cy="52" rx="26" ry="6" fill="#fff"/><path d="M6 40Q16 50 28 40Z" fill="#C8322B"/><path d="M8 72Q16 82 28 72Z" fill="#2F9E62"/><path d="M12 14Q24 26 38 14Z" fill="#F6B21B"/><path d="M60 14Q56 8 62 4Q72 2 70 12Q66 18 64 22M64 30V31"/>'),
    't0830-1704': ('A watch that is still running', '<path d="M46 24L48 0H72L74 24M46 76L48 100H72L74 76" fill="#8C9A5B"/><circle cx="60" cy="50" r="28" fill="#fff"/><path d="M60 50V32M60 50L72 58M60 27V29M83 50H81M60 73V71M37 50H39"/>'),
}
def cup(k='', small=False):
    label, d = DOODLES.get(k, ('', ''))
    art_ = f'<g class="ink" transform="translate(23 27) scale(1.3)" fill="none" stroke="#17130F" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">{d}</g>' if d else ''
    return ('<svg class="cup" viewBox="0 0 202 190" ' + (f'role="img" aria-label="Paper cup: {label}"' if label else 'aria-hidden="true"') + '><path d="M12 14H190L168 178Q101 190 34 178Z" fill="#FFFDF8"/><path d="M150 14H190L168 178Q152 182 136 183Z" fill="#E9E2D6"/>'
            f'<path d="M31 160L34 178Q101 190 168 178L171 160Q101 172 31 160Z" fill="#EFE9DE"/>{art_}<rect x="5" y="5" width="192" height="13" rx="6.5" fill="#fff" stroke="#D8CFBF" stroke-width="1.5"/></svg>')
def pyramid(rows_, link=True):
    out = ''
    for r_ in rows_:
        out += '<div class="tier">' + ''.join(f'<a href="#{k}">{cup(k)}</a>' if link else f'<span>{cup(k)}</span>' for k in r_) + '</div>'
    return out
KEYS = ['t0716-2121', 't0817-1929', 't0625-1619', 't0608-1204', 't0709-2259', 't0714-1217', 't0613-1830', 't0807-1600', 't0603-1814', 't0627-1524', 't0604-1152', 't0625-0704', 't0729-1627', 't0715-1235', 't0830-1704']
PYR = [KEYS[0:1], KEYS[1:3], KEYS[3:6], KEYS[6:10], KEYS[10:15]]
items = season(2023, 'Summer'); rows = []; side = 0
assert all(any(p.id == k for p in items) for k in KEYS)
for what, p in months(items):
    if what == 'month':
        rows.append(f'<h2 class="mon" id="m{p}">{ {6: "June", 7: "July", 8: "August"}[p] }</h2>')
        continue
    side += 1; c = f'<div class="mug">{cup(p.id)}</div>' if p.id in DOODLES else ''
    rows.append(f'<article class="post k-{p.kind} {"has" if c else ""} {"flip" if side % 2 else ""}" id="{p.id}">{c}<div class="text"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></div></article>')
page('2023-summer', '画杯子 — Marginalia', bar(2023, 'Summer') + f"""
<main>
<section class="hero"><div class="say"><h1 lang="zh">画杯子</h1><blockquote class="epi" lang="zh"><p>最近喜欢画杯子</p><a href="#t0714-0139">14 Jul 2023</a></blockquote></div>
<div class="stacked"><div class="pyr">{pyramid(PYR)}</div><div class="pyr mirror" aria-hidden="true">{re.sub(r' role="img" aria-label="[^"]*"', '', pyramid(PYR[::-1][:2], False))}</div></div></section>
<section class="posts">{"".join(rows)}</section>
<section class="yours"><div class="blank">{cup()}<canvas aria-label="A blank paper cup you can draw on"></canvas></div><div class="pens" role="group" aria-label="Markers"><button style="--c:#17130F" aria-label="Black" aria-pressed="true"></button><button style="--c:#D9342B" aria-label="Red"></button><button style="--c:#2F9E62" aria-label="Green"></button><button style="--c:#2F6FDE" aria-label="Blue"></button><button style="--c:#F6B21B" aria-label="Yellow"></button><button class="new">New cup</button></div></section>
{turn('2023-summer')}
</main>""", 'family=Long+Cang&family=Noto+Sans+SC:wght@400;500;700&family=Bricolage+Grotesque:wght@400;600;800', 'i-cups')

# ─── 2026 winter: the cat with the duck (gallery 2026-01-07_0212), and the noise it makes ───
def cat():
    rnd = random.Random(26)
    edge = [(0, 845), (130, 790), (240, 682), (320, 660), (385, 590), (415, 480), (440, 380), (482, 300)]
    low = [(1030, 900), (1062, 1060), (985, 1240), (830, 1320), (760, 1440), (700, 1600)]
    def fringe(pts, sign, n):
        out = ''
        for (ax, ay), (bx, by) in zip(pts, pts[1:]):
            L = math.hypot(bx - ax, by - ay)
            for _ in range(int(L / n)):
                t = rnd.random(); x, y = ax + (bx - ax) * t, ay + (by - ay) * t; nx, ny = (by - ay) / L * sign, -(bx - ax) / L * sign
                k = rnd.uniform(12, 34); s = rnd.uniform(-.7, .7)
                out += f'M{x-nx*14:.0f} {y-ny*14:.0f}l{nx*k+(bx-ax)/L*k*s+nx*14:.0f} {ny*k+(by-ay)/L*k*s+ny*14:.0f}'
        return out
    fluff = ''.join(f'M{x:.0f} {y:.0f}q{rnd.uniform(-8,8):.0f} {rnd.uniform(16,30):.0f} {rnd.uniform(-30,30):.0f} {rnd.uniform(34,64):.0f}' for x, y in ((rnd.uniform(300, 950), rnd.uniform(960, 1300)) for _ in range(90)))
    return ('<svg class="cat" viewBox="0 40 1300 1160" role="img" aria-label="A white cat with a black patch by one eye and a black chin, lying on a chair and hugging a white toy duck">'
            '<path d="M-40 150Q500 120 1010 190Q1110 200 1140 330L1260 1200H-40Z" fill="#3A3A40"/><path d="M1000 205Q1075 205 1085 300L1130 1200H1010L950 440Q960 260 1000 205Z" fill="#7FBF4D"/><path d="M1105 300L1155 1200" stroke="#7FBF4D" stroke-width="4" stroke-dasharray="16 12" fill="none"/>'
            f'<g class="hum"><path d="{fringe(edge, 1, 3.2)}{fringe(low, 1, 3.2)}" stroke="#fff" stroke-width="7" stroke-linecap="round"/>'
            '<path d="M0 845L130 790Q200 690 320 660Q390 610 415 480Q420 370 482 300C474 220 470 110 492 74Q506 54 540 88Q588 140 602 246Q700 214 812 268L905 345Q950 410 945 490L1040 760L1030 900Q1080 980 1062 1060Q1040 1200 830 1320L700 1600H0Z" fill="#fff"/>'
            '<path d="M492 268C486 190 486 120 502 90Q520 80 544 122Q576 172 584 238Q530 250 492 268Z" fill="#F0B9B4"/><path d="M802 262Q850 214 922 172Q950 184 964 208Q950 290 906 350Q860 300 802 262Z" fill="#17171A"/><path d="M858 262Q900 220 946 210Q936 270 904 316Q884 284 858 262Z" fill="#D99C9A"/>'
            f'<path d="{fluff}" stroke="#D9D5CE" stroke-width="5" stroke-linecap="round" fill="none"/><path d="M400 790Q560 850 790 830M330 700Q300 800 380 900M480 980Q520 1040 560 1050" stroke="#DDD8D0" stroke-width="9" stroke-linecap="round" fill="none"/><path d="M0 1040Q90 1080 110 1200H0Z" fill="#F5CFC9"/>'
            '<path d="M746 338Q752 306 782 310Q808 318 802 346L786 372Q800 400 790 414Q762 424 752 388Q744 362 746 338Z" fill="#17171A"/>'
            '<g class="eyes"><path d="M578 352Q606 326 640 342Q660 362 656 384Q626 404 594 386Q582 372 578 352Z" fill="#17171A"/><ellipse cx="620" cy="366" rx="29" ry="23" fill="#8C9C6A"/><ellipse cx="622" cy="366" rx="21" ry="21" fill="#0B0B0D"/><circle cx="612" cy="357" r="6.5" fill="#fff"/>'
            '<path d="M776 384Q790 362 820 368Q840 378 840 396Q820 416 790 408Q778 398 776 384Z" fill="#17171A"/><ellipse cx="808" cy="389" rx="24" ry="17" fill="#8C9C6A"/><ellipse cx="808" cy="389" rx="17" ry="17" fill="#0B0B0D"/><circle cx="800" cy="382" r="5.5" fill="#fff"/></g>'
            '<g class="shut" fill="none" stroke="#17171A" stroke-width="9" stroke-linecap="round"><path d="M582 362Q618 396 656 370M778 392Q808 416 840 390"/></g>'
            '<path d="M676 460Q710 440 748 460Q742 488 714 506Q688 490 676 460Z" fill="#E8A0A0"/><path d="M674 458Q692 446 706 456Q704 474 692 480Q680 472 674 458ZM726 452Q742 450 750 460Q744 474 732 474Q724 464 726 452ZM700 486Q716 478 728 486Q726 502 714 508Q704 500 700 486Z" fill="#17171A"/>'
            '<path d="M714 508V530M714 530Q690 552 650 536M714 530Q744 550 790 538" stroke="#17171A" stroke-width="6" stroke-linecap="round" fill="none"/><path d="M645 546Q712 546 792 546Q770 576 716 576Q668 574 645 546Z" fill="#17171A"/>'
            '<path d="M560 470Q470 470 390 500M566 494Q470 510 410 548M850 470Q900 470 960 456" stroke="#17171A" stroke-width="3" stroke-linecap="round" fill="none" opacity=".55"/>'
            '<path d="M838 560Q880 476 990 474Q1110 490 1130 600Q1132 690 1106 772L820 760Q880 720 868 690Q812 668 800 628Q806 590 838 560Z" fill="#FBF3DF"/><path d="M838 560Q806 590 800 628Q812 668 868 690Q900 640 880 600Q866 570 838 560Z" fill="#F6B73C"/><path d="M804 632Q840 640 876 640" stroke="#C98A1E" stroke-width="5" fill="none" stroke-linecap="round"/><circle cx="957" cy="622" r="21" fill="#17171A"/><circle cx="950" cy="615" r="6" fill="#fff"/><path d="M1000 520Q1080 540 1090 640" stroke="#E6DABD" stroke-width="8" stroke-linecap="round" fill="none"/>'
            '<path d="M690 780Q820 726 1000 736Q1130 764 1216 890Q1240 980 1180 1004Q1130 1000 1070 940Q960 880 800 890Q700 880 690 780Z" fill="#fff"/><path d="M806 884Q860 836 960 852Q1020 884 1064 934Q960 886 890 908Q826 916 806 884Z" fill="#17171A"/><path d="M1168 996Q1176 968 1206 960M1146 984Q1150 958 1178 944" stroke="#D9D5CE" stroke-width="6" stroke-linecap="round" fill="none"/></g></svg>')

def purr(text, w=1200, h=64):
    """The words of a post, turned into the sound under it."""
    ks = [ord(c) for c in re.sub(r'\s', '', text)] or [1]
    n = 110; d = f'M0 {h//2}'
    size = min(1, .22 + len(ks) / 260)
    for i in range(1, n):
        k = ks[i * len(ks) // n if len(ks) > n else i % len(ks)]
        a = (.25 + (k * 37 % 97) / 97 * .75) * size * math.sin(math.pi * i / n) ** .7 * (.35 + .65 * abs(math.sin(i * .19)))
        d += f'L{i*w/n:.0f} {h/2 + (1 if i % 2 else -1) * a * h * .48:.0f}'
    return f'<svg class="purr" viewBox="0 0 {w} {h}" preserveAspectRatio="none" aria-hidden="true"><path d="{d}L{w} {h//2}"/></svg>'

items = season(2026, 'Winter'); rows = []
for what, p in months(items):
    if what == 'month':
        rows.append(f'<h2 class="mon" id="m{p}">{ {12: "December", 1: "January", 2: "February"}[p] }</h2>')
        continue
    n = len(b.plain(p.html)); size = 'essay' if n > 500 else 'short' if n < 30 and 'fig' not in p.html and '<img' not in p.html else ''
    rows.append(f'<article class="post k-{p.kind} {size}" id="{p.id}"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></article>{purr(b.plain(p.html))}')
page('2026-winter', '猫一直响 — Marginalia', bar(2026, 'Winter') + f"""
<main>
<section class="hero"><canvas class="rings" aria-hidden="true"></canvas><h1 lang="zh"><span>猫</span><span>一</span><span>直</span><span>响</span></h1><button class="pet" aria-pressed="false" aria-label="Pet the cat: it purrs, with sound">{cat()}</button></section>
<blockquote class="epi" lang="zh"><p>小猫到底谁发明的呢？毛茸茸，臭烘烘，还会响。</p><a href="#{next(p.id for p in items if '小猫到底谁发明的呢' in p.html)}">{(lambda p: f'{p.date.day} {b.MONTHS[p.date.month-1].title()} {p.date.year}')(next(p for p in items if '小猫到底谁发明的呢' in p.html))}</a></blockquote>
<section class="posts">{"".join(rows)}</section>
{turn('2026-winter')}
</main>""", 'family=Noto+Sans+SC:wght@400;500;900&family=Bricolage+Grotesque:wght@400;600;800', 'i-cat')

# ─── 2023 autumn: the seagull that stayed forty-five minutes ───
def gull(cls=''):
    return (f'<svg class="gull {cls}" viewBox="0 0 250 226" aria-hidden="true"><g class="legs" stroke="#E79A92" stroke-width="7" stroke-linecap="round" fill="none"><path class="l1" d="M112 146L116 208M116 209L138 213M116 209L128 217M116 209H104"/><path class="l2" d="M134 144L140 208M140 209L162 213M140 209L152 217M140 209H128"/></g>'
            '<path d="M8 118L46 104L70 138L20 132Z" fill="#fff"/><path d="M36 116Q70 78 130 70Q160 62 172 40L206 58Q212 104 186 132Q158 160 108 156Q62 152 36 116Z" fill="#fff"/><path d="M60 142Q110 168 162 148Q190 134 200 104Q184 128 150 134Q100 142 60 142Z" fill="#D7DEE2"/>'
            '<path d="M4 128Q36 104 84 86Q126 70 152 88Q160 116 120 130Q74 142 30 134L4 128Z" fill="#8995A0"/><path d="M4 128Q30 116 62 112Q58 126 30 134Z" fill="#23282D"/><path d="M60 118Q100 118 140 100M52 128Q96 130 132 116" stroke="#6E7A85" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M12 126L24 122M24 130L36 125" stroke="#fff" stroke-width="4" stroke-linecap="round"/>'
            '<g class="head"><path d="M164 52Q162 18 192 14Q220 16 222 42Q220 66 200 74Q172 78 164 52Z" fill="#fff"/><path d="M216 34Q236 34 246 44Q250 52 243 57Q240 50 218 52Z" fill="#F6C945"/><path d="M218 45L243 48" stroke="#C99A1E" stroke-width="2"/><circle cx="236" cy="51" r="3.6" fill="#D8372B"/><circle class="eye" cx="203" cy="36" r="5.4" fill="#F1E3A0"/><circle class="eye" cx="203.5" cy="36" r="3.2" fill="#17181B"/><path class="lid" d="M196 36Q203 41 210 36" stroke="#6E7A85" stroke-width="3" fill="none" stroke-linecap="round"/></g></svg>')

def roof(uid='rf'):
    """The brick end wall and the parking structure from the photo, with the title painted on the bricks."""
    rnd = random.Random(1013); bricks = ''
    for r_ in range(40):
        for c_ in range(28):
            x, y = c_ * 46 - (r_ % 2) * 23, 250 + r_ * 20
            if y < 250 + (x - 20) * .3 - 30: continue
            bricks += f'<rect x="{x}" y="{y}" width="43" height="17" fill="{rnd.choice(["#A8584A", "#B5675A", "#9A4E42", "#BC7468", "#A8584A", "#8B463C"])}"/>'
    lots = ''.join(f'<path d="M0 {y}H1600V{y+150}H0Z" fill="#A9B2B6"/><path d="M0 {y}H1600V{y+16}H0Z" fill="#C2C9CC"/><path d="M0 {y+150}H1600V{y+262}H0Z" fill="#20272C"/><path d="M0 {y+222}H1600" stroke="#7C878D" stroke-width="6"/>' + ''.join(f'<path d="M{x} {y+222}V{y+262}" stroke="#7C878D" stroke-width="6"/>' for x in range(60, 1600, 170)) for y in (-190, 72, 334, 596, 858)).replace('<path d="M0 32H1600" stroke="#7C878D" stroke-width="6"/>', "")
    return (f'<svg class="roof" viewBox="0 0 1600 1000" preserveAspectRatio="xMinYMin slice" aria-hidden="true"><defs><clipPath id="{uid}"><path d="M0 262L1180 616V1000H0Z"/></clipPath></defs>{lots}<path d="M1240 0H1390V1000H1240Z" fill="#B7BFC2"/><path d="M1370 0H1390V1000H1370Z" fill="#949EA3"/>'
            f'<g clip-path="url(#{uid})"><path d="M0 0H1200V1000H0Z" fill="#D3BDB2"/>{bricks}<path d="M1100 0H1180V1000H1100Z" fill="#3A1D18" opacity=".18"/></g><path d="M-10 238L1204 602V642L-10 278Z" fill="#D5DDE0"/><path d="M-10 270L1204 634V648L-10 284Z" fill="#7D8990"/></svg>')

items = season(2023, 'Autumn'); rows = []
for what, p in months(items):
    if what == 'month':
        rows.append(f'<h2 class="mon" id="m{p}">{ {9: "September", 10: "October", 11: "November"}[p] }</h2>')
        continue
    n = len(b.plain(p.html))
    rows.append(f'<article class="post k-{p.kind} {"short" if n < 36 and "<img" not in p.html else ""}" id="{p.id}"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></article>')
SAN = re.search(r'<p>四十五分钟了.*?</p>', next(p for p in items if p.id == 't1013-1350').html, re.S)[0]
FERRY = '<svg class="ferry" viewBox="0 0 320 90"><path d="M8 58H312L298 84H24Z" fill="#fff"/><path d="M30 38H290V58H30Z" fill="#fff"/><path d="M70 22H250V38H70Z" fill="#fff"/><path d="M140 6H176V22H140Z" fill="#2F6B57"/><path d="M8 62H312L308 70H14Z" fill="#2F6B57"/><path d="M40 44H280" stroke="#4A5A63" stroke-width="7" stroke-dasharray="10 6"/><path d="M82 28H240" stroke="#4A5A63" stroke-width="5" stroke-dasharray="7 6"/></svg>'
page('2023-autumn', '挂机的海鸥 — Marginalia', bar(2023, 'Autumn') + f"""
<div class="pier" aria-hidden="true"><div class="far"></div>{FERRY}<div class="water"></div><div class="rail"></div><div class="stand">{gull()}</div></div>
<main>
<section class="hero">{roof()}<div class="sit">{gull()}</div><h1 lang="zh">挂机的<br>海鸥</h1></section>
<blockquote class="epi" lang="zh">{SAN}<a href="#t1013-1350">13 Oct 2023</a></blockquote>
<section class="posts">{"".join(rows)}</section>
{turn('2023-autumn')}
</main>""", 'family=Noto+Sans+SC:wght@400;500;900&family=Bricolage+Grotesque:wght@400;600;800', 'i-gull')

# ─── 2021 spring: letters, and the lights of Hakodate at dusk ───
STAMPS = [
    ('#F3C6CF', '<circle cx="40" cy="42" r="19" fill="#FFF3D6"/><path d="M0 74Q20 58 40 70T80 66V100H0Z" fill="#1D3A78"/><path d="M0 84Q20 74 40 82T80 80" stroke="#F3C6CF" stroke-width="2" fill="none"/>'),
    ('#C9DCEB', '<path d="M14 62Q22 40 44 42Q50 30 60 34Q66 38 72 40L62 44Q62 60 46 68L30 70Z" fill="#fff"/><path d="M24 58Q36 44 48 56Q40 68 24 70Z" fill="#8FA3B8"/><circle cx="59" cy="39" r="1.8" fill="#17181B"/><path d="M42 69V80M48 67V80" stroke="#D8372B" stroke-width="2.5"/><path d="M0 81H80V100H0Z" fill="#D8372B"/>'),
    ('#1D3A78', '<path d="M0 66L22 44L40 60L58 38L80 60V100H0Z" fill="#0F2148"/><g fill="#FFD98A"><circle cx="16" cy="74" r="1.8"/><circle cx="26" cy="80" r="1.8"/><circle cx="36" cy="74" r="1.8"/><circle cx="46" cy="82" r="1.8"/><circle cx="56" cy="74" r="1.8"/><circle cx="66" cy="80" r="1.8"/><circle cx="30" cy="88" r="1.8"/><circle cx="52" cy="90" r="1.8"/></g><circle cx="58" cy="22" r="8" fill="#F3EFE3"/>'),
    ('#F6D58A', '<path d="M26 34H54L50 82H30Z" fill="#fff"/><path d="M28 48H52L49 80H31Z" fill="#C98645"/><path d="M42 34L48 14" stroke="#D8372B" stroke-width="4"/><g fill="#3A2413"><circle cx="35" cy="75" r="3"/><circle cx="43" cy="76" r="3"/><circle cx="39" cy="69" r="3"/><circle cx="46" cy="69" r="3"/></g>'),
    ('#DDE6D8', '<path d="M0 78H80V100H0Z" fill="#C9A24C"/><path d="M8 58H58Q64 58 64 66V78H8Z" fill="#F6C425"/><path d="M12 62H56V69H12Z" fill="#3E5A66"/><circle cx="20" cy="79" r="5" fill="#17181B"/><circle cx="52" cy="79" r="5" fill="#17181B"/><g stroke="#17181B" stroke-width="2.5" fill="none"><path d="M12 24Q17 18 22 24Q27 18 32 24M36 36Q41 30 46 36Q51 30 56 36M46 16Q51 10 56 16Q61 10 66 16M58 48Q62 43 66 48Q70 43 74 48"/></g>'),
    ('#E9DFF0', '<path d="M40 92Q38 60 40 40" stroke="#5E8A3C" stroke-width="3" fill="none"/><path d="M40 70Q56 60 62 66Q54 78 40 76" fill="#5E8A3C"/><g fill="#D8372B"><path d="M40 42Q22 40 24 24Q34 22 40 34Q46 22 56 24Q58 40 40 42Z"/><path d="M40 42Q30 30 40 14Q50 30 40 42Z" fill="#F0705F"/></g>'),
]
def stamp(i):
    bg, art_ = STAMPS[i % len(STAMPS)]
    holes = ''.join(f'<circle cx="{x}" cy="{y}" r="3.2"/>' for x in range(0, 97, 8) for y in (0, 116)) + ''.join(f'<circle cx="{x}" cy="{y}" r="3.2"/>' for y in range(4, 116, 8) for x in (0, 96))
    return f'<svg class="stamp" viewBox="0 0 96 116" aria-hidden="true"><mask id="sm{i}"><rect width="96" height="116" fill="#fff"/><g fill="#000">{holes}</g></mask><g mask="url(#sm{i})"><rect width="96" height="116" fill="#FFFEFA"/><g transform="translate(8 8)"><rect width="80" height="100" fill="{bg}"/>{art_}</g></g></svg>'
def mark_(p, i):
    t = f'{p.date.day:02d} {b.MONTHS[p.date.month-1].upper()} {p.date.year}'
    return f'<svg class="mark" viewBox="0 0 260 110" aria-hidden="true"><g fill="none" stroke="#1B2A4A" stroke-width="2.6"><circle cx="56" cy="55" r="46"/><circle cx="56" cy="55" r="30"/><path d="M10 44H102M10 66H102" stroke-width="2"/>' + ''.join(f'<path d="M108 {y}q18-9 36 0t36 0t36 0t36 0"/>' for y in (22, 38, 54, 70, 86)) + f'</g><rect x="8" y="45" width="96" height="20" fill="#F3EFE3"/><text x="56" y="60" text-anchor="middle" font-size="13.5" font-weight="800" fill="#1B2A4A">{t}</text></svg>'

items = season(2021, 'Spring'); rows = []
LAST = 't0528-2122'
for i, p in enumerate(items):
    n = len(b.plain(p.html))
    if p.id == LAST:
        final = f'<article class="post" id="{p.id}"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></article>'
        continue
    kind = 'letter' if n > 90 or p.kind == 'poem' else 'envelope'
    rows.append(f'<article class="post k-{p.kind} {kind} t{i % 3}" id="{p.id}">' + (stamp(i) + mark_(p, i) if kind == 'envelope' else '') + f'<p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></article>')
assert items[-1].id == LAST
page('2021-spring', '见信如晤 — Marginalia', bar(2021, 'Spring') + f"""
<main>
<section class="hero"><canvas class="city" role="img" aria-label="Hakodate from the mountain at dusk: the city lights, with the harbour on the left and the strait curving in on the right"></canvas><h1 lang="zh">见信如晤</h1></section>
<section class="posts">{"".join(rows)}</section>
<section class="post-last"><canvas class="city" data-night aria-hidden="true"></canvas><div class="sheet">{final}</div></section>
{turn('2021-spring')}
</main>""", 'family=Ma+Shan+Zheng&family=Noto+Serif+SC:wght@400;600&family=Noto+Serif+TC:wght@400;600&family=Bricolage+Grotesque:wght@400;600;800', 'i-mail')

# ─── 2021 autumn: the milk-tea shop on the island, and no fireworks ───
def isle(uid='is'):
    """The night shop, after Gulangyu: a red-brick house with an arched verandah, a banyan, round granite, Xiamen dark across the water."""
    rnd = random.Random(1117)
    far, x = 'M0 560', 0
    while x < 1600:
        w = rnd.randrange(16, 46); h = rnd.choice([18, 26, 34, 44, 58, 74]) + (34 if 560 < x < 900 and rnd.random() < .4 else 0); far += f'V{560-h}H{x+w}'; x += w
    far += 'V560H0Z M640 560V404H652V384H660V404H676V560Z M716 560V446H764V560Z M860 560V420Q872 408 884 420V560Z'
    twins = '<path d="M986 560C982 490 986 420 1012 376Q1023 372 1023 390V560ZM1033 560V416Q1034 398 1045 404C1066 444 1068 500 1064 560Z" fill="#0A1526"/><path d="M1012 376Q1023 372 1023 390V560M1033 560V416Q1034 398 1045 404" stroke="#22395A" stroke-width="2.5" fill="none"/>'
    glim = ''.join(f'<path d="M{975+rnd.uniform(-1,1)*(26+i*7):.0f} {590+i*13}h{rnd.uniform(26,96):.0f}" opacity="{max(.1,.75-i*.038):.2f}"/>' for i in range(16) for _ in range(2))
    waves = ''.join(f'<path d="M{rnd.uniform(-60,1500):.0f} {rnd.uniform(572,860):.0f}q30-6 60 0t60 0"/>' for _ in range(60))
    glass = lambda x, c, h: f'<path d="M{x} {746-h}h20l-3 {h}h-14z" fill="{c}"/>'
    bricks = ''.join(f'M1100 {y}H1480' + ''.join(f'M{x+(y//9%2)*13} {y}v9' for x in range(1104, 1478, 26)) for y in range(446, 826, 9))
    arch = lambda x, w, top, bot: f'M{x} {bot}V{top+w/2:.0f}A{w/2} {w/2} 0 0 1 {x+w} {top+w/2:.0f}V{bot}Z'
    up = [1122, 1242, 1362]
    leaves = ''.join(f'<circle cx="{1530+math.cos(a)*r*1.25:.0f}" cy="{452+math.sin(a)*r*.62:.0f}" r="{rnd.uniform(26,46):.0f}" fill="{rnd.choice(["#12261F", "#16302A", "#0F2020"])}"/>' for a, r in ((rnd.uniform(0, 6.28), rnd.uniform(10, 92)) for _ in range(46)))
    roots = ''.join(f'M{x:.0f} {rnd.uniform(470,500):.0f}q{rnd.uniform(-7,7):.0f} 60 {rnd.uniform(-4,4):.0f} {rnd.uniform(80,240):.0f}' for x in (rnd.uniform(1492, 1600) for _ in range(20)))
    rock = lambda x, y, w, h: f'<path d="M{x} {y}C{x-w*.02:.0f} {y-h*.7:.0f} {x+w*.24:.0f} {y-h} {x+w*.52:.0f} {y-h}C{x+w*.86:.0f} {y-h*.98:.0f} {x+w:.0f} {y-h*.55:.0f} {x+w} {y}Z" fill="#232C3B"/><path d="M{x+w*.4:.0f} {y-h*.94:.0f}C{x+w*.8:.0f} {y-h*1.02:.0f} {x+w*.97:.0f} {y-h*.6:.0f} {x+w*.99:.0f} {y-h*.1:.0f}C{x+w*.84:.0f} {y-h*.5:.0f} {x+w*.7:.0f} {y-h*.74:.0f} {x+w*.4:.0f} {y-h*.94:.0f}Z" fill="#5D5148"/><path d="M{x-12} {y+3}H{x+w+14}" stroke="#3A5273" stroke-width="3" stroke-linecap="round"/>'
    return (f'<svg class="isle" viewBox="0 0 1600 1000" preserveAspectRatio="xMaxYMax slice" role="img" aria-label="Night on Gulangyu: a red-brick house with an arched verandah and a milk-tea shop at street level, one lamp on, under a banyan; Xiamen dark across the water; no stars, no moon, no fireworks">'
            f'<path d="{far}" fill="#0B182C"/>{twins}<path d="M0 560H1600V1000H0Z" fill="#0D1C34"/><g stroke="#1E3556" stroke-width="3" fill="none" stroke-linecap="round">{waves}</g><g stroke="#FFC96B" stroke-width="4" stroke-linecap="round">{glim}</g>'
            f'{rock(664, 858, 128, 62)}{rock(770, 884, 176, 96)}{rock(604, 890, 86, 34)}'
            '<path d="M640 1000C760 900 900 872 1010 846C1130 812 1290 800 1600 792V1000Z" fill="#2B2A33"/><path d="M930 1000C1000 900 1080 842 1180 826C1330 806 1480 812 1600 806V1000Z" fill="#8A6236"/><path d="M1050 1000C1080 910 1130 856 1200 840C1320 826 1420 840 1500 1000Z" fill="#D69A4E"/>'
            f'<path d="M1540 830C1552 720 1530 640 1520 520L1566 510C1572 620 1580 720 1600 800V830Z" fill="#1D1A1A"/>{leaves}<path d="{roots}" stroke="#1F2A25" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
            # the house
            f'<path d="M1096 440H1484V836H1096Z" fill="#8F3F2B"/><path d="{bricks}" stroke="#6F2D20" stroke-width="1.6" fill="none"/>'
            f'<path d="{"".join(arch(x-7, 110, 465, 612) for x in up)}" fill="#D8BE95"/><path d="{"".join(arch(x, 96, 472, 612) for x in up)}" fill="#1B1518"/>'
            + ''.join(f'<path d="M{x+28} 520h18v72h-18zM{x+50} 520h18v72h-18z" fill="#2C4A40"/><path d="M{x+44} 459h8l4 20h-16z" fill="#F0DCB6"/>' for x in up) +
            '<path d="M1110 590H1470V597H1110ZM1110 612H1470V620H1110Z" fill="#D8BE95"/>' + ''.join(f'<path d="M{x} 597h8q4 8 0 15h-8q-4-7 0-15z" fill="#C9AE88"/>' for x in range(1116, 1466, 16)) +
            '<path d="M1086 622H1494V640H1086Z" fill="#E3CBA2"/><path d="M1086 640H1494V645H1086Z" fill="#5A2318"/><path d="M1084 430H1496V448H1084Z" fill="#E3CBA2"/><path d="M1096 448H1484V453H1096Z" fill="#5A2318"/>'
            '<path d="M1104 430V414H1226Q1236 402 1290 400Q1344 402 1354 414H1476V430Z" fill="#C9AE88"/><circle cx="1290" cy="417" r="8" fill="#8F3F2B"/><path d="M1096 453H1108V836H1096ZM1472 453H1484V836H1472Z" fill="#D8BE95"/>'
            '<path d="M1124 664H1354V780H1124Z" fill="#FFD98A"/><path d="M1124 664H1354V694L1124 730Z" fill="#FFE9B4"/><path d="M1124 746H1354V751H1124Z" fill="#8A5230"/>'
            + glass(1138, '#6B3F28', 34) + glass(1170, '#B9572F', 44) + glass(1202, '#FFF6E2', 30) + glass(1234, '#3F5B49', 46) + glass(1266, '#C98645', 38) + glass(1298, '#7A3324', 42) + glass(1328, '#FFF6E2', 32) +
            '<path d="M1112 780H1366V800H1112Z" fill="#C98645"/>'
            f'<path d="{arch(1378, 84, 656, 836)}" fill="#E3CBA2"/><path d="{arch(1386, 68, 664, 836)}" fill="#2E1A12"/><path d="M1394 722H1446V778H1394Z" fill="#FFC96B"/><circle cx="1442" cy="796" r="4.5" fill="#C98645"/>'
            + ''.join(f'<path d="M{1112+i*42.5} 646h42.5l-6 38q-15 11-30 0z" fill="{"#FFF1D2" if i % 2 else "#C98645"}"/>' for i in range(6)) +
            '<path d="M1096 664H1080V676" stroke="#2A1710" stroke-width="5" fill="none"/><circle cx="1080" cy="690" r="34" fill="#FFD98A" opacity=".28"/><circle cx="1080" cy="690" r="15" fill="#FFF1C2"/>'
            '<path d="M1000 846V812M1050 838V806M992 808H1058M1018 860V832M990 868V788" stroke="#1C1210" stroke-width="7" stroke-linecap="round" fill="none"/></svg>')

def bottle(x, full, uid):
    """Shoulders, neck, and what is left in it."""
    shape = 'M34 0H58V58C58 78 82 84 82 116V286Q82 300 68 300H24Q10 300 10 286V116C10 84 34 78 34 58Z'
    return f'<g transform="translate({x} 300)"><clipPath id="{uid}"><path d="{shape}"/></clipPath><path d="{shape}" fill="#1C3550"/><g clip-path="url(#{uid})"><rect class="fill" style="--full:{full}" x="0" y="70" width="92" height="230" fill="#C9822F"/><path d="M22 0V300" stroke="#fff" stroke-width="7" opacity=".22"/></g><path d="M18 156H74V232H18Z" fill="#FFF1D2"/><path d="M28 176H64M28 192H64M28 208H50" stroke="#C98645" stroke-width="5"/><path d="M31-10H61V12H31Z" fill="#FFE3A6"/></g>'

GLASS = '''<svg class="russian" viewBox="0 0 260 300" aria-hidden="true"><path d="M30 24H230L212 270Q210 284 196 284H64Q50 284 48 270Z" fill="#2B4566"/><path d="M40 92H220L208 262Q206 272 196 272H64Q54 272 52 262Z" fill="#3B2015"/><path d="M40 92H220L217 134C196 152 190 128 172 146C158 162 166 196 150 206C138 212 142 176 126 160C112 148 104 186 90 184C76 180 88 148 70 140C60 136 50 146 43 134Z" fill="#FFF4DC"/><path d="M92 74L138 60L158 100L112 114ZM150 82L190 72L204 108L166 120Z" fill="#DCE9F2" opacity=".85"/><path d="M46 40L62 262" stroke="#fff" stroke-width="7" opacity=".35" stroke-linecap="round"/></svg>'''

items = season(2021, 'Autumn'); rows = []
SONG = 't1117-1040'
for what, p in months(items):
    if what == 'month':
        rows.append(f'<h2 class="mon" id="m{p}">{ {9: "September", 10: "October", 11: "November"}[p] }</h2>')
        continue
    n = len(b.plain(p.html))
    if p.id == SONG:
        rows.append(f'<article class="post song" id="{p.id}">{GLASS}<div><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></div></article>')
        continue
    rows.append(f'<article class="post k-{p.kind} {"short" if n < 48 else ""}" id="{p.id}"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></article>')
song = next(p for p in items if p.id == SONG)
LAST_LINE = re.search(r'晚上遛到海邊.*?沒有煙火的世紀末。', song.html, re.S)[0]
SHELF = f'<svg viewBox="0 0 340 640" class="shelf" aria-hidden="true"><path d="M170 0V84" stroke="#C98645" stroke-width="4"/><path d="M112 146Q116 86 170 84Q224 86 228 146Z" fill="#C98645"/><path d="M140 146a30 24 0 0 0 60 0Z" fill="#FFF1C2"/><path d="M112 146H228L330 604H10Z" fill="#FFC96B" opacity=".13"/>{bottle(26, 1, "b1")}{bottle(124, .5, "b2")}{bottle(222, 0, "b3")}<path d="M0 602H340V614H0Z" fill="#C98645"/></svg>'
page('2021-autumn', '世纪末烟火 — Marginalia', bar(2021, 'Autumn') + f"""
<main>
<section class="hero">{isle()}<canvas class="sky" aria-hidden="true"></canvas><h1 lang="zh">世纪末<br>烟火</h1></section>
<blockquote class="epi" lang="zh-Hant"><p>{LAST_LINE}</p><a href="#{SONG}">17 Nov 2021</a></blockquote>
<div class="bench"><section class="posts">{"".join(rows)}</section><aside>{SHELF}</aside></div>
{turn('2021-autumn')}
</main>""", 'family=Zhi+Mang+Xing&family=Noto+Sans+SC:wght@400;500;700&family=Noto+Sans+TC:wght@400;500;700&family=Bricolage+Grotesque:wght@400;600;800', 'i-isle')

# ─── 2022 summer: four plastic cars, and the four that went back ───
PAINT = {'red': ('#E3262E', '#A3121C', '#FF8A86'), 'orange': ('#F58A1F', '#B95C0B', '#FFC98A'), 'blue': ('#1D5FD1', '#103A86', '#86B4FF'), 'white': ('#FBFAF6', '#C4C9D0', '#FFFFFF')}
CAR = 'M8 100V76Q8 68 17 67L62 65L88 34Q92 30 99 30H170Q177 30 182 35L212 65L286 70Q296 71 296 80V102Q296 112 286 112H18Q8 112 8 100Z'
def car(c, cls=''):
    a, d, l = PAINT[c]
    wheel = lambda x: f'<g transform="translate({x} 114)"><circle r="27" fill="#17181B"/><g class="wheel"><circle r="15" fill="{a if c != "white" else "#E3262E"}"/><path d="M0-15V15M-13-7.5L13 7.5M-13 7.5L13-7.5" stroke="{d if c != "white" else "#A3121C"}" stroke-width="4"/></g><circle r="4.5" fill="#fff"/></g>'
    return (f'<svg class="car {cls}" viewBox="0 0 304 146" aria-hidden="true"><path d="{CAR}" fill="{a}"/><path d="M8 94H296V102Q296 112 286 112H18Q8 112 8 102Z" fill="{d}"/><path d="M96 40H130V65H75ZM138 40H171L196 65H138Z" fill="{d}"/><path d="M92 57L102 47M149 57V48H161" stroke="{l}" stroke-width="5" stroke-linecap="round" fill="none"/>'
            f'<path d="M24 76H62M218 77H270" stroke="{l}" stroke-width="6" stroke-linecap="round" fill="none"/><path d="M134 68V106M78 68V84" stroke="{d}" stroke-width="3"/><path d="M142 78H156M84 78H98" stroke="{d}" stroke-width="5" stroke-linecap="round"/><rect x="283" y="75" width="13" height="13" rx="2" fill="#FFF3B8"/><path d="M8 76H16V89H8Z" fill="{d}"/><path d="M280 94H302V103H280ZM2 94H24V103H2Z" fill="#17181B"/>{wheel(74)}{wheel(230)}</svg>')
def gone(cls=''):
    return f'<svg class="car gone {cls}" viewBox="0 0 304 146" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="3.5" stroke-dasharray="11 9" stroke-linecap="round"><path d="{CAR}"/><circle cx="74" cy="114" r="27"/><circle cx="230" cy="114" r="27"/></g></svg>'
LANES = [('红', 'red', 'white'), ('橙', 'orange', 'blue'), ('蓝', 'blue', 'orange'), ('白', 'white', 'red')]

items = season(2022, 'Summer'); rows, band = [], ''
CARS = 't0818-2333'
for what, p in months(items):
    if what == 'month':
        rows.append(('</section>' if rows else '') + f'<section class="band m{p}" id="m{p}"><h2 class="mon">{ {6: "June", 7: "July", 8: "August"}[p] }</h2>')
        continue
    if p is items[-1]:
        last = f'<section class="band end"><article class="post" id="{p.id}"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></article></section>'
        continue
    n = len(b.plain(p.html)); extra = ''
    if p.id == CARS:
        extra = '<div class="four">' + ''.join(car(c) for _, c, _ in LANES) + ''.join(gone() for _ in LANES) + '</div>'
    rows.append(f'<article class="post k-{p.kind} {"cars" if extra else "short" if n < 60 else "long" if n > 230 else ""}" id="{p.id}">{extra}<div><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></div></article>')
KEEP = re.search(r'關關去年兒童節.*?明晃晃的私心。', next(p for p in items if p.id == CARS).html, re.S)[0]
page('2022-summer', '红橙蓝白 — Marginalia', bar(2022, 'Summer') + f"""
<main>
<section class="hero"><h1 class="lanes" lang="zh">{"".join(f'<span class="lane on-{g}"><b class="is-{c}">{z}</b><button class="go" aria-label="The {c} car: pull it back and let go">{car(c)}</button>{gone()}</span>' for z, c, g in LANES)}</h1></section>
<blockquote class="epi" lang="zh-Hant"><p>{KEEP}</p><a href="#{CARS}">18 Aug 2022</a></blockquote>
{"".join(rows)}</section>{last}
{turn('2022-summer')}
</main>""", 'family=ZCOOL+KuaiLe&family=Noto+Sans+SC:wght@400;500;700;900&family=Noto+Sans+TC:wght@400;500;700;900&family=Bricolage+Grotesque:wght@400;600;800', 'i-cars')

# ─── 2023 winter: cabbages under the snow ───
def cabbage(seed, cls=''):
    rnd = random.Random(seed); out = ''
    def leaf(cx, tilt, w, h, fill, rib):
        pts = []; n = 26
        for i in range(n + 1):
            t = i / n; a = math.pi * (1 - t); r = 1 + (.055 if i % 2 else -.03) + rnd.uniform(-.025, .025)
            k = math.sin(a); wide = w * (.62 + .38 * k)
            pts.append((cx + math.cos(a) * wide * r, -h * .42 - k * h * .58 * r))
        edge = f'M{cx-w*.34:.0f} 0Q{cx-w*.66:.0f} {-h*.2:.0f} {pts[0][0]:.0f} {pts[0][1]:.0f}' + ''.join(f'Q{(p[0]+q[0])/2+rnd.uniform(-4,4):.0f} {(p[1]+q[1])/2-5:.0f} {q[0]:.0f} {q[1]:.0f}' for p, q in zip(pts, pts[1:]))
        body = edge + f'Q{cx+w*.66:.0f} {-h*.2:.0f} {cx+w*.34:.0f} 0Z'
        veins = ''.join(f'M{cx:.0f} {-h*(.3+j*.13):.0f}Q{cx+s*w*.34:.0f} {-h*(.42+j*.13):.0f} {cx+s*w*(.74-j*.1):.0f} {-h*(.5+j*.12):.0f}' for j in range(4) for s in (-1, 1))
        frost = ''.join(f'M{x:.0f} {y:.0f}l{(x-cx)*.05+rnd.uniform(-3,3):.0f} {-rnd.uniform(4,11):.0f}' for x, y in pts for _ in range(2))
        return f'<g transform="rotate({tilt})"><path d="{body}" fill="{fill}"/><path d="{veins}" stroke="{rib}" stroke-width="3" fill="none" stroke-linecap="round" opacity=".75"/><path d="M{cx-w*.3:.0f} 0Q{cx-w*.16:.0f} {-h*.4:.0f} {cx:.0f} {-h*.8:.0f}Q{cx+w*.16:.0f} {-h*.4:.0f} {cx+w*.3:.0f} 0Z" fill="{rib}"/><path d="{edge}" fill="none" stroke="#F7FBFB" stroke-width="5" stroke-linejoin="round"/><path d="{frost}" stroke="#fff" stroke-width="2.5" stroke-linecap="round"/></g>'
    out += leaf(0, -24, 66, 214, '#6F9460', '#CFDDC0') + leaf(0, 23, 66, 208, '#789C66', '#CFDDC0') + leaf(0, -11, 70, 240, '#8FB076', '#DFE8D0') + leaf(0, 12, 68, 234, '#9ABA7E', '#E6EDD8') + leaf(0, rnd.uniform(-3, 3), 62, 206, '#B9D097', '#F4F6EA')
    return f'<svg class="cabbage {cls}" viewBox="-150 -262 300 266" aria-hidden="true">{out}</svg>'
def rowof(seed, n, cls):
    rnd = random.Random(seed)
    return f'<div class="patch {cls}">' + ''.join(f'<i style="--r:{rnd.uniform(-9, 9):.0f}deg;--y:{rnd.uniform(-6, 10):.0f}%">{cabbage(seed * 10 + k)}</i>' for k in range(n)) + '</div>'
def larch(x, y, h, seed):
    """A bare larch, thin and open, with rime on every twig."""
    rnd = random.Random(seed); br = tw = ''; lean = rnd.uniform(-.02, .02) * h
    n = int(h / 6)
    for i in range(n):
        if rnd.random() < .12: continue
        t = i / n; s = -1 if i % 2 else 1; yy = y - h * (.2 + .77 * t); cx = x + lean * (.2 + .77 * t)
        l = (h * .17 * (1 - t) ** .75 + 4) * rnd.uniform(.5, 1.15); up = l * rnd.uniform(.02, .34)
        br += f'M{cx:.0f} {yy:.0f}q{s*l*.55:.0f} {up*.5:.0f} {s*l:.0f} {-up*.6:.0f}'
        for k in (.35, .6, .82):
            tw += f'M{cx+s*l*k:.0f} {yy+up*.12:.0f}l{s*rnd.uniform(1, 5):.0f} {rnd.uniform(.04, .1)*h**.8+3:.0f}'
    return (f'<path d="M{x-h*.012-1:.1f} {y}L{x+lean:.1f} {y-h}L{x+h*.012+1:.1f} {y}Z" fill="#5F6F77"/><path d="{br}" stroke="#7F919A" stroke-width="{h*.006+1.4:.1f}" fill="none" stroke-linecap="round"/>'
            f'<path d="{br}" stroke="#fff" stroke-width="{h*.007+1:.1f}" fill="none" stroke-linecap="round" transform="translate(0 -1.8)"/><path d="{tw}" stroke="#fff" stroke-width="{h*.006+1:.1f}" stroke-linecap="round" opacity=".9"/>')
def rink():
    """The open-air rink every northern town has: boards, flags, people going round, a child on an ice sledge."""
    cx, cy, rx, ry = 1230, 752, 330, 38
    def body(c, hat, pose):
        legs = ('M1-24L-6-12L-3 0M1-24L13-14L25-13', 'M0-24L-3-12L-1 0M0-24L7-13L12-3')[pose]
        arms = ('M-3-39L-15-33L-22-37M0-39L11-37L19-43', 'M-3-38L-12-30L-17-34M1-38L9-30L15-28')[pose]
        return (f'<path d="{legs}" stroke="#34424A" stroke-width="4.6"/><path d="M-9 1H4{("M20-9L30-15", "M7-1H18")[pose]}" stroke="#74868F" stroke-width="2"/><path d="{arms}" stroke="{c}" stroke-width="4.6"/>'
                f'<path d="M-6-42Q0-46 5-41L7-20H-5Z" fill="{c}" stroke="{c}" stroke-width="2"/><circle cx="-4" cy="-50" r="5.6" fill="#F1D3BE"/><path d="M-10-51Q-9-59-3-59T3-50Z" fill="{hat}"/><circle cx="-3" cy="-60" r="2.3" fill="#fff"/><path d="M-7-44H4M3-43L13-40" stroke="{hat}" stroke-width="3.4"/>')
    sled = '<path d="M-15-6H15M-13 0H15M-11-6V0M11-6V0" stroke="#7B5745" stroke-width="3.4"/><path d="M-3-18L-13-9H-17" stroke="#34424A" stroke-width="5"/><path d="M-6-34Q0-38 5-33L6-8H-5Z" fill="#F0B429" stroke="#F0B429" stroke-width="2"/><path d="M-2-29L-11-22M-11-24L-19-2" stroke="#F0B429" stroke-width="4"/><path d="M-11-26L-20-1" stroke="#34424A" stroke-width="2"/><circle cx="-2" cy="-41" r="5.4" fill="#F1D3BE"/><path d="M-8-42Q-7-50-1-50T5-41Z" fill="#D7362B"/><circle cx="-1" cy="-51" r="2.3" fill="#fff"/>'
    who = [(.5, .86, 1, body('#D7362B', '#F0B429', 0)), (1.35, .6, .8, body('#2F62B8', '#D7362B', 1)), (2.3, .84, 1.12, body('#2E7D5B', '#EDE4D0', 0)), (3.5, .8, .92, body('#7A4C93', '#F0B429', 1)), (4.4, .62, 1.05, body('#E07A2F', '#2F62B8', 0)), (5.5, .88, .86, body('#34424A', '#D7362B', 1)), (1.95, .3, .34, sled)]
    def put(a, r, v, art):
        x, y, k = cx + math.cos(a) * rx * r, cy + math.sin(a) * ry * r, .86 + .2 * math.sin(a) * r
        return y, f'<g class="sk" data-a="{a}" data-r="{r}" data-v="{v}" transform="translate({x:.0f} {y:.0f}) scale({k if math.sin(a) > 0 else -k:.2f} {k:.2f})" fill="none" stroke-linecap="round" stroke-linejoin="round">{art}</g>'
    folk = ''.join(g for _, g in sorted(put(*w) for w in who))
    arc = lambda up, d: f'M{cx-rx} {cy+d}A{rx} {ry} 0 0 {1 if up else 0} {cx+rx} {cy+d}'
    posts = lambda s: ''.join(f'M{cx+math.cos(t)*rx:.0f} {cy+s*math.sin(t)*ry:.0f}v-16' for t in (math.pi * i / 14 for i in range(15)))
    poles = [(930, 737), (1130, 716), (1330, 716), (1530, 737)]; flags = ''; tops = [(x, y - 74) for x, y in poles]
    for n, ((x1, y1), (x2, y2)) in enumerate(zip(tops, tops[1:])):
        flags += f'<path d="M{x1} {y1}Q{(x1+x2)/2} {(y1+y2)/2+34} {x2} {y2}" stroke="#5F6F77" stroke-width="1.8" fill="none"/>'
        for i in range(1, 11):
            t = i / 11; x = (1-t)**2*x1 + 2*t*(1-t)*(x1+x2)/2 + t*t*x2; y = (1-t)**2*y1 + 2*t*(1-t)*((y1+y2)/2+34) + t*t*y2
            flags += f'<path d="M{x-6:.0f} {y:.0f}h12l-6 13z" fill="{["#D7362B", "#F0B429", "#2F62B8", "#2E7D5B"][(i + n) % 4]}"/>'
    return (f'<g class="rink" data-o="{cx} {cy} {rx} {ry}"><path d="M0 716C300 694 560 706 800 704S1300 682 1600 694V1000H0Z" fill="#EEF3F4"/><ellipse cx="{cx}" cy="{cy+4}" rx="{rx+22}" ry="{ry+13}" fill="#fff"/><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#BFD8E2"/><ellipse cx="{cx-20}" cy="{cy-5}" rx="{rx*.8:.0f}" ry="{ry*.66:.0f}" fill="#D3E6ED"/>'
            '<path d="M1010 752q90 26 220 24M1070 738q120-18 260-10M1290 770q90-4 150-20M1120 758q80 10 170 2" stroke="#fff" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
            '<path d="' + ''.join(f'M{x} {y}V{y-76}' for x, y in poles) + f'" stroke="#5F6F77" stroke-width="4" stroke-linecap="round"/>{flags}'
            f'<path d="{posts(-1)}" stroke="#8FA3AC" stroke-width="3"/><path d="{arc(True, -14)}" stroke="#D7362B" stroke-width="6" fill="none"/><path d="{arc(True, -7)}" stroke="#fff" stroke-width="7" fill="none"/>'
            '<path d="M1186 676H1274V706H1186Z" fill="#D7362B"/><path d="M1190 676V662M1270 676V662" stroke="#5F6F77" stroke-width="2"/><text x="1230" y="699" text-anchor="middle" font-family="\'Noto Serif SC\', serif" font-weight="900" font-size="23" letter-spacing="5" fill="#fff" lang="zh">冰场</text>'
            f'<g class="folk">{folk}</g><path d="{posts(1)}" stroke="#8FA3AC" stroke-width="3"/><path d="{arc(False, -14)}" stroke="#D7362B" stroke-width="6" fill="none"/><path d="{arc(False, -5)}" stroke="#fff" stroke-width="11" fill="none"/><path d="{arc(False, 1)}" stroke="#A9BCC5" stroke-width="2" fill="none"/></g>')
def genhe():
    """After Genhe: low hills of larch under rime, and the river that steams because it never freezes."""
    rnd = random.Random(114)
    ridge = lambda x, y, a, p: y - a * math.sin(x / 1600 * math.pi * 1.35 + p) - a * .25 * math.sin(x / 190 + p)
    hill = lambda y, a, p, c: f'<path d="M0 640' + ''.join(f'L{x} {ridge(x, y, a, p):.0f}' for x in range(0, 1601, 40)) + f'L1600 640Z" fill="{c}"/>'
    wood = lambda y, a, p, h, c, w: '<path d="' + ''.join(f'M{x} {ridge(x, y, a, p)+12:.0f}v{-rnd.uniform(.55, 1)*h:.0f}' for x in range(0, 1601, w)) + f'" stroke="{c}" stroke-width="{w*.62:.1f}" stroke-linecap="round"/>'
    near = [(1118, 604, 150), (1068, 600, 112), (1392, 606, 214), (1446, 610, 290), (1508, 606, 240), (1562, 612, 330), (1596, 604, 220), (1022, 598, 84), (1418, 604, 170), (1478, 602, 200), (1534, 606, 260)]
    logs = ''.join(f'M1176 {y}H1348' for y in range(534, 606, 9))
    win = lambda x, y: f'<path d="M{x} {y}h22v26h-22z" fill="#FFD98A"/><path d="M{x+11} {y}v26M{x} {y+12}h22" stroke="#6B4A38" stroke-width="2.5"/>'
    return ('<svg class="genhe" viewBox="0 0 1600 1000" preserveAspectRatio="xMaxYMax slice" role="img" aria-label="Genhe in winter: low hills of rimed larch, an inn on the bank with the Empire State Building in its window, a river steaming because it never freezes, and an ice rink with flags and people going round">'
            + hill(486, 34, .3, '#CBD7DC') + wood(486, 34, .3, 30, '#D9E3E7', 8) + hill(536, 26, 1.7, '#B7C6CD') + wood(536, 26, 1.7, 46, '#E3EBEE', 9) + wood(552, 24, 1.7, 40, '#F2F6F7', 11) +
            '<path d="M0 576C300 560 700 592 1000 584S1400 600 1600 590V1000H0Z" fill="#F1F5F6"/>'
            + ''.join(larch(*t, i) for i, t in enumerate(near[:2])) +
            # the inn on the bank
            f'<path d="M1322 500V462H1338V506Z" fill="#7B5A49"/><path class="smoke" d="M1330 456C1322 436 1344 424 1334 402S1352 372 1342 350" stroke="#fff" stroke-width="13" fill="none" stroke-linecap="round" opacity=".75"/><path d="M1176 530H1348V606H1176Z" fill="#8A6350"/><path d="{logs}" stroke="#6B4A38" stroke-width="2"/><path d="M1222 606V502L1262 466L1302 502V606Z" fill="#7B5745"/>'
            '<path d="M1238 596V520Q1238 498 1262 498T1286 520V596Z" fill="#FFD98A"/><path d="M1246 596V562H1250V546H1254V532H1258V522L1261 517V503H1263V517L1266 522V532H1270V546H1274V562H1278V596Z" fill="#6B4A38"/>'
            + win(1188, 552) + win(1314, 552) + '<path d="M1162 536Q1170 512 1190 508L1226 506L1262 462L1298 506L1336 508Q1356 512 1362 536Q1330 528 1304 530L1262 484L1220 530Q1190 528 1162 536Z" fill="#fff"/><path d="M1162 606Q1260 594 1364 606Z" fill="#fff"/>'
            + ''.join(larch(*t, i + 5) for i, t in enumerate(near[2:])) +
            '<path d="M0 640C260 606 520 612 800 626S1300 606 1600 618V720H0Z" fill="#FBFDFD"/><path d="M0 664C240 630 520 632 800 644S1290 622 1600 634V690C1300 676 1060 700 800 700S300 690 0 716Z" fill="#7F99A5"/><path d="M0 676C240 646 520 648 800 658S1290 636 1600 646V666C1300 654 1060 676 800 676S300 668 0 694Z" fill="#69858F"/>'
            '<path d="M120 668q70-12 150-10M420 664h110M690 668q80 6 170 2M980 662q80-8 150-8M1250 650h120M1440 654h90" stroke="#C6D6DC" stroke-width="3" fill="none" stroke-linecap="round"/>' + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.2:.0f}" fill="#F7FBFC"/><ellipse cx="{x}" cy="{y}" rx="{r*.7:.0f}" ry="{r*.12:.0f}" fill="#E1EAEE"/>' for x, y, r in ((330, 672, 40), (610, 674, 24), (905, 680, 46), (1180, 668, 30), (1410, 664, 40), (1530, 668, 20))) + rink() + '</svg>'
            '<div class="steam" aria-hidden="true">' + ''.join(f'<i style="left:{rnd.uniform(-6, 98):.0f}%;--w:{rnd.uniform(16, 34):.0f}svh;--d:{-rnd.uniform(0, 14):.1f}s;--l:{rnd.uniform(10, 17):.1f}s"></i>' for _ in range(16)) + '</div>')

SKATER = '<svg class="skater" viewBox="0 0 96 74" aria-hidden="true"><g stroke="#3B4A50" stroke-width="4.2" fill="none" stroke-linecap="round" stroke-linejoin="round"><circle cx="20" cy="15" r="5.5" fill="#3B4A50" stroke="none"/><path d="M27 22L46 34" stroke-width="7"/><path d="M46 34L37 48L42 64M46 34L66 38L86 30M29 24L14 33L5 29M31 24L45 18L56 12"/><path d="M42 32L58 44L40 43Z" fill="#3B4A50" stroke-width="2"/><path d="M30 67H49M80 25L92 34" stroke-width="2.2"/></g><path d="M50 68.5H96" stroke="#fff" stroke-width="2"/></svg>'

items = season(2023, 'Winter'); rows = []
NORTH = 't0114-1637'
for what, p in months(items):
    if what == 'month':
        rows.append(f'<h2 class="mon" id="m{p}">{ {12: "December", 1: "January", 2: "February"}[p] }</h2>')
        continue
    n = len(b.plain(p.html))
    rows.append(f'<article class="post k-{p.kind} {"north" if p.id == NORTH else "short" if n < 48 else ""}" id="{p.id}"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></article>')
SNOW = re.search(r'河岸旅馆.*?冬日的白。', next(p for p in items if p.id == NORTH).html, re.S)[0]
page('2023-winter', '北方一片苍茫 — Marginalia', '<canvas class="flakes" aria-hidden="true"></canvas>' + bar(2023, 'Winter') + f"""
<main>
<section class="hero">{genhe()}<h1 lang="zh">北方<br>一片苍茫</h1>{SKATER}<div class="field">{rowof(1, 13, "p1")}{rowof(2, 10, "p2")}{rowof(3, 8, "p3")}<canvas class="cover-snow" role="img" aria-label="A field of frosted cabbages under snow. Brush the snow away and it slowly comes back."></canvas></div></section>
<blockquote class="epi" lang="zh"><p>{SNOW}</p><a href="#{NORTH}">14 Jan 2023</a></blockquote>
<section class="posts">{"".join(rows)}</section>
{turn('2023-winter')}
</main>""", 'family=Noto+Serif+SC:wght@200;400;600;900&family=Noto+Serif+TC:wght@200;400;600&family=Bricolage+Grotesque:wght@400;600;800', 'i-north')

def cover(i):
    y, s, slug, t, bg, ink, acc = i
    n = len(season(y, s))
    if slug == '2023-spring':
        pic = f'<div class="c-bag">{watch("still")}</div><b class="c-hand" lang="zh">{t}</b>'
    elif slug == '2025-autumn':
        pic = f'<img src="moon.jpg" alt=""><svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMax slice" aria-hidden="true">{pile(300, 400, 36, 3, .22, .4, .12)}{leaf(222, 92, .34, 28, 0)}{leaf(118, 262, .26, 200, 2)}{leaf(250, 226, .22, 120, 1)}</svg><b class="c-vert" lang="zh">{t}</b>'
    elif slug == '2024-autumn':
        pic = f'<i class="c-sheet"></i><b class="c-round" lang="zh">{t}</b>'
    elif slug == '2021-winter':
        pic = f'<div class="c-basket">{basket().replace("bk", "bkc")}</div><div class="c-slip" lang="zh"><b>{t}</b><i></i></div>'
    elif slug == '2024-winter':
        pic = f'<img src="/gallery/marginalia/2023/2023-04-07_0542_1.jpg" alt=""><b class="c-day" lang="zh">{t}</b>'
    elif slug == '2025-spring':
        pic = f'{small_maze()}<b class="c-pencil" lang="zh">忘记了<br>怎么走</b>'
    elif slug == '2024-spring':
        pic = f'<div class="c-temple">{temple()}</div><b class="c-carved" lang="zh">{t}</b>'
    elif slug == '2024-summer':
        pic = f'<div class="c-hills">{ridges(1400)}</div><div class="c-sign"><b lang="zh">{t}</b>{ARROW}</div>'
    elif slug == '2025-winter':
        pic = f'<canvas data-lilies data-from=".13" aria-hidden="true"></canvas><b class="c-lily" lang="zh">{t}</b>'
    elif slug == '2021-autumn':
        pic = f'<div class="c-isle">{isle("isc")}</div><b class="c-fire" lang="zh">世纪末<br>烟火</b>'
    elif slug == '2022-summer':
        pic = '<div class="c-lanes" lang="zh">' + ''.join(f'<span class="on-{g}"><b class="is-{c}">{z}</b>{car(c)}</span>' for z, c, g in LANES) + '</div>'
    elif slug == '2023-winter':
        drift = '<svg viewBox="0 0 300 200"><path d="M0 150Q50 128 110 142T220 136T300 146V200H0Z" fill="#fff"/></svg>'
        pic = f'<div class="c-field">{genhe().split("<div")[0]}{drift}</div><b class="c-vast" lang="zh">北方<br>一片苍茫</b>'
    elif slug == '2026-winter':
        pic = f'<b class="c-loud" lang="zh">猫一直响</b><div class="c-cat">{cat()}</div>'
    elif slug == '2023-autumn':
        pic = f'<div class="c-roof">{roof("rfc")}</div><div class="c-gull">{gull()}</div><b class="c-paint" lang="zh">挂机的<br>海鸥</b>'
    elif slug == '2021-spring':
        pic = f'<canvas class="city" aria-hidden="true"></canvas><b class="c-letter" lang="zh">{t}</b>{stamp(2).replace("sm2", "smc")}'
    elif slug == '2022-spring':
        pic = f'<b class="c-pup" lang="zh">国际<br>小狗日</b>{dog()}'
    elif slug == '2021-summer':
        rd = random.Random(81)
        wet = ''.join(f'M{x:.0f} {y:.0f}l{-l*.13:.1f} {l:.0f}' for x, y, l in ((rd.uniform(0, 330), rd.uniform(-20, 400), rd.uniform(12, 34)) for _ in range(150)))
        pic = f'<div class="c-dance">{dancers("cd")}<svg class="c-wet" viewBox="0 0 300 400" preserveAspectRatio="none"><path d="{wet}" stroke="#D3E0E8" stroke-width=".9" opacity=".42" fill="none"/></svg></div><b class="c-rainy" lang="zh">下雨了，<br>该跳<i>tango</i>了</b>'
    elif slug == '2023-summer':
        pic = f'<div class="c-cups">{pyramid([KEYS[2:3], KEYS[1:2] + KEYS[5:6]], False)}</div><b class="c-marker" lang="zh">{t}</b>'
    else:
        k = (y * 4 + 'WinterSpringSummerAutumn'.index(s)) % 3
        pic = f'<b class="c-type p{k}" lang="zh" style="--l:{len(t)}">{t}</b>'
    head = f'<span class="c-mast">Marginalia</span><span class="c-date">{s} {y}</span>'
    foot = f'<span class="c-n">{n} pieces</span>'
    first = season(y, s)[0]
    tag = 'a'
    href = f' href="/marginalia/{slug}/"' if slug else f' href="/marginalia/{first.date.year}/#{first.id}"'
    return f'<li class="slot"><{tag} class="cover {"c-" + slug if slug else "todo"}"{href} style="--bg:{bg};--ink:{ink};--acc:{acc}">{head}{pic}{foot}</{tag}>{"" if slug else "<small>not drawn yet</small>"}</li>'

shelves = ''
for y in range(2026, 2020, -1):
    li = ''.join(cover(i) for i in ISSUES if i[0] == y)
    if y == 2026:
        li += '<li class="slot open"><div class="cover">Spring<br>still being gathered</div></li><li class="slot open"><div class="cover">Summer<br>still being gathered</div></li>'
    shelves += f'<section class="shelf"><h2>{y}</h2><ol>{li}</ol></section>'
loose = f'<p class="loose"><a href="/marginalia/{undated[0].slug}/"><span>Undated, {undated[0].when}</span><b lang="zh">{undated[0].title}</b></a></p>'
page('index', 'Marginalia — Annemi Li', f'''<main><header class="top"><h1>Marginalia</h1><p class="word" lang="zh"><span>写下的每个字都是我的个人历史，我的碑铭。</span><span>在我的身后，所有人都逐渐忘记我，</span><span>但只要还有人读到我的文字，就是在与我相识。</span></p><a href="/">annemi.studio</a></header>{shelves}{loose}<p class="rest"><a href="/marginalia/all/">Everything, by kind and by year</a><a href="/marginalia/feed.xml">RSS</a></p></main>''',
     'family=Bricolage+Grotesque:wght@400;600;800&family=Long+Cang&family=Zhi+Mang+Xing&family=Liu+Jian+Mao+Cao&family=ZCOOL+KuaiLe&family=ZCOOL+QingKe+HuangYou&family=Ma+Shan+Zheng&family=Playfair+Display:ital,wght@1,900&family=ZCOOL+XiaoWei&family=Noto+Sans+SC:wght@900&family=Noto+Serif+SC:wght@200;400;600;900', 'i-wall')
print(f'封面墙：{len(DRAWN)} 季')

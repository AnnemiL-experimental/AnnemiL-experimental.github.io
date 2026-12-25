#!/usr/bin/env python3
"""ANNEMI — Marginalia
Turns the Markdown files in _writing/ into the pages under marginalia/.
Old posts moved in from elsewhere (Weibo, WeChat Moments…) go in bulk, many to a file, in _writing/old/:
they live on the page of their year and get no page, number or RSS item of their own.
Nothing to install: Python's standard library only. How to write a post: _writing/README.md

    python3 _writing/build.py            publish: _writing/*.md          → marginalia/
    python3 _writing/build.py --drafts   preview: those + drafts/*.md    → _preview/ (never committed)
"""
import datetime as dt
import hashlib
import html
import math
import random
import re
import subprocess
import sys
from email.utils import format_datetime
from pathlib import Path
from urllib.parse import quote

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SITE = 'https://annemi.studio'
MARK = '<meta name="generator" content="_writing/build.py">'

KINDS = {  # key: (中文, English, other names accepted in `kind:`)
    'essay':   ('长文', 'Essay',   ['long', '文章']),
    'poem':    ('诗',   'Poem',    ['诗歌', 'poetry']),
    'thought': ('碎念', 'Thought', ['thoughts', '碎片', '短句']),
    'travel':  ('游记', 'Travel',  ['travels', '旅行']),
    'note':    ('随笔', 'Note',    ['notes', '日记', '笔记']),
}
KEYS = {'title', 'date', 'kind', 'summary', 'cover', 'place', 'vertical', 'lang', 'slug', 'when'}
FRONT = 24  # how many posts the front page lays out; everything is on the page of its year
MONTHS = 'JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC'.split()
CJK = r'\u3040-\u30ff\u3400-\u4dbf\u4e00-\u9fff\uac00-\ud7af'

warnings = []


class Problem(Exception):
    """Something in a post that has to be fixed before it can be built."""


def find_kind(name):
    name = name.strip().lower()
    for k, (zh, en, more) in KINDS.items():
        if name in [k, zh, en.lower(), *more]:
            return k
    raise Problem(f'不认识的类型「{name}」，可以用：' + '、'.join(f'{k}（{v[0]}）' for k, v in KINDS.items()))


def esc(s):
    return html.escape(str(s), quote=True)


def plain(markup):
    s = re.sub(r'<sup class="fn".*?</sup>', '', markup, flags=re.S)
    s = re.sub(r'<br>\n?|</p>|</li>|</h\d>', ' ', s)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s))).strip()


def weight(s):
    """Length as the eye sees it: a Chinese character counts 1, a Latin letter 1/2."""
    n = len(re.findall(f'[{CJK}]', s))
    return n + (len(s) - n) * 0.5


def clip(s, limit):
    if weight(s) <= limit:
        return s
    out, w = '', 0
    for ch in s:
        w += weight(ch)
        if w > limit:
            break
        out += ch
    if re.search(r'[A-Za-z]$', out) and ' ' in out[-20:]:
        out = out.rsplit(' ', 1)[0]
    return out.rstrip(' ，,。.、；;：:') + '…'


# ─── Markdown ────────────────────────────────────────────────────
class Markdown:
    """The part of Markdown a zine needs. One deliberate difference: a line break
    in the file is a line break on the page."""

    IMG = re.compile(r'!\[([^\]]*)\]\(((?:[^()\s]|\([^()\s]*\))+)(?:\s+"([^"]*)")?\)')
    LINK = re.compile(r'\[([^\]]+)\]\(((?:[^()\s]|\([^()\s]*\))+)(?:\s+"([^"]*)")?\)')

    def __init__(self, src, poem=False):
        self.poem = poem
        self.notes, self.order, self.images = {}, [], []
        lines = self.take_notes(src.replace('\r\n', '\n').expandtabs(4).split('\n'))
        self.body = self.blocks(lines)
        self.html = self.body + self.footnotes()

    def take_notes(self, lines):
        out, key, fence = [], None, False
        for ln in lines:
            if re.match(r'\s*(```|~~~)', ln):
                fence = not fence
            m = None if fence else re.match(r'\[\^([^\]]+)\]:\s*(.*)', ln)
            if m:
                key = m[1]
                self.notes[key] = m[2]
            elif key and re.match(r'\s{2,}\S', ln):
                self.notes[key] += '\n' + ln.strip()
            else:
                key = None
                out.append(ln)
        return out

    def footnotes(self):
        if not self.order:
            return ''
        items, i = '', 0
        while i < len(self.order):  # a note may itself cite another note
            items += (f'<li id="fn-{i + 1}">{self.inline(self.notes[self.order[i]])} '
                      f'<a class="fn-back" href="#fnref-{i + 1}" aria-label="Back to text">↩</a></li>\n')
            i += 1
        return f'<ol class="footnotes" aria-label="Notes">\n{items}</ol>\n'

    # ── inside a line ──
    @staticmethod
    def url(u):
        u = u.strip()
        if not re.match(r'(?:[a-z][a-z0-9+.-]*:|/|#)', u, re.I):
            u = '/' + re.sub(r'^(?:\.{1,2}/)+', '', u)
        return u.replace('"', '&quot;')

    def inline(self, s):
        stash = []

        def keep(markup):
            stash.append(markup)
            return f'\x00{len(stash) - 1}\x00'

        def link(m):
            u = self.url(m[2])
            ext = ' target="_blank" rel="noopener"' if re.match(r'https?:', u) else ''
            tip = f' title="{m[3].replace(chr(34), "&quot;")}"' if m[3] else ''
            return keep(f'<a href="{u}"{tip}{ext}>') + m[1] + keep('</a>')

        def cite(m):
            key = html.unescape(m[1])
            if key not in self.notes:
                raise Problem(f'脚注 [^{key}] 没有写内容（需要一行 [^{key}]: …）')
            first = key not in self.order
            if first:
                self.order.append(key)
            n = self.order.index(key) + 1
            ref = f' id="fnref-{n}"' if first else ''
            return keep(f'<sup class="fn"{ref}><a href="#fn-{n}" aria-label="Note {n}">{n}</a></sup>')

        def em(m):
            zh = ' class="zh"' if re.search(f'[{CJK}]', m[1]) else ''
            return f'<em{zh}>{m[1]}</em>'

        s = re.sub(r'(`+)(.+?)\1', lambda m: keep(f'<code>{html.escape(m[2].strip(), quote=False)}</code>'), s, flags=re.S)
        s = re.sub(r'\\([\\`*_{}\[\]()#+\-.!~>|])', lambda m: keep(html.escape(m[1])), s)
        s = html.escape(s, quote=False)
        s = self.IMG.sub(lambda m: keep(self.img(m)), s)
        s = re.sub(r'\[\^([^\]]+)\]', cite, s)
        s = self.LINK.sub(link, s)
        s = re.sub(r'(?:&lt;)?(https?://[^\s<>()\x00\u3000-\u303f\uff00-\uffef]+?)(?:&gt;|(?=[.,;:!?]*(?:[\s()\x00\u3000-\u303f\uff00-\uffef]|$)))',
                   lambda m: keep(f'<a href="{self.url(m[1])}" target="_blank" rel="noopener">{m[1]}</a>'), s)
        s = re.sub(r'\*\*(?=\S)(.+?)(?<=\S)\*\*', r'<strong>\1</strong>', s, flags=re.S)
        s = re.sub(r'(?<![0-9A-Za-z*])\*(?=\S)(.+?)(?<=\S)\*(?![0-9A-Za-z*])', em, s, flags=re.S)
        s = re.sub(r'(?<!\w)_(?=\S)(.+?)(?<=\S)_(?!\w)', em, s, flags=re.S)
        s = re.sub(r'~~(?=\S)(.+?)(?<=\S)~~', r'<del>\1</del>', s, flags=re.S)
        s = re.sub(r' *\n', '<br>\n', s)
        while '\x00' in s:
            s = re.sub('\x00(\\d+)\x00', lambda m: stash[int(m[1])], s)
        return s

    # ── images ──
    def img(self, m):
        src = self.url(m[2])
        self.images.append((html.unescape(src), html.unescape(m[1])))
        return f'<img src="{src}" alt="{m[1].replace(chr(34), "&quot;")}" loading="lazy" decoding="async">'

    def figure(self, line):
        m, cap = self.IMG.fullmatch(html.escape(line, quote=False)), self.IMG.fullmatch(line)[3]
        note = f'<figcaption class="ra-cap">{self.inline(cap)}</figcaption>' if cap else ''
        label = '' if m[1] else ' aria-label="Open photograph"'
        if re.search(r'\.(?:mp4|m4v)$', m[2], re.I):  # a video plays in place; its first picture is the .jpg of the same name
            src, still = self.url(m[2]), self.url(re.sub(r'\.\w+$', '.jpg', m[2]))
            self.images += [(html.unescape(still), html.unescape(m[1])), (html.unescape(src), html.unescape(m[1]))]
            name = m[1].replace(chr(34), '&quot;') or 'Video'
            return f'<figure class="is-video"><video src="{src}" poster="{still}" controls playsinline preload="none" aria-label="{name}"></video>{note}</figure>'
        if re.search(r'_long\.\w+$', m[2]):  # a strip of stills: scroll inside a frame, it would be a sliver in the lightbox
            return f'<figure class="is-long"><div class="long-strip" tabindex="0" role="group" aria-label="长图，可以往下滚">{self.img(m)}</div>{note}</figure>'
        return f'<figure><a href="{self.url(m[2])}" data-lightbox="post" aria-haspopup="dialog"{label}>{self.img(m)}</a>{note}</figure>'

    # ── blocks ──
    ITEM = re.compile(r'( *)([-*+]|\d{1,3}[.)])\s+(.*)')

    def blocks(self, lines):
        out, i, n = [], 0, len(lines)
        starts = re.compile(r'\s*(?:```|~~~)|#{1,6}\s|>|\s*(?:[-*_]\s*){3,}$')
        while i < n:
            ln = lines[i]
            if not ln.strip():
                i += 1
                continue
            m = re.match(r'\s*(```|~~~)\s*([\w+-]*)', ln)
            if m:
                j = i + 1
                while j < n and not lines[j].strip().startswith(m[1]):
                    j += 1
                code = html.escape('\n'.join(lines[i + 1:j]), quote=False)
                out.append(f'<pre tabindex="0"><code>{code}</code></pre>')
                i = j + 1
                continue
            m = re.match(r'(#{1,6})\s+(.*?)\s*#*$', ln)
            if m:
                level = min(max(len(m[1]), 2), 4)  # the page's h1 is the title
                out.append(f'<h{level}>{self.inline(m[2])}</h{level}>')
                i += 1
                continue
            if re.match(r'\s*(?:(?:-\s*){3,}|(?:\*\s*){3,}|(?:_\s*){3,})$', ln):
                out.append('<hr>')
                i += 1
                continue
            if ln.startswith('>'):
                j = i
                while j < n and lines[j].startswith('>'):
                    j += 1
                out.append('<blockquote>\n' + self.blocks([re.sub(r'^> ?', '', x) for x in lines[i:j]]) + '</blockquote>')
                i = j
                continue
            if self.IMG.fullmatch(ln.strip()):
                j, figs = i, []
                while j < n and self.IMG.fullmatch(lines[j].strip()):
                    figs.append(self.figure(lines[j].strip()))
                    j += 1
                if len(figs) > 1 and all('class="is-long"' in f and '<figcaption' not in f for f in figs):  # several strips in a row share one frame
                    figs = [''.join([figs[0].split('<img', 1)[0]] + ['<img' + f.split('<img', 1)[1].split('>', 1)[0] + '>\n' for f in figs] + ['</div></figure>'])]
                out.append(figs[0] if len(figs) == 1 else '<div class="fig-row">\n' + '\n'.join(figs) + '\n</div>')
                i = j
                continue
            if not self.poem and self.ITEM.match(ln):
                block, i = self.list(lines, i)
                out.append(block)
                continue
            if not self.poem and '|' in ln and i + 1 < n and re.fullmatch(r'\s*\|?(?:\s*:?-{2,}:?\s*\|)*\s*:?-{2,}:?\s*\|?\s*', lines[i + 1]) and '|' in lines[i + 1]:
                j = i + 2
                while j < n and '|' in lines[j]:
                    j += 1
                out.append(self.table(lines[i], lines[i + 2:j]))
                i = j
                continue
            if re.match(r'</?[a-zA-Z][^>]*>', ln):  # raw HTML passes straight through to the next blank line
                j = i
                while j < n and lines[j].strip():
                    j += 1
                out.append('\n'.join(lines[i:j]))
                i = j
                continue
            j = i + 1
            while j < n and lines[j].strip() and not starts.match(lines[j]) and not self.IMG.fullmatch(lines[j].strip()) \
                    and (self.poem or not self.ITEM.match(lines[j])):
                j += 1
            para = [x.rstrip() for x in lines[i:j]]
            if self.poem:  # indents are part of a poem
                para = [re.sub(r'^[ \u3000]+', lambda m: '\u2003' * max(1, round(sum(2 if c == '\u3000' else 1 for c in m[0]) / 2)), x) for x in para]
            else:
                para = [x.strip() for x in para]
            # Two or more blank lines are a longer silence than one.
            wide = out and i > 1 and not lines[i - 1].strip() and not lines[i - 2].strip()
            out.append(('<p class="gap">' if wide else '<p>') + self.inline(chr(10).join(para)) + '</p>')
            i = j
        return '\n'.join(out) + '\n'

    def list(self, lines, i):
        first = self.ITEM.match(lines[i])
        base, ordered = len(first[1]), first[2][0].isdigit()
        items, n = [], len(lines)
        while i < n:
            m = self.ITEM.match(lines[i])
            if not m or len(m[1]) != base or m[2][0].isdigit() != ordered:
                break
            head, inner, i = m[3], [], i + 1
            while i < n:
                nxt = lines[i]
                if not nxt.strip():
                    if i + 1 < n and re.match(' ' * (base + 2) + r'\S| {%d,}\S' % (base + 2), lines[i + 1]):
                        inner.append('')
                        i += 1
                        continue
                    break
                if len(nxt) - len(nxt.lstrip()) >= base + 2:
                    inner.append(nxt)
                    i += 1
                    continue
                break
            pad = min((len(x) - len(x.lstrip()) for x in inner if x.strip()), default=0)
            items.append(f'<li>{self.inline(head)}' + ('\n' + self.blocks([x[pad:] for x in inner]) if inner else '') + '</li>')
            if i + 1 < n and not lines[i].strip():  # a blank line between items keeps the list going
                k = self.ITEM.match(lines[i + 1])
                if k and len(k[1]) == base and k[2][0].isdigit() == ordered:
                    i += 1
        tag = 'ol' if ordered else 'ul'
        start = int(re.match(r'\d+', first[2])[0]) if ordered else 1
        return f'<{tag}{f" start={chr(34)}{start}{chr(34)}" if start != 1 else ""}>\n' + '\n'.join(items) + f'\n</{tag}>', i

    def table(self, head, rows):
        cells = lambda r: [c.strip() for c in r.strip().strip('|').split('|')]
        th = ''.join(f'<th scope="col">{self.inline(c)}</th>' for c in cells(head))
        body = '\n'.join('<tr>' + ''.join(f'<td>{self.inline(c)}</td>' for c in cells(r)) + '</tr>' for r in rows)
        return f'<div class="table-wrap" tabindex="0"><table><thead><tr>{th}</tr></thead><tbody>\n{body}\n</tbody></table></div>'


# ─── Posts ───────────────────────────────────────────────────────
class Post:
    def __init__(self, path, draft=False):
        self.path, self.draft = path, draft
        text = path.read_text(encoding='utf-8-sig')
        meta, body = {}, text
        m = re.match(r'\s*---[ \t]*\n(.*?)\n---[ \t]*(?:\n|$)', text, re.S)
        if m:
            body = text[m.end():]
            for ln in m[1].split('\n'):
                if not ln.strip() or ln.lstrip().startswith('#'):
                    continue
                k = re.match(r'\s*(\w+)\s*[:：]\s*(.*?)\s*$', ln)
                if not k:
                    raise Problem(f'开头的这一行看不懂：{ln.strip()}')
                key = k[1].lower()
                if key not in KEYS:
                    warnings.append(f'{path.name}：不认识「{k[1]}」这一项，已忽略')
                meta[key] = re.sub(r'^(["\'])(.*)\1$', r'\2', k[2])

        name = re.match(r'(?:(\d{4}-\d{1,2}-\d{1,2})[-_ ]?)?(.*)', path.stem)
        when = meta.get('date') or name[1]
        if when:
            try:
                self.date = dt.date(*map(int, re.split(r'[-/.]', when)))
            except (ValueError, TypeError):
                raise Problem(f'日期「{when}」不对，要写成 2026-12-22')
        elif draft:
            self.date = dt.date.today()
        else:
            raise Problem('没有日期：文件名写成 2026-12-22-名字.md，或在开头加一行 date: 2026-12-22')

        self.kind = find_kind(meta.get('kind') or 'note')

        self.slug = re.sub(r'[^\w-]+', '-', meta.get('slug') or name[2] or self.date.isoformat()).strip('-').lower()
        if not self.slug:
            self.slug = self.date.isoformat()
        self.vertical = meta.get('vertical', '').lower() in ('true', 'yes', '1', '是')
        self.place = meta.get('place', '')
        self.when = meta.get('when', '')  # shown instead of the date, when the day itself is lost
        md = Markdown(body, poem=self.kind == 'poem')
        self.html, self.body = md.html, md.body
        self.text = plain(re.sub(r'<figure>.*?</figure>|<h\d>.*?</h\d>', ' ', md.body, flags=re.S))
        if not self.text and not md.images:
            raise Problem('正文是空的')
        self.lang = meta.get('lang') or ('zh' if len(re.findall(f'[{CJK}]', self.text)) * 4 > len(self.text) else 'en')
        self.title = meta.get('title', '')
        self.name = self.title or clip(self.text, 18) or self.date.isoformat()  # what to call it where a title is needed
        self.summary = meta.get('summary') or clip(self.text, 90)
        cover = Markdown.url(meta['cover']) if meta.get('cover') else ''
        self.cover = html.unescape(cover) or (md.images[0][0] if self.kind == 'travel' and md.images else '')
        cjk = len(re.findall(f'[{CJK}]', self.text))
        words = len(re.findall(r"[A-Za-z0-9'’-]+", self.text))
        self.minutes = max(1, math.ceil(cjk / 350 + words / 220))
        for src in {s for s, _ in md.images} | ({self.cover} if self.cover else set()):
            if src.startswith('/') and not (ROOT / src.lstrip('/')).exists():
                warnings.append(f'{path.name}：找不到图片 {src}')

    @property
    def day(self):
        return self.when or f'{self.date.day} {MONTHS[self.date.month - 1]} {self.date.year}'

    def lines(self, count):
        """Opening lines, as broken in the file, with a blank between stanzas (poems)."""
        body = re.sub(r'<(figure|h\d).*?</\1>', '', self.body, flags=re.S)
        out, left = [], count
        for stanza in re.findall(r'<p(?: class="gap")?>(.*?)</p>', body, re.S):
            got = [re.sub(r'<[^>]+>', '', x) for x in re.split(r'<br>\n', stanza)]
            if left <= 0:
                out.append('…')
                break
            out.append('<br>'.join(got[:left]) + ('<br>…' if len(got) > left else ''))
            left -= len(got)
            if left < 0:
                break
        return '<br><br>'.join(out)


class Old:
    """One entry of a file in _writing/old/ — a moment, a weibo."""

    def __init__(self, when, clock, place, kind, source, body, draft):
        self.date, self.clock, self.place, self.kind, self.source, self.draft = when, clock, place, kind, source, draft
        md = Markdown(body, poem=kind == 'poem')
        self.html, self.images = md.html, md.images
        text = plain(md.html)
        self.lang = 'zh' if len(re.findall(f'[{CJK}]', text)) * 4 > len(text) else 'en'

    @property
    def day(self):
        return f'{self.date.day} {MONTHS[self.date.month - 1]} {self.date.year}'


def read_old(path, draft):
    head = re.compile(r'##\s+(\d{4})-(\d{1,2})-(\d{1,2})(?:[ T]+(\d{1,2}:\d{2})(?::\d{2})?)?(?:\s*·\s*(.*?))?(?:\s*\{(.+?)\})?\s*$')
    text = path.read_text(encoding='utf-8-sig').replace('\r\n', '\n')
    source = ''
    m = re.match(r'\s*---[ \t]*\n(.*?)\n---[ \t]*(?:\n|$)', text, re.S)
    if m:
        text = text[m.end():]
        got = re.search(r'^\s*source\s*[:：]\s*(.*?)\s*$', m[1], re.M)
        source = got[1] if got else ''
    out, now, body = [], None, []

    def done():
        if now is None:
            if ''.join(body).strip():
                raise Problem('第一条前面有文字，每条要以 ## 2018-03-04 21:30 这样的一行开头')
            return
        if not ''.join(body).strip():
            warnings.append(f'{path.name}：{now[0]} 有一条是空的，已跳过')
            return
        old = Old(*now, source, '\n'.join(body), draft)
        for src, _ in old.images:
            if src.startswith('/') and not (ROOT / src.lstrip('/')).exists():
                warnings.append(f'{path.name}：找不到图片 {src}')
        out.append(old)

    for ln in text.split('\n'):
        m = head.match(ln)
        if not m:
            body.append(ln)
            continue
        done()
        try:
            day = dt.date(int(m[1]), int(m[2]), int(m[3]))
        except ValueError:
            raise Problem(f'日期不对：{ln}')
        now, body = (day, (m[4] or '').zfill(5) if m[4] else '', m[5] or '', find_kind(m[6] or 'thought')), []
    done()
    return out


# ─── Cover art: two halftone plates of interfering ripples, printed slightly
#     out of register. Seeded by the post's address, so a cover never changes. ───
INKS = [('#FFE600', '#FF2E88', '#00B4EE'), ('#00B4EE', '#FFE600', '#FF2E88'),
        ('#FF2E88', '#FFE600', '#0E0E10'), ('#FBF6E6', '#00B4EE', '#FF2E88')]


def art(post, n):
    rnd = random.Random(int(hashlib.sha256(post.slug.encode()).hexdigest(), 16))
    paper, a, b = INKS[n % len(INKS)]
    W, H, step = 320, 200, 8
    srcs = [(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(26, 52), rnd.uniform(0, 6.28)) for _ in range(2)]
    levels = {}
    for r in range(-1, H // step + 2):
        for c in range(-1, W // step + 2):
            x, y = c * step + (step / 2 if r % 2 else 0), r * step
            v = sum(math.sin(math.hypot(x - sx, y - sy) / wl * 6.283 + ph) for sx, sy, wl, ph in srcs) / 4 + 0.5
            k = round(v * 5)
            if k:
                levels.setdefault(k, []).append(f'M{x:g} {y:g}h0')
    dots = ''.join(f'<path stroke-width="{k * 1.75:g}" d="{"".join(d)}"/>' for k, d in sorted(levels.items()))
    uid = 'art-' + hashlib.sha256(post.slug.encode()).hexdigest()[:8]
    return (f'<svg class="bz-art" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false" color="{a}" style="background:{paper}">'
            f'<g id="{uid}" fill="none" stroke="currentColor" stroke-linecap="round">{dots}</g>'
            f'<use href="#{uid}" color="{b}" transform="translate(4 -3)"/></svg>')


# ─── Cards on the index: one kind of paper per kind of writing ───
def old_card(p):
    said = p.html.replace('data-lightbox="post"', f'data-lightbox="{p.id}"')
    facts = [f'<a href="#{p.id}"><time datetime="{p.date}{"T" + p.clock if p.clock else ""}">{p.day}{" " + p.clock if p.clock else ""}</time></a>']
    facts += [esc(x) for x in (p.place, p.source) if x]
    flag = '<span class="bz-draft">Draft</span>' if p.draft else ''
    meta = f'<p class="bz-meta">{" · ".join(facts)}</p>'
    text = f'<div class="bz-said" lang="{p.lang}">{said}</div>'
    if p.kind == 'poem':
        inner = f'<div class="bz-slip"><div class="bz-torn"><div class="bz-verse">{text}</div>{meta}</div></div>'
    elif p.kind == 'essay':
        inner = f'<div class="bz-foot"><p class="bz-kind">{KINDS[p.kind][1]}</p>{text}{meta}</div>'
    elif p.kind == 'note':
        inner = meta + text
    elif p.kind == 'travel':
        inner = text + meta
    else:
        inner = f'<div class="bz-bubble">{text}</div>{meta}'
    return (f'<article class="bz bz-{p.kind} bz-old fade-in" id="{p.id}" data-kind="{p.kind}"><div class="bz-in">'
            f'{inner}{flag}</div></article>')


def card(p, base, n):
    href = f'{base}{quote(p.slug)}/'
    en = KINDS[p.kind][1]
    when = f'<time datetime="{p.date}">{p.day}</time>'
    no = f'№ {p.no:02d}'
    lang = f' lang="{esc(p.lang)}"'

    def head(cls='bz-title', text=None):
        return f'<h3 class="{cls}"{lang}><a class="bz-link" href="{href}">{esc(text or p.name)}</a></h3>'

    def picture():
        return f'<img class="bz-pic" src="{esc(p.cover)}" alt="" loading="lazy" decoding="async">'

    if p.kind == 'essay':
        inner = (f'<div class="bz-front">{picture() if p.cover else art(p, n)}'
                 f'<p class="bz-corner"><b>{no}</b><span>{when}</span><span>{p.minutes} min</span></p></div>'
                 f'<div class="bz-foot"><p class="bz-kind">{en}</p>{head()}<p class="bz-lede"{lang}>{esc(p.summary)}</p></div>')
    elif p.kind == 'travel':
        photo = picture() if p.cover else f'<span class="bz-nowhere">{esc(p.place or p.name)}</span>'
        place = f'<span class="bz-place">{esc(p.place)}</span>' if p.place else ''
        inner = (f'<div class="bz-photo">{photo}{place}</div>'
                 f'<p class="bz-meta">{no} · {en} · {when}</p>{head()}<p class="bz-lede"{lang}>{esc(p.summary)}</p>')
    elif p.kind == 'poem':
        verse = p.lines(8)
        v = ' is-vertical' if p.vertical else ''
        title = head() if p.title else head('sr-only')
        inner = f'<div class="bz-slip"><div class="bz-torn"><div class="bz-verse{v}"{lang}>{title}<p>{verse}</p></div><p class="bz-meta">{no} · {en} · {when}</p></div></div>'
    elif p.kind == 'thought':
        whole = weight(p.text) <= 170 and not re.search(r'<figure|<sup|<pre|<table', p.html)
        said = p.html if whole else f'<p>{esc(clip(p.text, 150))}</p>'
        title = head() if p.title else head('sr-only')
        inner = f'<div class="bz-bubble">{title}<div class="bz-said"{lang}>{said}</div></div><p class="bz-meta">{no} · {en} · {when}</p>'
    else:
        inner = f'<p class="bz-meta"><span>{no} · {en}</span>{when}</p>{head()}<p class="bz-lede"{lang}>{esc(p.summary)}</p>'
    flag = '<span class="bz-draft">Draft</span>' if p.draft else ''
    return f'<article class="bz bz-{p.kind} fade-in" data-kind="{p.kind}"><div class="bz-in">{inner}{flag}</div></article>'


def listing(items, base, title, desc, tools='', by='year', foot=''):
    """A page of papers, newest first, under a heading per year (or per month, inside one year)."""
    out = ['<!-- Written by _writing/build.py: edit the Markdown there, not this file. -->',
           '<section id="marginalia" class="zine-page">',
           f'  <div class="section-head fade-in" data-word="{esc(title).upper()}">',
           '    <p class="section-label">Zine</p>',
           f'    <h1 class="section-title"><span data-chroma="static">{esc(title)}</span></h1>',
           f'    <p class="gallery-desc">{desc}</p>',
           '  </div>', tools]
    if not items:
        out.append('  <p class="bz-empty">The first issue is still being written.</p>')
    groups, essays = {}, 0
    for p in items:
        groups.setdefault(p.date.year if by == 'year' else p.date.month, []).append(p)
    for key, group in groups.items():
        name = key if by == 'year' else MONTHS[key - 1]
        out.append(f'  <div class="bz-year">\n    <h2 class="bz-yr">{name}</h2>\n    <div class="bz-grid">')
        for p in group:
            out.append('      ' + (old_card(p) if isinstance(p, Old) else card(p, base, essays)))
            essays += p.kind == 'essay'
        out.append('    </div>\n  </div>')
    out += [foot, '</section>']
    return '\n'.join(x for x in out if x)


def kind_links(items, base, here=''):
    used = [k for k in KINDS if any(p.kind == k for p in items)]
    if len(used) < 2:
        return ''
    link = lambda href, name, on: f'<a href="{href}"{" aria-current=" + chr(34) + "page" + chr(34) if on else ""}>{name}</a>'
    return ('  <div class="view-switch" role="group" aria-label="Kinds of writing">' + link(f'{base}all/', 'All', not here)
            + ''.join(link(f'{base}{k}/', KINDS[k][1], k == here) for k in used) + '</div>')


def kind_buttons(items):
    used = [k for k in KINDS if any(p.kind == k for p in items)]
    if len(used) < 2:
        return ''
    return ('  <div class="view-switch bz-filter" role="group" aria-label="Show only one kind of writing">'
            '<button type="button" data-show="" aria-pressed="true">All</button>'
            + ''.join(f'<button type="button" data-show="{k}" aria-pressed="false">{KINDS[k][1]}</button>' for k in used) + '</div>')


def year_links(items, base, hash=''):
    count = {}
    for p in items:
        count[p.date.year] = count.get(p.date.year, 0) + 1
    if not count:
        return ''
    return ('  <p class="bz-years"><span>By year</span>'
            + ''.join(f'<a href="{base}{y}/{hash}">{y}<small>{n}</small></a>' for y, n in sorted(count.items(), reverse=True)) + '</p>')


def post_page(p, older, newer, base):
    en = KINDS[p.kind][1]
    title = (f'<h1 class="post-title"><span data-chroma="static">{esc(p.title)}</span></h1>' if p.title
             else f'<h1 class="sr-only">{esc(p.name)}</h1>')
    facts = [f'<time datetime="{p.date}">{p.day}</time>']
    if p.place:
        facts.append(esc(p.place))
    if p.kind != 'poem' and p.minutes > 1:
        facts.append(f'{p.minutes} min')
    turn = ''
    for q, cls, word in ((older, 'is-older', '← Previous'), (newer, 'is-newer', 'Next →')):
        if q:
            turn += (f'<a class="turn {cls}" href="{base}{quote(q.slug)}/"><span>{word} · № {q.no:02d}</span>'
                     f'<b lang="{esc(q.lang)}">{esc(q.name)}</b></a>')
    # Not a <nav>: frames.css pins every <nav> to the top of the window.
    turn = f'<div class="post-turn" role="navigation" aria-label="Other issues">{turn}</div>' if turn else ''
    return f'''<!-- Written by _writing/build.py: edit the Markdown there, not this file. -->
<section id="marginalia" class="post post-{p.kind}{' is-vertical' if p.vertical else ''}">
<article class="post-sheet">
<header class="post-head">
<p class="section-label">№ {p.no:02d} · {en}</p>
{title}
<p class="post-meta">{' · '.join(facts)}</p>
</header>
<div class="post-body" lang="{esc(p.lang)}">
{p.html}</div>
</article>
{turn}
<p class="archive-note films-back"><a href="{base}">← back to Marginalia</a></p>
</section>'''


def feed(posts, base):
    items = ''
    for p in posts[:30]:
        link = f'{SITE}{base}{quote(p.slug)}/'
        body = re.sub(r'(href|src)="/', rf'\1="{SITE}/', p.html)
        body = re.sub(r'href="#', f'href="{link}#', body).replace(']]>', ']]]]><![CDATA[>')
        stamp = format_datetime(dt.datetime(p.date.year, p.date.month, p.date.day, 12, tzinfo=dt.timezone.utc))
        items += (f'<item>\n<title>{esc(p.name)}</title>\n<link>{link}</link>\n<guid>{link}</guid>\n<pubDate>{stamp}</pubDate>\n'
                  f'<category>{KINDS[p.kind][1]}</category>\n<description><![CDATA[{body}]]></description>\n</item>\n')
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel>\n'
            f'<title>Annemi Li — Marginalia</title>\n<link>{SITE}{base}</link>\n<description>Poems, stray thoughts, travels, notes, long posts.</description>\n'
            f'<atom:link href="{SITE}{base}feed.xml" rel="self" type="application/rss+xml"/>\n{items}</channel></rss>\n')


# ─── Build ───────────────────────────────────────────────────────
def main():
    unknown = [a for a in sys.argv[1:] if a != '--drafts']
    if unknown:
        sys.exit(f'不认识的参数：{" ".join(unknown)}（只有 --drafts）')
    drafts = '--drafts' in sys.argv
    out, base = (ROOT / '_preview', '/_preview/') if drafts else (ROOT / 'marginalia', '/marginalia/')

    files = [(f, False) for f in sorted(HERE.glob('*.md')) if f.name != 'README.md']
    if drafts:
        files += [(f, True) for f in sorted((HERE / 'drafts').glob('*.md'))]
    posts, bad, seen = [], [], {}
    for f, is_draft in files:
        try:
            p = Post(f, is_draft)
            if p.slug in KINDS or p.slug == 'all' or re.fullmatch(r'\d{4}(-(winter|spring|summer|autumn))?', p.slug):
                raise Problem(f'网址「{p.slug}」留给分类和年份了，换个文件名')
            if p.slug in seen:
                raise Problem(f'网址「{p.slug}」和 {seen[p.slug]} 重复了，改一下文件名')
            seen[p.slug] = f.name
            posts.append(p)
        except Problem as e:
            bad.append(f'{f.name}：{e}')
    old = []
    for folder, is_draft in [(HERE / 'old', False)] + ([(HERE / 'drafts' / 'old', True)] if drafts else []):
        for f in sorted(folder.glob('*.md')):
            try:
                old += read_old(f, is_draft)
            except Problem as e:
                bad.append(f'old/{f.name}：{e}')
    if bad:  # publish everything or nothing
        sys.exit('没有生成，先改一下这些：\n  ' + '\n  '.join(bad))

    posts.sort(key=lambda p: (p.date, p.path.name))
    for n, p in enumerate(posts, 1):
        p.no = n
    shell = (HERE / 'page.html').read_text(encoding='utf-8')
    shell = re.sub(r'\{\{v:([\w.]+)\}\}', lambda m: hashlib.sha256((ROOT / 'assets' / m[1]).read_bytes()).hexdigest()[:8], shell)

    def write(path, text):
        path.parent.mkdir(parents=True, exist_ok=True)
        if not path.exists() or path.read_text(encoding='utf-8') != text:
            path.write_text(text, encoding='utf-8')

    def page(path, body, **f):
        f = {k: esc(v) for k, v in f.items()}
        f.update(base=base, main=body)
        write(path, re.sub(r'\{\{(\w+)\}\}', lambda m: f[m[1]], shell))

    for i, p in enumerate(posts):
        cover = p.cover or '/assets/og.png'
        page(out / p.slug / 'index.html', post_page(p, posts[i - 1] if i else None, posts[i + 1] if i + 1 < len(posts) else None, base),
             lang=p.lang, title=f'{p.name} — Annemi Li', description=p.summary, ogtype='article',
             url=f'{SITE}{base}{quote(p.slug)}/', image=cover if cover.startswith('http') else SITE + quote(cover))
    newest = posts[::-1]
    ids = {}
    for p in sorted(old, key=lambda p: (p.date, p.clock)):
        stem = f'{p.date:%m%d}' + (f'-{p.clock.replace(":", "")}' if p.clock else '')
        n = ids[(p.date.year, stem)] = ids.get((p.date.year, stem), 0) + 1
        p.id = f't{stem}' + (f'-{n}' if n > 1 else '')
    everything = sorted(posts + old, key=lambda p: (p.date, getattr(p, 'clock', ''), getattr(p, 'no', 0)), reverse=True)

    def sheet(where, body, title, desc):
        page(out / where / 'index.html', body, lang='en', title=title, description=desc, ogtype='website',
             url=f'{SITE}{base}{where}{"/" if where else ""}', image=SITE + '/assets/og.png')

    home = f'  <p class="archive-note films-back"><a href="{base}">← back to Marginalia</a></p>'
    years = year_links(everything, base) if old or len(posts) > FRONT else ''
    # The front of Marginalia is the wall of issues (issues/make.py); this plain list sits behind it.
    sheet('all', listing(newest[:FRONT], base, 'Marginalia', 'poems, stray thoughts, travels, notes, long posts', kind_links(everything, base) + '\n' + years,
                      foot=f'  <p class="archive-note films-back"><a href="{base}">← back to Marginalia</a> · <a href="{base}feed.xml">RSS</a></p>'),
          'Marginalia — Annemi Li', 'Annemi Li — poems, stray thoughts, travels, notes, and long posts.')

    made = set(seen) | {'all'}
    for k, (_, en, _) in KINDS.items():
        mine = [p for p in everything if p.kind == k]
        if not mine or not kind_links(everything, base):
            continue
        made.add(k)
        own = [p for p in mine if not isinstance(p, Old)]
        # Old thoughts can run to thousands: they are read a year at a time.
        rest = year_links(mine, base, f'#{k}') if len(own) < len(mine) else ''
        sheet(k, listing(own, base, en, f'{len(mine)} in all', kind_links(everything, base, k) + '\n' + rest, foot=home) if own else
              listing(mine[:FRONT], base, en, f'{len(mine)} in all, the latest here', kind_links(everything, base, k) + '\n' + rest, foot=home),
              f'{en} — Marginalia — Annemi Li', f'Annemi Li — Marginalia: {en.lower()}.')

    all_years = sorted({p.date.year for p in everything}) if years else []
    for i, y in enumerate(all_years):
        made.add(str(y))
        mine = [p for p in everything if p.date.year == y]
        turn = ''
        for j, cls, word in ((i - 1, 'is-older', '← Before'), (i + 1, 'is-newer', 'After →')):
            if 0 <= j < len(all_years):
                turn += f'<a class="turn {cls}" href="{base}{all_years[j]}/"><span>{word}</span><b>{all_years[j]}</b></a>'
        turn = f'  <div class="post-turn" role="navigation" aria-label="Other years">{turn}</div>\n' if turn else ''
        sheet(str(y), listing(mine, base, str(y), f'{len(mine)} from this year', kind_buttons(mine), by='month', foot=turn + home),
              f'{y} — Marginalia — Annemi Li', f'Annemi Li — Marginalia, {y}.')
    write(out / 'feed.xml', feed(newest, base))

    # Clear pages whose Markdown is gone (only ones this script wrote).
    for f in out.glob('*/index.html'):
        if f.parent.name not in made and MARK in f.read_text(encoding='utf-8'):
            f.unlink()
            if not any(f.parent.iterdir()):
                f.parent.rmdir()
            print(f'移除 {f.parent.relative_to(ROOT)}')

    if not drafts:
        subprocess.run([sys.executable, str(HERE / 'issues' / 'make.py')], check=True)

    for w in warnings:
        print('注意  ' + w)
    print(f'好了：{len(posts)} 篇' + (f' + 旧内容 {len(old)} 条' if old else '') + f' → {out.name}/')
    if drafts:
        print('预览：http://127.0.0.1:4321/_preview/')


if __name__ == '__main__':
    main()

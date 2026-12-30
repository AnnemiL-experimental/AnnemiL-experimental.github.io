"""The shelf the issues stand on, after the one in the room: pine, with everything that lives on it."""
import random

PINE, DARK, RED = '#E6C291', '#C99E66', '#B8332A'

def bottle(x, w, h, cw, ch, glass, juice=None, cap='#17181A', label='#F7F4EC', full=.7, base=284):
    """One bottle of perfume: glass, what is left in it, a cap and a label."""
    t = base - h + ch; bh = h - ch; r = min(6, w / 5); s = ''
    s += f'<rect x="{x + (w - cw) / 2:.1f}" y="{base - h}" width="{cw}" height="{ch}" rx="2" fill="{cap}"/>'
    s += f'<rect x="{x}" y="{t}" width="{w}" height="{bh}" rx="{r:.1f}" fill="{glass}"/>'
    if juice: s += f'<path d="M{x + 3} {base - 3 - bh * full:.1f}H{x + w - 3}V{base - 6}Q{x + w - 3} {base - 3} {x + w - 6} {base - 3}H{x + 6}Q{x + 3} {base - 3} {x + 3} {base - 6}Z" fill="{juice}"/>'
    if label: s += f'<rect x="{x + w * .16:.1f}" y="{t + bh * .4:.1f}" width="{w * .68:.1f}" height="{bh * .36:.1f}" fill="{label}"/><path d="M{x + w * .28:.1f} {t + bh * .52:.1f}h{w * .44:.1f}M{x + w * .34:.1f} {t + bh * .64:.1f}h{w * .32:.1f}" stroke="#55504A" stroke-width="1"/>'
    return s + f'<path d="M{x + 3.5} {t + 6}V{base - 8}" stroke="#fff" stroke-width="2" stroke-linecap="round" opacity=".55"/>'

def plank(w, y):
    grain = ''.join(f'<path d="M{a} {y + b}q{min(c, w - a) / 2} {d} {min(c, w - a)} 0" fill="none" stroke="{DARK}" stroke-width=".8" opacity=".55"/>' for a, b, c, d in [(20, 5, 260, 2), (180, 11, 320, -2), (430, 6, 210, 3), (600, 12, 280, -3), (820, 5, 240, 2), (960, 11, 200, 2)] if a + 30 < w)
    return f'<rect y="{y}" width="{w}" height="17" fill="{PINE}"/><rect y="{y}" width="{w}" height="2" fill="#F3D9B0"/>{grain}'

ELEPHANT = '''<g class="elephant"><ellipse cx="808" cy="242" rx="43" ry="44" fill="#B39A83"/>
<g class="ear"><path d="M786 150Q748 134 744 172Q742 206 776 206Z" fill="#B39A83"/><path d="M780 160Q756 150 754 174Q754 194 776 196Z" fill="#CDB39D"/></g><g class="ear b"><path d="M830 150Q868 134 872 172Q874 206 840 206Z" fill="#B39A83"/><path d="M836 160Q860 150 862 174Q862 194 840 196Z" fill="#CDB39D"/></g>
<path d="M774 176Q774 138 808 138T842 176Q842 212 808 212T774 176Z" fill="#BEA68F"/><path d="M808 184Q808 220 812 236Q818 252 834 246" fill="none" stroke="#A98F78" stroke-width="21" stroke-linecap="round"/><path d="M808 184Q808 220 812 236Q818 252 834 246" fill="none" stroke="#BEA68F" stroke-width="18" stroke-linecap="round"/><path d="M800 208q8 3 17 0M802 221q8 3 17-1" fill="none" stroke="#A98F78" stroke-width="1.6"/>
<circle cx="791" cy="174" r="4" fill="#241B15"/><circle cx="826" cy="174" r="4" fill="#241B15"/><circle cx="792.4" cy="172.6" r="1.2" fill="#fff"/><circle cx="827.4" cy="172.6" r="1.2" fill="#fff"/>
<ellipse cx="778" cy="268" rx="20" ry="17" fill="#A98F78"/><ellipse cx="776" cy="269" rx="12" ry="11" fill="#D8C2AD"/><ellipse cx="842" cy="268" rx="20" ry="17" fill="#A98F78"/><ellipse cx="844" cy="269" rx="12" ry="11" fill="#D8C2AD"/></g>'''

BEAR = '''<path d="M882 160H1032V184H882Z" fill="#26242A"/><path d="M944 160h28v24h-28Z" fill="#A82A2C"/><path d="M882 160H1032" stroke="#45424A" stroke-width="2"/>
<g class="bear"><circle cx="930" cy="48" r="11" fill="#EEF2F5"/><circle cx="984" cy="48" r="11" fill="#EEF2F5"/><circle cx="930" cy="49" r="6" fill="#D5DEE6"/><circle cx="984" cy="49" r="6" fill="#D5DEE6"/>
<ellipse cx="957" cy="128" rx="40" ry="35" fill="#F4F6F7"/><path d="M922 112Q900 122 904 142Q918 146 930 130ZM992 112Q1014 122 1010 142Q996 146 984 130Z" fill="#E9EEF2"/>
<ellipse cx="957" cy="72" rx="36" ry="33" fill="#FAFBFB"/><ellipse cx="957" cy="82" rx="15" ry="11" fill="#EDF1F4"/><path d="M951 76q6-4 12 0q-2 6-6 6t-6-6Z" fill="#1C1E22"/><path d="M957 82v4q-4 4-8 1M957 86q4 4 8 1" fill="none" stroke="#1C1E22" stroke-width="1.5" stroke-linecap="round"/><circle cx="942" cy="67" r="3.4" fill="#1C1E22"/><circle cx="972" cy="67" r="3.4" fill="#1C1E22"/>
<ellipse cx="926" cy="148" rx="19" ry="17" fill="#FAFBFB"/><ellipse cx="988" cy="148" rx="19" ry="17" fill="#FAFBFB"/><ellipse cx="925" cy="149" rx="9" ry="8.5" fill="#D5DEE6"/><ellipse cx="989" cy="149" rx="9" ry="8.5" fill="#D5DEE6"/>
<path d="M926 95Q957 112 988 95L990 106Q957 123 924 106Z" fill="#4FAEDD"/><path d="M961 108l17-4l7 50l-19 3Z" fill="#5DBAE6"/><path d="M966 157l1 6m5-7l1 6m5-7l1 6" stroke="#4FAEDD" stroke-width="2.4"/><path d="M964 120l18-3M966 131l18-3M967 142l18-3" stroke="#4FAEDD" stroke-width="1.6"/></g>'''

PRINTER = '''<g class="printer"><path d="M868 190Q868 184 876 184H1040Q1048 184 1049 190L1056 278Q1056 284 1050 284H870Q863 284 863 278Z" fill="#F3F4F4"/><path d="M868 190Q868 184 876 184H1040Q1048 184 1049 190V194H868Z" fill="#fff"/><path d="M863 270V278Q863 284 870 284H1050Q1056 284 1056 278L1055 270Z" fill="#D9DCDE"/>
<path d="M888 246H1031L1035 268H884Z" fill="#1F2225"/><path d="M892 250H1027" stroke="#4A4F54" stroke-width="3"/><path d="M880 268H1039L1042 276H877Z" fill="#E9EBEC"/><circle class="lamp" cx="1036" cy="202" r="3" fill="#58C46B"/></g>'''

SPEAKER = '''<path d="M1066 284A74 74 0 1 1 1190 284" fill="none" stroke="#8F969B" stroke-width="10"/><path d="M1066 284A74 74 0 1 1 1190 284" fill="none" stroke="#C3C8CB" stroke-width="5"/>
<path d="M1076 284A65 65 0 1 1 1180 284Z" fill="#1B2027"/><circle class="cone" cx="1128" cy="238" r="38" fill="#252C35"/><circle class="cone b" cx="1128" cy="238" r="20" fill="#2F3843"/>'''

PIANO = '''<path d="M1066 252Q1062 236 1080 232Q1108 230 1106 246V258H1064Z" fill="#2B2D31"/><path d="M1070 236Q1086 206 1112 212L1106 246Q1100 232 1080 232Z" fill="#3A3D42"/><path d="M1060 256H1108V265H1060Z" fill="#17181B"/><path d="M1063 256H1105V260H1063Z" fill="#F7F5EF"/><path d="M1068 256v2.6m6-2.6v2.6m5-2.6v2.6m7-2.6v2.6m6-2.6v2.6m6-2.6v2.6" stroke="#17181B" stroke-width="2"/><path d="M1066 265V284M1102 265V284" stroke="#17181B" stroke-width="4"/>'''

CDS = '''<g stroke="#D9D4CB" stroke-width="1"><path d="M1144 232l46-4l4 56h-46Z" fill="#6D4630"/><path d="M1150 232l46-3l4 55h-47Z" fill="#7F5236"/></g><path d="M1155 234l43-3l2 53h-43Z" fill="#C98952"/><path d="M1156 262l43-3l1 25h-43Z" fill="#8E5836"/><circle cx="1178" cy="250" r="7" fill="#F0C58C"/><path d="M1155 234l43-3l2 53h-43Z" fill="none" stroke="#F4EFE6" stroke-width="1.6"/>'''

def record(x, y, t=-3):
    """Wish You Were Here, in its sleeve: two men in suits shake hands between the film-studio sheds, and one of them is on fire."""
    man = lambda f, d, hair: (f'<path d="M-5.4 -23Q-6.4 -31 0 -31.5Q6.4 -31 5.4 -23L4.6 -13H-4.6Z" fill="{f}"/><path d="M-4.4 -14L-5 0H-1.2L0 -11L1.2 0H5L4.4 -14Z" fill="{d}"/><path d="M-1.4 -31L0 -25L1.4 -31Z" fill="#F3EFE6"/><path d="M-6 0.6h5v1.6h-5zM1 .6h5v1.6h-5z" fill="#1A1614"/>'
                              f'<ellipse cx="0" cy="-35.6" rx="3.3" ry="4" fill="#D9A98A"/><path d="M-3.5 -35Q-4 -40.4 0 -40.6Q4 -40.4 3.5 -35Q2.6 -38 0 -38Q-2.6 -38 -3.5 -35Z" fill="{hair}"/>')
    fire = ''.join(f'<path class="lick" style="--w:{-i * .23:.2f}s" d="{d}" fill="{f}"/>' for i, (d, f) in enumerate((
        ('M61 74Q58 62 62 54Q61 47 65 40Q66 30 72 22Q71 32 76 36Q80 44 77 54Q80 64 75 74Z', '#E2571E'), ('M70 34Q70 24 77 14Q76 24 81 28Q82 36 77 42Z', '#F08A24'), ('M63 70Q61 60 66 54Q66 46 70 40Q72 50 75 56Q76 66 72 72Z', '#F7B733'), ('M66 66Q66 58 69 53Q72 60 71 68Z', '#FFE9A0'))))
    shed = lambda pts, f: f'<path d="M{pts}Z" fill="{f}"/>'
    windows = ''.join(f'<path d="M{8 + i * 8} {42 + i * 1.7:.1f}v{12 - i * 1.6:.1f}h4v{-(11.4 - i * 1.6):.1f}Z" fill="#8E7B62"/><path d="M{96 - i * 8} {42 + i * 1.7:.1f}v{12 - i * 1.6:.1f}h-4v{-(11.4 - i * 1.6):.1f}Z" fill="#A08C70"/>' for i in range(4))
    pic = ('<rect x="6" y="6" width="92" height="92" fill="#BFD3DC"/><rect x="6" y="6" width="92" height="30" fill="#A9C4D2"/><path d="M6 98V62H98V98Z" fill="#B9A98E"/><path d="M40 62H64L92 98H14Z" fill="#CBBCA0"/><path d="M6 78Q40 74 98 80V98H6Z" fill="#C2B296"/>'
           + shed('6 22L42 46V64L6 74', '#D8C4A0') + shed('6 18L42 44V47L6 24', '#B79E78') + shed('98 22L62 46V64L98 74', '#E6D5B4') + shed('98 18L62 44V47L98 24', '#C2AA84') + '<path d="M42 48h20v15H42Z" fill="#CDBB9C"/><path d="M47 52h10v11H47Z" fill="#9A866A"/>' + windows
           + '<ellipse cx="42" cy="83" rx="11" ry="2" fill="#6B5A44" opacity=".45"/><ellipse cx="66" cy="83" rx="12" ry="2" fill="#6B5A44" opacity=".45"/>'
           + f'<g transform="translate(40 82)">{man("#4A4744", "#3A3735", "#3A2A20")}</g>{fire}<g transform="translate(66 82)">{man("#5E4632", "#4A3728", "#4A2E1C")}</g><path d="M44 54L53.4 58.6" stroke="#4A4744" stroke-width="3.4" stroke-linecap="round"/><path d="M62 54L54.6 58.6" stroke="#5E4632" stroke-width="3.4" stroke-linecap="round"/><ellipse cx="54" cy="58.8" rx="2" ry="1.5" fill="#D9A98A"/>'
           + '<path class="lick" style="--w:-.4s" d="M66 58Q66 50 71 46Q71 52 74 56Q74 64 69 68Q66 64 66 58Z" fill="#F7B733" opacity=".9"/><path class="lick" style="--w:-.7s" d="M62 72Q62 66 65 63Q67 68 66 74Z" fill="#F08A24"/>')
    disc = '<circle cx="86" cy="52" r="48" fill="#111215"/>' + ''.join(f'<circle cx="86" cy="52" r="{r}" fill="none" stroke="#2E3036" stroke-width=".8"/>' for r in (44, 40, 36, 32, 28, 24)) + '<path d="M86 52L128 28A48 48 0 0 1 134 50Z" fill="#fff" opacity=".12"/>'
    return f'<g class="lp" transform="translate({x} {y}) rotate({t} 52 104) scale(1.2)">{disc}<rect x="1.5" y="2" width="104" height="104" fill="#000" opacity=".18"/><rect width="104" height="104" fill="#FBFAF6"/>{pic}<rect width="104" height="104" fill="none" stroke="#D8D4C8" stroke-width=".8"/></g>'

def small():
    """What stands low, under the sentence on the wall."""
    s = ''
    for a in [(6, 34, 74, 12, 10, '#3A2A1E', '#8A5B2C', '#EDE9E0', '#F7F4EC', .8), (44, 34, 74, 12, 10, '#F0EBDD', '#E9D9AE', '#EDE9E0', '#F7F4EC', .55), (82, 34, 74, 12, 10, '#F0EBDD', '#D9B779', '#1A1A1C', '#F7F4EC', .7),
              (121, 27, 86, 27, 24, '#1C1D20', None, '#0F1012', None, 0), (152, 30, 56, 16, 15, '#DDEBEA', '#8FC7C5', '#B58B4C', None, .6), (186, 24, 62, 13, 17, '#F4EFE4', '#E8C879', '#C9A25F', '#fff', .65), (214, 38, 48, 14, 13, '#E4ECE6', '#B9D49A', '#D6D9D8', None, .4), (256, 26, 80, 26, 20, '#17181B', None, '#0D0E10', '#E9E5DC', 0), (286, 22, 46, 11, 14, '#F6E4D8', '#E9A58A', '#C9A25F', '#fff', .7), (311, 20, 40, 10, 12, '#F6E4D8', '#D9785F', '#C9A25F', '#fff', .5)]:
        s += bottle(a[0], a[1], a[2], a[3], a[4], a[5], a[6], a[7], a[8], a[9])
    # the flask
    s += '<path d="M350 224h13v9q13 3 13 14v29q0 8-8 8h-23q-8 0-8-8v-29q0-11 13-14Z" fill="#141518"/><path d="M349 219h15v9h-15Z" fill="#2B2D32"/><path d="M343 250v24" stroke="#3B3E45" stroke-width="3" stroke-linecap="round"/>'
    # the jar of beads
    rnd = random.Random(5); beads = ''
    for k in range(34):
        beads += f'<circle cx="{398 + (k % 9) * 7 + rnd.uniform(-1.5, 1.5):.1f}" cy="{278 - (k // 9) * 6.4 + rnd.uniform(-1.2, 1.2):.1f}" r="{rnd.uniform(3, 4.4):.1f}" fill="{rnd.choice(["#1F3A4A", "#C8402F", "#2F7F86", "#E3C35A", "#14161A", "#7A2F4B", "#DDE6E4", "#3E6FA8"])}"/>'
    s += f'<path d="M416 238h22v8h-22Z" fill="#DCE3E2"/><path d="M392 246h70v7h-70Z" fill="#E08A5C"/>{beads}<path d="M392 252h70v28q0 4-4 4h-62q-4 0-4-4Z" fill="#DCEAEA" opacity=".38" stroke="#fff" stroke-width="1.4"/>'
    # the hourglass
    s += '<path d="M482 212h36v7h-36ZM480 277h40v7h-40Z" fill="#86B7DC"/><path d="M486 219h28q0 18-11 27q0 3 0 4q11 9 11 27h-28q0-18 11-27v-4q-11-9-11-27Z" fill="#E7F1F6" stroke="#A9CCE3" stroke-width="2"/><path class="sand" d="M489 230h22q-2 9-9 15h-4q-7-6-9-15Z" fill="#5E9DCB"/><path d="M489 276q2-10 11-13q9 3 11 13Z" fill="#5E9DCB"/><path class="grain" d="M500 245V264" stroke="#5E9DCB" stroke-width="1.6" stroke-dasharray="3 3"/>'
    # the record leans on the wall behind the glasses
    s += record(520, 159, -2)
    # glasses, folded
    s += '<g fill="none" stroke="#B23A34" stroke-width="4"><ellipse cx="556" cy="271" rx="15" ry="11"/><ellipse cx="592" cy="271" rx="15" ry="11"/><path d="M571 268q3-4 6 0M541 268l-5-7h60"/></g><ellipse cx="556" cy="271" rx="13" ry="9" fill="#fff" opacity=".35"/><ellipse cx="592" cy="271" rx="13" ry="9" fill="#fff" opacity=".35"/>'
    # the blue lorry
    s += '<g transform="translate(1300 0) scale(-1 1)"><path d="M632 250h26q4 0 5 4l5 14v10h-36Z" fill="#1F3E9A"/><path d="M641 254h15l5 12h-20Z" fill="#BCD0EA"/></g><path d="M668 262h52v16h-52Z" fill="#E45CA6"/><path d="M668 262h52v4h-52Z" fill="#F29AC9"/><path d="M676 273q7-7 14 0t14 0t12-1" fill="none" stroke="#fff" stroke-width="2"/>' + ''.join(f'<circle cx="{x}" cy="279" r="5.4" fill="#17181B"/><circle cx="{x}" cy="279" r="2" fill="#C9CDD0"/>' for x in (643, 660, 682, 700, 712))
    return s

TOP = (f'<svg class="top-l" viewBox="0 0 736 301" aria-hidden="true"><g transform="translate(14 0)">{small()}</g>{plank(736, 284)}</svg>'
       f'<svg class="top-r" viewBox="736 0 464 301" aria-hidden="true"><g transform="translate(-18 0)">{ELEPHANT}{BEAR}{PRINTER}{SPEAKER}{PIANO}{CDS}</g><g transform="translate(736 0)">{plank(464, 284)}</g></svg>')

# ─── below: the books that were read ───
O = '#E8792B'
BOOKS = [  # title, width, height, spine, ink, band across the foot
    ('尼采', 19, 158, O, '#2A1508', ''), ('尼采', 19, 158, O, '#2A1508', ''), ('查拉图斯特拉如是说', 17, 158, O, '#2A1508', ''), ('人性论', 16, 158, O, '#2A1508', ''), ('哲学研究', 15, 158, O, '#2A1508', ''), ('作为意志和表象的世界', 21, 158, O, '#2A1508', ''), ('纯粹理性批判', 20, 158, O, '#2A1508', ''), ('美学', 15, 158, O, '#2A1508', ''), ('美学', 15, 158, O, '#2A1508', ''), ('逻辑学', 17, 158, O, '#2A1508', ''), ('佛教逻辑', 19, 158, O, '#2A1508', ''),
    ('万寿寺', 17, 168, '#5B5270', '#fff', '#F4F2EE'), ('我的精神家园', 17, 168, '#F6F5F1', '#24262A', ''), ('沉默的大多数', 18, 168, '#F6F5F1', '#24262A', ''), ('我的阴阳两界', 17, 168, '#F6F5F1', '#24262A', ''), ('绿毛水怪', 17, 168, '#17202A', '#E9E36B', '#F0A93B'), ('黑铁时代', 17, 168, '#131416', '#fff', '#BFE3C6'), ('白银时代', 17, 168, '#131416', '#fff', '#DDE1E4'), ('黄金时代', 17, 168, '#131416', '#fff', '#D88A80'), ('似水柔情', 17, 168, '#131416', '#fff', '#E7B7C4'), ('寻找无双', 17, 168, '#131416', '#fff', '#DDE1E4'), ('革命时期的爱情', 18, 168, '#131416', '#fff', '#76D0D8'), ('一只特立独行的猪', 17, 168, '#F6F5F1', '#24262A', ''), ('爱你就像爱生命', 17, 168, '#F6F5F1', '#24262A', ''), ('红拂夜奔', 17, 168, '#131416', '#fff', '#DDE1E4'),
    ('笑场', 17, 160, '#EFE9E0', '#4A3F38', ''), ('冷场', 17, 160, '#6E6379', '#fff', '#EFE9E0'), ('正午', 26, 172, '#DEDBD6', '#6A6763', ''), ('必有人重写爱情', 19, 162, '#F3F2EF', '#33363A', ''), ('晚风枕酒', 17, 162, '#D9D6D0', '#4B4844', ''), ('九万字', 16, 152, '#F7F5F0', '#C22A22', '#C22A22'),
    ('疯癫与文明', 17, 166, '#2A2C31', '#fff', ''), ('规训与惩罚', 18, 166, '#6B5A4A', '#fff', ''), ('古典时代疯狂史', 26, 170, '#F4F4F2', '#17181B', ''), ('逻辑学导论', 28, 176, '#CFCBB8', '#2B2C28', ''), ('见证疯狂', 19, 156, '#7FD6BE', '#1D3A34', ''), ('GEORGE ORWELL  1984', 20, 178, '#DB3B33', '#fff', ''), ('LISA RANDALL', 21, 168, '#1D8C94', '#F3D64E', ''), ('THE RED BOOK', 27, 172, '#8E1F22', '#3A0B0D', ''), ('病玫瑰', 21, 162, '#A9E0D2', '#1F4A42', ''),
]
CUT = 25  # on a narrow screen the row breaks here
def books(x=104, base=200):
    s = ''; rows = []
    for k, (t, w, h, bg, ink, foot) in enumerate(BOOKS):
        if k == CUT: rows.append(s); mid = x; s = ''
        y = base - h; latin = t.isascii(); size = min(w * .62, 13.5) if not latin else w * .6
        s += f'<g class="read"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/>'
        if foot: s += f'<rect x="{x}" y="{base - 40}" width="{w}" height="40" fill="{foot}"/>'
        s += f'<rect x="{x}" y="{y}" width="2.4" height="{h}" fill="#fff" opacity=".25"/><rect x="{x + w - 2.6}" y="{y}" width="2.6" height="{h}" fill="#000" opacity=".2"/>'
        cx = x + w / 2
        if latin: s += f'<text transform="translate({cx} {y + 10}) rotate(90)" y="{size * .35:.1f}" font-size="{size:.1f}" font-family="Bricolage Grotesque, sans-serif" font-weight="800" fill="{ink}" textLength="{min(h - 24, len(t) * size * .62):.0f}">{t}</text>'
        else:
            step = min(size * 1.12, (h - 56) / len(t)); size = min(size, step)
            s += ''.join(f'<text x="{cx}" y="{y + 14 + size * .8 + i * step:.1f}" text-anchor="middle" font-size="{size:.1f}" fill="{ink}">{c}</text>' for i, c in enumerate(t))
        s += '</g>'; x += w + .6
    return rows + [s], mid, x

def night(x, y, w, h):
    """The starry night, built out of bricks."""
    import math
    n, m = 20, 16; a, b = w / n, h / m; s = ''; rnd = random.Random(88)
    for j in range(m):
        for i in range(n):
            u, v = i + .5, j + .5
            c = '#173B7A' if math.sin(u * .9 + math.sin(v * .8) * 2.2) > .1 else '#2C66B0'
            d = math.hypot(u - 10, v - 6.4); q = math.atan2(v - 6.4, u - 10)
            if d < 4.4: c = '#CFE0E4' if math.sin(d * 2.1 - q * 1.6) > .15 else '#3F83C4'
            if math.hypot(u - 17, v - 3) < 2.4: c = '#F3CB3E'
            if math.hypot(u - 17, v - 3) < 1.2: c = '#FBE99A'
            for sx, sy in ((3, 3), (6.5, 1.6), (13.5, 2), (4.6, 7.4)):
                if math.hypot(u - sx, v - sy) < 1.1: c = '#F6E07A'
            if v > 11.4 + math.sin(u * .5) * 1.1: c = rnd.choice(['#1E4A5C', '#27606A', '#1B3A56'])
            if v > 13.4: c = rnd.choice(['#14263F', '#1D3A4C', '#14263F', '#E0A93E' if rnd.random() < .5 else '#14263F'])
            if abs(u - 2.4) < max(0, (v - 5) * .17): c = '#10201F'
            s += f'<path d="M{x + i * a:.1f} {y + j * b:.1f}h{a + .2:.2f}v{b + .2:.2f}h-{a + .2:.2f}Z" fill="{c}"/><circle cx="{x + u * a:.1f}" cy="{y + v * b:.1f}" r="{a * .28:.1f}" fill="#fff" opacity=".13"/>'
    return f'<rect x="{x - 6}" y="{y - 6}" width="{w + 12}" height="{h + 12}" fill="#15161A"/>{s}'

def cabinet(x, base=200):
    """The jewellery box: three arched doors of gilt lattice, two drawers."""
    s = f'<path d="M{x} {base - 142}h226v10h-226Z" fill="#5A2C1B"/><path d="M{x + 6} {base - 132}h214v126h-214Z" fill="#7A3E26"/><path d="M{x} {base - 10}h226v10h-226Z" fill="#5A2C1B"/>'
    for k in range(3):
        a = x + 14 + k * 68; lat = ''.join(f'<path d="M{a + 7 + i * 9} {base - 132}l70 76M{a + 7 + i * 9} {base - 132}l-70 76"/>' for i in range(-1, 8))
        d = f'M{a + 7} {base - 54}V{base - 100}Q{a + 7} {base - 120} {a + 31} {base - 120}T{a + 55} {base - 100}V{base - 54}Z'
        s += f'<path d="M{a} {base - 126}h62v80h-62Z" fill="#8A4A2E" stroke="#5A2C1B" stroke-width="1.6"/><path d="{d}" fill="#2C1510"/><clipPath id="d{k}"><path d="{d}"/></clipPath><g clip-path="url(#d{k})">'
        for j in range(3): s += f'<path d="M{a + 16 + j * 13} {base - 118}q-3 {26 + j * 5} 4 {40 + j * 4}q8 -14 5 -{42 + j * 3}" fill="none" stroke="{["#F0D48A", "#E9EDF0", "#D88A80"][(j + k) % 3]}" stroke-width="1.5" stroke-dasharray="2.2 1.4"/><circle class="gem" style="animation-delay:{(k * 3 + j) * .7:.1f}s" cx="{a + 20 + j * 13}" cy="{base - 74 + j * 4}" r="2.6" fill="#fff"/>'
        s += f'<g fill="none" stroke="#D9B36A" stroke-width=".9" opacity=".85">{lat}</g></g><path d="{d}" fill="none" stroke="#5A2C1B" stroke-width="2"/>'
    for k in range(2):
        a = x + 14 + k * 102; s += f'<path d="M{a} {base - 40}h96v26h-96Z" fill="#8A4A2E" stroke="#5A2C1B" stroke-width="1.6"/><path d="M{a + 34} {base - 27}q14 8 28 0" fill="none" stroke="#D9B36A" stroke-width="2.6"/>'
    # glasses cases and glasses left on top
    s += f'<path d="M{x + 14} {base - 142}q2-20 30-20q26 0 30 20Z" fill="#ECEDEF"/><path d="M{x + 14} {base - 142}q26-10 60 0Z" fill="#CDD1D5"/><g fill="none" stroke="#22252A" stroke-width="3"><circle cx="{x + 118}" cy="{base - 151}" r="9"/><circle cx="{x + 142}" cy="{base - 151}" r="9"/><path d="M{x + 127} {base - 153}h6M{x + 109} {base - 153}l-5-5h44"/></g><g fill="none" stroke="#C0392F" stroke-width="3.4"><ellipse cx="{x + 178}" cy="{base - 150}" rx="11" ry="8"/><ellipse cx="{x + 205}" cy="{base - 150}" rx="11" ry="8"/><path d="M{x + 189} {base - 152}h5"/></g>'
    return s

def watch(x, y):
    """His watch. The strap is pale green leather, and it is more than an hour slow, and it is still going."""
    ticks = ''.join(f'<path d="M0-17V-14" transform="rotate({k * 30})" stroke="#4C5A52" stroke-width="1.6"/>' for k in range(12))
    return (f'<g transform="translate({x} {y}) rotate(-8)"><path d="M-88-6.5Q-91 0-88 6.5L-20 9.500V-9.500ZM112-5Q121 0 112 5L20 9.500V-9.500Z" fill="#B7D3BE"/><path d="M-80-4L-22-6.500M-80 4L-22 6.500M110-3L22-6.500M110 3L22 6.500" stroke="#DCEBDD" stroke-width="1" stroke-dasharray="3 2"/><path d="M62 0h2m6 0h2m6 0h2m6 0h2m6 0h2" stroke="#5F7F69" stroke-width="2.4" stroke-linecap="round"/>'
            f'<path d="M-88-7H-100V7H-88M-88 0H-101" fill="none" stroke="#AEB4B7" stroke-width="2.4"/><circle r="23" fill="#C9CED0"/><circle r="20" fill="#FBFAF5"/><path d="M23-3h4v6h-4Z" fill="#AEB4B7"/><g transform="rotate(8)">{ticks}<g class="hh" transform="rotate(304)"><path d="M0 2V-10" stroke="#22302A" stroke-width="3" stroke-linecap="round"/></g><g class="mm" transform="rotate(48)"><path d="M0 3V-15" stroke="#22302A" stroke-width="2" stroke-linecap="round"/></g><g class="ss"><path d="M0 5V-16" stroke="#C23A22" stroke-width="1"/></g><circle r="2" fill="#22302A"/></g></g>')

def spinner(x, base=200):
    """The orange-crowned thing off the 3D printer, which turns."""
    petals = ''.join(f'<path class="petal" style="--k:{k};animation-delay:-{k * .75}s" d="M-9 0Q-8 15 0 15T9 0Z" fill="#F0823A" stroke="#C65C1B" stroke-width="1"/>' for k in range(8))
    return (f'<g transform="translate({x} {base})"><ellipse cy="-7" rx="50" ry="8" fill="#E9E3D4"/><path d="M-50-7v3q0 6 50 6t50-6v-3Z" fill="#CFC8B6"/><path d="M-15-72H15V-9Q0-4-15-9Z" fill="#1F3E9A"/><path d="M-15-72h6v65q-4 0-6-2Z" fill="#3C5DBB"/><ellipse cy="-86" rx="44" ry="9" fill="#C65C1B"/><path d="M-38-90Q0-112 38-90Q20-80 0-80T-38-90Z" fill="#F0823A"/><g transform="translate(0 -88)">{petals}</g></g>')

def monster(x, base=200):
    """The brown furry one, all hair and two horns."""
    rnd = random.Random(3); import math; s = ''
    for ring in range(6, 0, -1):
        for k in range(ring * 7):
            q = k / (ring * 7) * math.tau; a, b = x + math.cos(q) * ring * 4.2, base - 33 + math.sin(q) * ring * 4.7
            s += f'<path d="M{a:.1f} {b:.1f}q{math.cos(q) * 3 + rnd.uniform(-2, 2):.1f} 3 {math.cos(q) * 5 + rnd.uniform(-2, 2):.1f} {min(8 + rnd.uniform(-2, 2), base - 1 - b):.1f}"/>'
    return (f'<g class="monster"><path d="M{x - 17} {base - 56}Q{x - 25} {base - 66} {x - 20} {base - 76}Q{x - 11} {base - 70} {x - 7} {base - 60}ZM{x + 17} {base - 56}Q{x + 25} {base - 66} {x + 20} {base - 76}Q{x + 11} {base - 70} {x + 7} {base - 60}Z" fill="#E9D9B8"/><ellipse cx="{x}" cy="{base - 31}" rx="27" ry="31" fill="#6B4630"/><g fill="none" stroke="#8C6244" stroke-width="2.4" stroke-linecap="round">{s}</g>'
            f'<circle cx="{x - 9}" cy="{base - 40}" r="7.5" fill="#fff"/><circle cx="{x + 9}" cy="{base - 40}" r="7.5" fill="#fff"/><circle cx="{x - 7.5}" cy="{base - 39}" r="3.4" fill="#17181B"/><circle cx="{x + 7.5}" cy="{base - 39}" r="3.4" fill="#17181B"/><path d="M{x - 8} {base - 24}q8 6 16 0" fill="none" stroke="#2A1810" stroke-width="2.6" stroke-linecap="round"/><path d="M{x - 5} {base - 22}l2 5l3-4Z" fill="#fff"/></g>')

(ROW_A, ROW_B), MID, END = books()
END += 8
def piece(cls, x, w, inside): return f'<svg class="{cls}" style="--w:{w:.1f}" viewBox="{x:.1f} 0 {w:.1f} 217" aria-hidden="true">{inside}<g transform="translate({x:.1f} 0)">{plank(w, 200)}</g></svg>'
LOW = (piece('low-a', 0, MID, f'{night(8, 108, 84, 80)}<path d="M4 194h92v6h-92Z" fill="#15161A"/>{ROW_A}{watch(395, 176)}')
       + piece('low-b', MID, END - MID, ROW_B + spinner(MID + 66))
       + piece('low-c', END, 1200 - END, monster(END + 32) + cabinet(1200 - 226 - 26)))

def braid(d, a, c): return f'<path d="{d}" fill="none" stroke="{a}" stroke-width="7" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{c}" stroke-width="6" stroke-dasharray="3.4 5"/>'
def tassel(x, y, a, c): return f'<g transform="translate({x} {y})"><circle r="6.5" fill="{a}"/><path d="M-6 4L-9 44H9L6 4Z" fill="{a}"/><path d="M-4 8L-6 43M0 8V43M4 8L6 43" stroke="{c}" stroke-width="1.6"/><path d="M-6 6H6" stroke="{c}" stroke-width="2.6"/></g>'
CORDS = ('<svg class="cords" viewBox="0 0 60 520" aria-hidden="true">'
         f'<g class="sway b">{braid("M30 6Q14 60 18 200T16 400", "#D9A92F", "#F8F2DF")}{tassel(16, 404, "#E0B02E", "#F6DD8A")}</g>'
         f'<g class="sway">{braid("M30 6Q42 90 36 240T40 452", "#B92B2E", "#F6EFE4")}{tassel(40, 456, "#C23337", "#F3C9C4")}</g>'
         f'<g class="sway c">{braid("M30 6Q26 120 28 230T27 350", "#1F2F78", "#D9A92F")}{tassel(27, 354, "#24379A", "#7F92E0")}</g><circle cx="30" cy="7" r="6" fill="#C99E66"/><circle cx="30" cy="7" r="3" fill="#8A6535"/></svg>')
BADGE = ('<svg class="badge" viewBox="0 0 90 330" aria-hidden="true"><g class="sway"><path d="M45 4Q30 110 38 212" fill="none" stroke="#F2F5F8" stroke-width="10"/><path d="M45 4Q58 110 50 212" fill="none" stroke="#1D4FA3" stroke-width="10"/><path d="M49 24V196" stroke="#8FB4E8" stroke-width="1.6" stroke-dasharray="9 7"/>'
         '<path d="M36 208h16v10h-16Z" fill="#9BA2A8"/><circle cx="44" cy="226" r="7" fill="none" stroke="#B7BDC2" stroke-width="3"/><g transform="translate(0 232)"><rect x="3" width="84" height="62" rx="3" fill="#FCFCFA" stroke="#C9CED2"/><path d="M3 3q0-3 3-3H84q3 0 3 3V14H3Z" fill="#1B2A44"/><path d="M22 27H68" stroke="#24272C" stroke-width="5"/><path d="M28 38H62M34 46H56" stroke="#9AA0A6" stroke-width="2.4"/></g></g><circle cx="45" cy="6" r="6" fill="#C99E66"/><circle cx="45" cy="6" r="3" fill="#8A6535"/></svg>')

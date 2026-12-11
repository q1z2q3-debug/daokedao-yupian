# -*- coding: utf-8 -*-
"""图二：义理 SVG 760x400（玉篇版）。用法 python3 scripts/fig/fig2.py [n...]"""
import os, sys

PAPER = '#F7F4EE'
INK = '#25211D'
FADE = '#7C6D5C'
ZHE = '#994433'
LINE = '#D9CFBF'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'docs', 'assets', 'fig2')
FONT = 'RunzeSerif,Noto Serif SC,Songti SC,serif'


def svg_open():
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="760" height="400" viewBox="0 0 760 400">'
            '<rect width="760" height="400" fill="%s"/>' % PAPER)


def T(x, y, s, size=15, col=INK, anchor='middle', bold=False):
    w = ' font-weight="700"' if bold else ''
    return ('<text x="%s" y="%s" font-family="%s" font-size="%s" fill="%s" text-anchor="%s"%s>%s</text>'
            % (x, y, FONT, size, col, anchor, w, s))


def L(x1, y1, x2, y2, sw=1, col=INK):
    return '<path d="M%s,%s L%s,%s" stroke="%s" stroke-width="%s" fill="none"/>' % (x1, y1, x2, y2, col, sw)


def C(cx, cy, r, col=INK, sw=1, fill='none'):
    return '<circle cx="%s" cy="%s" r="%s" stroke="%s" stroke-width="%s" fill="%s"/>' % (cx, cy, r, col, sw, fill)


def R(x, y, w, h, col=INK, sw=1):
    return ('<rect x="%s" y="%s" width="%s" height="%s" stroke="%s" stroke-width="%s" fill="none"/>'
            % (x, y, w, h, col, sw))


def seal(x=690, y=330, s=26):
    return ('<rect x="%s" y="%s" width="%s" height="%s" fill="%s"/>'
            '<text x="%s" y="%s" font-family="%s" font-size="%s" fill="%s" text-anchor="middle">潤</text>'
            '<text x="%s" y="%s" font-family="%s" font-size="%s" fill="%s" text-anchor="middle">澤</text>'
            % (x, y, s, s, ZHE, x + s / 2, y + s * 0.42, FONT, s * 0.55, PAPER,
               x + s / 2, y + s * 0.92, FONT, s * 0.55, PAPER))


def head(t):
    return T(380, 28, t, 12, FADE)


def f001():
    s = [svg_open(), head('导读一　偏旁有定体')]
    s.append(T(210, 120, '玉', 86, INK, bold=True))
    s.append(L(300, 120, 380, 120, 1, FADE))
    s.append('<path d="M382,116 L392,120 L382,124" stroke="%s" stroke-width="1" fill="none"/>' % FADE)
    s.append(T(470, 96, '王', 62, ZHE, bold=True))
    s.append(T(470, 156, '＋', 24, FADE))
    s.append(T(470, 196, '丶', 44, ZHE, bold=True))
    s.append(T(470, 240, '＝ 玉', 22, INK))
    s.append(T(210, 210, '偏旁定，则触类而长', 15, FADE))
    s.append(T(210, 238, '玉从王，加点以别之', 13, FADE))
    s.append(L(60, 290, 520, 290, 1, LINE))
    s.append(T(210, 320, '五百四十二部，部各有定体；体定而后字有定形。', 13, INK))
    s.append(T(210, 348, '故玉篇冠篆书偏旁於总目，非为观美，为字学立骨。', 13, ZHE))
    s.append(seal())
    return ''.join(s) + '</svg>'


def f002():
    s = [svg_open(), head('导读二　五百四十二部')]
    for i in range(30):
        w = 10
        x = 60 + i * 12.4
        n = [8, 14, 13, 13, 10, 10, 11, 3, 29, 19, 17, 5, 1, 22, 33, 20, 11, 16, 1, 27, 28, 14, 26, 12, 10, 15, 7, 11, 40, 36][i]
        h = n * 5.2
        s.append('<rect x="%s" y="%s" width="%s" height="%s" fill="%s"/>' % (x, 300 - h, w, h, ZHE if n >= 30 else FADE))
        s.append(T(x + 4, 320, str(i + 1), 8, FADE, anchor='middle'))
    s.append(L(60, 300, 460, 300, 1, INK))
    s.append(T(260, 348, '三十卷部数（卷四、卷十一、卷十四题记阙）', 12, FADE))
    s.append(T(560, 130, '542', 40, ZHE, bold=True))
    s.append(T(560, 160, '部', 16, FADE))
    s.append(T(560, 220, '三十卷', 16, INK))
    s.append(T(560, 250, '二万二千', 13, FADE))
    s.append(T(560, 272, '余字', 13, FADE))
    s.append(seal())
    return ''.join(s) + '</svg>'


def f003():
    s = [svg_open(), head('导读三　卷一八部之次')]
    bu = ['一', '上', '示', '二', '三', '王', '玉', '與']
    for i, b in enumerate(bu):
        x = 70 + i * 52
        s.append(C(x, 150, 22, INK, 1))
        s.append(T(x, 158, b, 20, INK))
        if i < 7:
            s.append(T(x + 26, 156, '→', 14, FADE))
    s.append(T(240, 210, '卷一部次：一　上　示　二　三　王　玉　與', 13, INK))
    s.append(T(240, 240, '八部自「一」始，而「與」终卷一', 12, FADE))
    s.append(L(60, 270, 520, 270, 1, LINE))
    s.append(T(240, 300, '部次非以字数多少为序，而以字形相从为序：', 12, INK))
    s.append(T(240, 328, '王玉與三字皆从一王，故相属。', 12, ZHE))
    s.append(seal())
    return ''.join(s) + '</svg>'


def f004():
    s = [svg_open(), head('一部之象　道立於一')]
    s.append(L(120, 190, 560, 190, 6, INK))
    s.append(C(120, 190, 5, ZHE, 1, ZHE))
    s.append(T(120, 232, '始', 13, FADE))
    s.append(T(560, 232, '末', 13, FADE))
    s.append(T(340, 150, '一', 30, ZHE, bold=True))
    s.append(L(120, 260, 560, 260, 1, LINE))
    s.append(T(340, 296, '惟初太始，道立於一，造分天地，化成万物。', 13, INK))
    s.append(T(340, 324, '天得一以清，地得一以寧——诸字皆自一始。', 13, ZHE))
    s.append(seal())
    return ''.join(s) + '</svg>'


def f005():
    s = [svg_open(), head('上部之象　指事相形')]
    s.append(L(160, 240, 420, 240, 5, INK))
    s.append(L(300, 150, 340, 150, 5, ZHE))
    s.append(T(330, 130, '上', 24, ZHE, bold=True))
    s.append(T(290, 196, '一画在上，一画在下', 12, FADE))
    s.append(L(500, 240, 560, 240, 5, INK))
    s.append(L(522, 300, 538, 300, 5, ZHE))
    s.append(T(530, 330, '下', 20, ZHE))
    s.append(T(240, 300, '上下同部而相形：所指在上则上，在下则下。', 13, INK))
    s.append(T(240, 328, '此指事之始，非象形也。', 13, ZHE))
    s.append(seal())
    return ''.join(s) + '</svg>'


def f006():
    s = [svg_open(), head('示部之象　天垂象示人')]
    s.append(L(220, 140, 420, 140, 4, INK))
    s.append(L(200, 190, 440, 190, 4, INK))
    for x in (270, 320, 370):
        s.append(L(x, 210, x - 8, 270, 3, ZHE))
    s.append(T(320, 116, '二（上天下地）', 11, FADE))
    s.append(T(470, 250, '三垂：日月星', 12, FADE))
    s.append(T(150, 250, '示', 34, INK, bold=True))
    s.append(L(120, 290, 520, 290, 1, LINE))
    s.append(T(320, 320, '天垂象，见吉凶，所以示人也。', 13, INK))
    s.append(T(320, 348, '示部一百四十五字，皆神事祭祀福祚——礼之根也。', 13, ZHE))
    s.append(seal())
    return ''.join(s) + '</svg>'


def f007():
    s = [svg_open(), head('二部之象　一之对')]
    s.append(L(150, 150, 470, 150, 4, INK))
    s.append(L(150, 230, 470, 230, 4, INK))
    s.append(T(150, 138, '天', 12, FADE))
    s.append(T(150, 258, '地', 12, FADE))
    s.append(T(520, 190, '二', 34, ZHE, bold=True))
    s.append(L(120, 290, 520, 290, 1, LINE))
    s.append(T(320, 320, '二，地之数也。一立其始，二立其对。', 13, INK))
    s.append(T(320, 348, '两仪既分，而数生焉；故二部之字多取偶义。', 13, ZHE))
    s.append(seal())
    return ''.join(s) + '</svg>'


FIGS = {1: f001, 2: f002, 3: f003, 4: f004, 5: f005, 6: f006, 7: f007}


def build(n):
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, '%03d.svg' % n)
    open(p, 'w', encoding='utf-8').write(FIGS[n]())
    print('fig2', n, '->', p)


if __name__ == '__main__':
    ns = [int(a) for a in sys.argv[1:]] or sorted(FIGS)
    for n in ns:
        build(n)

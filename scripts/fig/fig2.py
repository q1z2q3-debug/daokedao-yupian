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


def f008():
    s = [svg_open(), head('三部之象　三画天地人')]
    for i, (y, lab) in enumerate([(120, '天'), (200, '地'), (280, '人')]):
        s.append(L(180, y, 500, y, 4, INK))
        s.append(T(150, y + 6, lab, 13, FADE))
    s.append(T(560, 150, '三', 30, ZHE, bold=True))
    s.append(T(380, 74, '三画既备，参通之者王', 13, INK))
    s.append(L(120, 330, 560, 330, 1, LINE))
    s.append(T(340, 356, '道生一，一生二，二生三，三生万物。', 12, FADE))
    s.append(seal())
    return ''.join(s) + '</svg>'


def f009():
    s = [svg_open(), head('王部之象　一贯三为王')]
    s.append(L(240, 120, 240, 300, 5, INK))
    s.append(L(240, 166, 460, 166, 4, INK))
    s.append(L(240, 254, 460, 254, 4, INK))
    s.append(T(150, 160, '天', 12, FADE))
    s.append(T(150, 250, '地', 12, FADE))
    s.append(T(150, 310, '人', 12, FADE))
    s.append(T(500, 200, '王', 34, ZHE, bold=True))
    s.append(L(120, 330, 560, 330, 1, LINE))
    s.append(T(340, 358, '三画而运其中谓之王：参通天地人者，王也。', 12, INK))
    s.append(seal())
    return ''.join(s) + '</svg>'


def f010():
    s = [svg_open(), head('玉部之象　君子比德於玉')]
    s.append(T(140, 130, '玉', 60, INK, bold=True))
    s.append(C(140, 96, 0, ZHE))
    de = ['仁：温润而泽', '知：缜密以粟', '义：廉而不刿', '礼：垂之如队', '乐：叩之清越', '忠：瑕不揜瑜', '信：孚筠旁达']
    for i, d in enumerate(de):
        s.append(T(300, 80 + i * 34, d, 12, INK if i % 2 == 0 else ZHE, anchor='start'))
    s.append(L(290, 60, 290, 320, 1, LINE))
    s.append(T(560, 140, '五德', 16, FADE))
    s.append(T(560, 170, '七德', 16, FADE))
    s.append(T(560, 206, '九德', 16, FADE))
    s.append(T(560, 240, '皆以玉', 12, FADE))
    s.append(T(560, 262, '为比', 12, FADE))
    s.append(T(400, 360, '石之美者有五德——玉部二百七十七字，皆自此德出。', 11, INK))
    s.append(seal())
    return ''.join(s) + '</svg>'


def f011():
    s = [svg_open(), head('玨部之象　二玉为一玨')]
    s.append(R(150, 130, 70, 70, INK, 1))
    s.append(T(185, 176, '玉', 20, INK))
    s.append(R(250, 130, 70, 70, INK, 1))
    s.append(T(285, 176, '玉', 20, INK))
    s.append(T(360, 175, '＝', 26, FADE))
    s.append(T(430, 175, '玨', 40, ZHE, bold=True))
    s.append(L(120, 260, 560, 260, 1, LINE))
    s.append(T(340, 292, '二玉为一玨，或作㲄；分瑞玉则曰班。', 12, INK))
    s.append(T(340, 322, '底本部题作「與」，所训乃玨——刻本源楷相混，记而不改。', 11, ZHE))
    s.append(seal())
    return ''.join(s) + '</svg>'


def f012():
    s = [svg_open(), head('土部之象　地之吐生物')]
    s.append(L(130, 220, 470, 220, 5, INK))
    s.append(L(300, 220, 300, 130, 4, ZHE))
    s.append(T(320, 190, '吐生', 12, FADE))
    s.append(T(300, 250, '土', 30, ZHE, bold=True))
    s.append(L(120, 280, 560, 280, 1, LINE))
    s.append(T(340, 306, '土者，非地之块之谓，乃地之吐生物之谓。', 12, INK))
    s.append(T(340, 334, '故土部三百五十六字，皆言「生」「载」「封」「平」之事。', 11, ZHE))
    s.append(seal())
    return ''.join(s) + '</svg>'


def f013():
    s = [svg_open(), head('垚部之象　三土为垚')]
    for i in range(3):
        y = 270 - i * 50
        s.append('<ellipse cx="240" cy="%s" rx="70" ry="14" fill="none" stroke="%s" stroke-width="2"/>' % (y, INK))
    s.append(T(240, 300, '三土相累，其高曰垚', 12, FADE))
    s.append(T(430, 180, '垚', 34, ZHE, bold=True))
    s.append(T(430, 220, '土高也', 12, FADE))
    s.append(L(120, 330, 560, 330, 1, LINE))
    s.append(T(340, 356, '高而具德则为堯：善行德义曰堯。', 12, INK))
    s.append(seal())
    return ''.join(s) + '</svg>'


def f014():
    s = [svg_open(), head('堇部之象　草与黏土，以声附部')]
    s.append(T(170, 120, '堇', 44, INK, bold=True))
    s.append(T(170, 165, '居隐切：草也', 12, FADE))
    s.append(T(170, 190, '又巨巾切：黏土也', 12, FADE))
    s.append(L(300, 100, 300, 300, 1, LINE))
    s.append(T(430, 110, '堇为声符', 14, ZHE))
    for i, c in enumerate(['難', '艱']):
        s.append(T(430 + i * 90, 160, c, 30, INK))
    s.append(T(430, 230, '难、艰，皆从堇声', 12, FADE))
    s.append(T(430, 258, '故玉篇以声附部', 12, FADE))
    s.append(L(120, 320, 560, 320, 1, LINE))
    s.append(T(340, 350, '底本部名失写，据训校为堇部——以形附部之外，尚有以声附部。', 11, INK))
    s.append(seal())
    return ''.join(s) + '</svg>'


def f015():
    s = [svg_open(), head('里部之象　五家为轨，十轨为里')]
    for i in range(5):
        s.append(R(120 + i * 62, 120, 52, 52, INK, 1))
        s.append(T(146 + i * 62, 152, '家', 12, FADE))
    s.append(T(300, 200, '五家为轨', 12, FADE))
    s.append(T(160, 240, '十轨为里', 13, ZHE))
    s.append(T(430, 150, '里', 40, ZHE, bold=True))
    s.append(T(430, 210, '邑里也', 13, INK))
    s.append(L(120, 300, 560, 300, 1, LINE))
    s.append(T(340, 330, '里者，非道路之里之谓，乃五家十轨所聚之里之谓。', 11, INK))
    s.append(seal())
    return ''.join(s) + '</svg>'


def f016():
    s = [svg_open(), head('田部之象　树谷曰田')]
    s.append(R(140, 120, 160, 160, INK, 1))
    s.append(L(220, 120, 220, 280, 1, INK))
    s.append(L(140, 200, 300, 200, 1, INK))
    s.append(T(220, 300, '树谷曰田：一纵一横，井之形也', 11, FADE))
    s.append(T(400, 140, '田', 30, ZHE, bold=True))
    s.append(T(400, 180, '土也、地也', 12, INK))
    s.append(T(400, 206, '说文：陈也', 12, FADE))
    s.append(T(400, 240, '畿：天子千里', 11, FADE))
    s.append(T(400, 262, '甸：畿甸也', 11, FADE))
    s.append(T(400, 284, '畝：步百为畝', 11, FADE))
    s.append(L(120, 330, 560, 330, 1, LINE))
    s.append(T(340, 356, '田部八十一字，皆言「界」「治」「量」之事：田有畔，田有畛。', 11, INK))
    s.append(seal())
    return ''.join(s) + '</svg>'


def f017():
    s = [svg_open(), head('丠部之象　土高曰丘')]
    s.append('<path d="M160,270 Q200,190 240,150 Q280,190 320,270" fill="none" stroke="%s" stroke-width="3"/>' % INK)
    s.append(L(140, 270, 340, 270, 2, INK))
    s.append(T(240, 300, '土高曰丘', 12, FADE))
    for i, c in enumerate(['丠', '㐀', '丘']):
        s.append(T(420, 140 + i * 56, c, 26, INK))
    s.append(T(490, 160, '一训三形', 12, ZHE))
    s.append(T(420, 300, '虚：大丘也，今作墟', 11, FADE))
    s.append(L(120, 330, 560, 330, 1, LINE))
    s.append(T(340, 356, '丘之三体并收，玉篇不以异体重出为嫌——此其宽也。', 11, INK))
    s.append(seal())
    return ''.join(s) + '</svg>'


def _std(title, main, l1, l2, l3, foot, foot2):
    s = [svg_open(), head(title)]
    s += main
    s.append(L(120, 300, 560, 300, 1, LINE))
    s.append(T(340, 330, foot, 12, INK))
    s.append(T(340, 356, foot2, 11, ZHE))
    s.append(seal())
    return ''.join(s) + '</svg>'


def f018():
    main = [T(200, 150, '京', 48, INK, bold=True),
            T(200, 200, '绝高为之京', 11, FADE),
            T(200, 226, '人力所作，故曰大', 11, FADE),
            T(430, 150, '就', 36, ZHE, bold=True),
            T(430, 190, '成也、即也、久也', 11, FADE),
            T(430, 216, '成就以终也', 11, FADE)]
    return _std('京部之象　绝高为之京', main, 0, 0, 0,
                '京者，绝高而人力所作：高非天成，乃人成。', '故京部与就同部：京为所成之形，就为成之之事。')


def f019():
    main = [R(150, 130, 160, 120, INK, 1),
            T(230, 200, '冂', 30, ZHE, bold=True),
            T(230, 270, '林外曰冂，象远界', 11, FADE),
            T(400, 150, '市', 26, INK),
            T(400, 190, '祝融作市', 11, FADE),
            T(400, 230, '央', 26, INK),
            T(400, 268, '中央，一曰久', 11, FADE)]
    return _std('冂部之象　象远界', main, 0, 0, 0,
                '冂者，界也；市者，聚也；央者，中也。', '界而后有聚，聚而后有中：三部之义相次。')


def f020():
    main = [R(150, 140, 220, 110, INK, 1),
            R(170, 160, 180, 90, INK, 1),
            T(260, 210, '郭', 26, ZHE, bold=True),
            T(260, 275, '外城曰郭', 11, FADE),
            T(430, 150, '都', 24, INK),
            T(430, 190, '城', 24, INK),
            T(430, 230, '堵', 24, INK),
            T(430, 268, '陴·墉', 20, INK)]
    return _std('郭部之象　外城曰郭', main, 0, 0, 0,
                '郭为外城，都为采地，城堵陴墉皆城之事。', '底本部名阙，据训「今作郭」校为郭部，记而不改。')


def f021():
    main = [T(190, 150, '四井为邑', 13, FADE),
            T(190, 190, '五家为邻', 13, FADE),
            T(190, 226, '百家为鄼', 13, FADE),
            T(190, 262, '秦三十六郡', 13, FADE),
            T(420, 160, '邑', 40, ZHE, bold=True),
            T(420, 205, '国也', 13, INK),
            T(420, 240, '二百七十八字', 11, FADE)]
    return _std('邑部之象　四井为邑', main, 0, 0, 0,
                '邑部之字，皆自「聚」与「界」二义出：聚而成邑，界而成邦。', '自邑而邻、而鄼、而郡，聚之四级也。')


def f022():
    main = [T(180, 150, '司', 44, INK, bold=True),
            T(180, 200, '司者，主也', 12, FADE),
            T(180, 226, '臣司事于外', 11, FADE),
            T(400, 150, '伺', 30, ZHE, bold=True),
            T(400, 195, '候也、察也', 11, FADE),
            T(400, 240, '詞', 30, INK),
            T(400, 282, '意内而言外', 11, FADE)]
    return _std('司部之象　司者主也', main, 0, 0, 0,
                '司为主，伺为察，词为言：主之、察之、言之，一事之三节。', '司部四字，而「主」义贯之。')


def f023():
    main = [T(200, 140, '一', 24, INK), T(200, 200, '十', 24, INK),
            T(250, 175, '推一合十', 11, FADE),
            T(420, 150, '士', 40, ZHE, bold=True),
            T(420, 195, '事也', 13, INK),
            T(420, 230, '通古今、辩不然', 11, FADE),
            T(420, 256, '谓之仕', 11, FADE)]
    return _std('士部之象　推一合十曰士', main, 0, 0, 0,
                '数始於一，终於十；推一合十，则事通矣。', '故士者，非位之谓，乃能事之谓也。')


def f024():
    main = [T(180, 130, '人', 46, INK, bold=True),
            T(180, 175, '惟人万物之灵', 12, FADE),
            T(180, 200, '天地所生，惟人所贵', 11, FADE),
            T(180, 240, '五百二十一字', 12, ZHE),
            T(180, 266, '全书最大部', 11, FADE),
            T(430, 120, '德：仁·儒·俊·杰·俭', 11, INK, anchor='start'),
            T(430, 148, '职：仕·僚·候·保', 11, INK, anchor='start'),
            T(430, 176, '态：傲·僪·偞', 11, INK, anchor='start'),
            T(430, 204, '行：僮·傂·偂', 11, INK, anchor='start')]
    return _std('人部之象　惟人万物之灵', main, 0, 0, 0,
                '人部五百二十一字，以「德、职、态、行」四层统之。', '一部之量，即一社会之量。')


def f025():
    main = [T(180, 150, '儿', 46, ZHE, bold=True),
            T(180, 200, '仁人也', 12, FADE),
            T(180, 226, '人在下，故诘屈', 11, FADE),
            T(400, 140, '兒', 30, INK), T(400, 175, '孺子也', 11, FADE),
            T(400, 220, '兀', 30, INK), T(400, 255, '高而上平', 11, FADE),
            T(400, 290, '亮：朗也、信也', 11, FADE)]
    return _std('儿部之象　儿者仁人也', main, 0, 0, 0,
                '儿为人之在下者：在下则诘屈，诘屈而后能仁。', '故儿部十字，皆言「幼」「高」「信」「免」之事。')


def f026():
    main = [T(180, 140, '父', 46, INK, bold=True),
            T(180, 190, '矩也', 13, FADE),
            T(180, 216, '家长率教者也', 11, FADE),
            T(400, 130, '爹　爸　爺　㸙', 20, INK),
            T(400, 170, '皆父之称', 12, ZHE),
            T(400, 210, '父之训在「率教」', 11, FADE),
            T(400, 236, '不在「生」', 11, FADE)]
    return _std('父部之象　家长率教者也', main, 0, 0, 0,
                '父者，非生之谓，乃率教之谓也。', '五字皆父之称，而训只「矩」一字：率教者以矩。')


def f027():
    main = [T(180, 140, '臣', 44, INK, bold=True),
            T(180, 190, '牵也，事君也', 12, FADE),
            T(180, 216, '白虎通：臣者，繵也', 11, FADE),
            T(180, 242, '属志目坚固也', 11, FADE),
            T(410, 150, '臧', 26, ZHE), T(410, 185, '善也', 11, FADE),
            T(410, 225, '臦', 26, INK), T(410, 260, '乖也', 11, FADE)]
    return _std('臣部之象　牵也事君也', main, 0, 0, 0,
                '臣者，非位之谓，乃牵而事君之谓也。', '臧为善、臦为乖：一正一反，而皆为臣之事。')


def f028():
    main = [T(180, 140, '男', 44, INK, bold=True),
            T(180, 190, '从田从力', 12, FADE),
            T(180, 216, '言男力于田', 11, FADE),
            T(400, 130, '舅', 26, INK), T(400, 165, '母之兄弟', 11, FADE),
            T(400, 210, '甥', 26, INK), T(400, 245, '姊妹之子', 11, FADE),
            T(400, 290, '嬲：戏相扰', 11, FADE)]
    return _std('男部之象　男任也', main, 0, 0, 0,
                '男者，非性之谓，乃任事之谓：力于田，任王者事。', '舅甥二字，皆因男而系亲属。')


def f029():
    main = [T(190, 150, '民', 46, INK, bold=True),
            T(190, 200, '众氓也', 13, FADE),
            T(190, 226, '后非民罔使', 11, FADE),
            T(420, 160, '氓', 32, ZHE, bold=True),
            T(420, 205, '民之；氓之蚩蚩', 11, FADE)]
    return _std('民部之象　众氓也', main, 0, 0, 0,
                '民为总名，氓为流民：一居一徙，而同为所使。', '二字之部，而立治民之基。')


def f030():
    main = [T(180, 140, '夫', 44, INK, bold=True),
            T(180, 190, '丈夫', 12, FADE),
            T(180, 216, '夫三为屋，一家田为一夫', 10, FADE),
            T(410, 130, '规', 26, ZHE), T(410, 165, '正圜之器', 11, FADE),
            T(410, 210, '替', 26, INK), T(410, 245, '废也', 11, FADE)]
    return _std('夫部之象　丈夫与一夫', main, 0, 0, 0,
                '夫有二义：人为丈夫，田为一夫——人与田同量。', '规为准绳之始，替为废坠之忧：一立一废。')


def f031():
    main = [T(190, 150, '予', 44, INK, bold=True),
            T(190, 200, '我也；推予前人也', 11, FADE),
            T(420, 150, '舒', 32, ZHE, bold=True),
            T(420, 195, '叙也，舒緩也', 11, FADE)]
    return _std('予部之象　推予前人也', main, 0, 0, 0,
                '予为自谓，又为推予：一内一外，而皆出於己。', '舒者，推之而使缓：予之义至此而广。')


def f032():
    main = [T(190, 140, '我', 44, INK, bold=True),
            T(190, 190, '施身自谓也', 12, FADE),
            T(420, 140, '義', 32, ZHE, bold=True),
            T(420, 185, '己之威仪；仁义', 11, FADE),
            T(420, 225, '羛：墨翟书义字', 11, FADE)]
    return _std('我部之象　施身自谓', main, 0, 0, 0,
                '我者，自谓之辞；义者，自处之则。', '自谓而后有自处：我部四字，而立一身之则。')


def f033():
    main = [T(180, 140, '身', 44, INK, bold=True),
            T(180, 190, '躳也', 12, FADE),
            T(180, 222, '躳／躬：身也', 11, FADE),
            T(410, 130, '躯：体也', 11, FADE),
            T(410, 160, '躶：赤体，亦作祼', 11, FADE),
            T(410, 190, '躸：身单貌', 11, FADE),
            T(410, 220, '躿：身长貌', 11, FADE),
            T(410, 262, '二十七字皆言体貌', 11, ZHE)]
    return _std('身部之象　身者躳也', main, 0, 0, 0,
                '身为体之总名，部内诸字皆体之形、体之貌。', '自躯而躶而躸，体之状尽矣。')


def f034():
    main = [T(180, 140, '兄', 44, INK, bold=True),
            T(180, 190, '昆也', 12, FADE),
            T(180, 222, '尔雅：男子先生', 11, FADE),
            T(410, 130, '兢：兢兢，戒慎也', 11, FADE),
            T(410, 160, '说文：竞也，一曰相畏', 11, FADE),
            T(410, 200, '兄以序　兢以敬', 11, ZHE),
            T(410, 262, '长幼之序自此始', 11, ZHE)]
    return _std('兄部之象　兄者昆也', main, 0, 0, 0,
                '男子先生为兄，兄为一家之长。', '一序一敬，兄弟之伦立矣。')


def f035():
    main = [T(180, 140, '弟', 44, INK, bold=True),
            T(180, 190, '次第也', 12, FADE),
            T(180, 222, '男子后生为弟', 11, FADE),
            T(410, 130, '第：今为第几也', 11, FADE),
            T(410, 160, '罤／晜：周人谓兄曰罤', 11, FADE),
            T(410, 200, '兄在前　弟在后', 11, ZHE),
            T(410, 262, '昆弟之名，一序所生', 11, ZHE)]
    return _std('弟部之象　弟者次第也', main, 0, 0, 0,
                '韦束之次第为弟，故弟训次第。', '弟不独后生之称，乃次序之名。')


def f036():
    main = [T(180, 140, '女', 44, INK, bold=True),
            T(180, 190, '妇人也', 12, FADE),
            T(180, 222, '尼与切：男女也', 11, FADE),
            T(410, 120, '姓：姓氏', 11, FADE),
            T(410, 148, '姞、姚、嬀、姜、嬴', 11, FADE),
            T(410, 176, '——上古著姓尽在此部', 11, FADE),
            T(410, 216, '好：美也', 11, FADE),
            T(410, 244, '媞、婉、娃、嫣：形容之属', 11, FADE),
            T(410, 286, '四百一十八字，卷三第二大部', 11, ZHE)]
    return _std('女部之象　女者妇人也', main, 0, 0, 0,
                '女部聚姓、聚形容、聚人事。', '一部之巨，见玉篇之广。')

def f037():
    main = [T(180, 130, '頁', 44, INK, bold=True),
            T(180, 180, '頭也', 12, FADE),
            T(180, 212, '下结切：说文云頭也', 11, FADE),
            T(410, 120, '骨：顱、頂、顙、頡', 11, FADE),
            T(410, 150, '貌：碩、頎、顥、頵', 11, FADE),
            T(410, 180, '用：顧、頓、顫、頮', 11, FADE),
            T(410, 220, '顏：眉面之间', 11, FADE),
            T(410, 250, '顧：瞻也，回首曰顧', 11, FADE),
            T(410, 292, '百九十九字，卷四其次', 11, ZHE)]
    return _std('頁部之象　頁者頭也', main, 0, 0, 0,
                '頁象首形，部内诸字皆首面之事。', '骨、貌、用三层，尽于一百九十九字。')


def f038():
    main = [T(180, 140, '頻', 44, INK, bold=True),
            T(180, 190, '急也', 12, FADE),
            T(180, 222, '国步斯頻', 11, FADE),
            T(410, 130, '说文：水厓也', 11, FADE),
            T(410, 160, '人所賔附，蹙不前而止', 11, FADE),
            T(410, 200, '顰：顰蹙忧愁不乐之状', 11, FADE),
            T(410, 240, '易本作頻，注谓頻蹙之貌', 11, FADE),
            T(410, 282, '一字而蹙迫、蹙眉', 11, ZHE)]
    return _std('頻部之象　頻者急也', main, 0, 0, 0,
                '水厓曰頻，人临之而蹙，故为急。', '蹙迫在步，蹙眉在貌，一义所分。')


def f039():
    main = [T(180, 140, '𩠐', 40, INK, bold=True),
            T(180, 190, '人头也，象形', 12, FADE),
            T(180, 222, '舒酉切', 11, FADE),
            T(410, 130, '首部之「首」为今文', 11, FADE),
            T(410, 160, '𩠐部之「𩠐」为古文', 11, FADE),
            T(410, 200, '一古一今，玉篇并立二部', 11, FADE),
            T(410, 240, '脜：面和也，今为柔字', 11, FADE),
            T(410, 282, '野王案语，旧注存焉', 11, ZHE)]
    return _std('𩠐部之象　𩠐者人头也', main, 0, 0, 0,
                '首之古文作𩠐，与首部并立。', '一字二体，各为一部，此玉篇之宽。')


def f040():
    main = [T(180, 140, '首', 44, INK, bold=True),
            T(180, 190, '古文首也', 12, FADE),
            T(180, 222, '舒酉切', 11, FADE),
            T(410, 130, '䭬：首至地，今作稽', 11, FADE),
            T(410, 165, '——稽首之礼', 11, FADE),
            T(410, 205, '馘：杀而献其首', 11, FADE),
            T(410, 240, '——馘首之刑', 11, FADE),
            T(410, 282, '一头之部，礼与刑并在', 11, ZHE)]
    return _std('首部之象　首者人头也', main, 0, 0, 0,
                '首为身之最上，故礼刑皆著于首。', '稽首以敬，馘首以威，同部而二道。')

def f041():
    main = [T(180, 140, '縣', 44, INK, bold=True),
            T(180, 190, '繫也', 12, FADE),
            T(180, 222, '胡涓切，今俗作懸', 11, FADE),
            T(410, 120, '倒首系于木，是为縣', 11, FADE),
            T(410, 150, '说文：縣，繫也', 11, FADE),
            T(410, 190, '野王：县首于竿头', 11, FADE),
            T(410, 225, '大辟，秦刑也', 11, FADE),
            T(410, 262, '又胡绢切：五鄙为县', 11, FADE),
            T(410, 296, '悬首之刑，转为县邑之名', 11, ZHE)]
    return _std('阙部之象　倒首为縣', main, 0, 0, 0,
                '部首字佚，部训存「倒首」之义。', '一字之转，由刑名而为县邑。')


def f042():
    main = [T(180, 130, '面', 44, INK, bold=True),
            T(180, 180, '颜前也', 12, FADE),
            T(180, 212, '弥箭切', 11, FADE),
            T(410, 120, '䩉：颊也，亦作辅', 11, FADE),
            T(410, 150, '䩊：眉目之间美貌', 11, FADE),
            T(410, 180, '诗「清扬䩊兮」，今作婉', 11, FADE),
            T(410, 215, '靨：靨辅在颊前', 11, FADE),
            T(410, 245, '靦：慙貌', 11, FADE),
            T(410, 275, '靧：洗面，与頮同', 11, FADE),
            T(410, 310, '二十九字，皆面之事', 11, ZHE)]
    return _std('面部之象　面者颜前也', main, 0, 0, 0,
                '面为颜之前，颊、辅、靨附焉。', '貌、色、慙、洗，皆一面的之事。')


def f043():
    main = [T(180, 140, '色', 44, INK, bold=True),
            T(180, 190, '采色也', 12, FADE),
            T(180, 222, '又人颜容也', 11, FADE),
            T(410, 115, '縹色：艵', 11, FADE),
            T(410, 145, '无色：䒍', 11, FADE),
            T(410, 175, '青黑：靘䒌', 11, FADE),
            T(410, 205, '大赤：赩', 11, FADE),
            T(410, 235, '黄病：䒊', 11, FADE),
            T(410, 265, '不悦：艴；俗豔：艶', 11, FADE),
            T(410, 305, '十三字自成一谱', 11, ZHE)]
    return _std('色部之象　色者采色也', main, 0, 0, 0,
                '色兼采色与颜容二义。', '一部之色，自成谱系：缥、无、青黑、赤、黄。')

def f044():
    main = [T(180, 140, '囟', 44, INK, bold=True),
            T(180, 190, '脑盖也', 12, FADE),
            T(180, 222, '象人头会，或作顖', 11, FADE),
            T(410, 120, '巤：毛巤，亦作鬣', 11, FADE),
            T(410, 150, '发在囟上，故巤从囟', 11, FADE),
            T(410, 190, '人脐之字从囟从比', 11, FADE),
            T(410, 220, '取其气所遍也', 11, FADE),
            T(410, 262, '形阙一字，记而不补', 11, FADE),
            T(410, 296, '四字皆首与气之事', 11, ZHE)]
    return _std('囟部之象　囟者脑盖也', main, 0, 0, 0,
                '囟为脑盖，气之所通。', '发在其上，脐应其下，一气所遍。')


def f045():
    main = [T(180, 140, '臣', 40, INK, bold=True),
            T(180, 190, '頥之古文', 12, FADE),
            T(180, 222, '以之切，篆作頥', 11, FADE),
            T(410, 120, '卷三臣：事君之臣', 11, FADE),
            T(410, 150, '卷四臣：頥之古文', 11, FADE),
            T(410, 180, '同名异字，各归其部', 11, FADE),
            T(410, 215, '巸：广臣也，长也，美也', 11, FADE),
            T(410, 250, '广頥即美——下颌宽为美', 11, FADE),
            T(410, 288, '賾：深难见也', 11, ZHE)]
    return _std('臣部之象　臣者頥之古文', main, 0, 0, 0,
                '此臣非事君之臣，乃頥之古形。', '一部三字，辨同形异字之界。')


def f046():
    main = [T(180, 140, '亢', 44, INK, bold=True),
            T(180, 190, '人颈也', 12, FADE),
            T(180, 222, '又高也，直颈莽', 11, FADE),
            T(410, 130, '颈之直者曰亢', 11, FADE),
            T(410, 165, '故兼高、直、强三义', 11, FADE),
            T(410, 205, '䶳：仰也', 11, FADE),
            T(410, 240, '仰首则颈亢', 11, FADE),
            T(410, 280, '一部皆颈与仰之事', 11, ZHE)]
    return _std('亢部之象　亢者人颈也', main, 0, 0, 0,
                '亢为颈，颈直则高，故亢兼高义。', '一颈而三义，字之转在形不在训。')

def f047():
    main = [T(180, 140, '鼻', 44, INK, bold=True),
            T(180, 190, '引气自卑', 12, FADE),
            T(180, 222, '鼻者，肺之使也', 11, FADE),
            T(410, 120, '息：齂、鼾', 11, FADE),
            T(410, 150, '臭：齅，以鼻就臭', 11, FADE),
            T(410, 180, '塞：鼽，病寒鼻塞', 11, FADE),
            T(410, 210, '病：齆、齇、䶌', 11, FADE),
            T(410, 240, '齃：鼻茎，与頞同', 11, FADE),
            T(410, 280, '二十七字皆鼻之事', 11, ZHE)]
    return _std('鼻部之象　鼻者肺之使', main, 0, 0, 0,
                '气自下而上，故曰引气自卑。', '鼻为肺之使，一部皆息塞臭味。')


def f048():
    main = [T(180, 140, '自', 44, INK, bold=True),
            T(180, 190, '鼻也，象形', 12, FADE),
            T(180, 222, '又由也、从也、率也', 11, FADE),
            T(410, 130, '自本为鼻', 11, FADE),
            T(410, 160, '借为自谓之自', 11, FADE),
            T(410, 195, '臭从自（鼻）从犬', 11, FADE),
            T(410, 225, '犬以鼻辨气', 11, FADE),
            T(410, 260, '臱：不见也', 11, FADE),
            T(410, 295, '一部五字，本义借义并存', 11, ZHE)]
    return _std('自部之象　自者鼻也', main, 0, 0, 0,
                '自为鼻之象形，借为自谓。', '本义不亡，借义不掩，此玉篇之并收。')


def f049():
    main = [T(180, 130, '目', 44, INK, bold=True),
            T(180, 180, '气之精神也', 12, FADE),
            T(180, 214, '莫六切，眼目也', 11, FADE),
            T(410, 115, '体：眼、睛、眸、瞳、眥、睫', 11, FADE),
            T(410, 145, '用：看、相、瞻、眺、睨、眄', 11, FADE),
            T(410, 175, '病：盲、瞽、眇、眊、瞀、眚', 11, FADE),
            T(410, 205, '情：睡、瞑、瞪、瞬', 11, FADE),
            T(410, 245, '说文：人眼，象形，重瞳子', 11, FADE),
            T(410, 285, '三百四十字，卷四最大', 11, ZHE)]
    return _std('目部之象　目者气之精神', main, 0, 0, 0,
                '目聚气之精，故为神明之户。', '体、用、病、情四层，尽于三百四十字。')

def f050():
    main = [T(180, 140, '盾', 44, INK, bold=True),
            T(180, 190, '所以扞身蔽目', 12, FADE),
            T(180, 222, '殊尹切（緫目）', 11, FADE),
            T(410, 120, '卷四页六a至九a四叶空', 11, FADE),
            T(410, 150, '六部部头与部文俱佚', 11, FADE),
            T(410, 190, '盾、䀠、（名阙）、見、覞、苜', 11, FADE),
            T(410, 225, '存目而不存文', 11, FADE),
            T(410, 262, '盾以蔽目，故入目类', 11, ZHE)]
    return _std('盾部之象　盾者蔽目之器', main, 0, 0, 0,
                '部文虽佚，部目犹存。', '以目为枢者，盾亦在其中。')


def f051():
    main = [T(180, 140, '䀠', 40, INK, bold=True),
            T(180, 190, '左右视也', 12, FADE),
            T(180, 222, '九遇切（緫目）', 11, FADE),
            T(410, 130, '从二目', 11, FADE),
            T(410, 165, '二目并见，视之两向', 11, FADE),
            T(410, 205, '与目部「睨，衺视」相映', 11, FADE),
            T(410, 245, '部文佚，存目存义', 11, FADE),
            T(410, 285, '一字写视之两向', 11, ZHE)]
    return _std('䀠部之象　䀠者左右视', main, 0, 0, 0,
                '䀠从二目，左右并视。', '视不独一向，故有二目之形。')


def f052():
    main = [T(180, 150, '〇', 56, INK, bold=True),
            T(180, 210, '部名阙', 12, FADE),
            T(410, 130, '緫目仅存切语「火域切」', 11, FADE),
            T(410, 165, '部名与部首字皆罕见之体', 11, FADE),
            T(410, 200, '今无通行楷字', 11, FADE),
            T(410, 240, '部次在䀠之后、見之前', 11, FADE),
            T(410, 275, '可推其义与视相关', 11, FADE),
            T(410, 310, '格中作〇，示无字可摹', 11, ZHE)]
    return _std('阙部之象　名佚而次存', main, 0, 0, 0,
                '一课而无部名，全书之最阙者。', '名可阙，次不可乱。')


def f053():
    main = [T(180, 140, '見', 44, INK, bold=True),
            T(180, 190, '视也', 12, FADE),
            T(180, 222, '吉荐切（緫目）', 11, FADE),
            T(410, 130, '从目从儿', 11, FADE),
            T(410, 165, '目之所出接于物曰见', 11, FADE),
            T(410, 205, '见非目之谓', 11, FADE),
            T(410, 235, '乃目之接物之谓', 11, FADE),
            T(410, 275, '部文佚，存目存义', 11, ZHE)]
    return _std('見部之象　見者视也', main, 0, 0, 0,
                '目在内，见在外；目接于物而后见。', '一部之佚，不碍一字之明。')

FIGS = {1: f001, 2: f002, 3: f003, 4: f004, 5: f005, 6: f006, 7: f007, 8: f008, 9: f009, 10: f010, 11: f011, 12: f012, 13: f013, 14: f014, 15: f015, 16: f016, 17: f017, 18: f018, 19: f019, 20: f020, 21: f021, 22: f022, 23: f023, 24: f024, 25: f025, 26: f026, 27: f027, 28: f028, 29: f029, 30: f030, 31: f031, 32: f032, 33: f033, 34: f034, 35: f035, 36: f036, 37: f037, 38: f038, 39: f039, 40: f040, 41: f041, 42: f042, 43: f043, 44: f044, 45: f045, 46: f046, 47: f047, 48: f048, 49: f049, 50: f050, 51: f051, 52: f052, 53: f053}


def build(n):
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, '%03d.svg' % n)
    open(p, 'w', encoding='utf-8').write(FIGS[n]())
    print('fig2', n, '->', p)


if __name__ == '__main__':
    ns = [int(a) for a in sys.argv[1:]] or sorted(FIGS)
    for n in ns:
        build(n)

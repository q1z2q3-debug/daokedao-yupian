# -*- coding: utf-8 -*-
"""图一：纸本 1328x699，Pillow 分层手绘。（玉篇版）"""
import os, sys, random
from PIL import Image, ImageDraw, ImageFont

SERIF = '/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc'
SERIF_B = '/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'
W, H, SS = 760, 400, 3
KW = 0.95
PAPER = (245, 238, 222)
INK = (52, 48, 44)
FADE = (118, 112, 102)
ZHE = (164, 92, 48)
WHITE = (250, 247, 240)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'docs', 'assets', 'fig1')


def canvas():
    img = Image.new('RGB', (int(W * SS), int(H * SS)), PAPER)
    d = ImageDraw.Draw(img)
    rnd = random.Random(20261211)
    for _ in range(int(9000 * KW)):
        x, y = rnd.randrange(img.width), rnd.randrange(img.height)
        c = rnd.randrange(18)
        d.point((x, y), fill=(236 - c, 229 - c, 212 - c))
    for _ in range(240):
        x, y = rnd.randrange(img.width), rnd.randrange(img.height)
        r = rnd.randrange(30, 130) * SS // 3
        d.ellipse([x - r, y - r, x + r, y + r], outline=(238, 231, 214))
    return img, d


def P(x, y):
    return (int(x * SS), int(y * SS))


def ink(d, pts, w=2.2, col=INK, jit=0.7):
    rnd = random.Random(hash(tuple(pts[:3])) % 99991)
    for _ in range(2):
        pp = [P(x + rnd.uniform(-jit, jit), y + rnd.uniform(-jit, jit)) for x, y in pts]
        d.line(pp, fill=col, width=max(1, int(w * SS * 0.7)))


def arc(d, cx, cy, r, a0, a1, w=2.0, col=INK):
    d.arc([(cx - r) * SS, (cy - r) * SS, (cx + r) * SS, (cy + r) * SS],
          a0, a1, fill=col, width=max(1, int(w * SS * 0.7)))


def line(d, x0, y0, x1, y1, w=1.8, col=INK):
    d.line([P(x0, y0), P(x1, y1)], fill=col, width=max(1, int(w * SS * 0.7)))


def box(d, x0, y0, x1, y1, w=1.8, col=INK):
    ink(d, [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)], w=w, col=col)


def dot(d, x, y, r=3, col=ZHE):
    d.ellipse([x * SS - r * SS, y * SS - r * SS, x * SS + r * SS, y * SS + r * SS], fill=col)


def circ(d, cx, cy, r, w=1.2, col=INK):
    d.ellipse([(cx - r) * SS, (cy - r) * SS, (cx + r) * SS, (cy + r) * SS],
              outline=col, width=max(1, int(w * SS * 0.6)))


def txt(d, x, y, s, size=22, col=INK, bold=False, anchor='mm'):
    f = ImageFont.truetype(SERIF_B if bold else SERIF, int(size * SS))
    d.text((x * SS, y * SS), s, font=f, fill=col, anchor=anchor)


def caption(d, x, y, s, size=13, col=FADE):
    f = ImageFont.truetype(SERIF, int(size * SS))
    for i, ln in enumerate(s if isinstance(s, (list, tuple)) else [s]):
        d.text((x * SS, (y + i * size * 1.35) * SS), ln, font=f, fill=col, anchor='lt')


def seal(d, x, y, s=26):
    d.rectangle([x * SS, y * SS, (x + s) * SS, (y + s) * SS], fill=ZHE)
    f = ImageFont.truetype(SERIF, int(s * 0.62 * SS))
    d.text(((x + s / 2) * SS, (y + s * 0.28) * SS), '潤', font=f, fill=PAPER, anchor='mm')
    d.text(((x + s / 2) * SS, (y + s * 0.74) * SS), '澤', font=f, fill=PAPER, anchor='mm')


def head(d, t):
    txt(d, 380, 26, t, 12, FADE)


def sc_001(d):
    head(d, '玉篇　导读一　緫目偏旁篆书之法　五百四十二字')
    box(d, 60, 52, 470, 318, w=1.3)
    rads = ['一', '上', '示', '玉', '玨', '气', '士', '丨', '屮', '艸', '小', '八', '采',
            '半', '牛', '犛', '告', '口', '凵', '吅', '品', '喿', '舌', '干', '谷',
            '只', '甘', '欠', '飮', '食', '旨', '鬲', '倉', '龠', '冊', '㗊', '古',
            '十', '寸', '丈', '皕', '甲', '乙', '丙', '丁', '戊', '己', '巴', '庚',
            '辛', '辡', '桀', '壬', '癸', '子', '了', '孨', '丑', '寅', '卯']
    for i, ch in enumerate(rads):
        cx = 92 + (i % 10) * 38
        cy = 84 + (i // 10) * 38
        txt(d, cx, cy, ch, 19, INK)
    caption(d, 64, 330, ['右六十一例，皆自篆书偏旁写定：', '偏旁有定体，则触类而长。'], 10)
    txt(d, 562, 108, '玉篇緫目', 13, ZHE)
    caption(d, 534, 138, ['五百四十二部', '之目，一一以', '篆书偏旁冠其', '首，故读玉篇', '先识偏旁之形。'], 12)
    caption(d, 646, 138, ['字有定形，部', '有定序，训有', '定主；三定既', '立，而後可以', '言字学。'], 12, ZHE)
    seal(d, 690, 300)


def sc_002(d):
    head(d, '玉篇　导读二　五百四十二部　三十卷总目')
    box(d, 60, 50, 470, 320, w=1.3)
    for i in range(542):
        cx = 78 + (i % 27) * 15.2
        cy = 66 + (i // 27) * 12.0
        d.rectangle([(cx - 3) * SS, (cy - 3) * SS, (cx + 3) * SS, (cy + 3) * SS], fill=FADE)
    caption(d, 64, 336, ['五百四十二部，三十卷分系：', '卷一自「一」始，卷三十终於「亥」。'], 10)
    txt(d, 562, 108, '三十卷', 13, ZHE)
    caption(d, 534, 138, ['卷一　八部', '卷二　十四部', '卷三　十三部', '卷四　十三部', '卷五　十部'], 12)
    caption(d, 646, 138, ['卷十五　卅三部', '卷廿一　廿八部', '卷廿九　四十部', '卷三十　卅六部', '合五百四十二'], 12, ZHE)
    seal(d, 690, 300)


def sc_003(d):
    head(d, '玉篇　导读三　三十卷与部次　凡五百四十二部')
    box(d, 60, 50, 470, 320, w=1.3)
    juan = [8, 14, 13, 13, 10, 10, 11, 3, 29, 19, 17, 5, 1, 22, 33, 20, 11, 16, 1, 27,
            28, 14, 26, 12, 10, 15, 7, 11, 40, 36]
    for i, n in enumerate(juan):
        cx = 96 + (i % 6) * 62
        cy = 82 + (i // 6) * 44
        txt(d, cx, cy - 10, '卷%d' % (i + 1), 8, FADE)
        txt(d, cx, cy + 8, str(n), 15, INK, bold=True)
    caption(d, 64, 296, ['部数依宋本卷首「凡N部」题记；', '卷四、卷十一、卷十四题记阙，', '以正文部首头补。'], 9)
    txt(d, 562, 108, '部次之例', 13, ZHE)
    caption(d, 534, 138, ['卷一卷二多承', '说文之次而为', '序；卷三以下', '随字附部，故', '部次间有倒置。'], 12)
    seal(d, 690, 300)


def sc_004(d):
    head(d, '玉篇卷一　一部第一　凡八字　部首「一」')
    box(d, 92, 62, 470, 300, w=1.3)
    chars = ['一', '弌', '天', '元', '丕', '吏']
    for i, ch in enumerate(chars):
        cx = 140 + (i % 3) * 112
        cy = 132 + (i // 3) * 96
        circ(d, cx, cy, 30, 1.1)
        txt(d, cx, cy, ch, 26, INK)
    caption(d, 100, 238, ['户表：一（弌）、天、元、', '丕（㔻）、吏；底本题「凡', '八字」，兼计古文重出。'], 9)
    txt(d, 562, 108, '本部之训', 13, ZHE)
    caption(d, 532, 138, ['一，於逸切。', '说文曰：惟初', '太始，道立於', '一，造分天地，', '化成万物。'], 12)
    caption(d, 646, 138, ['道德经云：天得', '一以清，地得', '一以寜。故一', '部不以字少为', '轻，而以「一」', '为诸字之枢。'], 12, ZHE)
    seal(d, 690, 300)


def sc_005(d):
    head(d, '玉篇卷一　上部第二　凡九字　部首「上」')
    box(d, 92, 62, 470, 300, w=1.3)
    chars = ['上', '丄', '帝', '旁', '雱', '下']
    for i, ch in enumerate(chars):
        cx = 150 + (i % 3) * 96
        cy = 130 + (i // 3) * 100
        circ(d, cx, cy, 32, 1.1)
        txt(d, cx, cy, ch, 28, INK)
    caption(d, 100, 242, ['户表：上（丄）、帝、旁（雱）、下；', '底本题「凡九字」。'], 9)
    txt(d, 562, 108, '本部之训', 13, ZHE)
    caption(d, 532, 138, ['上，市让切。', '说文曰：高也。', '又居也。', '', '帝，丁计切。说', '文云：谛也，王', '天下之号。'], 12)
    caption(d, 646, 138, ['上之为字，一画', '在上，一画在下，', '指事而已；其对', '者为下，故上下', '相形而义立。'], 12, ZHE)
    seal(d, 690, 300)


def sc_006(d):
    head(d, '玉篇卷一　示部第三　凡一百四十五字　部首「示」')
    box(d, 92, 62, 470, 300, w=1.3)
    chars = ['示', '神', '祇', '祕', '祖', '禷', '祐', '福', '祠', '禱', '祭', '禋']
    for i, ch in enumerate(chars):
        cx = 124 + (i % 6) * 62
        cy = 116 + (i // 6) * 82
        circ(d, cx, cy, 22, 1.0)
        txt(d, cx, cy, ch, 18, INK)
    caption(d, 100, 240, ['户表首十二：示、神、祇、祕、祖、禷、', '祐、福、祠、禱、祭、禋……凡一百四十五字。'], 8)
    txt(d, 562, 108, '本部之训', 13, ZHE)
    caption(d, 532, 138, ['示，时至切。说', '文曰：天垂象，', '见吉凶，所以', '示人也；从二，', '三垂，日月星', '也。'], 12)
    caption(d, 646, 138, ['示部之字皆言神', '事、祭祀、福祚。', '一部之中示部最', '近礼，读示部即', '读礼之根。'], 12, ZHE)
    seal(d, 690, 300)


def sc_007(d):
    head(d, '玉篇卷一　二部第四　凡十四字　部首「二」')
    box(d, 92, 62, 470, 300, w=1.3)
    chars = ['二', '恒', '亝', '亟', '凡', '竺']
    for i, ch in enumerate(chars):
        cx = 140 + (i % 3) * 112
        cy = 132 + (i // 3) * 96
        circ(d, cx, cy, 30, 1.1)
        txt(d, cx, cy, ch, 26, INK)
    caption(d, 100, 242, ['户表：二、恒（亙）、亝、亟、凡、竺；', '底本题「凡十四字」。'], 9)
    txt(d, 562, 108, '本部之训', 13, ZHE)
    caption(d, 532, 138, ['二，而至切。说', '文曰：地之数也', '（底本作「数也」，', '从亘）。'], 12)
    caption(d, 646, 138, ['二者一之对：一立', '其始，二立其对，', '此易之两仪；故', '二部之字多取', '「两」「偶」之义。'], 12, ZHE)
    seal(d, 690, 300)


def sc_008(d):
    head(d, '玉篇卷一　三部第五　凡二字　部首「三」')
    box(d, 92, 62, 470, 300, w=1.3)
    for i, ch in enumerate(['三', '弎']):
        cx = 226 + i * 120
        cy = 140
        circ(d, cx, cy, 34, 1.1)
        txt(d, cx, cy, ch, 30, INK)
    caption(d, 100, 234, ['户表：三、弎（古文）。底本题「凡二字」，', '一字一体，别无属字：三部不统字，只统其体。'], 10)
    txt(d, 562, 108, '本部之训', 13, ZHE)
    caption(d, 532, 138, ['三，思甘切。', '说文：天地人道。', '', '老子：道生一，', '一生二，二生', '三，三生万物。'], 12)
    caption(d, 646, 138, ['三画者，天地人：', '一画天，一画地，', '一画人。三画既', '备，而「参通之', '者王」之义生。'], 12, ZHE)
    seal(d, 690, 300)


def sc_009(d):
    head(d, '玉篇卷一　王部第六　凡五字　部首「王」')
    box(d, 92, 62, 470, 300, w=1.3)
    chars = ['王', '閏', '皇']
    for i, ch in enumerate(chars):
        cx = 170 + i * 106
        cy = 150
        circ(d, cx, cy, 32, 1.1)
        txt(d, cx, cy, ch, 28, INK)
    caption(d, 100, 234, ['户表：王、閏、皇，及古文重出；', '底本题「凡五字」，三正二重。'], 10)
    txt(d, 562, 108, '本部之训', 13, ZHE)
    caption(d, 532, 138, ['王，禹方切。', '说文云：天下所', '归往。董仲舒曰：', '古之造文，三画', '而运其中谓之王。'], 12)
    caption(d, 646, 138, ['三画者，天地人；', '参通之者王也。', '孔子曰：一贯三', '为王。故王部之', '字，皆言「统」与', '「大」。'], 12, ZHE)
    seal(d, 690, 300)


def sc_010(d):
    head(d, '玉篇卷一　玉部第七　凡二百七十七字　部首「玉」')
    box(d, 92, 62, 470, 300, w=1.3)
    chars = ['玉', '璙', '瓘', '璥', '璇', '瑾', '瓊', '璧', '琮', '圭', '璋', '璜']
    for i, ch in enumerate(chars):
        cx = 124 + (i % 6) * 62
        cy = 116 + (i // 6) * 82
        circ(d, cx, cy, 22, 1.0)
        txt(d, cx, cy, ch, 18, INK)
    caption(d, 100, 230, ['户表首十二：玉、璙、瓘、璥、璇、瑾、', '瓊、璧、琮、圭、璋、璜……凡二百七十七字。'], 9)
    txt(d, 562, 108, '本部之训', 13, ZHE)
    caption(d, 530, 138, ['玉，魚録切。', '记曰：君子比德', '於玉焉：温润而', '泽，仁也；缜密', '以粟，知也；廉', '而不刿，义也。'], 11)
    caption(d, 642, 138, ['垂之如队，礼也；', '叩之其声清越', '而长，乐也；瑕', '不揜瑜，忠也；', '孚筠旁达，信也。', '玉有五德。'], 11)
    seal(d, 690, 300)


def sc_011(d):
    head(d, '玉篇卷一　玨部第八（底本作「與部」）　凡四字')
    box(d, 92, 62, 470, 300, w=1.3)
    chars = ['玨', '斑', '班', '韍']
    for i, ch in enumerate(chars):
        cx = 150 + (i % 2) * 120
        cy = 130 + (i // 2) * 96
        circ(d, cx, cy, 30, 1.1)
        txt(d, cx, cy, ch, 26, INK)
    caption(d, 100, 228, ['户表：玨（底本作與）、斑、班、韍；', '底本题「凡四字」。'], 10)
    txt(d, 562, 108, '存疑一行', 13, ZHE)
    caption(d, 530, 138, ['底本部题作「與', '部第八」，而部首', '训曰「二玉为一', '與，或作㲄」——', '所训乃玨字。当', '是刻本源楷混', '「玨」为「與」。', '记而不改。'], 11)
    seal(d, 690, 300)


def sc_012(d):
    head(d, '玉篇卷二　土部第九　三百五十六字　部首「土」')
    box(d, 92, 62, 470, 300, w=1.3)
    chars = ['土', '坤', '壤', '堵', '城', '基', '型', '壇', '地', '圭', '均', '墊']
    for i, ch in enumerate(chars):
        cx = 124 + (i % 6) * 62
        cy = 112 + (i // 6) * 78
        circ(d, cx, cy, 22, 1.0)
        txt(d, cx, cy, ch, 18, INK)
    caption(d, 100, 226, ['户表首十二：土、坤、壤、堵、城、基、型、壇、', '地、圭、均、墊……凡三百五十六字，卷二大部。'], 9)
    txt(d, 562, 108, '本部之训', 13, ZHE)
    caption(d, 530, 138, ['土，他户、达户', '二切。说文：地', '之吐生物也。', '', '坤，苦魂切；从', '土申，土位在申。'], 11)
    caption(d, 642, 138, ['壤，如掌切：地', '之缓肥曰壤。', '堵，都鲁切：五', '版为堵。', '城，视盈切：鲧', '作城，百雉而城。'], 11)
    seal(d, 690, 300)


def sc_013(d):
    head(d, '玉篇卷二　垚部第十　凡三字　部首「垚」')
    box(d, 92, 62, 470, 300, w=1.3)
    for i, ch in enumerate(['垚', '堯']):
        cx = 200 + i * 140
        cy = 140
        circ(d, cx, cy, 34, 1.1)
        txt(d, cx, cy, ch, 30, INK)
    caption(d, 100, 236, ['户表：垚、堯（古文）。底本题「凡三字」，', '垚为部首，堯为善行德义之号。'], 10)
    txt(d, 562, 108, '本部之训', 13, ZHE)
    caption(d, 530, 138, ['垚，五幺切：', '土高也。', '', '堯，五彫切：', '善行德义曰堯。'], 12)
    caption(d, 646, 138, ['三土相累为垚，', '言其高也；高而', '有德则为堯。', '故垚部虽三字，', '而「高」与「德」', '二义具焉。'], 12, ZHE)
    seal(d, 690, 300)


def sc_014(d):
    head(d, '玉篇卷二　（名阙）部第十一　凡九字　部首「堇」（据训校）')
    box(d, 92, 62, 470, 300, w=1.3)
    chars = ['堇', '䒺', '難', '艱']
    for i, ch in enumerate(chars):
        cx = 150 + (i % 2) * 120
        cy = 118 + (i // 2) * 76
        circ(d, cx, cy, 30, 1.1)
        txt(d, cx, cy, ch, 26, INK)
    caption(d, 100, 240, ['户表：堇、䒺（古文）、難、艱；底本', '部名失写，据训「居隐切，草也」校为堇部。'], 9)
    txt(d, 562, 108, '存疑一行', 13, ZHE)
    caption(d, 530, 138, ['底本作「︻　部', '第十一」，部首字', '阙；训曰「居隐', '切，草也；说文', '又巨巾切，黏土', '也」。据训及部', '内堇字，定为堇', '部。记而不改。'], 11)
    seal(d, 690, 300)


def sc_015(d):
    head(d, '玉篇卷二　里部第十二　凡三字　部首「里」')
    box(d, 92, 62, 470, 300, w=1.3)
    chars = ['里', '野', '釐']
    for i, ch in enumerate(chars):
        cx = 150 + i * 110
        cy = 140
        circ(d, cx, cy, 30, 1.1)
        txt(d, cx, cy, ch, 26, INK)
    caption(d, 100, 236, ['户表：里、野、釐；底本题「凡三字」，', '三字皆言「居」「野」「理」之事。'], 10)
    txt(d, 562, 108, '本部之训', 13, ZHE)
    caption(d, 530, 138, ['里，力拟切：', '邑里也。周礼五', '邻为里；国语五', '家为轨，十轨为', '里。'], 11)
    caption(d, 646, 138, ['野，余者切：', '郊外也。', '釐，力之切：', '理也；方言云贪', '也；亦祭余肉也。'], 11)
    seal(d, 690, 300)


def sc_016(d):
    head(d, '玉篇卷二　田部第十三　八十一字　部首「田」')
    box(d, 92, 62, 470, 300, w=1.3)
    chars = ['田', '畔', '畝', '畦', '畿', '甸', '畛', '疇', '畬', '界', '畸', '畎']
    for i, ch in enumerate(chars):
        cx = 124 + (i % 6) * 62
        cy = 112 + (i // 6) * 78
        circ(d, cx, cy, 22, 1.0)
        txt(d, cx, cy, ch, 18, INK)
    caption(d, 100, 226, ['户表首十二：田、畔、畝、畦、畿、甸、畛、疇、', '畬、界、畸、畎……凡八十一字。'], 9)
    txt(d, 562, 108, '本部之训', 13, ZHE)
    caption(d, 530, 138, ['田，徒坚切：土', '也、地也。说文：', '陈也，树谷曰田。'], 11)
    caption(d, 642, 138, ['畿，渠衣切：天', '子千里地。甸，', '徒见切：畿甸也。', '畝，莫走切：步', '百为畝。'], 11)
    seal(d, 690, 300)


def sc_017(d):
    head(d, '玉篇卷二　丠部第十六　凡五字　部首「丠」')
    box(d, 92, 62, 470, 300, w=1.3)
    chars = ['丠', '㐀', '丘', '虚', '屔']
    for i, ch in enumerate(chars):
        cx = 128 + (i % 4) * 76
        cy = 140 + (i // 4) * 88
        circ(d, cx, cy, 26, 1.1)
        txt(d, cx, cy, ch, 22, INK)
    caption(d, 100, 236, ['户表：丠、㐀、丘、虚、屔；底本', '题「凡五字」，丘之三体并见。'], 10)
    txt(d, 562, 108, '本部之训', 13, ZHE)
    caption(d, 530, 138, ['丠，去留切：虚', '也、聚也、冢也；', '土高曰丘。', '', '虚，丘居切：大丘', '也，今作墟。'], 11)
    caption(d, 646, 138, ['丘之三体：丠、', '㐀、丘，一训而', '三形，玉篇同部', '并收之，不以异', '体重出为嫌。'], 11, ZHE)
    seal(d, 690, 300)


def sc_bu(d, title, chars, note, cols=6, size=20, r=22, right_t=None, right=None, right2=None):
    head(d, title)
    box(d, 92, 62, 470, 300, w=1.3)
    x0 = 404 if cols == 1 else (124 if cols == 6 else 140)
    for i, ch in enumerate(chars):
        cx = 124 + (i % 6) * 62 if cols == 6 else 128 + (i % 4) * 76
        cy = 112 + (i // 6) * 78 if cols == 6 else 140 + (i // 4) * 88
        circ(d, cx, cy, r, 1.0)
        txt(d, cx, cy, ch, size, INK)
    caption(d, 100, 230, note, 9)
    if right_t:
        txt(d, 562, 108, right_t, 13, ZHE)
    if right:
        caption(d, 530, 138, right, 11)
    if right2:
        caption(d, 642, 138, right2, 11, ZHE)
    seal(d, 690, 300)


def sc_018(d):
    sc_bu(d, '玉篇卷二　京部第十七　凡四字　部首「京」', ['京', '就'],
          ['户表：京、就（籀文）；底本题「凡四字」。'],
          right_t='本部之训',
          right=['京，居英切。', '尔雅：绝高为', '之京。郭璞云：', '人力所作。', '公羊传：京者何？', '大也。'],
          right2=['就，才救切：', '成也、即也、', '久也。郭璞云：', '成就以终也。'])


def sc_019(d):
    sc_bu(d, '玉篇卷二　冂部第十八　凡八字　部首「冂」',
          ['冂', '坰', '冋', '市', '冘', '央', '冊', '隺'],
          ['户表：冂、坰、冋（古文）、市、冘、央、冊、隺；底本题「凡八字」。'],
          right_t='本部之训',
          right=['冂，古萤切：', '林外曰冂，象', '远界。', '市，时止切：', '世本云祝融', '作市。'],
          right2=['央，於良切：', '中央；一曰久', '也。诗传：央，', '且也。'])


def sc_020(d):
    sc_bu(d, '玉篇卷二　（名阙）部第十九　凡八字　部首「郭」（据训校）',
          ['郭', '陴', '墉', '都', '城', '堵'],
          ['户表：郭（阙名）、陴、墉、都、城、堵；', '底本题「凡八字」。'],
          right_t='存疑一行',
          right=['底本作「︻　部', '第十九」，部首', '阙；训曰「古穫', '切，今作郭，大', '也、度也；苦宂', '切，缺也；于元', '切，籕文垣」。', '据训定为郭部。'],
          right2=['郭者，外城也。', '都、城、堵、', '陴、墉，皆城', '郭之事，故同', '部。'])


def sc_021(d):
    sc_bu(d, '玉篇卷二　邑部第二十　二百七十八字　部首「邑」',
          ['邑', '邦', '鄼', '䣊', '郡', '鄰', '郛', '鄙', '郊', '都', '郵', '那'],
          ['户表首十二：邑、邦、鄼、䣊、郡、鄰、郛、鄙、', '郊、都、郵、那……凡二百七十八字，卷二最大部。'],
          right_t='本部之训',
          right=['邑，於急切：', '国也。四井为', '邑。', '邦，补江切：', '大曰邦，小曰', '国，亦界也。'],
          right2=['鄼：百家为鄼。', '鄰：五家为邻。', '郡：秦三十六郡。', '郊：邑外曰郊。', '郵：境上行书舍。'])


def sc_022(d):
    sc_bu(d, '玉篇卷二　司部第二十一　凡四字　部首「司」', ['司', '伺', '詞'],
          ['户表：司、伺（或作覗）、詞（籀文）；底本', '题「凡四字」。'],
          right_t='本部之训',
          right=['司，胥兹切：', '司者，主也。', '说文：臣司事', '于外者也。', '', '伺，胥咨、司', '志二切：候也、', '察也。'],
          right2=['詞，似兹切：', '意内而言外', '也。', '', '司部之字，皆', '「主」与「察」', '二义。'])


def sc_023(d):
    sc_bu(d, '玉篇卷二　士部第二十二　凡四字　部首「士」', ['士', '壻', '壯', '墫'],
          ['户表：士、壻（或作婿）、壯、墫（或作鐏／蹲）；', '底本题「凡四字」。卷二讫。'],
          right_t='本部之训',
          right=['士，事几切：', '事也。传曰：通', '古今、辩不然，', '谓之仕。', '数始於一，终', '於十。'],
          right2=['孔子曰：推一', '合十曰士。', '壮，阻亮切：健', '也、大也。', '墫，七旬切：诗', '云墫墫舞我。'])


SCENES = {1: sc_001, 2: sc_002, 3: sc_003, 4: sc_004, 5: sc_005, 6: sc_006, 7: sc_007, 8: sc_008, 9: sc_009, 10: sc_010, 11: sc_011, 12: sc_012, 13: sc_013, 14: sc_014, 15: sc_015, 16: sc_016, 17: sc_017, 18: sc_018, 19: sc_019, 20: sc_020, 21: sc_021, 22: sc_022, 23: sc_023}


def build(n):
    img, d = canvas()
    SCENES[n](d)
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, '%03da-tu1.jpg' % n)
    img.resize((1328, 699), Image.LANCZOS).save(p, quality=92)
    print('fig1', n, '->', p)


if __name__ == '__main__':
    ns = [int(a) for a in sys.argv[1:]] or sorted(SCENES)
    for n in ns:
        build(n)

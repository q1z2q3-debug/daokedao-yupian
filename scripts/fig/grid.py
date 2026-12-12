# -*- coding: utf-8 -*-
"""田字格：300×300，楷字一格。用法 python3 scripts/fig/grid.py [n...]"""
import os, sys
from PIL import Image, ImageDraw, ImageFont

SERIF = '/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc'
PAPER = (247, 244, 238)
INK = (37, 33, 29)
LINE = (150, 140, 126)

CHARS = {1: '玉', 2: '部', 3: '卷', 4: '一', 5: '上', 6: '示', 7: '二', 8: '三', 9: '王', 10: '玉', 11: '玨', 12: '土', 13: '垚', 14: '堇', 15: '里', 16: '田', 17: '丠', 18: '京', 19: '冂', 20: '郭', 21: '邑', 22: '司', 23: '士', 24: '人', 25: '儿', 26: '父', 27: '臣', 28: '男', 29: '民', 30: '夫', 31: '予', 32: '我', 33: '身', 34: '兄', 35: '弟', 36: '女', 37: '頁', 38: '頻', 39: '𩠐', 40: '首', 41: '縣', 42: '面', 43: '色', 44: '囟', 45: '臣', 46: '亢', 47: '鼻', 48: '自', 49: '目', 50: '盾', 51: '䀠', 52: '〇', 53: '見', 54: '覞', 55: '苜', 56: '耳', 57: '口', 58: '谷', 59: '舌', 60: '齒', 61: '牙', 62: '須', 63: '彡', 64: '彣', 65: '文', 66: '髟', 67: '手', 68: '弇', 69: '〇', 70: '舁', 71: '臼', 72: '爪', 73: '丮', 74: '鬥', 75: '〇', 76: '又', 77: '足', 78: '疋', 79: '傘', 80: '骨', 81: '血', 82: '肉', 83: '筋', 84: '力', 85: '吕', 86: '㝱', 87: '心', 88: '思', 89: '惢', 90: '言', 91: '誩', 92: '曰', 93: '乃', 94: '丂', 95: '可', 96: '兮', 97: '号', 98: '亐', 99: '云', 100: '音', 101: '吿', 102: '凵', 103: '吅', 104: '品', 105: '喿', 106: '龠', 107: '冊', 108: '㗊', 109: '只', 110: '矞', 111: '欠', 112: '食', 113: '甘', 114: '旨', 115: '㳄', 116: '㚔', 117: '夲', 118: '夰', 119: '彳', 120: '行', 121: '冘', 122: '攵', 123: '乆', 124: '夊', 125: '舛', 126: '走', 127: '辵', 128: '廴', 129: '癶', 130: '歩', 131: '止', 132: '處', 133: '立', 134: '竝', 135: '此', 136: '正', 137: '是'}
SS = 2

def build(n):
    ch = CHARS[n]
    S = 300 * SS
    img = Image.new('RGB', (S, S), PAPER)
    d = ImageDraw.Draw(img)
    m = 24 * SS
    d.rectangle([m, m, S - m, S - m], outline=INK, width=SS)
    cx, cy = S // 2, S // 2
    for i in range(0, S - 2 * m, 6 * SS):
        d.line([m + i, cy, m + i + 3 * SS, cy], fill=LINE, width=max(1, SS // 2))
        d.line([cx, m + i, cx, m + i + 3 * SS], fill=LINE, width=max(1, SS // 2))
    f = ImageFont.truetype(SERIF, int(S * 0.46))
    bb = d.textbbox((0, 0), ch, font=f)
    d.text((cx - (bb[2] - bb[0]) / 2 - bb[0], cy - (bb[3] - bb[1]) / 2 - bb[1]), ch, font=f, fill=INK)
    out = os.path.join(os.path.dirname(__file__), '..', '..', 'docs', 'assets', 'tian')
    os.makedirs(out, exist_ok=True)
    img.resize((300, 300), Image.LANCZOS).save(os.path.join(out, '%03d.png' % n))
    print('grid', n, ch)

if __name__ == '__main__':
    ns = [int(a) for a in sys.argv[1:]] or list(CHARS)
    for n in ns:
        build(n)

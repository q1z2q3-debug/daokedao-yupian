# -*- coding: utf-8 -*-
"""从底本抽部：python3 scripts/extract_bu.py <卷号>  → 打印该卷各部（部号/部首/字数/首字/切语）"""
import re, sys, glob, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'book', 'src', 'kanripo-YP')
HDR = re.compile(r'︻\s*([^\s（(¶]+)部第([一二三四五六七八九十百零0-9]+)\(([^)¶]*)\)')
for f in sorted(glob.glob(os.path.join(D, 'KR1j0056_0*.txt')))[1:]:
    no = int(os.path.basename(f).split("_")[-1][:3])
    if len(sys.argv) > 1 and no != int(sys.argv[1]):
        continue
    s = open(f, encoding='utf-8').read()
    hs = list(HDR.finditer(s))
    for k, m in enumerate(hs):
        seg = s[m.end(): hs[k + 1].start() if k + 1 < len(hs) else len(s)]
        ents = re.findall(r'([^¶\s（(]{1,4})\(([^)¶]{0,12}?)[切；]', seg)
        print(no, m.group(1), m.group(2), m.group(3).replace('/', ''), '|', '；'.join(a + '(' + b + '切)' for a, b in ents[:6]))

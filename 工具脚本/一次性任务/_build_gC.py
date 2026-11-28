# -*- coding: utf-8 -*-
"""补充抽样包 gC（14条老条目，排除组A已抽的）。只读。"""
import json, io, random, re, os
os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
s = io.open('index.html', encoding='utf-8').read()

def field(line, key):
    m = re.search(key + r':"((?:[^"\\]|\\.)*)"', line)
    return m.group(1) if m else ''

entries = []
for ln in s.splitlines():
    m = re.match(r'\s*\{id:(\d+),name:"', ln)
    if m:
        entries.append({'id': int(m.group(1)), 'name': field(ln, 'name'), 'source': field(ln, 'source'),
                        'type': field(ln, 'type'), 'cv': field(ln, 'cv'), 'race': field(ln, 'race'),
                        'birth': field(ln, 'birth'), 'desc': field(ln, 'desc')[:200]})

ga = json.loads(io.open('工具脚本/一次性任务/_packet_gA.json', encoding='utf-8').read())
used = set(e['id'] for e in ga if e['id'] < 1265)
old = [e for e in entries if e['id'] < 1265 and e['id'] not in used]
rng = random.Random(88202611)
sample = rng.sample(old, 14)
io.open('工具脚本/一次性任务/_packet_gC.json', 'w', encoding='utf-8').write(
    json.dumps(sample, ensure_ascii=False, indent=1))
print('gC:', len(sample), 'ids:', sorted(e['id'] for e in sample))
print('G total:', 88 + 14)

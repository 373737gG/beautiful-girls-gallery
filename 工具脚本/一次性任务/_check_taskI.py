# -*- coding: utf-8 -*-
"""任务I收尾严格体检：条目/图引用/悬空(全名)/孤儿/零图/缺缩略图"""
import re, os, sys

os.chdir(r"D:\zhumian\工作区\项目归档\美少女图鉴")
t = open('index.html', encoding='utf-8').read()
i = t.index('const DEFAULT_DATA = [') + len('const DEFAULT_DATA = [')
depth = 1; j = i; instr = False; esc = False
BS = chr(92)
while depth > 0:
    c = t[j]
    if instr:
        if esc: esc = False
        elif c == BS: esc = True
        elif c == '"': instr = False
    else:
        if c == '"': instr = True
        elif c == '[': depth += 1
        elif c == ']': depth -= 1
    j += 1
body = t[i:j-1]
rows = re.findall(r'\{id:\d+,', body)
ids = [int(x) for x in re.findall(r'\{id:(\d+),', body)]
refs = []
for arr in re.findall(r'images:\[([^\]]*)\]', body):
    for f in re.findall(r'"([^"]+)"', arr):
        refs.append(f)
missing = [r for r in refs if not os.path.exists(os.path.join('images', r.replace('/', os.sep)))]
disk = set()
for root, dirs, files in os.walk('images'):
    dirs[:] = [d for d in dirs if d != 'thumbs']
    for fn in files:
        if fn.startswith('_'): continue
        rel = os.path.relpath(os.path.join(root, fn), 'images').replace(os.sep, '/')
        disk.add(rel)
refset = set(refs)
orphans = sorted(disk - refset)
zero_img = sum(1 for arr in re.findall(r'\{id:\d+.*?images:\[([^\]]*)\]', body) if not arr.strip())
nothumb = []
for r in refs:
    d, fn = r.split('/', 1)
    base = fn.rsplit('.', 1)[0]
    tp = os.path.join('images', 'thumbs', d)
    names = os.listdir(tp) if os.path.isdir(tp) else []
    if fn not in names and not any(x.startswith(base + '.') for x in names):
        nothumb.append(r)
print('条目数:', len(rows))
print('id范围:', min(ids), '-', max(ids))
print('图引用总数:', len(refs))
print('悬空(严格全名):', len(missing), missing[:5])
print('孤儿:', len(orphans), orphans[:8])
print('零图条目:', zero_img)
print('缺缩略图:', len(nothumb), nothumb[:5])
print('race分布top6:', sorted(__import__('collections').Counter(re.findall(r'race:"([^"]*)"', body)).items(), key=lambda x: -x[1])[:6])

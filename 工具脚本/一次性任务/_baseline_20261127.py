# -*- coding: utf-8 -*-
"""20261127 开工基线实测：条目数/max id/零图/悬空图/缺缩略图/DATA_VERSION/type 统计。
只读，不改任何文件。"""
import io, os, re, sys, json
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HTML = os.path.join(ROOT, "index.html")
IMG = os.path.join(ROOT, "images")
THUMB = os.path.join(IMG, "thumbs")

src = io.open(HTML, "r", encoding="utf-8").read()

m = re.search(r"DATA_VERSION\s*=\s*'([^']+)'", src)
print("DATA_VERSION =", m.group(1) if m else "NOT FOUND")

# 数据行提取：每条 {id:..,...} 一行
entry_re = re.compile(r'\{id:(\d+),')
ids = [int(x) for x in entry_re.findall(src)]
print("条目数(name:\" 计口径备用) =", len(re.findall(r'name:"', src)))
print("条目数({id: 口径) =", len(ids))
print("max id =", max(ids), "min id =", min(ids), "重复 id =", [k for k, v in Counter(ids).items() if v > 1])

# 逐行解析每条数据（一行一条对象）
lines = src.splitlines()
entries = []
for ln in lines:
    mm = re.match(r'\s*\{id:(\d+),name:"', ln)
    if mm:
        entries.append((int(mm.group(1)), ln))

print("数据行数 =", len(entries))

def field(line, key):
    m2 = re.search(key + r':"((?:[^"\\]|\\.)*)"', line)
    return m2.group(1) if m2 else ""

zero_img = []
dangling = []
no_thumb = []
race_counter = Counter()
type_by_race = {}
for eid, ln in entries:
    race = field(ln, "race")
    race_counter[race] += 1
    t = field(ln, "type")
    type_by_race.setdefault(race, Counter())[t] += 1
    mi = re.search(r'images:\[([^\]]*)\]', ln)
    imgs = []
    if mi and mi.group(1).strip():
        imgs = [x.strip().strip('"') for x in mi.group(1).split(",") if x.strip()]
    if not imgs:
        zero_img.append(eid)
    for p in imgs:
        full = os.path.join(IMG, p.replace("/", os.sep))
        if not os.path.exists(full):
            dangling.append((eid, p))
        else:
            base = os.path.splitext(p)[0]
            th = os.path.join(THUMB, base + ".webp")
            if not os.path.exists(th):
                no_thumb.append((eid, p))

print("零图条目 =", len(zero_img), zero_img[:10])
print("悬空图引用 =", len(dangling), dangling[:5])
print("缺缩略图 =", len(no_thumb), no_thumb[:5])
print("race 分布 =", dict(race_counter))
print("孤儿文件（磁盘有未引用）=", end=" ")
referenced = set()
for eid, ln in entries:
    mi = re.search(r'images:\[([^\]]*)\]', ln)
    if mi and mi.group(1).strip():
        for x in mi.group(1).split(","):
            x = x.strip().strip('"')
            if x:
                referenced.add(x.replace("/", os.sep).lower())
orphans = 0
for dirpath, _, files in os.walk(IMG):
    for f in files:
        rel = os.path.relpath(os.path.join(dirpath, f), IMG)
        if rel.startswith("thumbs"):
            continue
        if rel.lower() not in referenced:
            orphans += 1
print(orphans)

# type 统计（任务A相关）
print("\n=== 各 race type 种数 ===")
for r in race_counter:
    tc = type_by_race[r]
    print(r, "人数", race_counter[r], "type种数", len(tc))

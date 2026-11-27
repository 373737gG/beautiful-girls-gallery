# -*- coding: utf-8 -*-
"""辅助查看：机娘 type 分布 + 孤儿文件。只读。"""
import io, re, os
from collections import Counter

os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
src = io.open("index.html", "r", encoding="utf-8").read()
entries = []
for ln in src.splitlines():
    mm = re.match(r'\s*\{id:(\d+),name:"', ln)
    if mm:
        entries.append((int(mm.group(1)), ln))

def field(line, key):
    m = re.search(key + r':"((?:[^"\\]|\\.)*)"', line)
    return m.group(1) if m else ""

tc = Counter()
for eid, ln in entries:
    if field(ln, "race") == "机娘":
        tc[field(ln, "type")] += 1
print("机娘 types:", dict(tc))

referenced = set()
for eid, ln in entries:
    mi = re.search(r"images:\[([^\]]*)\]", ln)
    if mi and mi.group(1).strip():
        for x in mi.group(1).split(","):
            x = x.strip().strip('"')
            if x:
                referenced.add(x.replace("/", os.sep).lower())
for dirpath, _, files in os.walk("images"):
    for f in files:
        rel = os.path.relpath(os.path.join(dirpath, f), "images")
        if rel.startswith("thumbs"):
            continue
        if rel.lower() not in referenced:
            print("orphan:", rel)

# 人族高频 type（任务A验收用）
pc = Counter()
for eid, ln in entries:
    if field(ln, "race") == "人族":
        pc[field(ln, "type")] += 1
print("人族 top12:", pc.most_common(12))
print("人族 type种数:", len(pc))

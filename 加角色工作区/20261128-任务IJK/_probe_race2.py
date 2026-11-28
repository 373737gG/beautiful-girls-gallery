# -*- coding: utf-8 -*-
import re, io
t = io.open(r"D:\zhumian\工作区\项目归档\美少女图鉴\index.html", encoding="utf-8").read()
rows = [ln for ln in t.split("\n") if ln.startswith("{id:")]
# 鬼的捉迷藏 batch5 与 鬼娘/鬼族/雪女 先例
for kw in ["鬼的捉迷藏", "鬼娘", "鬼族", "雪女", "おに", "死神", "雪"]:
    hits = []
    for r in rows:
        if kw in r:
            n = re.search(r'name:"([^"]*)"', r); rc = re.search(r'race:"([^"]*)"', r)
            ty = re.search(r'type:"([^"]*)"', r); src = re.search(r'source:"([^"]*)"', r)
            hits.append((n.group(1), src.group(1) if src else "?", rc.group(1) if rc else "?", ty.group(1) if ty else "?"))
    print("==", kw, len(hits))
    for h in hits[:12]: print("  ", h)

# -*- coding: utf-8 -*-
import re, io
t = io.open(r"D:\zhumian\工作区\项目归档\美少女图鉴\index.html", encoding="utf-8").read()
print("count id:", len(re.findall(r"\{id:\d+,", t)))
rows = [ln for ln in t.split("\n") if ln.startswith("{id:")]
print("rows-line:", len(rows))
kws = ["雪女", "鬼", "妖精", "独角", "聖牛", "圣牛", "半吸血鬼", "混血", "ハーフ"]
for kw in kws:
    hits = []
    for r in rows:
        if kw in r:
            n = re.search(r'name:"([^"]*)"', r)
            rc = re.search(r'race:"([^"]*)"', r)
            ty = re.search(r'type:"([^"]*)"', r)
            hits.append((n.group(1) if n else "?", rc.group(1) if rc else "?", ty.group(1) if ty else "?"))
    print("==", kw, len(hits), hits[:12])
# 也统计各 race 数
from collections import Counter
print(Counter(re.findall(r'race:"([^"]*)"', "\n".join(rows))))

# -*- coding: utf-8 -*-
"""补查两部遗漏作品：Kin'iro Loveriche / 黄昏の禁忌の薬（含角色与特征）"""
import json, urllib.request, urllib.error

def q(filters, fields, results=10):
    body = json.dumps({"filters": filters, "fields": fields, "results": results}).encode('utf-8')
    req = urllib.request.Request("https://api.vndb.org/kana/vn", data=body, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

def chars(vid):
    out = []
    page = 1
    while True:
        body = json.dumps({"filters": ["vn", "=", ["id", "=", vid]], "fields": "id,name,aliases,role,hair_color,hair_length,hair_style,eye_color,cup_size,height,weight,age", "results": 50, "page": page}).encode('utf-8')
        req = urllib.request.Request("https://api.vndb.org/kana/character", data=body, headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=30) as r:
            d = json.load(r)
        out.extend(d.get("results", []))
        if not d.get("more"): break
        page += 1
    return out

for vid, label in [("v21852", "Kin'iro Loveriche 本体"), ("v24717", "Kin'iro Loveriche -Golden Time- FD")]:
    d = q(["id", "=", vid], "id,title,released,developers.name,length_minutes,tags.name")
    for v in d["results"]:
        devs = ", ".join(x["name"] for x in v.get("developers", []))
        tags = ", ".join(x["name"] for x in v.get("tags", [])[:12])
        print(f"=== {label}: {v['title']} | {devs} | {v['released']}")
        print("    tags:", tags)
    print("  --- characters ---")
    for c in chars(vid):
        print("  ", c["role"], "|", c["name"], "| hair:", c.get("hair_length"), c.get("hair_color"), "| eyes:", c.get("eye_color"), "| age:", c.get("age"))

print()
d = q(["search", "=", "黄昏の禁忌の薬"], "id,title,released,developers.name", 5)
print("=== 黄昏の禁忌の薬 搜索:")
for v in d.get("results", []):
    devs = ", ".join(x["name"] for x in v.get("developers", []))
    print(" ", v["id"], "|", v["title"], "|", devs, "|", v["released"])

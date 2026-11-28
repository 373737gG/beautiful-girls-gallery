# -*- coding: utf-8 -*-
"""VNDB kana API 连通性探测：VN 搜索 + 角色（图/日配CV/出处）"""
import json, urllib.request, io

def post(path, body):
    req = urllib.request.Request("https://api.vndb.org/kana" + path,
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "User-Agent": "one-off gallery research 2026-11-27"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())

d = post("/vn", {"filters": ["search", "=", "千恋万花"], "fields": "id,title,alttitle,image.url,released", "results": 5})
print("VN results:", json.dumps(d.get("results", []), ensure_ascii=False)[:400])
vnid = d["results"][0]["id"] if d.get("results") else None
if vnid:
    c = post("/character", {"filters": ["vn", "=", [vnid]], "fields": "id,name,original,image.url,sex,voice{id,actor.name},vns.title", "results": 30})
    print("characters:", len(c.get("results", [])))
    for ch in c.get("results", [])[:12]:
        va = ", ".join(v["actor"]["name"] for v in ch.get("voice", []))
        print(" -", ch["original"], ch["name"], "| CV:", va, "| img:", bool(ch.get("image")))

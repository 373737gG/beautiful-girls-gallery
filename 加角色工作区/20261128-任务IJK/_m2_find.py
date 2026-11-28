# -*- coding: utf-8 -*-
"""M-2 备料第1步：按作品名搜 v-id，再拉 /chars 页解析角色 (c-id, 名字, 缩略图)"""
import re, json, sys, urllib.request, urllib.parse, io, time

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(req, timeout=40).read().decode("utf-8", errors="replace")

TITLES = [
 "さくらの雲＊スカアレットの恋",
 "LOVELY×CATION",
 "ご主人様、セイラに夢みたいないちゃラブご奉仕",
 "サヤガタリ",
 "ディメンション凸ラバース",
 "プラマイウォーズ",
 "花束を君に贈ろう",
 "Clover Day's",
 "顔のない月",
 "LOVEPICAL-POPPY",
 "てんぷれっ",
 "おにごっこ",
 "出会って5分は俺のもの",
]

out = {}
for t in TITLES:
    q = urllib.parse.quote(t)
    try:
        html = fetch(f"https://vndb.org/v?q={q}")
    except Exception as e:
        out[t] = {"err": str(e)}
        print(t, "SEARCH ERR", e); continue
    vids = re.findall(r'href="(/v\d+)"[^>]*>', html)
    seen = []
    for v in vids:
        if v not in seen: seen.append(v)
    out[t] = {"cands": seen[:6]}
    print(t, "->", seen[:6])
json.dump(out, io.open(r"D:\zhumian\工作区\项目归档\美少女图鉴\加角色工作区\20261128-任务IJK\_m2_vids.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("saved _m2_vids.json")

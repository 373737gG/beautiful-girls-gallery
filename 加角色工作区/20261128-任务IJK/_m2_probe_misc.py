# -*- coding: utf-8 -*-
"""M-2 备料第3步：补查 倉木水菜 / おにごっこ 相关条目"""
import re, urllib.request, urllib.parse, io, json

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(req, timeout=40).read().decode("utf-8", errors="replace")

# 1) char search 倉木水菜
h = fetch("https://vndb.org/c?q=" + urllib.parse.quote("倉木水菜"))
ms = re.findall(r'href="(/c\d+)"[^>]*lang="ja-Latn">([^<]+)</a><small[^>]*lang="ja">([^<]+)</small>', h)
print("char search 倉木水菜:", ms[:10])

# 2) VN search おにごっこ（全角感叹号/平假名）
for q in ["おにごっこ！", "おにごっこ", "鬼ごっこ ALcot", "onigokko"]:
    try:
        h = fetch("https://vndb.org/v?q=" + urllib.parse.quote(q))
        ms = re.findall(r'href="(/v\d+)"[^>]*title="([^"]*)"', h)
        ms2 = re.findall(r'href="(/v\d+)"[^>]*>', h)
        print("VN search", q, "->", list(dict.fromkeys(ms2))[:8])
        for m in ms[:8]:
            print("   title attr:", m)
    except Exception as e:
        print(q, "ERR", e)

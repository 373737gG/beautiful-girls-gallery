# -*- coding: utf-8 -*-
"""M-2 备料第4步：鬼ごっこFD chars + 倉木水菜 再查"""
import re, urllib.request, urllib.parse, io, json

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(req, timeout=40).read().decode("utf-8", errors="replace")

PAT = re.compile(
    r'https://t\.vndb\.org/ch/[\w/]+\.(?:jpg|png|webp|gif)"[^>]*/>.*?'
    r'<a href="(/c\d+)"[^>]*lang="ja-Latn">([^<]+)</a><small[^>]*lang="ja">([^<]+)</small>'
    r'.*?title="Sex: ([^"]+)"', re.S)

out = {}
for v in ["v7625", "v5549"]:
    h = fetch(f"https://vndb.org/{v}/chars")
    chars = []
    blocks = re.split(r'(?=https://t\.vndb\.org/ch/)', h)
    for b in blocks:
        m = PAT.search(b)
        if not m: continue
        imgm = re.match(r'https://t\.vndb\.org/ch/[\w/]+\.(?:jpg|png|webp|gif)', b)
        mh = re.search(r'trait_group_i1"><td class="key"><a href="/i1">Hair</a></td><td>(.*?)</td>', b, re.S)
        hair = re.sub(r'<[^>]+>', '', mh.group(1)).strip() if mh else ""
        chars.append({"cid": m.group(1), "latin": m.group(2), "kanji": m.group(3), "sex": m.group(4),
                      "img": imgm.group(0) if imgm else "", "hair": hair})
    out[v] = chars
    print(v, len(chars))
    for c in chars:
        print("  ", c["cid"], c["kanji"], c["sex"], "|", c["hair"][:70])

# 倉木水菜: romaji 搜索 + v240 页面正文提及
h = fetch("https://vndb.org/c?q=" + urllib.parse.quote("Kuraki Minase"))
ms = re.findall(r'href="(/c\d+)"[^>]*lang="ja-Latn">([^<]+)</a><small[^>]*lang="ja">([^<]+)</small>', h)
print("char search Kuraki Minase:", ms[:10])
h = fetch("https://vndb.org/v240")
for m in re.finditer(r'水菜', h):
    print("v240 mentions 水菜 at", m.start(), repr(h[m.start()-80:m.start()+80]))
    break
else:
    print("v240 page: no 水菜 mention")
json.dump(out, io.open(r"D:\zhumian\工作区\项目归档\美少女图鉴\加角色工作区\20261128-任务IJK\_m2_onigokko.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

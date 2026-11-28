# -*- coding: utf-8 -*-
"""M-2 备料第2步：拉 /chars 列表页，输出每角色 c-id/名字/性别/发特征/缩略图URL"""
import re, json, io, urllib.request, time

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(req, timeout=40).read().decode("utf-8", errors="replace")

WORKS = {
 "さくらの雲＊スカアレットの恋": ["v26664", "v33175"],
 "LOVELY×CATION": ["v6682", "v10288"],
 "ご主人様、セイラに夢みたいないちゃラブご奉仕": ["v37016"],
 "サヤガタリ-妖刀の約束-": ["v64038"],
 "ディメンション凸ラバース!!": ["v60663"],
 "プラマイウォーズ": ["v16339"],
 "花束を君に贈ろう-Kinsenka-": ["v54048"],
 "Clover Day's": ["v13325"],
 "顔のない月": ["v240", "v50076"],
 "LOVEPICAL-POPPY！": ["v48420", "v53208"],
 "てんぷれっ！！": ["v22357"],
 "出会って5分は俺のもの！": ["v23388"],
}

PAT = re.compile(
    r'https://t\.vndb\.org/ch/[\w/]+\.(?:jpg|png|webp|gif)"[^>]*/>.*?'
    r'<a href="(/c\d+)"[^>]*lang="ja-Latn">([^<]+)</a><small[^>]*lang="ja">([^<]+)</small>'
    r'.*?title="Sex: ([^"]+)"', re.S)

out = {}
for work, vids in WORKS.items():
    out[work] = {}
    for v in vids:
        try:
            h = fetch(f"https://vndb.org/{v}/chars")
        except Exception as e:
            out[work][v] = {"err": str(e)}
            print(work, v, "ERR", e); continue
        chars = []
        # 分块：按图片URL切，保证 img 与名字配对
        blocks = re.split(r'(?=https://t\.vndb\.org/ch/)', h)
        for b in blocks:
            m = PAT.search(b)
            if not m: continue
            imgm = re.match(r'https://t\.vndb\.org/ch/[\w/]+\.(?:jpg|png|webp|gif)', b)
            mh = re.search(r'trait_group_i1"><td class="key"><a href="/i1">Hair</a></td><td>(.*?)</td>', b, re.S)
            hair = re.sub(r'<[^>]+>', '', mh.group(1)).strip() if mh else ""
            chars.append({"cid": m.group(1), "latin": m.group(2), "kanji": m.group(3), "sex": m.group(4),
                          "img": imgm.group(0) if imgm else "", "hair": hair})
        out[work][v] = {"n": len(chars), "chars": chars}
        print(work, v, len(chars))
json.dump(out, io.open(r"D:\zhumian\工作区\项目归档\美少女图鉴\加角色工作区\20261128-任务IJK\_m2_chars.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("saved _m2_chars.json")

# -*- coding: utf-8 -*-
"""safebooru official_art solo 高清官方图检索。输出 _gal_safebooru.json"""
import io, json, os, sys, time, urllib.request, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "_gal_safebooru.json")

# tag 映射（safebooru 用罗马字下划线 tag）
TAGS = json.loads(io.open(sys.argv[1], encoding="utf-8").read())

def api(q, limit=8):
    url = "https://safebooru.org/index.php?page=dapi&s=post&q=index&json=1&limit=%d&tags=%s" % (
        limit, urllib.parse.quote(q))
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 gallery"})
    raw = urllib.request.urlopen(req, timeout=25).read()
    if not raw.strip():
        return []
    return json.loads(raw)

prev = {}
if os.path.exists(OUT):
    prev = json.loads(io.open(OUT, encoding="utf-8").read())
for cn, tag in TAGS.items():
    best = None
    for q in ["%s official_art solo -multiple_girls" % tag,
              "%s official_art 1girl solo" % tag,
              "%s official_art" % tag]:
        try:
            posts = api(q)
        except Exception as ex:
            posts = []
        cand = []
        for p in posts:
            w, h = int(p.get("width") or 0), int(p.get("height") or 0)
            if w < 500:
                continue
            tags = (p.get("tags") or "")
            # 排除明显不适合：多人/横版封面
            if "multiple_girls" in tags or "2girls" in tags or "3girls" in tags or "6+girls" in tags or "1boy" in tags or "crossover" in tags:
                continue
            if w < h * 1.2:  # 排除横版（封面/壁纸多为横版）
                cand.append((w * h, w, h, p.get("rating"), p.get("file_url") or p.get("sample_url"), tags[:120]))
        if cand:
            cand.sort(reverse=True)
            w2, w, h, rating, url, tg = cand[0]
            if rating in ("safe", "general", "g"):
                best = {"query": q, "width": w, "height": h, "url": url, "tags": tg}
                break
        time.sleep(1.2)
    prev[cn] = best
    print(cn, "->", (best or {}).get("width"), (best or {}).get("height"), (best or {}).get("url", "")[:80])
    time.sleep(1.2)
io.open(OUT, "w", encoding="utf-8").write(json.dumps(prev, ensure_ascii=False, indent=1))
print("saved", OUT)

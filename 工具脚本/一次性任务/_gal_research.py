# -*- coding: utf-8 -*-
"""VNDB 研究：每个作品 dump 全部角色（原名/罗马字/图/日配CV/VN发行日）。
输出 _gal_research_vndb.json。只读网络。用法: python _gal_research.py <批号1|2|3>"""
import io, json, os, sys, time, urllib.request, urllib.error

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_gal_research_vndb.json")

B1 = ["Clannad", "Kanon", "Air", "Little Busters!", "Summer Pockets", "Senren * Banka", "Sabbat of the Witch"]
B2 = ["Riddle Joker", "Fate/stay night", "Tsukihime -A piece of blue glass moon-", "Tsukihime", "Fate/hollow ataraxia", "9 -nine-", "Aokana - Four Rhythm Across the Blue", "ISLAND", "White Album 2"]
B3 = ["Grisaia no Kajitsu", "Kimi ga Nozomu Eien", "To Heart 2", "ATRI -My Dear Moments-", "Sakura no Uta", "Symphonic Rain", "Otoboku", "Koihime musou", "Daitoshokan no Hitsujikai"]

def post(path, body, retry=2):
    for i in range(retry + 1):
        try:
            req = urllib.request.Request("https://api.vndb.org/kana" + path,
                data=json.dumps(body).encode(),
                headers={"Content-Type": "application/json", "User-Agent": "one-off gallery research 2026-11-27"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read().decode())
        except Exception as ex:
            if i == retry:
                raise
            time.sleep(2)

VN_FIELDS = "id,title,alttitle,released,image.url,va.staff.name,va.character.id"

def find_vn(term):
    d = post("/vn", {"filters": ["search", "=", term], "fields": VN_FIELDS, "results": 8})
    return d.get("results", [])

def dump_vn(term):
    vns = find_vn(term)
    out = []
    for v in vns[:2]:   # 前2个候选
        vn = {"vnid": v["id"], "title": v["title"], "alttitle": v.get("alttitle"),
              "released": v.get("released"), "va": {}}
        for r in v.get("va", []):
            staff = r.get("staff", {}).get("name")
            cid = r.get("character", {}).get("id")
            if staff and cid:
                vn["va"][cid] = staff
        c = post("/character", {"filters": ["vn", "=", ["id", "=", v["id"]]],
                                "fields": "id,name,original,image.url,sex", "results": 40})
        chars = []
        for ch in c.get("results", []):
            chars.append({"id": ch["id"], "name": ch["name"], "original": ch.get("original"),
                          "img": (ch.get("image") or {}).get("url"), "sex": ch.get("sex"),
                          "cv": vn["va"].get(ch["id"])})
        vn["characters"] = chars
        out.append(vn)
    return {"term": term, "candidates": out}

prev = {}
if os.path.exists(OUT):
    prev = json.loads(io.open(OUT, encoding="utf-8").read())
batch_no = sys.argv[1] if len(sys.argv) > 1 else "1"
terms = {"1": B1, "2": B2, "3": B3}.get(batch_no, [])
for t in terms:
    try:
        prev[t] = dump_vn(t)
        c0 = prev[t]["candidates"][0] if prev[t]["candidates"] else {}
        print(t, "->", c0.get("title"), c0.get("released"), "| chars:", len(c0.get("characters", [])))
    except Exception as ex:
        prev[t] = {"term": t, "error": str(ex)}
        print(t, "ERROR", ex)
    time.sleep(1.2)
io.open(OUT, "w", encoding="utf-8").write(json.dumps(prev, ensure_ascii=False, indent=1))
print("saved", OUT)

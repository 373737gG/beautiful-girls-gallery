# -*- coding: utf-8 -*-
"""AniList 角色搜索（extraLarge 图 + media 校验），输出 _gal_anilist.json。"""
import io, json, os, sys, time, urllib.request, urllib.error

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "_gal_anilist.json")

Q = """query($s:String){
  Character(search:$s){
    id name{full native}
    image{large}
    media(perPage:5){nodes{id type format title{romaji english native}}}
  }
}"""

def gql(q, variables):
    req = urllib.request.Request("https://graphql.anilist.co",
        data=json.dumps({"query": q, "variables": variables}).encode(),
        headers={"Content-Type": "application/json", "User-Agent": "gallery-batch/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())

CAND = json.loads(io.open(sys.argv[1], encoding="utf-8").read())
prev = {}
if os.path.exists(OUT):
    prev = json.loads(io.open(OUT, encoding="utf-8").read())
for cn, romaji, expect in CAND:
    try:
        d = gql(Q, {"s": romaji})
        c = d["data"]["Character"]
        if not c:
            print(cn, "MISS")
            continue
        titles = []
        for m in c["media"]["nodes"]:
            t = m["title"]
            titles.append(t.get("romaji") or t.get("english") or t.get("native"))
        media_ok = any(expect.lower() in (t or "").lower() for t in titles)
        prev[cn] = {"anilist_id": c["id"], "full": c["name"]["full"], "native": c["name"]["native"],
                    "img_l": c["image"]["large"],
                    "titles": titles[:5], "media_ok": media_ok}
        print(cn, "->", c["name"]["full"], "| media:", titles[:3], "| ok:", media_ok)
    except urllib.error.HTTPError as e:
        prev[cn] = {"miss": True}
        print(cn, "HTTP", e.code)
    except Exception as ex:
        print(cn, "ERR", ex)
    time.sleep(0.7)
io.open(OUT, "w", encoding="utf-8").write(json.dumps(prev, ensure_ascii=False, indent=1))
print("saved", OUT)

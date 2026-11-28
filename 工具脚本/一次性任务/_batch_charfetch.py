# -*- coding: utf-8 -*-
"""K-2 批次备料 v2：按角色 id 列表抓 CV/描述/年龄/图URL/性别，存 JSON"""
import re, json, sys, urllib.request

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(req, timeout=40).read().decode("utf-8", errors="replace")

def strip_tags(s):
    s = re.sub(r'<br\s*/?>', ' ', s)
    s = re.sub(r'<[^>]+>', '', s)
    s = re.sub(r'\s+', ' ', s)
    return s.strip()

def fetch_char(cid):
    html = fetch(f"https://vndb.org/{cid}")
    d = {'cid': cid}
    m = re.search(r'<a href="/c\d+"[^>]*>([^<]+)</a><small[^>]*lang="ja">([^<]+)</small>', html)
    if m: d['latin'], d['kanji'] = m.group(1), m.group(2)
    mcv = re.search(r'Voiced by</td><td>(.*?)</td>', html, re.S)
    if mcv: d['cv'] = strip_tags(mcv.group(1))[:80]
    mdesc = re.search(r'class="chardesc"><h2>Description</h2>(.*?)</td>', html, re.S)
    if mdesc: d['desc'] = strip_tags(mdesc.group(1))[:900]
    mag = re.search(r'Age</td><td>([^<]*)<', html)
    if mag: d['age'] = mag.group(1).strip()
    mimg = re.search(r'(https://t\.vndb\.org/ch/\d+/\d+\.(?:jpg|png|webp|gif))', html)
    if mimg: d['img'] = mimg.group(1)
    mh = re.search(r'trait_group_i1"><td class="key"><a href="/i1">Hair</a></td><td>(.*?)</td>', html, re.S)
    if mh: d['hair'] = strip_tags(mh.group(1))
    msex = re.search(r'title="Sex: ([^"]+)"', html)
    if msex: d['sex'] = msex.group(1)
    return d

ids = json.load(open(sys.argv[1], encoding='utf-8'))
outpath = sys.argv[2]
result = {}
for cid, note in ids.items():
    try:
        d = fetch_char(cid)
        d['note'] = note
        result[cid] = d
        print(f"{cid} {d.get('kanji') or d.get('latin')} | cv:{d.get('cv','')[:28]} | sex:{d.get('sex','?')} | img:{'Y' if d.get('img') else 'N'} | desc:{len(d.get('desc',''))}")
    except Exception as e:
        print(f"{cid} ERR {e}")
json.dump(result, open(outpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('saved', outpath)

# -*- coding: utf-8 -*-
"""批量提取 VNDB 作品角色 v3：单遍扫描，按 h1 定位分区"""
import re, urllib.request

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=40) as r:
        return r.read().decode("utf-8", errors="replace")

def extract(vid):
    html = fetch(f"https://vndb.org/{vid}/chars")
    # 定位各分区起点
    marks = [(m.start(), m.group(1)) for m in re.finditer(r'<h1[^>]*>((?:Main characters|Side characters|Protagonist))</h1>', html)]
    out = []
    for b in re.finditer(r'<div class="chardetails(?: charsep)?">(.*?)</table>\s*</div>', html, re.S):
        seg = b.group(1)
        pos = b.start()
        sec = '?'
        for mp, name in marks:
            if mp < pos:
                sec = name
        mh = re.search(r'trait_group_i1"><td class="key"><a href="/i1">Hair</a></td><td>(.*?)</td>', seg, re.S)
        hair = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', mh.group(1))).strip() if mh else '?'
        head = re.search(r'<a href="/c(\d+)"[^>]*>([^<]+)</a><small[^>]*lang="ja">([^<]+)</small>', seg)
        if head:
            cid, lat, kanji = head.group(1), head.group(2), head.group(3)
        else:
            h2 = re.search(r'<a href="/c(\d+)"[^>]*>([^<]+)</a>', seg)
            if not h2:
                continue
            cid, lat, kanji = h2.group(1), h2.group(2), ''
        glasses = 'GLASSES' if 'Glasses<' in seg else ''
        sung = 'SUNGLASSES' if 'Sunglasses<' in seg else ''
        contact = '+CONTACTS' if 'Contact Lenses<' in seg else ''
        out.append((sec, f"c{cid} {kanji or lat} ({lat}) | hair: {hair} | {glasses}{sung}{contact}".rstrip()))
    return out

targets = [
    ("v12856", "桜舞う乙女のロンド"),
    ("v14551", "桜舞う乙女のロンドFD冬桜"),
    ("v15653", "乙女が奏でる恋のアリア"),
    ("v17004", "乙女が奏でる恋のアリア エンコードFD"),
    ("v26537", "Aikotoba"),
    ("v45247", "Aikotoba SSS FD"),
    ("v23388", "出会って5分は俺のもの"),
    ("v21552", "Making*Lovers"),
    ("v22594", "Making*Lovers FD"),
    ("v3938", "Tasogare no Sinsemilla"),
    ("v24717", "Kin'iro Loveriche -Golden Time-"),
]
for vid, label in targets:
    try:
        rows = extract(vid)
        print(f"=== {label} ({vid}) — {len(rows)}")
        for sec, r in rows:
            tag = {'Main characters': 'M', 'Side characters': 'S', 'Protagonist': 'P'}.get(sec, '?')
            print(f"  [{tag}] {r}")
    except Exception as e:
        print(f"=== {label} ({vid}) ERR {e}")

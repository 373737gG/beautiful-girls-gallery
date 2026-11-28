# -*- coding: utf-8 -*-
"""M-2 备料第6步：重抓38角色页（CV日文名+特征+落盘HTML）"""
import re, json, io, os, urllib.request, time

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(req, timeout=45).read().decode("utf-8", errors="replace")

def strip_tags(s):
    s = re.sub(r'<br\s*/?>', ' ', s)
    s = re.sub(r'<[^>]+>', '', s)
    return re.sub(r'\s+', ' ', s).strip()

B10 = ["c90692","c90691","c90689","c10746","c10748","c10749","c112138","c169568",
       "c161702","c161703","c161704","c161705","c30653","c30654","c30652","c30650"]
B11 = ["c146472","c17620","c17621","c17686","c17470","c17685","c20133","c20138",
       "c133160","c133161","c133162","c133163","c133164","c66911","c66909","c66910","c66908",
       "c72522","c72524","c72526","c72527","c72523"]

HTMLDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_m2_html")
os.makedirs(HTMLDIR, exist_ok=True)

def fetch_char(cid):
    html = fetch(f"https://vndb.org/{cid}")
    io.open(os.path.join(HTMLDIR, cid + ".html"), "w", encoding="utf-8").write(html)
    d = {"cid": cid}
    m = re.search(r'<a href="/c\d+"[^>]*lang="ja-Latn">([^<]+)</a>', html)
    if m: d["latin"] = m.group(1)
    m = re.search(r'<small[^>]*lang="ja">([^<]+)</small>', html)
    if m: d["kanji"] = m.group(1)
    mcv = re.search(r'Voiced by</td><td>(.*?)</td>', html, re.S)
    if mcv:
        cell = mcv.group(1)
        d["cv_jp"] = re.findall(r'<a href="/s\d+"[^>]*title="([^"]*)"', cell)
        d["cv_latin"] = re.findall(r'<a href="/s\d+"[^>]*>([^<]+)</a>', cell)
    mdesc = re.search(r'class="chardesc"><h2>Description</h2>(.*?)</td>', html, re.S)
    if mdesc: d["desc"] = strip_tags(mdesc.group(1))[:900]
    mag = re.search(r'Age</td><td>([^<]*)<', html)
    if mag: d["age"] = mag.group(1).strip()
    mimg = re.search(r'(https://t\.vndb\.org/ch/\d+/\d+\.(?:jpg|png|webp|gif))', html)
    if mimg: d["img"] = mimg.group(1)
    traits = {}
    for tm in re.finditer(r'trait_group_i(\d+)"><td class="key"><a href="/i\1">([^<]+)</a></td><td>(.*?)</td>', html, re.S):
        gid, gname, td = tm.groups()
        traits[gname] = re.findall(r'<a href="/i\d+"[^>]*>([^<]+)</a>', td)
    d["traits"] = traits
    return d

out = {}
for grp, ids in [("B10", B10), ("B11", B11)]:
    out[grp] = {}
    for cid in ids:
        try:
            d = fetch_char(cid)
            out[grp][cid] = d
            glasses = [t for t in d.get("traits", {}).get("Clothes", []) if "lass" in t]
            print(grp, cid, d.get("kanji"), "| cvjp:", (d.get("cv_jp") or [""])[0], "| glasses:", glasses, flush=True)
            time.sleep(0.3)
        except Exception as e:
            print(grp, cid, "ERR", e, flush=True)
json.dump(out, io.open(r"D:\zhumian\工作区\项目归档\美少女图鉴\加角色工作区\20261128-任务IJK\_m2_charinfo.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("saved")

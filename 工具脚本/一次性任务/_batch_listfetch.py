# -*- coding: utf-8 -*-
"""批次备料 v3：从 VN 列表页取主图（防角色页多图陷阱）+ 角色页取 CV/描述"""
import re, json, sys, urllib.request, io, os
from PIL import Image

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(req, timeout=40).read().decode("utf-8", errors="replace")

def strip_tags(s):
    s = re.sub(r'<br\s*/?>', ' ', s)
    s = re.sub(r'<[^>]+>', '', s)
    return re.sub(r'\s+', ' ', s).strip()

def list_images(vid):
    """返回 {cID: imgURL}"""
    html = fetch(f"https://vndb.org/{vid}/chars")
    out = {}
    for b in re.split(r'<div class="charimg">', html)[1:]:
        img = re.search(r'(https://t\.vndb\.org/ch/\d+/\d+\.(?:jpg|png|webp))', b)
        cid = re.search(r'<a href="/c(\d+)"', b)
        if img and cid:
            out['c'+cid.group(1)] = img.group(1)
    return out

def char_info(cid):
    html = fetch(f"https://vndb.org/{cid}")
    d = {}
    m = re.search(r'Voiced by</td><td>(.*?)</td>', html, re.S)
    if m:
        inner = m.group(1)
        d['cv_pairs'] = list(zip(re.findall(r'<a href="/s\d+"[^>]*>([^<]+)</a>', inner), re.findall(r'title="([^"]+)"', inner)))
    mdesc = re.search(r'class="chardesc"><h2>Description</h2>(.*?)</td>', html, re.S)
    if mdesc: d['desc'] = strip_tags(mdesc.group(1))[:800]
    return d

# 输入: {cID: 中文名}，需要 work 映射来定位列表页
work_file, out_dir = sys.argv[1], sys.argv[2]
cfg = json.load(open(work_file, encoding='utf-8'))  # {"vXXX": ["c...", "c..."]}
imgs = {}
for vid in cfg:
    imgs.update(list_images(vid))
result = {}
for vid, cids in cfg.items():
    for cid in cids:
        info = char_info(cid)
        info['img'] = imgs.get(cid, '')
        result[cid] = info
        print(cid, 'cv:', [p[1] for p in info.get('cv_pairs', [])][:2], 'img:', 'Y' if info['img'] else 'N')
json.dump(result, open(out_dir + '/_bdata.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('saved')

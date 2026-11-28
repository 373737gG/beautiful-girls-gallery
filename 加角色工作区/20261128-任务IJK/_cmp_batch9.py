# -*- coding: utf-8 -*-
"""批次9比对：下载 VNDB 参考图，与本地文件并排拼图（左参考/右本地）"""
import os, io, json, urllib.request
from PIL import Image

ROOT = r"D:\zhumian\工作区\项目归档\美少女图鉴\加角色工作区\20261128-任务IJK"
BD = json.load(io.open(os.path.join(ROOT, "_batch9", "_bdata.json"), encoding="utf-8"))

# c-id -> 本地文件名（按任务书归属表）
MAP = {
 "c69587": "苍江红音_1.jpg", "c69589": "鬼上铃鹿_1.jpg", "c69588": "塞拉·A·仙贺_1.jpg",
 "c91974": "苍江舞冻_1.jpg", "c91975": "鬼上夜叉_1.jpg",
 "c134473": "阿尔露_1.jpg", "c134472": "阿斯特莱亚_1.jpg", "c134471": "哈托尔_1.jpg", "c134474": "摩根·内凡_1.jpg",
 "c93084": "水无月爱瑠_1.jpg?", "c93085": "丹羽风薰_1.jpg?",
 "c136403": "玛丽戈尔德_1.jpg", "c136404": "迷迭香_1.jpg", "c136405": "薰衣草_1.jpg", "c136406": "黑百合_1.jpg", "c136408": "阿玛丽莉丝_1.jpg",
 "c117558": "菲涅_1.jpg", "c117559": "春若叶音_1.jpg", "c117560": "柳濑彩良_1.jpg", "c117561": "琉璃·P·特奥弗拉斯托斯_1.jpg",
}
REFD = os.path.join(ROOT, "_batch9_refs")
os.makedirs(REFD, exist_ok=True)
proxy = urllib.request.ProxyHandler({})
opener = urllib.request.build_opener(proxy)
opener.addheaders = [("User-Agent", "Mozilla/5.0")]

tiles = []
for cid, info in BD.items():
    url = info["img"]
    ext = os.path.splitext(url)[1] or ".jpg"
    ref = os.path.join(REFD, cid + ext)
    if not os.path.exists(ref):
        with opener.open(url, timeout=30) as r, open(ref, "wb") as f:
            f.write(r.read())
    tiles.append((cid, ref, MAP.get(cid, "?"), os.path.join(ROOT, "_batch9_imgs", MAP.get(cid, "?").rstrip("?"))))

# 并排拼图：每行 [cid标签 | 参考图 | 本地图]
TH = 300
cols = []
for cid, ref, name, loc in tiles:
    im1 = Image.open(ref).convert("RGB"); im1.thumbnail((TH, TH), Image.LANCZOS)
    im2 = None
    if os.path.exists(loc):
        im2 = Image.open(loc).convert("RGB"); im2.thumbnail((TH, TH), Image.LANCZOS)
    from PIL import ImageDraw, ImageFont
    w = im1.width + (im2.width if im2 else TH) + 20
    h = TH + 30
    tile = Image.new("RGB", (w, h), (245, 245, 245))
    tile.paste(im1, (0, 30))
    if im2: tile.paste(im2, (im1.width + 20, 30))
    d = ImageDraw.Draw(tile)
    try:
        f = ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", 16)
    except Exception:
        f = ImageFont.load_default()
    d.text((2, 4), f"{cid} [{name}] ref|local", fill=(0, 0, 0), font=f)
    cols.append(tile)

# 5 列网格
import math
N = 5
cw = max(t.width for t in cols); ch = max(t.height for t in cols)
rowsn = math.ceil(len(cols) / N)
sheet = Image.new("RGB", (cw * N, ch * rowsn), (255, 255, 255))
for i, tl in enumerate(cols):
    sheet.paste(tl, ((i % N) * cw, (i // N) * ch))
out = os.path.join(ROOT, "_cmp_batch9.jpg")
sheet.save(out, quality=88)
print("saved", out, sheet.size)

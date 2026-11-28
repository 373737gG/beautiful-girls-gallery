# -*- coding: utf-8 -*-
"""下载 AniList large + VNDB cv/ 两版图片并拼对比表。用法: python _gal_cmp.py <manifest.json>"""
import io, json, os, sys, time, urllib.request
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
PICS = os.path.join(HERE, "_gal_pics")
os.makedirs(PICS, exist_ok=True)

def dl(url, dst, retry=2):
    for i in range(retry + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 gallery-batch 2026-11-27"})
            with urllib.request.urlopen(req, timeout=40) as r:
                data = r.read()
            if len(data) < 1500:
                raise ValueError("too small %d" % len(data))
            with open(dst, "wb") as f:
                f.write(data)
            im = Image.open(dst)
            im.verify()
            return Image.open(dst).size
        except Exception:
            if i == retry:
                raise
            time.sleep(2)

# manifest: [{"cn":名, "al":url或null, "cv":url或null}, ...]
items = json.loads(io.open(sys.argv[1], encoding="utf-8").read())
results = []
for it in items:
    cn = it["cn"]
    row = {"cn": cn}
    for key in ("al", "cv"):
        url = it.get(key)
        if not url:
            continue
        fname = "%s_%s.jpg" % (key, cn)
        try:
            row[key] = {"file": fname, "size": dl(url, os.path.join(PICS, fname))}
            print("OK", fname, row[key]["size"])
        except Exception as ex:
            row[key] = None
            print("FAIL", fname, str(ex)[:80])
        time.sleep(0.7)
    results.append(row)

# 对比表
cell_w, cell_h = 300, 340
cols = 0
for r in results:
    cols += sum(1 for k in ("al", "cv") if r.get(k)) or 1
cols = max(cols, 1)
canvas = Image.new("RGB", (cols * cell_w, cell_h), (255, 255, 255))
dr = ImageDraw.Draw(canvas)
x = 0
for r in results:
    for k in ("al", "cv"):
        if r.get(k):
            f = os.path.join(PICS, r[k]["file"])
            im = Image.open(f).convert("RGB")
            im.thumbnail((cell_w - 6, cell_h - 30))
            canvas.paste(im, (x + (cell_w - im.width) // 2, 26))
            w, h = r[k]["size"]
            dr.text((x + 4, 4), "%s %s %dx%d" % (r["cn"], k.upper(), w, h), fill=(0, 0, 0))
            x += cell_w
    if not r.get("al") and not r.get("cv"):
        dr.text((x + 4, 4), r["cn"] + " no img", fill=(255, 0, 0))
        x += cell_w
canvas.save(os.path.join(HERE, "_gal_cmp_%s.jpg" % sys.argv[2]), quality=85)
print("cmp sheet saved", sys.argv[2])

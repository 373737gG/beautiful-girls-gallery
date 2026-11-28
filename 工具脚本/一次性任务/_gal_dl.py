# -*- coding: utf-8 -*-
"""下载批次图片 + 拼图目检。用法: python _gal_dl.py <json键值对文件>"""
import io, json, os, sys, time, urllib.request
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))

def dl(url, dst, retry=2):
    for i in range(retry + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 gallery-batch 2026-11-27"})
            with urllib.request.urlopen(req, timeout=40) as r:
                data = r.read()
            if len(data) < 2000:
                raise ValueError("too small: %d" % len(data))
            with open(dst, "wb") as f:
                f.write(data)
            im = Image.open(dst)
            im.verify()
            return Image.open(dst).size
        except Exception as ex:
            if i == retry:
                raise
            time.sleep(2)

# 表：本地文件名 -> img url
pairs = json.loads(io.open(sys.argv[1], encoding="utf-8").read())
outdir = os.path.join(HERE, "_gal_pics")
os.makedirs(outdir, exist_ok=True)
sizes = {}
fail = []
for fname, url in pairs.items():
    dst = os.path.join(outdir, fname)
    try:
        sizes[fname] = dl(url, dst)
        print("OK", fname, sizes[fname])
    except Exception as ex:
        fail.append((cn, fname, str(ex)))
        print("FAIL", cn, fname, ex)
    time.sleep(0.8)

# 拼图（每格 340px 宽，带文件名+尺寸标签，5列）
if sizes:
    items = sorted(sizes.items())
    cols = 5
    cell = 350
    rows = (len(items) + cols - 1) // cols
    canvas = Image.new("RGB", (cols * cell, rows * (cell + 26)), (255, 255, 255))
    dr = ImageDraw.Draw(canvas)
    for i, (fname, size) in enumerate(items):
        im = Image.open(os.path.join(outdir, fname)).convert("RGB")
        im.thumbnail((cell - 8, cell - 8))
        x = (i % cols) * cell
        y = (i // cols) * (cell + 26)
        canvas.paste(im, (x + (cell - im.width) // 2, y))
        dr.text((x + 4, y + cell - 4), "%s %dx%d" % (fname, size[0], size[1]), fill=(0, 0, 0))
    canvas.save(os.path.join(HERE, "_gal_sheet_%s.jpg" % sys.argv[2]), quality=85)
    print("sheet saved, fails:", fail)

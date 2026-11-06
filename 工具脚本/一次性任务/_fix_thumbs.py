# -*- coding: utf-8 -*-
"""缩略图修复：1) 补齐全库缺失缩略图 2) 灰度/线稿图用 q92 重生成（q80 压线稿只剩像素）"""
import os, sys
from PIL import Image

IMG = os.path.dirname(os.path.abspath(__file__)) + os.sep + ".." + os.sep + ".." + os.sep + "images"
IMG = os.path.normpath(IMG)
THUMB = os.path.join(IMG, "thumbs")

def is_gray(im):
    if im.mode in ("L", "LA"):
        return True
    low = im.convert("RGB").resize((64, 64))
    diff = sum(max(r, g, b) - min(r, g, b) for r, g, b in low.getdata()) / (64 * 64)
    return diff < 8

def gen(src, dst):
    im = Image.open(src)
    im.load()
    gray = is_gray(im)
    if not (im.mode in ("RGBA", "LA", "PA") or "transparency" in im.info):
        im = im.convert("RGB")
    im.thumbnail((360, 360), Image.LANCZOS)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    im.save(dst, "WEBP", quality=92 if gray else 80, method=4)
    return gray

# 收集所有原图（跳过 thumbs 自身与 gif）
srcs = []
for dp, dn, fn in os.walk(IMG):
    if "thumbs" in dp:
        continue
    for f in fn:
        if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp", ".bmp", ".avif")):
            rel = os.path.relpath(os.path.join(dp, f), IMG)
            srcs.append(rel.replace(os.sep, "/"))

fixed, added, graycnt = 0, 0, 0
for rel in srcs:
    dst = os.path.join(THUMB, os.path.splitext(rel)[0] + ".webp")
    src = os.path.join(IMG, rel)
    if not os.path.isfile(dst):
        try:
            if gen(src, dst):
                graycnt += 1
            added += 1
        except Exception as e:
            print("FAIL-add", rel, e)
    else:
        # 已有缩略图：检测原图是否灰度 → 是则用 q92 重生成（修复黑白线稿被压烂）
        try:
            if is_gray(Image.open(src)):
                im = Image.open(src)
                im.load()
                if not (im.mode in ("RGBA", "LA", "PA") or "transparency" in im.info):
                    im = im.convert("RGB")
                im.thumbnail((360, 360), Image.LANCZOS)
                im.save(dst, "WEBP", quality=92, method=4)
                fixed += 1
                graycnt += 1
        except Exception as e:
            print("FAIL-regen", rel, e)

print(f"added(缺失补齐)={added} regenerated(灰度重生成)={fixed} gray_total(灰度图总数)={graycnt}")

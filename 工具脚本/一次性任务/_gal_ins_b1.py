# -*- coding: utf-8 -*-
"""批1图片落盘+缩略图（不含数据行，数据行单独插入）。用法: python _gal_ins_b1.py"""
import os, shutil, io
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PICS = os.path.join(HERE, "_gal_pics")

# (源文件, race, 目标名)
JOBS = [
    ("al_藤林杏.jpg",      "人族", "藤林杏_1.jpg"),
    ("al_坂上智代.jpg",    "人族", "坂上智代_1.jpg"),
    ("川澄舞_sb.jpg",      "人族", "川澄舞_1.jpg"),
    ("泽渡真琴_sb.jpg",    "人族", "泽渡真琴_1.jpg"),
    ("al_远野美凪.jpg",    "人族", "远野美凪_1.jpg"),
    ("al_来谷唯湖.jpg",    "人族", "来谷唯湖_1.jpg"),
    ("al_神北小毬.jpg",    "人族", "神北小毬_1.jpg"),
    ("空门苍_sb.jpg",      "人族", "空门苍_1.jpg"),
    ("紬·文德斯_sb.jpg",   "人族", "紬·文德斯_1.jpg"),
    ("久岛鸥_1.jpg",       "人族", "久岛鸥_1.jpg"),
    ("朝武芳乃_1.jpg",     "人族", "朝武芳乃_1.jpg"),
    ("常陆茉子_1.jpg",     "人族", "常陆茉子_1.jpg"),
    ("丛雨_1.jpg",         "精灵", "丛雨_1.jpg"),
    ("绫地宁宁_sb.jpg",    "魔女", "绫地宁宁_1.jpg"),
    ("因幡巡_1.jpg",       "人族", "因幡巡_1.jpg"),
]

for src, race, dstname in JOBS:
    dst = os.path.join(ROOT, "images", race, dstname)
    im = Image.open(os.path.join(PICS, src))
    im.load()
    if im.mode in ("RGBA", "LA", "P"):
        bg = Image.new("RGBA", im.size, (255, 255, 255, 255))
        bg.alpha_composite(im.convert("RGBA"))
        im = bg.convert("RGB")
    else:
        im = im.convert("RGB")
    if max(im.size) > 1600:
        im.thumbnail((1600, 1600), Image.LANCZOS)
    im.save(dst, "JPEG", quality=90)
    Image.open(dst).verify()
    # 缩略图
    tw = Image.open(dst)
    tw.thumbnail((360, 360), Image.LANCZOS)
    tdst = os.path.join(ROOT, "images", "thumbs", race, os.path.splitext(dstname)[0] + ".webp")
    os.makedirs(os.path.dirname(tdst), exist_ok=True)
    tw.save(tdst, "WEBP", quality=80, method=4)
    print("OK", race + "/" + dstname, Image.open(dst).size, "<-", src)

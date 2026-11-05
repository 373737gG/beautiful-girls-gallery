# -*- coding: utf-8 -*-
# 缩略图批量生成（一次性）：长边360 q80 统一WebP(支持alpha)，gif跳过走原图回退
import os, re, sys, io
from PIL import Image

ROOT = r"D:\zhumian\工作区\项目归档\美少女图鉴"
IMG = os.path.join(ROOT, "images")
THUMB = os.path.join(IMG, "thumbs")
HTML = os.path.join(ROOT, "index.html")

html = io.open(HTML, encoding='utf-8').read()
refs = sorted(set(re.findall(r'"([A-Za-z0-9_/一-龥·（）()・†-]+\.(?:jpg|jpeg|png|webp|gif))"', html)))
print(f"引用图总数: {len(refs)}")

os.makedirs(THUMB, exist_ok=True)
ok = skip = fail = 0
fails = []
for rel in refs:
    if rel.lower().endswith('.gif'):
        skip += 1
        continue
    src = os.path.join(IMG, rel.replace('/', os.sep))
    dst = os.path.join(THUMB, rel.replace('/', os.sep))
    if os.path.exists(dst) and os.path.getmtime(dst) >= os.path.getmtime(src):
        ok += 1
        continue
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    try:
        im = Image.open(src)
        im.load()
        try:
            has_alpha = im.mode in ('RGBA', 'LA', 'PA') or 'transparency' in im.info
        except Exception:
            has_alpha = False
        im = im.convert('RGBA' if has_alpha else 'RGB')
        im.thumbnail((360, 360), Image.LANCZOS)
        im.save(dst, 'WEBP', quality=80, method=4)
        ok += 1
    except Exception as e:
        fail += 1
        fails.append((rel, str(e)))

# 体积统计
total = 0
for dp, _, fns in os.walk(THUMB):
    for fn in fns:
        total += os.path.getsize(os.path.join(dp, fn))
print(f"完成 {ok}，跳过gif {skip}，失败 {fail}")
print(f"thumbs 总体积: {total/1048576:.1f}MB")
for r, e in fails[:10]: print("FAIL", r, e)

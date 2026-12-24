# -*- coding: utf-8 -*-
"""
add_images.py - daily incremental image tool (run via add_images.bat)
1) new PNGs under images/ -> lossless WebP (keeps alpha), auto-fix index.html refs, remove original PNG after verify
2) generate missing thumbnails (360px q80 WebP, alpha kept) into images/thumbs/<race>/
3) print report
Safety: JPG/JPEG/WebP source files are NEVER touched. gif thumbs skipped (falls back to original).
"""
import os, re
from PIL import Image

ROOT = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(ROOT, "images")
THUMB = os.path.join(IMG, "thumbs")
HTML = os.path.join(ROOT, "index.html")
RACES = ["龙族", "吸血鬼", "机娘", "魔女", "兽耳娘", "精灵", "魔族", "天使", "人族", "魔法少女", "其他"]

def human(n): return f"{n/1048576:.1f}MB" if n >= 1048576 else f"{n/1024:.0f}KB"

def main():
    html = open(HTML, encoding='utf-8').read()

    # ---- 1) PNG -> lossless WebP ----
    pngs = []
    for dp, _, fns in os.walk(IMG):
        if 'thumbs' in dp: continue
        for fn in fns:
            if fn.lower().endswith('.png'):
                pngs.append(os.path.join(dp, fn))
    conv = 0
    if pngs:
        print(f"[1] found {len(pngs)} PNG file(s), converting to lossless WebP...")
        for src in pngs:
            dst = src[:-4] + '.webp'
            try:
                im = Image.open(src); im.load()
                im.save(dst, 'WEBP', lossless=True)
                with Image.open(dst) as chk: chk.verify()
                rel = os.path.relpath(src, IMG).replace('\\', '/')
                newrel = rel[:-4] + '.webp'
                n = html.count('"' + rel + '"')
                if n:
                    html = html.replace('"' + rel + '"', '"' + newrel + '"')
                    print(f"    refs updated x{n}: {newrel}")
                os.remove(src)
                conv += 1
            except Exception as e:
                print(f"    [FAIL] {src}: {e} (original kept)")
        if conv:
            open(HTML, 'w', encoding='utf-8', newline='').write(html)
        print(f"[1] converted {conv}/{len(pngs)}")
    else:
        print("[1] no new PNG")

    # ---- 2) missing thumbnails ----
    refs = set(re.findall(r'"((?:' + '|'.join(RACES) + r')/[^"]+\.(?:jpg|jpeg|png|webp|gif))"', html))
    miss = []
    for rel in refs:
        if rel.lower().endswith('.gif'): continue
        src = os.path.join(IMG, rel.replace('/', os.sep))
        dst = os.path.join(THUMB, os.path.splitext(rel.replace('/', os.sep))[0] + '.webp')
        if not os.path.exists(src): continue
        if os.path.exists(dst) and os.path.getmtime(dst) >= os.path.getmtime(src): continue
        miss.append((rel, src, dst))
    gen = 0
    if miss:
        print(f"[2] missing thumbnails: {len(miss)}, generating...")
        for rel, src, dst in miss:
            try:
                im = Image.open(src); im.load()
                has_alpha = im.mode in ('RGBA', 'LA', 'PA') or 'transparency' in im.info
                # 灰度/线稿检测：彩色极差均值<8 用 q92（q80 压黑白线稿只剩像素）
                low = im.convert('RGB').resize((64, 64))
                diff = sum(max(r, g, b) - min(r, g, b) for r, g, b in low.getdata()) / (64 * 64)
                gray = im.mode in ('L', 'LA') or diff < 8
                im = im.convert('RGBA' if has_alpha else 'RGB')
                im.thumbnail((360, 360), Image.LANCZOS)
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                im.save(dst, 'WEBP', quality=92 if gray else 80, method=4)
                gen += 1
            except Exception as e:
                print(f"    [FAIL] {rel}: {e}")
        print(f"[2] thumbnails generated {gen}/{len(miss)}")
    else:
        print("[2] thumbnails all up to date")

    print("\ndone. if PNGs were converted, remember: git add the changed files.")

if __name__ == '__main__':
    main()

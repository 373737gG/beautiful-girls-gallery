# -*- coding: utf-8 -*-
"""K-2 批次图片下载+处理：VNDB图→白底JPG→images/<race>/<名>_1.jpg（先存批次夹待目检）"""
import json, os, re, urllib.request, io, sys
from PIL import Image

ROOT = r"D:\zhumian\工作区\项目归档\美少女图鉴"
CAND = os.path.join(ROOT, r"加角色工作区\20261128-任务IJK\_batch1_imgs")
os.makedirs(CAND, exist_ok=True)

# manifest: cid -> (中文名, race, 备注)
manifest = json.load(open(sys.argv[1], encoding='utf-8'))
datamerge = {}
for f in sys.argv[2:]:
    datamerge.update(json.load(open(f, encoding='utf-8')))

def dl(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(req, timeout=40).read()

report = []
for cid, (cn, race) in manifest.items():
    d = datamerge.get(cid)
    if not d or not d.get('img'):
        report.append(f"SKIP {cid} {cn} (无图)")
        continue
    try:
        raw = dl(d['img'])
        im = Image.open(io.BytesIO(raw)); im.load()
        if im.mode in ('RGBA', 'LA', 'PA'):
            bg = Image.new('RGB', im.size, (255, 255, 255))
            bg.paste(im, mask=im.split()[-1])
            im = bg
        elif im.mode != 'RGB':
            im = im.convert('RGB')
        # 超宽限宽
        if im.width > 1600:
            im = im.resize((1600, int(im.height * 1600 / im.width)), Image.LANCZOS)
        out = os.path.join(CAND, f"{cn}_1.jpg")
        im.save(out, 'JPEG', quality=92)
        with Image.open(out) as chk: chk.verify()
        report.append(f"OK {cid} {cn} {im.width}x{im.height} <- {d['img']}")
    except Exception as e:
        report.append(f"FAIL {cid} {cn}: {e}")
print('\n'.join(report))

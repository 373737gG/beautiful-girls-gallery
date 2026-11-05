# -*- coding: utf-8 -*-
# 存量 PNG → 无损 WebP 迁移（一次性）
# 1) index.html 提取被引用 png 2) 磁盘全量转换(无损,保alpha) 3) 替换引用 4) 报告
import os, re, sys
from PIL import Image

ROOT = r"D:\zhumian\工作区\项目归档\美少女图鉴"
IMG = os.path.join(ROOT, "images")
HTML = os.path.join(ROOT, "index.html")

def human(n): return f"{n/1048576:.1f}MB" if n >= 1048576 else f"{n/1024:.0f}KB"

html = open(HTML, encoding='utf-8').read()
refs = set(re.findall(r'"([A-Za-z0-9_/一-龥·（）()・-]+\.png)"', html))
print(f"被引用 png: {len(refs)}")

# 磁盘全量 png
disk_pngs = []
for dp, _, fns in os.walk(IMG):
    for fn in fns:
        if fn.lower().endswith('.png'):
            rel = os.path.relpath(os.path.join(dp, fn), IMG).replace('\\', '/')
            disk_pngs.append(rel)
print(f"磁盘 png: {len(disk_pngs)}")
unref = set(disk_pngs) - refs
if unref: print("未被引用(备用):", unref)

ok, fail = 0, []
before_sum = after_sum = 0
for rel in disk_pngs:
    src = os.path.join(IMG, rel.replace('/', os.sep))
    dst = src[:-4] + '.webp'
    try:
        im = Image.open(src)
        im.load()
        im.save(dst, 'WEBP', lossless=True)
        with Image.open(dst) as chk:
            chk.verify()
        if im.mode == 'P':  # 调色板图 verify 通过但需确认转换后模式合理
            pass
        before_sum += os.path.getsize(src)
        after_sum += os.path.getsize(dst)
        ok += 1
    except Exception as e:
        fail.append((rel, str(e)))
        if os.path.exists(dst): os.remove(dst)
print(f"转换成功 {ok}/{len(disk_pngs)}，{human(before_sum)} -> {human(after_sum)}")
if fail:
    print("失败清单:")
    for r, e in fail: print("  ", r, e)
    sys.exit(1)

# 引用替换（仅带引号完整路径）
cnt = 0
for rel in refs:
    new = rel[:-4] + '.webp'
    n = html.count('"' + rel + '"')
    html = html.replace('"' + rel + '"', '"' + new + '"')
    cnt += n
print(f"引用替换 {cnt} 处")
open(HTML, 'w', encoding='utf-8', newline='').write(html)

# 转换全成功的 png 原件列清单供 git rm
lst = os.path.join(ROOT, r"工具脚本\一次性任务\_png_migrated.txt")
open(lst, 'w', encoding='utf-8').write('\n'.join(disk_pngs))
print("清单已写:", lst)

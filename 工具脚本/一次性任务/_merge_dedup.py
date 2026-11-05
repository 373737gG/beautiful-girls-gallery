# -*- coding: utf-8 -*-
# 临时脚本：合并入库·备份后查重（用后即删）
import io, re, os, time
base = r'D:\zhumian\工作区\项目归档\美少女图鉴'
mt = os.path.getmtime(os.path.join(base, 'index.html'))
print('mtime 复核:', time.strftime('%H:%M:%S', time.localtime(mt)))
t = io.open(os.path.join(base, 'index.html'), encoding='utf-8').read()
lib = set(re.findall(r'\{id:\d+,name:"([^"]+)"', t))
print('库内 name 数:', len(lib))
names = []
for i in range(1, 13):
    p = os.path.join(base, '新增批次-魔法少女-20261105', '分片', 'G%d.js' % i)
    for line in io.open(p, encoding='utf-8'):
        m = re.match(r'\{id:\d+,name:"([^"]+)"', line.strip())
        if m:
            names.append((i, m.group(1)))
print('草稿行数:', len(names))
dups = [(g, n) for g, n in names if n in lib]
print('与库内重复:', dups if dups else '无')
inner = [n for _, n in names]
print('草稿内部重复:', [n for n in set(inner) if inner.count(n) > 1] or '无')

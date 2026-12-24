import os, sys, json, subprocess, collections
ROOT = r'D:/zhumian/工作区/项目归档/美少女图鉴'
sys.path.insert(0, ROOT)
import server
IMG = os.path.join(ROOT, 'images')
TH = os.path.join(IMG, 'thumbs')

# 1. 确认碰撞改名已生效且幂等
assert not os.path.exists(os.path.join(IMG, '龙族', '4_1.jpeg'))
assert os.path.isfile(os.path.join(IMG, '龙族', '4_1b.jpeg'))
html_p = os.path.join(ROOT, 'index.html')
html = open(html_p, encoding='utf-8').read()
assert '龙族/4_1.jpeg' not in html and html.count('"龙族/4_1b.jpeg"') == 1

# 清理此前 bug 版 add_images 产生的 .jpeg 双点产物，重生成正常缩略图
stray = os.path.join(TH, '龙族', '4_1b..webp')
if os.path.exists(stray): os.remove(stray)
for f in ['4_1.webp', '4_1..webp']:
    p = os.path.join(TH, '龙族', f)
    if os.path.exists(p): os.remove(p)
subprocess.run([sys.executable, os.path.join(ROOT, 'add_images.py')], check=True, cwd=ROOT)
assert os.path.isfile(os.path.join(TH, '龙族', '4_1.webp'))
assert os.path.isfile(os.path.join(TH, '龙族', '4_1b.webp'))

# 2. 从 git HEAD 还原全部原始 525 个双点路径与字节数（含上一轮已删的），逐条记录处置结果
out = subprocess.check_output(['git', 'ls-files', '-z', 'images/thumbs'], cwd=ROOT).decode('utf-8').split('\x00')
tracked_dbl = [p for p in out if p.endswith('..webp')]
orig_dbl = {}
for rel_git in tracked_dbl:
    sz = int(subprocess.check_output(['git', 'cat-file', '-s', 'HEAD:' + rel_git], cwd=ROOT).decode().strip())
    # git path is relative to repo root: images/thumbs/...
    orig_dbl[rel_git[len('images/'):]] = sz
# 加上磁盘现存但未被 HEAD 跟踪的双点（如有）
for dp, _, fs in os.walk(TH):
    for fn in fs:
        if fn.endswith('..webp'):
            rel = os.path.relpath(os.path.join(dp, fn), IMG).replace(os.sep, '/')
            orig_dbl[rel] = os.path.getsize(os.path.join(dp, fn))
print('reconstructed original double-dot set:', len(orig_dbl))

to_del, keep_smaller, keep_missing = [], [], []
for rel, ds in sorted(orig_dbl.items()):
    dp = os.path.join(IMG, rel.replace('/', os.sep))
    np = dp[:-6] + '.webp'
    rel_n = os.path.relpath(np, IMG).replace(os.sep, '/')
    if os.path.isfile(np):
        ns = os.path.getsize(np)
        if ns >= ds:
            to_del.append((rel, rel_n, ds, ns))
        else:
            keep_smaller.append((rel, rel_n, ds, ns))
    else:
        keep_missing.append((rel, None, ds, 0))

lines = ['# 双点缩略图（`..webp`）清理清单', '',
         f'- 原始盘点总数：{len(orig_dbl)}',
         f'- 删除（同名正常版存在且体积 ≥ 双点版）：{len(to_del)}',
         f'- 保留（正常版体积 < 双点版）：{len(keep_smaller)}',
         f'- 保留（无同名正常版）：{len(keep_missing)}', '',
         '## 一、已删除清单（路径 + 原始字节）', '', '| 双点缩略图路径 | 同名正常版路径 | 双点字节 | 正常版字节 |', '| --- | --- | --- | --- |']
for r in to_del:
    lines.append(f'| `images/{r[0]}` | `images/{r[1]}` | {r[2]} | {r[3]} |')
lines += ['', '## 二、保留：正常版体积小于双点版', '', '| 双点路径 | 正常版路径 | 双点字节 | 正常版字节 |', '| --- | --- | --- | --- |']
for r in keep_smaller:
    lines.append(f'| `images/{r[0]}` | `images/{r[1]}` | {r[2]} | {r[3]} |')
lines += ['', '## 三、保留：同名正常版不存在', '', '| 双点路径 | 双点字节 |', '| --- | --- |']
for r in keep_missing:
    lines.append(f'| `images/{r[0]}` | {r[2]} |')
with open(os.path.join(ROOT, '台账', '双点缩略图清理清单.md'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines) + '\n')

for r in to_del:
    dp = os.path.join(IMG, r[0].replace('/', os.sep))
    if os.path.exists(dp): os.remove(dp)

# 3. 孤儿正常名缩略图
data = server.parse_default_data(html)
refs = set(r for c in data for r in c['images'])
ref_nongif = {r for r in refs if not r.lower().endswith('.gif')}
expected_normal = {'thumbs/' + os.path.splitext(r)[0] + '.webp' for r in ref_nongif}
normal_thumbs = {os.path.relpath(os.path.join(dp, fn), IMG).replace(os.sep, '/') for dp, _, fs in os.walk(TH) for fn in fs if fn.endswith('.webp') and not fn.endswith('..webp')}
orphan_thumbs = sorted(normal_thumbs - expected_normal)
orph_lines = ['# 孤儿正常名缩略图清理清单', '', '- 批次 B（P3）', f'- 删除数量：{len(orphan_thumbs)}', '', '## 完整路径清单', '']
for r in orphan_thumbs:
    orph_lines.append(f'- `images/{r}`')
with open(os.path.join(ROOT, '台账', '孤儿缩略图清理清单.md'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(orph_lines) + '\n')
for r in orphan_thumbs:
    os.remove(os.path.join(IMG, r.replace('/', os.sep)))

# 4. detail 重生成碰撞对并增量补齐
subprocess.run([sys.executable, os.path.join(ROOT, 'add_detail.py'), '--files', '龙族/4_1.jpg', '--force'], check=True, cwd=ROOT)
subprocess.run([sys.executable, os.path.join(ROOT, 'add_detail.py'), '--files', '龙族/4_1b.jpeg', '--force'], check=True, cwd=ROOT)
subprocess.run([sys.executable, os.path.join(ROOT, 'add_detail.py')], check=True, cwd=ROOT)

orig_after = {os.path.relpath(os.path.join(dp, f), IMG).replace(os.sep, '/') for dp, dns, fs in os.walk(IMG) if os.path.relpath(dp, IMG).split(os.sep)[0] not in ('thumbs', 'detail') for f in fs if f.lower().endswith(('.jpg', '.jpeg', '.webp', '.gif', '.png'))}
dbl_after = sum(1 for dp, _, fs in os.walk(TH) for fn in fs if fn.endswith('..webp'))
normal_after = {os.path.relpath(os.path.join(dp, fn), IMG).replace(os.sep, '/') for dp, _, fs in os.walk(TH) for fn in fs if fn.endswith('.webp') and not fn.endswith('..webp')}
total_thumbs = sum(1 for dp, _, fs in os.walk(TH) for fn in fs if fn.endswith('.webp'))
detail_files = sum(1 for dp, _, fs in os.walk(os.path.join(IMG, 'detail')) for f in fs if f.endswith('.webp'))
missing_detail = [r for r in ref_nongif if not os.path.isfile(os.path.join(IMG, 'detail', os.path.splitext(r)[0] + '.webp'))]

stats = {
    'orig_count_after_incl_underscore': len(orig_after), 'orig_count_after_excl_underscore': sum(1 for x in orig_after if not os.path.basename(x).startswith('_')),
    'dbl_orig': len(orig_dbl), 'dbl_deleted': len(to_del), 'dbl_keep_smaller': len(keep_smaller), 'dbl_keep_missing': len(keep_missing), 'dbl_after': dbl_after,
    'orph_thumb_deleted': len(orphan_thumbs), 'orph_normal_left': len(normal_after - expected_normal),
    'normal_thumb_count': len(normal_after), 'total_thumb_count': total_thumbs,
    'ref_nongif_unique': len(ref_nongif), 'missing_normal_thumb': len(expected_normal - normal_after),
    'detail_files': detail_files, 'missing_detail': len(missing_detail),
    'kept_smaller_list': keep_smaller, 'kept_missing_list': keep_missing,
    'tuolong_exists': '魔族/_托龙_20261127_190246.webp' in orig_after,
}
json.dump(stats, open(os.path.join(ROOT, '工具脚本', '一次性任务', 'opt20261224', 'p3_stats.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print(json.dumps({k: v for k, v in stats.items() if not k.endswith('_list')}, ensure_ascii=False, indent=2))
print('keep_smaller:', keep_smaller)
print('keep_missing:', keep_missing)

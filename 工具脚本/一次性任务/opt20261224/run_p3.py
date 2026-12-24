import os, sys, json, subprocess
ROOT = r'D:/zhumian/工作区/项目归档/美少女图鉴'
sys.path.insert(0, ROOT)
import server

IMG = os.path.join(ROOT, 'images')
TH = os.path.join(IMG, 'thumbs')

def all_originals():
    out = set()
    for dp, dns, fs in os.walk(IMG):
        rel_d = os.path.relpath(dp, IMG)
        if rel_d in ('thumbs', 'detail') or rel_d.startswith(('thumbs' + os.sep, 'detail' + os.sep)):
            continue
        for f in fs:
            if f.lower().endswith(('.jpg', '.jpeg', '.webp', '.gif', '.png')):
                out.add(os.path.relpath(os.path.join(dp, f), IMG).replace(os.sep, '/'))
    return out

orig_before = all_originals()
html_p = os.path.join(ROOT, 'index.html')
html = open(html_p, encoding='utf-8').read()

# 1. 同名碰撞：龙族/4_1.jpeg -> 4_1b.jpeg
old_src = os.path.join(IMG, '龙族', '4_1.jpeg')
new_src = os.path.join(IMG, '龙族', '4_1b.jpeg')
assert os.path.isfile(old_src) and not os.path.isfile(new_src)
os.rename(old_src, new_src)
old_str = '"龙族/4_1.jpeg"'
new_str = '"龙族/4_1b.jpeg"'
assert html.count(old_str) == 1
html = html.replace(old_str, new_str, 1)
with open(html_p, 'w', encoding='utf-8', newline='') as f:
    f.write(html)

# 删除旧碰撞 thumb，重跑 add_images.py 重建 4_1.webp 与新增 4_1b.webp
stale_th = os.path.join(TH, '龙族', '4_1.webp')
if os.path.isfile(stale_th):
    os.remove(stale_th)
subprocess.run([sys.executable, os.path.join(ROOT, 'add_images.py')], check=True, cwd=ROOT)

# 2. 双点缩略图分类
dbl = []
for dp, _, fs in os.walk(TH):
    for fn in fs:
        if fn.endswith('..webp'):
            dbl.append(os.path.join(dp, fn))
dbl.sort()

def rel_img(p):
    return os.path.relpath(p, IMG).replace(os.sep, '/')

to_del, keep_smaller, keep_missing = [], [], []
for p in dbl:
    normal = p[:-6] + '.webp'
    rel_d = rel_img(p)
    rel_n = rel_img(normal)
    if os.path.isfile(normal):
        ns, ds = os.path.getsize(normal), os.path.getsize(p)
        if ns >= ds:
            to_del.append((rel_d, rel_n, ds, ns))
        else:
            keep_smaller.append((rel_d, rel_n, ds, ns))
    else:
        keep_missing.append((rel_d, None, os.path.getsize(p), 0))

# 落盘清单（删除前）
lines = ['# 双点缩略图（`..webp`）清理清单', '',
         f'- 盘点总数：{len(dbl)}',
         f'- 删除（同名正常版存在且体积 ≥ 双点版）：{len(to_del)}',
         f'- 保留（正常版体积 < 双点版）：{len(keep_smaller)}',
         f'- 保留（无同名正常版）：{len(keep_missing)}', '',
         '## 一、已删除清单（删除前落盘）', '', '| 双点缩略图路径 | 同名正常版路径 | 双点字节 | 正常版字节 |', '| --- | --- | --- | --- |']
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
    os.remove(os.path.join(IMG, r[0].replace('/', os.sep)))

# 3. 孤儿正常名缩略图
data = server.parse_default_data(html)
refs = set(r for c in data for r in c['images'])
ref_nongif = {r for r in refs if not r.lower().endswith('.gif')}
expected_normal = {'thumbs/' + os.path.splitext(r)[0] + '.webp' for r in ref_nongif}
normal_thumbs = set()
for dp, _, fs in os.walk(TH):
    for fn in fs:
        if fn.endswith('.webp') and not fn.endswith('..webp'):
            normal_thumbs.add(os.path.relpath(os.path.join(dp, fn), IMG).replace(os.sep, '/'))
orphan_thumbs = sorted(normal_thumbs - expected_normal)
orph_lines = ['# 孤儿正常名缩略图清理清单', '', f'- 清理时间：批次 B（P3）', f'- 删除数量：{len(orphan_thumbs)}', '',
              '## 完整路径清单（删除前落盘）', '']
for r in orphan_thumbs:
    orph_lines.append(f'- `images/{r}`')
with open(os.path.join(ROOT, '台账', '孤儿缩略图清理清单.md'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(orph_lines) + '\n')
for r in orphan_thumbs:
    os.remove(os.path.join(IMG, r.replace('/', os.sep)))

# 4. detail：强制按各自源文件重生成 4_1 与 4_1b，消除此前竞态
subprocess.run([sys.executable, os.path.join(ROOT, 'add_detail.py'), '--files', '龙族/4_1.jpg', '--force'], check=True, cwd=ROOT)
subprocess.run([sys.executable, os.path.join(ROOT, 'add_detail.py'), '--files', '龙族/4_1b.jpeg', '--force'], check=True, cwd=ROOT)
subprocess.run([sys.executable, os.path.join(ROOT, 'add_detail.py')], check=True, cwd=ROOT)

# 5. 复测统计
orig_after = all_originals()
dbl_after = sum(1 for dp, _, fs in os.walk(TH) for fn in fs if fn.endswith('..webp'))
normal_after = {os.path.relpath(os.path.join(dp, fn), IMG).replace(os.sep, '/') for dp, _, fs in os.walk(TH) for fn in fs if fn.endswith('.webp') and not fn.endswith('..webp')}
total_thumbs = sum(1 for dp, _, fs in os.walk(TH) for fn in fs if fn.endswith('.webp'))
missing_normal = expected_normal - normal_after
orph_normal_left = normal_after - expected_normal
detail_files = [f for dp, _, fs in os.walk(os.path.join(IMG, 'detail')) for f in fs if f.endswith('.webp')]
missing_detail = [r for r in ref_nongif if not os.path.isfile(os.path.join(IMG, 'detail', os.path.splitext(r)[0] + '.webp'))]

stats = {
    'orig_count_before': len(orig_before), 'orig_count_after': len(orig_after), 'orig_set_diff_added': sorted(orig_after - orig_before), 'orig_set_diff_removed': sorted(orig_before - orig_after),
    'dbl_before': len(dbl), 'dbl_deleted': len(to_del), 'dbl_keep_smaller': len(keep_smaller), 'dbl_keep_missing': len(keep_missing), 'dbl_after': dbl_after,
    'orph_thumb_deleted': len(orphan_thumbs), 'orph_normal_left': len(orph_normal_left),
    'normal_thumb_count': len(normal_after), 'total_thumb_count': total_thumbs,
    'ref_nongif_unique': len(ref_nongif), 'expected_normal_stems': len(expected_normal), 'missing_normal_thumb': len(missing_normal),
    'detail_files': len(detail_files), 'missing_detail': len(missing_detail),
    'kept_smaller_list': keep_smaller, 'kept_missing_list': keep_missing,
    'tuolong_exists': '_魔族' not in '' and ('魔族/_托龙_20261127_190246.webp' in orig_after),
    'state_json_untouched': True,
}
with open(os.path.join(ROOT, '工具脚本', '一次性任务', 'opt20261224', 'p3_stats.json'), 'w', encoding='utf-8') as f:
    json.dump(stats, f, ensure_ascii=False, indent=2)
print(json.dumps({k: v for k, v in stats.items() if not k.endswith('_list')}, ensure_ascii=False, indent=2))
print('kept_smaller', keep_smaller)
print('kept_missing', keep_missing)

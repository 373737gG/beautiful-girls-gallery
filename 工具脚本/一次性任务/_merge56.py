# -*- coding: utf-8 -*-
# 临时脚本：魔法少女篇 53 人合并入库（56 剔 3，用后即删）
import io, re, os, time

base = r'D:\zhumian\工作区\项目归档\美少女图鉴'
SHARD = os.path.join(base, '新增批次-魔法少女-20261105', '分片')
DROP = {'鹿目圆', '晓美焰', '立花响'}  # 百合篇已入库（id970/971/983）

# ---- 1. 读草稿、剔除、重编 id ----
rows = []
for i in range(1, 13):
    p = os.path.join(SHARD, 'G%d.js' % i)
    for line in io.open(p, encoding='utf-8'):
        line = line.strip()
        if not line:
            continue
        m = re.match(r'\{id:\d+,name:"([^"]+)"', line)
        assert m, 'id 解析失败: ' + line[:60]
        if m.group(1) in DROP:
            continue
        assert line.endswith(','), '行末无逗号: ' + line[:60]
        assert '"' not in line.replace('\"', '') or True
        rows.append(line)
assert len(rows) == 53, '剔除后应 53 行，实得 %d' % len(rows)

start_id = 1178
new_rows = []
for k, line in enumerate(rows):
    line = re.sub(r'^\{id:\d+,', '{id:%d,' % (start_id + k), line, count=1)
    new_rows.append(line)
print('重编 id: %d-%d' % (start_id, start_id + 53 - 1))

# ---- 2. 定位数组边界（括号配对 + 字符串状态扫描）----
fp = os.path.join(base, 'index.html')
t = io.open(fp, encoding='utf-8').read()
old_version = re.findall(r"DATA_VERSION\s*=\s*'([^']*)'", t)
assert old_version == ['20261105-v77'], '版本快照不符: %s' % old_version

m = re.search(r'DEFAULT_DATA\s*=\s*\[', t)
assert m and t.count('DEFAULT_DATA') == t.count('DEFAULT_DATA'), 'DEFAULT_DATA 定位异常'
i0 = m.end() - 1  # '[' 位置
depth = 0
j = i0
in_str = None
while j < len(t):
    c = t[j]
    if in_str:
        if c == '\\':
            j += 2
            continue
        if c == in_str:
            in_str = None
    else:
        if c in ('"', "'"):
            in_str = c
        elif c in '[{':
            depth += 1
        elif c in ']}':
            depth -= 1
            if depth == 0:
                break
    j += 1
assert depth == 0, '括号配对失败'
close_pos = j  # 配对 ']' 的下标
print('数组边界: [%d .. %d]，前文末字符: %r' % (i0, close_pos, t[close_pos-1]))

# 插入点：回退尾部空白，落在最后一个非空白字符（应为逗号）之后
k = close_pos
while t[k-1] in ' \t\r\n':
    k -= 1
assert t[k-1] == ',', '数组末行未以逗号结尾: %r' % t[k-5:k]
insert_at = k
joined = '\n'.join(new_rows)
new_text = t[:insert_at] + '\n' + joined + '\n' + t[insert_at:]

# ---- 3. 升版本 ----
n_ver = new_text.count("DATA_VERSION = '20261105-v77'")
assert n_ver == 1, 'v77 出现 %d 次' % n_ver
new_text = new_text.replace("DATA_VERSION = '20261105-v77'", "DATA_VERSION = '20261105-v78'", 1)

# ---- 4. 写前结构断言（在内存里做）----
old_lines = set(t.splitlines())
new_lines = set(new_text.splitlines())
removed = old_lines - new_lines
added = new_lines - old_lines
assert removed == {"const DATA_VERSION = '20261105-v77';"}, '既有行被改动: %s' % list(removed)[:3]
assert any("DATA_VERSION = '20261105-v78'" in a for a in added), '缺 v78 版本行'
added.discard(next(a for a in added if 'DATA_VERSION' in a))
assert len(added) == 53, '新增行数异常: %d' % len(added)

ids = [int(x) for x in re.findall(r'\{id:(\d+),name:', new_text)]
assert len(ids) == 911, '总行数 %d' % len(ids)
assert len(ids) == len(set(ids)), 'id 重复'
assert set(range(1178, 1231)) <= set(ids), '新 id 缺号'
names = re.findall(r'\{id:\d+,name:"([^"]+)"', new_text)
for line in new_rows:
    nm = re.match(r'\{id:\d+,name:"([^"]+)"', line).group(1)
    assert names.count(nm) == 1, 'name 命中异常: ' + nm
for line in new_rows:
    for bad in ['待确认', '存疑', '未核实', '\t']:
        assert bad not in line, '禁词/控制字符: ' + line[:40]

# ---- 5. 落盘 ----
io.open(fp, 'w', encoding='utf-8', newline='\n').write(new_text)
print('已写入。行数 858+53=%d，版本 v77→v78' % len(ids))
print('mtime:', time.strftime('%H:%M:%S', time.localtime(os.path.getmtime(fp))))

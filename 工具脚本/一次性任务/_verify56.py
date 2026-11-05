# -*- coding: utf-8 -*-
# 临时脚本：合并后对盘核查（用后即删）
import io, re, os
base = r'D:\zhumian\工作区\项目归档\美少女图鉴'
t = io.open(os.path.join(base, 'index.html'), encoding='utf-8').read()
refs = re.findall(r'images:\[([^\]]*)\]', t)
missing, allf = [], []
for r in refs:
    for p in re.findall(r'"([^"]+)"', r):
        allf.append(p)
        if not os.path.exists(os.path.join(base, 'images', *p.split('/'))):
            missing.append(p)
print('全库引用:', len(allf), '| 缺失:', len(missing))
for x in missing[:10]:
    print(' MISSING', x)

# 孤儿检查（images/魔法少女）
refd = set(os.path.basename(p) for p in allf if p.startswith('魔法少女/'))
disk = set(os.listdir(os.path.join(base, 'images', '魔法少女')))
orphans = disk - refd
print('魔法少女目录: 引用', len(refd), '/ 磁盘', len(disk), '/ 孤儿', len(orphans))
for o in sorted(orphans):
    print(' ORPHAN', o)

# 新行抽查（含 birth）
for nm in ['樱木加奈', '越谷瞳', '柊舞缇娜', '加贺野爱', '美树沙耶香', '佐仓杏子',
           '雪城穗乃香', '月野兔', '来海绘里香', '咲良羽音', '明智安娜', '朝雾彩',
           '高町奈叶', '春风DoReMi', '小小兔', '藤原石榴']:
    m = re.search(r'\{id:(\d+),name:"' + nm + r'"[^}]*\}', t)
    assert m, nm + ' 未命中'
    b = re.search(r'birth:"(\d+-\d+)"', m.group(0))
    print(nm, 'id' + m.group(1), 'birth:' + b.group(1) if b else 'birth:-')

# -*- coding: utf-8 -*-
"""应用组C抽检确凿错修正（4处）。"""
import io
P = 'index.html'
s = io.open(P, encoding='utf-8').read()

import re
# 1) 363 千早爱音：月之森→羽丘女子学园
m = re.search(r'\{id:363,name:"千早爱音"[^{}]*', s)
assert m, '363 not found'
line = m.group(0)
assert '月之森' in line, '363 anchor missing 月之森'
new = line.replace('月之森女子学园', '羽丘女子学园')
assert new != line
s = s.replace(line, new, 1)

# 2) 1084 艾露艾露：性格 温和文静→活泼开朗（ja.wiki テンションが高く元気いっぱい）
m = re.search(r'\{id:1084,name:"艾露艾露"[^{}]*', s)
assert m, '1084 not found'
line = m.group(0)
assert '温和文静' in line
new = line.replace('温和文静', '活泼开朗、活力满满')
assert new != line
s = s.replace(line, new, 1)

# 3) 139 贞德Alter：type 龙之巫女→复仇者（Avenger，龙之魔女）
m = re.search(r'\{id:139,name:"贞德Alter",source:"FGO",type:"[^"]+"', s)
assert m, '139 not found'
seg = m.group(0)
assert '龙之巫女' in seg, '139 type unexpected: ' + seg
new = seg.replace('type:"龙之巫女"', 'type:"复仇者"')
s = s.replace(seg, new, 1)

# 4) 51 风笛：race 龙族→兽耳娘（官方种族瓦伊凡，库内琴柳同判例）
m = re.search(r'\{id:51,name:"风笛"[^{}]*', s)
assert m, '51 not found'
line = m.group(0)
assert 'race:"龙族"' in line
new = line.replace('race:"龙族"', 'race:"兽耳娘"')
assert new != line
s = s.replace(line, new, 1)

io.open(P, 'w', encoding='utf-8').write(s)
print('groupC fixes applied: 4')

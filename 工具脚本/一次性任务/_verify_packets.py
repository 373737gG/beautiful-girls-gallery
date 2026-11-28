# -*- coding: utf-8 -*-
"""生成 G/H 核查分包 + 无官方生日体系来源的存疑 birth 清单。只读。"""
import io, re, json, random, os
os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
s = io.open('index.html', encoding='utf-8').read()

def field(line, key):
    m = re.search(key + r':"((?:[^"\\]|\\.)*)"', line)
    return m.group(1) if m else ''

entries = []
for ln in s.splitlines():
    m = re.match(r'\s*\{id:(\d+),name:"', ln)
    if m:
        eid = int(m.group(1))
        mi = re.search(r'images:\[([^\]]*)\]', ln)
        imgs = [x.strip().strip('"') for x in (mi.group(1).split(',') if mi and mi.group(1).strip() else [])]
        entries.append({
            'id': eid, 'name': field(ln, 'name'), 'source': field(ln, 'source'),
            'type': field(ln, 'type'), 'cv': field(ln, 'cv'), 'race': field(ln, 'race'),
            'birth': field(ln, 'birth'), 'desc': field(ln, 'desc'), 'story': field(ln, 'story'),
            'tags': (re.search(r'tags:\[([^\]]*)\]', ln).group(1) if re.search(r'tags:\[([^\]]*)\]', ln) else ''),
            'imgN': len(imgs)})

print('total', len(entries))
pool_new = [e for e in entries if 1265 <= e['id'] <= 1355]
rng = random.Random(20261127)
old = [e for e in entries if e['id'] < 1265]
sample_old = rng.sample(old, 14)
g_sample = pool_new + sample_old
print('G sample:', len(g_sample), 'id range', min(e['id'] for e in g_sample), '-', max(e['id'] for e in g_sample))

h_ids = [501,520,581,583,1018,1019,1020,1044,1069,1089,1099,1105,1135,1287,1288,1291,1292,1293,1294,1319,1323,1324,1346]
h_sample = [e for e in entries if e['id'] in h_ids]
print('H sample:', len(h_sample))

births = [e for e in entries if e['birth']]
print('有birth总数:', len(births))
sus = []
for e in births:
    src = e['source']
    if any(k in src for k in ['原神','星穹','Fate/Grand Order','FGO','东方','鸣潮','绝区零','王者荣耀','英雄联盟','恋与深空','崩坏3','崩坏三','光遇','第五人格','明日方舟','赛马娘','蔚蓝档案','碧蓝航线','LoveLive','偶像大师','BanG','孤独摇滚','LL','赛尔号','原神']):
        sus.append(e)
print('命中需人工复核来源的birth条目:', len(sus))
for e in sus:
    print(' ', e['id'], e['name'], e['source'], e['birth'])

io.open('工具脚本/一次性任务/_verify_packets.json', 'w', encoding='utf-8').write(json.dumps({
    'g': g_sample,
    'h': h_sample,
    'suspect_births': [{'id': e['id'], 'name': e['name'], 'source': e['source'], 'birth': e['birth']} for e in sus]
}, ensure_ascii=False, indent=1))
print('saved _verify_packets.json')

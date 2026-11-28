# -*- coding: utf-8 -*-
"""用角色名反查所属作品"""
import json, urllib.request

def char_search(query, results=8):
    body = json.dumps({'filters': ['search', '=', query], 'fields': 'id,name,vns{id,title,developer.name,released,role}', 'results': results}).encode('utf-8')
    req = urllib.request.Request('https://api.vndb.org/kana/character', data=body, headers={'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

for name in ['綾香', '千影 泉', '真奈美', '桜舞う乙女のロンド']:
    print('===', name)
    try:
        d = char_search(name)
        for c in d.get('results', []):
            vns = ', '.join(f"{v['title']}({v['id']},{','.join(x['name'] for x in v.get('developer', [])) if 'developer' in v else ''},{v.get('role','')})" for v in c.get('vns', [])[:4])
            print('  ', c['name'], '|', vns[:180])
    except Exception as e:
        print('  ERR', e)

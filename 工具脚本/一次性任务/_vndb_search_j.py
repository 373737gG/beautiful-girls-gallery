# -*- coding: utf-8 -*-
"""组J作品批量定名"""
import json, urllib.request

def q(query, results=6):
    body = json.dumps({'filters': ['search', '=', query], 'fields': 'id,title,released,developers.name', 'results': results}).encode('utf-8')
    req = urllib.request.Request('https://api.vndb.org/kana/vn', data=body, headers={'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

queries = ['アイコトバ', 'アイコトバ Silver Snow', '出会って5分', 'Making Lovers',
           'ロンド', '愛のアリア', 'アリア', 'オーケストラ 恋', '演繹', '奏']
for query in queries:
    try:
        d = q(query)
        print('===', query, '=>', len(d.get('results', [])))
        for v in d.get('results', []):
            devs = ', '.join(x['name'] for x in v.get('developers', []))
            print('  ', v['id'], '|', v['title'], '|', devs, '|', v['released'])
    except Exception as e:
        print('===', query, 'ERR', e)

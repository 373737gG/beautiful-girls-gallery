# -*- coding: utf-8 -*-
# 明细查询 v2：低频稳节奏（2.8s 间隔），增量落盘，进度实时可见
import json, urllib.request, io, os, time

BASE = os.path.dirname(os.path.abspath(__file__))
Q1 = '''query ($id: Int) {
  Character(id: $id) {
    id name{full native} favourites gender age
    description(asHtml:false)
    image{large}
    media(perPage: 3) { edges {
      characterRole
      voiceActors(language: JAPANESE) { name { full } }
      node { type title{romaji english native} }
    } }
  }
}'''
Q_SEARCH = '''query ($search: String) {
  Page(perPage: 3) { characters(search: $search, sort: FAVOURITES_DESC) {
    id name{full native} favourites gender age
    image{large}
    voiceActors(language: JAPANESE) { name{full} }
    media(perPage: 2) { nodes { type title{romaji english native} } }
  } }
}'''

def gql(query, variables):
    for attempt in range(2):
        try:
            req = urllib.request.Request('https://graphql.anilist.co',
                data=json.dumps({'query': query, 'variables': variables}).encode(),
                headers={'Content-Type': 'application/json', 'User-Agent': 'Mozilla/5.0'})
            return json.load(urllib.request.urlopen(req, timeout=30))
        except Exception as e:
            print('  retry', attempt, e, flush=True)
            time.sleep(45)
    return None

enum = json.load(io.open(os.path.join(BASE, '_cand/anilist_alice_shiina.json'), encoding='utf-8'))
detail = {}
outp = os.path.join(BASE, '_cand', 'detail.json')

def save():
    json.dump(detail, io.open(outp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

def fetch_char(c, tag):
    if str(c['id']) in detail: return
    d = gql(Q1, {'id': c['id']})
    if d and d.get('data', {}).get('Character'):
        d = d['data']['Character']
        detail[str(c['id'])] = d
        edges = d.get('media', {}).get('edges', [])
        vas = [v['name']['full'] for e in edges for v in e.get('voiceActors', [])]
        va = '/'.join(vas[:2])
        med = edges[0]['node']['title']['romaji'] if edges else '?'
        print(f"{tag} {d['id']:>7} {d['name']['full']:<24} CV:{va[:26]:<26} {med[:34]}", flush=True)
    else:
        print(f"{tag} MISS {c['id']} {c['name']['full']}", flush=True)
    save()
    time.sleep(2.8)

def find(enum_key, full, media_kw=None):
    for c in enum[enum_key]:
        if c['name']['full'] != full: continue
        if media_kw:
            m = c['media']['nodes'][0] if c['media']['nodes'] else {}
            if media_kw not in json.dumps(m.get('title', {}), ensure_ascii=False): continue
        return c
    return None

alice_want = ['Alice Zuberg','Alice Nakiri','Alice Lendrott','Alice Carroll','Alice Kisaragi',
 'Alice Carteret','Arisu Mizuki','Alice Stardia','Alice Maresato','Alice Yotsuba','Alice Gehabich',
 'Alice L. Malvin','Alice Liddell','Alice Swayne','Alice Corner','Alice Wonderland',
 'Alicerette Draqul','Alice Kurobane','Alis Color','Alice Rondo','Alice Tendou']
for full in alice_want:
    c = find('Alice', full)
    if c: fetch_char(c, 'A')
    else: print('!! miss', full, flush=True)
for kw, mk in [('Alice', 'Pandora'), ('Alice', 'Fate')]:
    c = find('Alice', kw, mk)
    if c: fetch_char(c, 'A')
    else: print('!! miss', kw, mk, flush=True)

shiina_want = ['Mayuri Shiina','Hiyori Shiina','Eri Shiina','Kagari Shiina','Miyako Shiina',
 'Mafuyu Shiina','Minatsu Shiina','Tsumugi Shiina','Anzu Shiina','Yuya Shiina','Mitsuki Shiina',
 'Sakurako Shiina']
for full in shiina_want:
    kw = 'BanG Dream' if full == 'Taki Shiina' else None
    c = find('Shiina', full, kw)
    if c: fetch_char(c, 'S')
    else: print('!! miss S', full, flush=True)
c = find('Shiina', 'Taki Shiina')
if not c:  # 上一步 media 匹配歪了，直接全局找
    for cc in enum['Shiina']:
        if cc['name']['full'] == 'Taki Shiina': c = cc
if c: fetch_char(c, 'S')

for kw in ['Aerith Gainsborough', 'Alice NIKKE']:
    d = gql(Q_SEARCH, {'search': kw})
    if d:
        for ch in d['data']['Page']['characters']:
            if str(ch['id']) not in detail:
                detail[str(ch['id'])] = ch
                va = '/'.join(v['name']['full'] for v in ch.get('voiceActors', [])[:2])
                med = ch['media']['nodes'][0]['title']['romaji'] if ch['media']['nodes'] else '?'
                print(f"X {ch['id']:>7} {ch['name']['full']:<24} CV:{va[:26]:<26} {med[:34]}", flush=True)
        save()
    time.sleep(2.8)

print('DONE', len(detail), flush=True)

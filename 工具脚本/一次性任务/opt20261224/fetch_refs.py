import sys, os, re, json, urllib.request, urllib.parse, time
from concurrent.futures import ThreadPoolExecutor
from bs4 import BeautifulSoup
ROOT = r'D:/zhumian/工作区/项目归档/美少女图鉴'
sys.path.insert(0, ROOT)
import server
data = server.parse_default_data(open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read())
byid = {c['id']: c for c in data}
targets = [432,434,435,437,438,439,440,441,443,447,449,450,451,454,1004,1233,1234,1236,1237,1238,1239,1240,1241,1242,1243,1244,1245,1246,1248,1249,1250,1253,1254,1255,1257,1258,1259,1260,1261,1262,1263,1264]
cache_dir = os.path.join(ROOT, '工具脚本', '一次性任务', 'opt20261224', 'ref_cache')
os.makedirs(cache_dir, exist_ok=True)
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36'

def vndb_search(c):
    names = [c['name']]
    # try stripping middle dot suffix for VN search if name long? Keep main name only
    for q in names:
        try:
            payload = {'filters': ['search', '=', q], 'fields': 'id, name, original, aliases, description, vns.title, vns.role'}
            req = urllib.request.Request('https://api.vndb.org/kana/character', data=json.dumps(payload).encode(), headers={'Content-Type': 'application/json'})
            r = json.loads(urllib.request.urlopen(req, timeout=25).read())
            return r.get('results', [])
        except Exception as e:
            return [{'error': str(e)}]
    return []

def moegirl_get(title):
    url = 'https://zh.moegirl.org.cn/' + urllib.parse.quote(title)
    try:
        req = urllib.request.Request(url, headers={'User-Agent': UA})
        raw = urllib.request.urlopen(req, timeout=25).read().decode('utf-8', 'ignore')
        soup = BeautifulSoup(raw, 'html.parser')
        pg_title = soup.title.get_text() if soup.title else ''
        box = soup.select_one('.mw-parser-output') or soup.select_one('#mw-content-text')
        if not box:
            return {'url': url, 'title': pg_title, 'text': ''}
        for tag in box.select('script, style, .navbox, .mw-editsection, .toc, .ambox'):
            tag.decompose()
        text = box.get_text('\n', strip=True)
        # 声优行
        infobox = ''
        ib = soup.select_one('.infobox') or box.select_one('table.wikitable')
        if ib:
            infobox = ib.get_text(' | ', strip=True)[:1500]
        return {'url': url, 'title': pg_title, 'text': text[:16000], 'infobox': infobox}
    except Exception as e:
        return {'url': url, 'title': '', 'text': '', 'error': str(e)}

def work(cid):
    c = byid[cid]
    v = vndb_search(c)
    m = moegirl_get(c['name'])
    # if moegirl page is disambiguation (消歧义) or nonexistent, try name(source) or name（source）
    out = {'id': cid, 'name': c['name'], 'source': c['source'], 'vndb': v, 'moegirl': m}
    if ('消歧义' in m.get('title', '') or '没有匹配' in m.get('text', '') or '暂无' in m.get('title', '') or len(m.get('text', '')) < 300 or c['name'] not in m.get('text', '')):
        for cand in [f"{c['name']}({c['source']})", f"{c['name']}（{c['source']}）"]:
            m2 = moegirl_get(cand)
            if len(m2.get('text', '')) > len(m.get('text', '')):
                m = m2; out['moegirl_alt'] = m; break
    json.dump(out, open(os.path.join(cache_dir, f'{cid}.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    return (cid, c['name'], len(v) if v and 'error' not in v[0] else str(v)[:50], m.get('title', ''), len(m.get('text', '')), m.get('url'))

with ThreadPoolExecutor(max_workers=4) as ex:
    for r in ex.map(work, targets):
        print(r, flush=True)

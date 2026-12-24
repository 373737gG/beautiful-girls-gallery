# -*- coding: utf-8 -*-
"""批次 D：抓取萌百正文（正文位于 MOE_SKIN_TEMPLATE_BODYCONTENT template 内，需按原文切片解析）。"""
import os, sys, json, time, re, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor
from bs4 import BeautifulSoup

ROOT = r'D:\zhumian\工作区\项目归档\美少女图鉴'
sys.path.insert(0, ROOT)
import server

DATA = server.parse_default_data(open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read())
BYID = {c['id']: c for c in DATA}
IDS = [432,434,435,437,438,439,440,441,443,447,449,450,451,454,1004,
       1233,1234,1236,1237,1238,1239,1240,1241,1242,1243,1244,1245,1246,
       1248,1249,1250,1253,1254,1255,1257,1258,1259,1260,1261,1262,1263,1264]
OUT_DIR = os.path.join(ROOT, '工具脚本', '一次性任务', 'opt20261224', 'mg_cache')
os.makedirs(OUT_DIR, exist_ok=True)

ALT_TITLES = {
    432: ['古桥文乃'],
    435: ['天羽美羽', '天羽美羽(纯白交响曲)'],
    437: ['椎名真昼'],
    438: ['樱庭晴海', '三坪房间的侵略者！？:樱庭晴海', '樱庭晴海(三坪房间的侵略者)'],
    439: ['雨月忍', '雨月忍(午夜的倾心旋律)'],
    447: ['星野静流', '静流(公主连结)', '静流'],
    451: ['卑弥呼(愚者信长)', '卑弥呼'],
    1004: ['叶曦(呼唤少女)', '叶曦'],
    1234: ['爱丽丝(死神少爷与黑女仆)', '爱丽丝·伦德罗特'],
    1238: ['爱丽丝(Fate/EXTRA)', '爱丽丝(Fate)', '爱丽丝(型月)', '爱丽丝'],
    1239: ['瑞城爱丽丝', '瑞城ありす'],
    1240: ['爱丽丝·布兰奇', '爱丽丝·布兰奇(异国迷路的克罗瓦泽)'],
    1241: ['爱丽丝·斯塔尔吉亚', '爱丽丝·斯特拉吉亚'],
    1242: ['希里爱丽丝', '希里·爱丽丝'],
    1244: ['爱丽丝·盖哈比奇', '爱丽丝(爆丸)'],
    1245: ['爱丽丝·L·马尔维恩', '爱丽丝·马尔维恩'],
    1246: ['爱丽丝·利德尔', '爱丽丝·利德尔(心之国的爱丽丝)'],
    1248: ['爱丽丝·汪德兰', '爱丽丝(虽然等级只有1级但是靠固有技能成为最强)'],
    1249: ['爱丽丝蕾特·德拉库尔', '爱丽丝雷特·德拉库尔'],
    1253: ['椎名日和'],
    1254: ['椎名枝里', '枝里'],
    1257: ['椎名京'],
    1259: ['椎名深夏'],
    1260: ['椎名紬', '椎名䌷'],
    1261: ['椎名杏子'],
    1262: ['椎名由夜'],
    1263: ['椎名观月'],
    1264: ['椎名樱子', '椎名樱子(魔法老师)'],
}

def get_html(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.geturl(), r.read().decode('utf-8', 'ignore')

def parse_page(raw, final_url):
    idx = raw.find('id="mw-content-text"')
    if idx < 0:
        return None
    start = raw.rfind('<div', 0, idx)
    end = raw.find('id="mw-data-after-content"', idx)
    if end < 0:
        end = raw.find('<footer', idx)
    if end < 0:
        end = idx + 200000
    frag = BeautifulSoup(raw[max(0, start):end], 'html.parser')
    box = frag.select_one('.mw-parser-output')
    if not box:
        return None
    ib = box.select_one('table.infobox') or box.select_one('.moe-infobox') or box.select_one('table.wikitable')
    infobox = ib.get_text(' | ', strip=True)[:1200] if ib else ''
    for tag in box.select('script, style, .navbox, .mw-editsection, .toc, .ambox, .printfooter, #catlinks'):
        tag.decompose()
    text = box.get_text('\n', strip=True)
    text = re.sub(r'\n{3,}', '\n\n', text)
    m = re.search(r'<title>(.*?)</title>', raw, re.S)
    pg_title = m.group(1).strip() if m else ''
    return {'pg_title': pg_title, 'url': final_url, 'text': text[:18000], 'infobox': infobox}

def search_moegirl(q):
    url = 'https://zh.moegirl.org.cn/index.php?search=' + urllib.parse.quote(q) + '&title=Special:%E6%90%9C%E7%B4%A2&fulltext=1'
    final, raw = get_html(url)
    s = raw.find('id="mw-content-text"')
    if s < 0:
        return []
    frag = BeautifulSoup(raw[max(0, s-100):s+90000], 'html.parser')
    links = []
    for a in frag.select('.mw-search-result-heading a, .mw-search-results a'):
        href = a.get('href', '')
        t = a.get_text(strip=True)
        if href.startswith('/wiki/') or href.startswith('/'):
            full = urllib.parse.urljoin('https://zh.moegirl.org.cn', href)
        else:
            full = href
        if full.startswith('http') and t and (t, full) not in links:
            links.append((t, full))
    return links[:4]

def work(cid):
    c = BYID[cid]
    cand = []
    for t in [c['name']] + ALT_TITLES.get(cid, []):
        if t not in cand:
            cand.append(t)
    tried = []
    best = None
    for t in cand:
        url = 'https://zh.moegirl.org.cn/' + urllib.parse.quote(t)
        tried.append(t)
        try:
            final, raw = get_html(url)
            res = parse_page(raw, final)
        except Exception as e:
            res = {'error': str(e), 'text': '', 'url': url, 'pg_title': ''}
        time.sleep(0.25)
        if res and len(res.get('text', '')) > 250 and '其他含义' not in res['text'][:250] and '消歧义' not in res['text'][:200]:
            best = res
            break
        if res and len(res.get('text', '')) > len((best or {}).get('text', '')):
            best = res
    # 若候选全部 404 或过短，尝试萌百搜索页
    if not best or len(best.get('text', '')) < 250 or '其他含义' in best.get('text', '')[:250]:
        try:
            sr = search_moegirl(f'{c["name"]} {c["source"][:4]}')
            if not sr:
                sr = search_moegirl(c['name'])
            for t, u in sr[:3]:
                try:
                    final, raw = get_html(u)
                    res = parse_page(raw, final)
                    time.sleep(0.25)
                    if res and len(res.get('text', '')) > 250 and '消歧义' not in res['text'][:200]:
                        best = res
                        break
                except Exception:
                    pass
        except Exception as e:
            pass
    out = {'id': cid, 'name': c['name'], 'source': c['source'], 'desc': c['desc'], 'best': best, 'tried': tried}
    with open(os.path.join(OUT_DIR, f'{cid}.json'), 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    b = best or {}
    flag = 'DISAMB?' if ('其他含义' in (b.get('text') or '')[:250] or '消歧义' in (b.get('text') or '')[:200]) else ''
    return f"{cid} {c['name']} | len={len(b.get('text') or '')} | pg={b.get('pg_title','')[:28]} {flag} | url={b.get('url','')}"

if __name__ == '__main__':
    with ThreadPoolExecutor(max_workers=3) as ex:
        for line in ex.map(work, IDS):
            print(line, flush=True)

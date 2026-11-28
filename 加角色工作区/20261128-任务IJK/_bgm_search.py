# -*- coding: utf-8 -*-
import urllib.request, re, time
def log(*a): print(*a, flush=True)
op = urllib.request.build_opener(urllib.request.ProxyHandler({}))
op.addheaders = [("User-Agent","Mozilla/5.0 (Windows NT 10.0; Win64; x64)")]
def get(url):
    for a in range(3):
        try: return op.open(url, timeout=40).read().decode("utf-8", errors="replace")
        except Exception as e: log("retry", a, type(e).__name__); time.sleep(2)
    return None
h = get("https://bangumi.tv/character/12383")
if h:
    imgs = re.findall(r'(https://lain\.bgm\.tv/pic/crt/[a-z0-9]+\.jpg)', h)
    log("kana imgs:", list(dict.fromkeys(imgs))[:5])
    m = re.search(r'鈴鹿', h)
    log("鈴鹿 mention:", bool(m))
# 搜 FD subject 角色页：鬼ごっこ FD subject id?
h2 = get("https://bangumi.tv/subject/58563/characters")
log("subject58563:", "characters" if h2 and "八卦" not in h2 else (len(h2) if h2 else None))

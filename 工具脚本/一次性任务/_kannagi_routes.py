# -*- coding: utf-8 -*-
"""提取已确认攻略页的路线名 + 猜测剩余slug"""
import re, urllib.request

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(req, timeout=25).read().decode("utf-8", errors="replace")

pages = [
    ("https://kannagi35.com/x/sakura-mau-otome-no-rondo-walkthrough", "桜舞う乙女のロンド"),
    ("https://kannagi35.com/x/otome-ga-kanaderu-koi-no-aria-walkthrough", "アリア"),
    ("https://kannagi35.com/x/otome-ga-kanaderu-koi-no-aria-kimi-ni-sasageru-encore-walkthrough", "アリアFD"),
    ("https://kannagi35.com/x/kin-iro-loveriche-walkthrough", "金色ラブリッチェ"),
    ("https://kannagi35.com/x/kin-iro-loveriche-golden-time-walkthrough", "金色GT"),
    ("https://kannagi35.com/x/making-lovers-walkthrough", "MakingLovers"),
    ("https://kannagi35.com/x/aikotoba-silver-snow-sister-walkthrough", "AikotobaSSS"),
]
for url, label in pages:
    try:
        h = get(url)
        # 路线顺序段：找含「END」的行
        text = re.sub(r'<script.*?</script>', '', h, flags=re.S)
        text = re.sub(r'<[^>]+>', '\n', text)
        lines = [l.strip() for l in text.splitlines() if l.strip()]
        endline = [l for l in lines if ('END' in l or 'エンド' in l) and len(l) < 60]
        print(f"=== {label}: END相关行 {len(endline)} 条")
        for l in endline[:18]:
            print("   ", l)
    except Exception as e:
        print(f"=== {label} ERR {e}")

print()
print("### 猜测缺失slug ###")
candidates = [
    "deatte-5-bun-wa-ore-no-mono-walkthrough",
    "deatte-5fun-wa-ore-no-mono-walkthrough",
    "aikotoba-azarashi-walkthrough",
    "aikotoba1-walkthrough",
]
for slug in candidates:
    url = f"https://kannagi35.com/x/{slug}"
    try:
        get(url)
        print("200", url)
    except Exception as e:
        print("ERR", url, e)

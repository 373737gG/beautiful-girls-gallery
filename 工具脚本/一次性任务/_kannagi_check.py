# -*- coding: utf-8 -*-
"""批量验证 kannagi35 攻略页存在性与路线名"""
import re, urllib.request

slugs = [
    ("sakura-mau-otome-no-rondo-walkthrough", "桜舞う乙女のロンド"),
    ("otome-ga-kanaderu-koi-no-aria-walkthrough", "乙女が奏でる恋のアリア"),
    ("otome-ga-kanaderu-koi-no-aria-kimi-ni-sasageru-encore-walkthrough", "アリア エンコードFD"),
    ("kin-iro-loveriche-walkthrough", "Kin'iro Loveriche"),
    ("kin-iro-loveriche-golden-time-walkthrough", "Kin'iro GT FD"),
    ("deatte-5-bun-wa-ore-no-mono-jikan-teishi-to-fukahi-na-unmei-walkthrough", "出会って5分"),
    ("making-lovers-walkthrough", "Making*Lovers"),
    ("aikotoba-walkthrough", "Aikotoba"),
    ("aikotoba-silver-snow-sister-walkthrough", "Aikotoba SSS"),
    ("tsui-no-stella-walkthrough", "終のステラ(对照)"),
]
for slug, label in slugs:
    url = f"https://kannagi35.com/x/{slug}"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        h = urllib.request.urlopen(req, timeout=25).read().decode("utf-8", errors="replace")
        title = re.search(r"<title>([^<]+)</title>", h)
        print(f"200 {label} | {url}")
        # 抓路线名（END 字样与「─」分隔的路线段）
        routes = re.findall(r'(END|エンド|ルート|ルート順)', h)
        print("    title:", (title.group(1)[:80] if title else "?"), "| 含END/ルート标记数:", len(routes))
    except Exception as e:
        print(f"ERR {label} | {url} | {e}")

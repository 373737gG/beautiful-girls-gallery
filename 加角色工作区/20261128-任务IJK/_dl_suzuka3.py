# -*- coding: utf-8 -*-
import urllib.request, re, io, time
from PIL import Image
def log(*a): print(*a, flush=True)
op = urllib.request.build_opener(urllib.request.ProxyHandler({}))
op.addheaders = [("User-Agent","Mozilla/5.0")]
h = None
for a in range(5):
    try:
        h = op.open("https://www.hikarinagi.org/characters/1735?work=galgame:122", timeout=90).read().decode("utf-8", errors="replace")
        break
    except Exception as e:
        log("retry", a, type(e).__name__); time.sleep(3)
open("_hikari_1735.html", "w", encoding="utf-8").write(h)
urls = re.findall(r'(?:https?://[^"\'\s\\]+)?/?[^"\'\s\\]*(?:ipx|yurari|images)[^"\'\s\\]*\.(?:webp|jpg|png)[^"\'\s\\]*', h)
log("raw url hits:", list(dict.fromkeys(urls))[:20])
# 找 aria-label=鈴鹿 的 img
for m in re.finditer(r'aria-label="鈴鹿".{0,2000}?src="([^"]+)"', h, re.S):
    log("suzuka img:", m.group(1))

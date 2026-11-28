# -*- coding: utf-8 -*-
import urllib.request, re, io, time
from PIL import Image
def log(*a): print(*a, flush=True)
op = urllib.request.build_opener(urllib.request.ProxyHandler({}))
op.addheaders = [("User-Agent","Mozilla/5.0")]
h = None
for a in range(4):
    try:
        h = op.open("https://www.hikarinagi.org/works/galgame:122", timeout=90).read().decode("utf-8", errors="replace")
        break
    except Exception as e:
        log("retry", a, type(e).__name__); time.sleep(3)
open("_hikari_work122.html", "w", encoding="utf-8").write(h)
i = h.find("characters/1735")
while i > 0:
    seg = h[max(0,i-800):i+400]
    urls = re.findall(r'https://imagesp\.yurari\.moe/images/[\w-]+\.webp', seg)
    if urls:
        log("found near 1735:", list(dict.fromkeys(urls)))
    i = h.find("characters/1735", i+1)

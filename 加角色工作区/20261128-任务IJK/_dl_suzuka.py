# -*- coding: utf-8 -*-
import urllib.request, re, io, sys
from PIL import Image
def log(*a): print(*a, flush=True)
op = urllib.request.build_opener(urllib.request.ProxyHandler({}))
op.addheaders = [("User-Agent","Mozilla/5.0")]
h = op.open("https://www.hikarinagi.org/characters/1735?work=galgame:122", timeout=60).read().decode("utf-8", errors="replace")
log("page", len(h))
imgs = re.findall(r'(https?://[^"\']+\.(?:jpg|png|webp))', h)
log("imgs:", imgs[:6])
raw = op.open(imgs[0], timeout=60).read()
open("_suzuka_fd_raw.webp", "wb").write(raw)
im = Image.open(io.BytesIO(raw)); im.load()
log("img size", im.size)

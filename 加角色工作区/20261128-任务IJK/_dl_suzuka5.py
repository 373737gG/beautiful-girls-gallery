# -*- coding: utf-8 -*-
import urllib.request, io
from PIL import Image
def log(*a): print(*a, flush=True)
op = urllib.request.build_opener(urllib.request.ProxyHandler({}))
op.addheaders = [("User-Agent","Mozilla/5.0")]
for u in ["https://imagesp.yurari.moe/images/e935c654-439b-4e4d-85fc-94e1b1c3201b.webp"]:
    for a in range(3):
        try:
            raw = op.open(u, timeout=60).read()
            open("_suzuka_cand.webp", "wb").write(raw)
            im = Image.open(io.BytesIO(raw)); im.load()
            log("ok", im.size)
            break
        except Exception as e:
            log("retry", a, e)

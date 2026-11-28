# -*- coding: utf-8 -*-
import urllib.request, re, io
from PIL import Image
def log(*a): print(*a, flush=True)
op = urllib.request.build_opener(urllib.request.ProxyHandler({}))
op.addheaders = [("User-Agent","Mozilla/5.0")]
h = op.open("https://www.hikarinagi.org/characters/1735?work=galgame:122", timeout=60).read().decode("utf-8", errors="replace")
imgs = re.findall(r'(https?://[^"\']+\.(?:jpg|png|webp))', h)
uniq = list(dict.fromkeys(imgs))
log("all imgs:", uniq)
tiles = []
for i, u in enumerate(uniq[:8]):
    try:
        raw = op.open(u, timeout=60).read()
        im = Image.open(io.BytesIO(raw)).convert("RGB"); im.load()
        im.thumbnail((220, 320), Image.LANCZOS)
        tiles.append((i, u, im))
        log(i, im.size, u)
    except Exception as e:
        log(i, "ERR", u, e)
if tiles:
    from PIL import ImageDraw, ImageFont
    W = sum(t[2].width + 10 for t in tiles)
    H = max(t[2].height for t in tiles) + 24
    sheet = Image.new("RGB", (W, H), (255,255,255))
    d = ImageDraw.Draw(sheet)
    try: f = ImageFont.truetype(r"C:/Windows/Fonts/msyh.ttc", 14)
    except Exception: f = ImageFont.load_default()
    x = 0
    for i, u, im in tiles:
        sheet.paste(im, (x, 22)); d.text((x, 2), f"#{i}", fill=(0,0,0), font=f); x += im.width + 10
    sheet.save("_suzuka_candidates.jpg", quality=90)
    log("saved _suzuka_candidates.jpg")

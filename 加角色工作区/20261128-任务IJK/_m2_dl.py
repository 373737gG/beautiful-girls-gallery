# -*- coding: utf-8 -*-
"""M-2 备料第7步：下载38张立绘→批次夹，并生成目检拼图（含标签）"""
import json, io, os, re, urllib.request, time
from PIL import Image, ImageDraw, ImageFont

ROOT = r"D:\zhumian\工作区\项目归档\美少女图鉴\加角色工作区\20261128-任务IJK"
info = json.load(io.open(os.path.join(ROOT, "_m2_charinfo.json"), encoding="utf-8"))

CN = {
 "c90692": ("水神莲", "B10"), "c90691": ("梅丽莎", "B10"), "c90689": ("所长", "B10"),
 "c10746": ("天ヶ瀬優希", "B10"), "c10748": ("犬吠埼绫", "B10"), "c10749": ("月冈三朝", "B10"),
 "c112138": ("塞拉", "B10"), "c169568": ("苍樱沙耶", "B10"),
 "c161702": ("夜乃樱", "B10"), "c161703": ("海漫华淡", "B10"), "c161704": ("索菲亚·兰卡斯特", "B10"), "c161705": ("崩月水仙", "B10"),
 "c30653": ("神宫蓝咲", "B10"), "c30654": ("神宫实乃璃", "B10"), "c30652": ("神宫巴", "B10"), "c30650": ("喜多境子", "B10"),
 "c146472": ("红绪祀", "B11"), "c17620": ("加贺美海利尔", "B11"), "c17621": ("加贺美光辉", "B11"),
 "c17686": ("龙胆燕", "B11"), "c17470": ("鹰仓杏铃", "B11"), "c17685": ("结桥泉", "B11"),
 "c20133": ("仓木铃菜", "B11"), "c20138": ("仓木由利子", "B11"),
 "c133160": ("近江希未", "B11"), "c133161": ("八乙女凉花", "B11"), "c133162": ("衣川美卯", "B11"),
 "c133163": ("寿珠祈", "B11"), "c133164": ("冈井蒲公英", "B11"),
 "c66911": ("藤宫凛音", "B11"), "c66909": ("恋祝星七", "B11"), "c66910": ("古坂未依", "B11"), "c66908": ("樱井诗央", "B11"),
 "c72522": ("光井琉璃", "B11"), "c72524": ("山吹诺亚", "B11"), "c72526": ("柊白亚", "B11"),
 "c72527": ("东云梓", "B11"), "c72523": ("黑濑樱良", "B11"),
}

def log(*a): print(*a, flush=True)
proxy = urllib.request.ProxyHandler({})
op = urllib.request.build_opener(proxy)
op.addheaders = [("User-Agent", "Mozilla/5.0")]

for grp in ["B10", "B11"]:
    d = os.path.join(ROOT, f"_m2_{grp}_imgs")
    os.makedirs(d, exist_ok=True)
    for cid, ch in info[grp].items():
        cn = CN.get(cid, (cid, grp))[0]
        url = ch.get("img")
        if not url:
            log("SKIP", cid, cn, "无图"); continue
        out = os.path.join(d, f"{cn}_1.jpg")
        if os.path.exists(out):
            log("keep", cn); continue
        try:
            raw = op.open(url, timeout=45).read()
            im = Image.open(io.BytesIO(raw)); im.load()
            if im.mode in ("RGBA", "LA", "PA"):
                bg = Image.new("RGB", im.size, (255, 255, 255))
                bg.paste(im, mask=im.split()[-1]); im = bg
            elif im.mode != "RGB":
                im = im.convert("RGB")
            if im.width > 1600:
                im = im.resize((1600, int(im.height * 1600 / im.width)), Image.LANCZOS)
            im.save(out, "JPEG", quality=92)
            log("OK", grp, cn, im.size)
        except Exception as e:
            log("FAIL", cn, e)
        time.sleep(0.2)

# 拼目检图
try: FONT = ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", 15)
except Exception: FONT = ImageFont.load_default()
for grp in ["B10", "B11"]:
    d = os.path.join(ROOT, f"_m2_{grp}_imgs")
    files = sorted(f for f in os.listdir(d) if f.endswith(".jpg"))
    tiles = []
    for fn in files:
        im = Image.open(os.path.join(d, fn)).convert("RGB")
        im.thumbnail((240, 340), Image.LANCZOS)
        tiles.append((fn[:-6], im))
    if not tiles: continue
    N = 5
    cw = max(t[1].width for t in tiles) + 8; chh = max(t[1].height for t in tiles) + 26
    rows = (len(tiles) + N - 1) // N
    sheet = Image.new("RGB", (cw * N, chh * rows), (250, 250, 250))
    dr = ImageDraw.Draw(sheet)
    for i, (name, im) in enumerate(tiles):
        x = (i % N) * cw; y = (i // N) * chh
        dr.text((x + 2, y + 2), name, fill=(0, 0, 0), font=FONT)
        sheet.paste(im, (x, y + 24))
    out = os.path.join(ROOT, f"_拼图目检_m2_{grp}.jpg")
    sheet.save(out, quality=88)
    log("saved", out, sheet.size)

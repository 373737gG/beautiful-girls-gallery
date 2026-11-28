# -*- coding: utf-8 -*-
import urllib.request, json
def log(*a): print(*a, flush=True)
op = urllib.request.build_opener(urllib.request.ProxyHandler({}))
op.addheaders = [("User-Agent","Mozilla/5.0")]
# CDX 查询 alcotsoft 官网 onigokko 相关快照
for pat in ["alcotsoft.co.jp/*onigokko*", "alcotsoft.co.jp/products/*"]:
    url = "http://web.archive.org/cdx/search/cdx?url=" + pat + "&output=json&limit=40&collapse=urlkey&filter=statuscode:200"
    try:
        raw = op.open(url, timeout=60).read().decode()
        rows = json.loads(raw)
        log("==", pat, len(rows)-1 if rows else 0)
        for r in rows[1:40]:
            log(" ", r[1], r[2][:110])
    except Exception as e:
        log("ERR", pat, e)

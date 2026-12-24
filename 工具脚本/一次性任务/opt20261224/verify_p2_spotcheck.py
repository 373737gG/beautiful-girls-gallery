# -*- coding: utf-8 -*-
"""P2 验收：抽查 5 条新增 story 与实时抓取的来源页面内容一致性。"""
import json, os, re, sys, urllib.request
from bs4 import BeautifulSoup

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from batch_d_payload import STORIES, STORY_SOURCES

ROOT = r"D:\zhumian\工作区\项目归档\美少女图鉴"
PROXY = "http://127.0.0.1:57621"

CASES = [
    (432, ["古桥文乃", "85", "离家出走", "唯我", "武元", "天文"], ["母亲", "做饭"]),
    (441, ["琴寄文乃", "仁浦", "NLNS", "狙击手", "巡逻"], ["防人"]),
    (449, ["蕾斯蒂亚", "神人", "戒指", "莲·阿修贝尔", "精灵剑舞祭", "精灵王"], ["劳伦弗洛斯特", "巴哈姆特"]),
    (1238, ["爱丽丝", "英国", "Mooncell", "童谣", "白野"], ["Last Encore"]),
    (1255, ["椎名立希", "CRYCHIC", "鼓手", "祥子", "灯"], ["MyGO"]),
]


def fetch(url):
    last = None
    for use_proxy in (False, True):
        try:
            handlers = []
            if use_proxy:
                handlers.append(urllib.request.ProxyHandler({"http": PROXY, "https": PROXY}))
            opener = urllib.request.build_opener(*handlers)
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with opener.open(req, timeout=25) as r:
                raw = r.read().decode("utf-8", "ignore")
                return r.status, raw
        except Exception as e:
            last = str(e)
    return 0, last or ""


def extract_text(raw):
    idx = raw.find('id="mw-content-text"')
    if idx != -1:
        start = raw.rfind("<div", 0, idx)
        end = raw.find('id="mw-data-after-content"', idx)
        if end == -1:
            end = raw.find("<footer", idx)
        if end == -1:
            end = idx + 200000
        frag = raw[max(0, start):end]
    else:
        frag = raw
    soup = BeautifulSoup(frag, "html.parser")
    node = soup.select_one(".mw-parser-output") or soup.body or soup
    for t in node.select("script, style, .navbox, .mw-editsection, .toc, .ambox"):
        t.decompose()
    return node.get_text("\n", strip=True)


def norm(s):
    return re.sub(r"\s+", "", s)


results = []
for cid, keys, soft in CASES:
    url = STORY_SOURCES[cid][0]
    status, raw = fetch(url)
    text = extract_text(raw) if status == 200 else ""
    ntext = norm(text)
    hit = [k for k in keys if norm(k) in ntext]
    miss = [k for k in keys if norm(k) not in ntext]
    shit = [k for k in soft if norm(k) in ntext]
    ok = status == 200 and len(miss) <= 1 and len(hit) >= 4
    results.append({
        "id": cid,
        "url": url,
        "http_status": status,
        "source_chars": len(text),
        "required_keys": keys,
        "hit_keys": hit,
        "miss_keys": miss,
        "extra_hit_keys": shit,
        "pass": ok,
    })
    print(json.dumps(results[-1], ensure_ascii=False))

out = {
    "checked": len(results),
    "passed": sum(1 for r in results if r["pass"]),
    "all_pass": all(r["pass"] for r in results),
    "method": "实时 HTTP 抓取来源页（短 UA，直连失败回退代理 127.0.0.1:57621），解析 mw-parser-output 正文并核对 story 关键情节词命中情况",
    "items": results,
}
with open(os.path.join(ROOT, "工具脚本/一次性任务/opt20261224/verify_p2_spotcheck.json"), "w", encoding="utf-8", newline="\n") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
print("SUMMARY", out["passed"], "/", out["checked"])

# -*- coding: utf-8 -*-
"""批次 G：P6 工程验证、结构完整性、红线 diff、体验改后测量（与改前同口径）。"""
import collections, json, os, re, statistics, subprocess, sys, time, urllib.request
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = r"D:\zhumian\工作区\项目归档\美少女图鉴"
WORK = os.path.join(ROOT, "工具脚本/一次性任务/opt20261224")
SHOT = os.path.join(ROOT, "规则手册/优化截图")
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
BASE = "http://127.0.0.1:8899/index.html"
os.chdir(ROOT)
sys.path.insert(0, ROOT)
import server  # noqa: E402

R = {"errors": []}

# 1. node --check
html = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
s0 = html.index("<script>") + 8
s1 = html.rindex("</script>")
tmp_js = os.path.join(WORK, "_g_syntax_tmp.js")
open(tmp_js, "w", encoding="utf-8", newline="\n").write(html[s0:s1])
nc = subprocess.run(["node", "--check", tmp_js], capture_output=True, text=True)
os.remove(tmp_js)
R["node_check"] = {"returncode": nc.returncode, "stderr": nc.stderr.strip(), "script_chars": s1 - s0, "pass": nc.returncode == 0}
R["script_tag_counts"] = {"open": html.count("<script>"), "close": html.count("</script>"), "external_script_src": len(re.findall(r"<script[^>]+src=", html))}

# 2. 结构完整性 + 红线 diff（对照批次 A 之前基线 commit）
base_text = subprocess.run(["git", "show", "22f11c1~1:index.html"], capture_output=True, text=True, encoding="utf-8").stdout
cur_data = server.parse_default_data(html)
old_data = server.parse_default_data(base_text)
cur_map = {c["id"]: c for c in cur_data}
old_map = {c["id"]: c for c in old_data}
base_metrics_json = json.load(open(os.path.join(WORK, "baseline.json"), encoding="utf-8"))

def img_metrics(data):
    refs = [p for c in data for p in (c.get("images") or [])]
    local = [p for p in refs if not p.startswith("http") and not p.startswith("data:")]
    nogif = [p for p in local if not p.lower().endswith(".gif")]
    zero = sum(1 for c in data if not c.get("images"))
    dangling = sorted({p for p in local if not os.path.exists(os.path.join(ROOT, "images", p.replace("/", os.sep)))})
    ids = [c["id"] for c in data]
    return {
        "count": len(data), "unique_ids": len(set(ids)), "maxid": max(ids),
        "refs_total": len(local), "refs_uniq": len(set(local)), "refs_nogif": len(set(nogif)),
        "zero_img": zero, "dangling": len(dangling),
    }

R["structure_before"] = base_metrics_json and {k: base_metrics_json[k] for k in ["count", "unique_ids", "maxid", "refs_total", "refs_uniq", "refs_nogif", "zero_img", "dangling"]}
R["structure_after"] = img_metrics(cur_data)
R["structure_matches_baseline_except_expected"] = (R["structure_after"] == R["structure_before"])

# 字段级 diff
diffs = collections.defaultdict(list)
unauth = []
AUTH = {
    "story": set([432,434,435,437,438,439,440,441,443,447,449,450,451,454,1004,1233,1234,1237,1238,1239,1240,1241,1242,1243,1244,1245,1246,1248,1250,1253,1254,1255,1257,1258,1259,1260,1261,1262,1263,1264,1236,1249]),
    "cv": {15, 29, 37, 48, 52, 54, 58},
    "desc": {54, 89},
    "tags": {1297, 1332, 36, 57, 59, 108, 228, 229},
    "images": {4},
}
all_keys = set()
for c in cur_data: all_keys.update(c.keys())
for c in old_data: all_keys.update(c.keys())

for cid in sorted(old_map):
    o, n = old_map[cid], cur_map.get(cid)
    if n is None:
        unauth.append(f"missing id {cid}")
        continue
    for k in sorted(all_keys):
        ov = o.get(k, "<ABSENT>")
        nv = n.get(k, "<ABSENT>")
        if ov != nv:
            diffs[k].append(cid)
            if k not in AUTH or cid not in AUTH[k]:
                unauth.append(f"id {cid} field {k}")
            else:
                if k in ("story", "cv"):
                    assert ov in ("", "<ABSENT>") and isinstance(nv, str) and nv.strip(), f"bad {k} {cid}"
                if k == "desc":
                    assert nv.startswith(ov), f"desc not prefix {cid}"
R["field_diff_summary"] = {k: {"count": len(v), "ids": v} for k, v in sorted(diffs.items())}
R["unauthorized_changes"] = unauth
R["non_empty_name_changes"] = sum(1 for cid in old_map if old_map[cid]["name"] != cur_map[cid]["name"])
R["name_source_type_race_star_birth_changes"] = sum(len(diffs.get(k, [])) for k in ["name", "source", "type", "race", "star", "birth"])

# 筛选/分页/排序判定代码块一致性
def grab(t, start, end):
    i = t.index(start)
    return t[i:t.index(end, i)]
old_filter_block = grab(base_text, "  let filtered = data.filter(c=>{", "  curFiltered = filtered;")
new_filter_block = grab(html, "  let filtered = data.filter(c=>{", "  curFiltered = filtered;")
R["filter_predicate_block_identical"] = old_filter_block == new_filter_block
R["page_size_before_after"] = (re.findall(r"PAGE_SIZE\s*=\s*\d+", base_text)[:1], re.findall(r"PAGE_SIZE\s*=\s*\d+", html)[:1])
R["loadMore_fn_identical"] = grab(base_text, "function loadMore(){", "\n}\n") == grab(html, "function loadMore(){", "\n}\n")
R["forbidden_words_base_vs_cur"] = {w: [base_text.count(w), html.count(w)] for w in ["待确认", "存疑", "未核实", "TODO"]}

# 磁盘资源核对
img_dir = os.path.join(ROOT, "images")
orig_files = []
detail_files = []
thumb_files = []
for root, dirs, files in os.walk(img_dir):
    rel = os.path.relpath(root, img_dir).replace(os.sep, "/")
    if rel.startswith("thumbs"):
        thumb_files.extend(os.path.join(root, f) for f in files)
        continue
    if rel.startswith("detail"):
        detail_files.extend(os.path.join(root, f) for f in files)
        continue
    orig_files.extend(os.path.join(root, f) for f in files if not f.startswith("_"))

dbl_thumbs = [p for p in thumb_files if ".." in os.path.basename(p)]
normal_thumbs = [p for p in thumb_files if p not in dbl_thumbs]
norm_stems = [os.path.splitext(p)[0] for p in normal_thumbs]
# 原图非 gif 引用 → detail 映射唯一数
all_nongif = sorted({p for c in cur_data for p in (c.get("images") or []) if not p.startswith("http") and not p.lower().endswith(".gif")})
detail_expected = [os.path.join(ROOT, "images/detail", os.path.splitext(p)[0] + ".webp") for p in all_nongif]
# 查 stem 碰撞对
stem_groups = collections.defaultdict(list)
for p in all_nongif:
    stem_groups[os.path.splitext(p)[0]].append(p)
collisions = {k: v for k, v in stem_groups.items() if len(v) > 1}

sizes_kb = sorted(os.path.getsize(f) / 1000.0 for f in detail_files)
p95_kb = round(sizes_kb[int(len(sizes_kb) * 0.95) - 1], 1)
# numpy 线性插值口径与 detail_stats.json 对照
idx = (len(sizes_kb) - 1) * 0.95
lo = int(idx); hi = min(lo + 1, len(sizes_kb) - 1)
p95_interp = round(sizes_kb[lo] + (sizes_kb[hi] - sizes_kb[lo]) * (idx - lo), 1)
max_kb = round(max(sizes_kb), 1)
gt3_details_kb = []
for p in all_nongif:
    fp = os.path.join(ROOT, "images", p.replace("/", os.sep))
    if os.path.exists(fp) and os.path.getsize(fp) > 3 * 1024 * 1024:
        dp = os.path.join(ROOT, "images/detail", os.path.splitext(p)[0] + ".webp")
        if os.path.exists(dp):
            gt3_details_kb.append(os.path.getsize(dp) / 1000.0)

R["disk"] = {
    "orig_excl_underscore": len(orig_files),
    "tuolong_exists": os.path.exists(os.path.join(img_dir, "魔族/_托龙_20261127_190246.webp")),
    "detail_files_on_disk": len(detail_files),
    "detail_expected_targets_uniq": len(set(detail_expected)),
    "detail_stem_collisions": collisions,
    "missing_detail_count": sum(1 for p in set(detail_expected) if not os.path.exists(p)),
    "thumb_total_on_disk": len(thumb_files),
    "thumb_double_dot_left": len(dbl_thumbs),
    "thumb_normal_stems_uniq": len(set(norm_stems)),
    "thumb_normal_stems_duplicate": len(norm_stems) - len(set(norm_stems)),
    "detail_p95_kb": p95_interp, "detail_max_kb": max_kb,
    "gt3_orig_count_matched": len(gt3_details_kb), "gt3_detail_max_kb": round(max(gt3_details_kb), 1) if gt3_details_kb else None,
    "gt3_detail_over400": sum(1 for x in gt3_details_kb if x > 400),
}

# 记录文件 git 未改动校验
R["record_files_diff_lines"] = len(subprocess.run(["git", "diff", "22f11c1~1", "--", "images/_下载记录.json", "images/_补图记录.json"], capture_output=True, text=True, encoding="utf-8").stdout)

# 3. 8899 selfcheck + orphans + 浏览器 3 状态 console + 改后同口径测速
sample20 = json.load(open(os.path.join(WORK, "sample20.json"), encoding="utf-8"))
R["sample20_count"] = len(sample20)

with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME, headless=True, args=["--disable-gpu"])
    ctx = b.new_context(viewport={"width": 1440, "height": 900})
    page = ctx.new_page()
    console_errs = []
    pageerrs = []
    not_found = []
    page.on("console", lambda m: console_errs.append(m.text) if (m.type == "error" and "Failed to load resource" not in m.text) else None)
    page.on("pageerror", lambda e: pageerrs.append(str(e)))
    page.on("response", lambda r: not_found.append(r.url) if r.status == 404 else None)

    # 首屏首图渲染（measure_before.py 同口径）
    t_nav = page.goto(BASE, wait_until="domcontentloaded")
    ms_dcl = page.evaluate("performance.now()")
    page.wait_for_selector(".card", timeout=15000)
    fi = page.evaluate('''() => new Promise(res => {
      const t0 = performance.now();
      const chk = () => {
        const im = document.querySelector('.card-img');
        if (im && im.complete && im.naturalWidth > 0) return res(performance.now());
        if (performance.now() - t0 > 15000) return res(-1);
        setTimeout(chk, 10);
      }; chk();
    })''')
    R["exp_first_img_after_ms"] = round(fi, 1)
    R["exp_domcontentloaded_after_ms"] = round(ms_dcl, 1)

    st_home = len(console_errs) + len(pageerrs)

    # selfcheck 用页面真实 data POST
    page_data_json = page.evaluate("() => JSON.stringify(data)")
    req = urllib.request.Request("http://127.0.0.1:8899/selfcheck", data=page_data_json.encode("utf-8"), headers={"Content-Type": "application/json"}, method="POST")
    with urllib.request.urlopen(req, timeout=120) as r:
        sc_raw = r.read().decode("utf-8")
    sc_obj = json.loads(sc_raw)
    with urllib.request.urlopen("http://127.0.0.1:8899/orphans", timeout=60) as r:
        orp_raw = r.read().decode("utf-8")
    orp_obj = json.loads(orp_raw)
    R["selfcheck"] = {"http_ok": True, "ok": sc_obj.get("ok"), "issues_count": len(sc_obj.get("issues", [])), "raw_full": sc_raw if len(sc_raw) < 500 else sc_raw[:500] + "...(truncated)"}
    R["orphans"] = {"ok": orp_obj.get("ok"), "orphans": orp_obj.get("orphans"), "raw_full": orp_raw}

    # 详情状态
    page.evaluate("openView(169)")
    page.wait_for_selector(".modal-img", timeout=10000)
    page.wait_for_timeout(300)
    st_detail = len(console_errs) + len(pageerrs)
    # 详情内 detailFail 真实回退测试
    fb = page.evaluate("""() => new Promise(done => {
      const im = document.createElement('img');
      im.dataset.full = resolveImg(data.find(c=>c.id===169).images[0]);
      im.onerror = function(){ detailFail(this); };
      im.onload = () => done({loaded: im.naturalWidth>0, isOriginal: !im.src.includes('/detail/'), src: im.src, fbk: im.dataset.fbk||''});
      im.onerror = (e) => { im.onerror = function(){ detailFail(this); }; detailFail(im); };
      im.src = 'images/detail/not_exist_g_test_99999.webp';
      document.body.appendChild(im);
      setTimeout(() => done({loaded:false, timeout:true}), 15000);
    })""")
    R["detail_fallback_test"] = fb
    page.keyboard.press("Escape")
    page.wait_for_timeout(150)

    # 全屏状态
    page.evaluate("openFS(169, 0)")
    page.wait_for_timeout(400)
    st_fs = len(console_errs) + len(pageerrs)
    R["console_3_states"] = {
        "home_new_errors": st_home, "detail_new_errors": st_detail - st_home, "fs_new_errors": st_fs - st_detail,
        "js_errors": pageerrs, "console_non_resource_errors": console_errs,
        "http_404_urls": sorted(set(not_found)),
    }
    ctx.close()

    # 最重 3 个角色详情封面耗时（measure_before.py 完全同口径，独立 context + 清缓存）
    detail_times = {}
    for cid in [111, 51, 224]:
        cctx = b.new_context(viewport={"width": 375, "height": 812})
        cctx.add_init_script("try{localStorage.clear();localStorage.setItem('dg_theme','dark');}catch(e){}")
        pg = cctx.new_page()
        pg.goto(BASE, wait_until="load")
        pg.wait_for_selector(".card", timeout=15000)
        cdp = cctx.new_cdp_session(pg)
        cdp.send("Network.clearBrowserCache")
        pg.evaluate("performance.clearResourceTimings()")
        t = pg.evaluate(f'''() => new Promise(res => {{
          const start = performance.now();
          openView({cid});
          const chk = () => {{
            const im = document.querySelector('.modal-img');
            if (im && im.complete && im.naturalWidth > 0) return res(performance.now() - start);
            if (performance.now() - start > 30000) return res(-1);
            setTimeout(chk, 15);
          }}; chk();
        }})''')
        pg.wait_for_timeout(300)
        info = pg.evaluate("() => { const im=document.querySelector('.modal-img'); return {src:decodeURIComponent(im.currentSrc), nw:im.naturalWidth, nh:im.naturalHeight, isDetail: im.currentSrc.includes('/detail/')}; }")
        pg.screenshot(path=os.path.join(SHOT, f"体验_改后_375_详情_{cid}.png"))
        detail_times[str(cid)] = {"ms": round(t, 1), **info}
        cctx.close()
    R["detail_375_after_fresh"] = detail_times

    # 最重 3 单图（重图 idx）切换耗时
    cctx = b.new_context(viewport={"width": 375, "height": 812})
    cctx.add_init_script("try{localStorage.clear();localStorage.setItem('dg_theme','dark');}catch(e){}")
    pg = cctx.new_page()
    pg.goto(BASE, wait_until="load"); pg.wait_for_selector(".card", timeout=15000)
    singles = []
    for it in json.load(open(os.path.join(WORK, "heavy5_single_before.json"), encoding="utf-8"))[:3]:
        cdp = cctx.new_cdp_session(pg); cdp.send("Network.clearBrowserCache")
        ms = pg.evaluate(f'''(it) => new Promise(res => {{
          const s=performance.now();
          closeModal('viewModal');
          openView(it.id);
          currentImgIdx[it.id]=it.idx;
          renderView(it.id);
          const im=document.querySelector('.modal-img');
          const done=()=>res(performance.now()-s);
          if(im.complete && im.naturalWidth>0) done(); else im.addEventListener('load',done,{{once:true}});
        }})''', it)
        pg.wait_for_timeout(200)
        info = pg.evaluate("() => {const im=document.querySelector('.modal-img'); return {src:decodeURIComponent(im.currentSrc), nw:im.naturalWidth, nh:im.naturalHeight, isDetail: im.currentSrc.includes('/detail/')};}")
        pg.screenshot(path=os.path.join(SHOT, f"体验_改后_375_最重单图_{it['id']}_{it['idx']}.png"))
        singles.append({**it, "final_after_ms": round(ms, 1), "final_src": info["src"], "final_nw": info["nw"], "final_nh": info["nh"], "isDetail": info["isDetail"]})
    pg.evaluate("closeModal('viewModal'); window.scrollTo(0,0);")
    pg.screenshot(path=os.path.join(SHOT, "体验_改后_375_首页.png"))
    R["heaviest_single_after_fresh"] = singles
    cctx.close()
    b.close()

R["pass"] = (
    R["node_check"]["pass"]
    and R["structure_matches_baseline_except_expected"]
    and not R["unauthorized_changes"]
    and R["filter_predicate_block_identical"]
    and R["loadMore_fn_identical"]
    and R["selfcheck"]["issues_count"] == 0 and R["selfcheck"]["ok"] is True
    and R["orphans"]["ok"] and R["orphans"]["orphans"] == []
    and sum(R["console_3_states"][k] for k in ["home_new_errors", "detail_new_errors", "fs_new_errors"]) == 0
    and R["detail_fallback_test"].get("loaded") and R["detail_fallback_test"].get("isOriginal")
)
json.dump(R, open(os.path.join(WORK, "verify_g.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=2)
print(json.dumps(R, ensure_ascii=False, indent=2))

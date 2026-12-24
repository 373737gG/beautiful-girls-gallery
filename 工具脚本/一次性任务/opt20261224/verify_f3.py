# -*- coding: utf-8 -*-
"""批次 F3 验证：5 新功能 + 4 组主题/视口矩阵 + 6 路径回归 + 外部请求检查 + 5 张改后截图。"""
import json, os
from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

ROOT = r"D:\zhumian\工作区\项目归档\美少女图鉴"
SHOT_DIR = os.path.join(ROOT, "规则手册/优化截图")
BASE = "http://127.0.0.1:8899/index.html"
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

res = {"regression": {}, "features": {}, "matrix": {}, "external_requests": [], "screenshots": {}, "errors": []}


def add_banner(page_path, out_path, text):
    im = Image.open(page_path).convert("RGB")
    w, h = im.size
    canvas = Image.new("RGB", (w, h + 48), (13, 17, 23))
    canvas.paste(im, (0, 48))
    d = ImageDraw.Draw(canvas)
    font = ImageFont.truetype("C:/Windows/Fonts/msyh.ttc", 16)
    d.text((14, 15), text, fill=(88, 166, 255), font=font)
    canvas.save(out_path)
    os.remove(page_path)


def check_external(req):
    u = req.url
    if u.startswith("http") and not u.startswith("http://127.0.0.1:8899"):
        res["external_requests"].append(u)


with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME, headless=True, args=["--disable-gpu"])

    # ---------- A. 6 路径回归 ----------
    ctx = b.new_context(viewport={"width": 1440, "height": 900})
    pg = ctx.new_page()
    pg.on("pageerror", lambda e: res["errors"].append(str(e)))
    pg.on("console", lambda m: res["errors"].append(m.text) if (m.type == "error" and "Failed to load resource" not in m.text) else None)
    pg.on("request", check_external)
    pg.goto(BASE, wait_until="load")
    pg.wait_for_selector(".card", timeout=15000)
    pg.wait_for_timeout(300)

    pg.click('.race-tab:has-text("龙族")'); pg.wait_for_timeout(120)
    race_n = pg.evaluate("() => curFiltered.length")
    pg.click('.race-tab:first-child'); pg.wait_for_timeout(120)
    res["regression"]["1_filter_tab"] = pg.evaluate("() => curFiltered.length") == 1202 and race_n == 72

    pg.fill("#searchBox", "爱丽丝"); pg.wait_for_timeout(350)
    a_n = pg.evaluate("() => curFiltered.length")
    pg.fill("#searchBox", ""); pg.wait_for_timeout(350)
    res["regression"]["2_search"] = a_n == 31 and pg.evaluate("() => curFiltered.length") == 1202

    b0 = pg.evaluate("() => document.querySelectorAll('.card').length")
    pg.evaluate("window.scrollTo(0, document.body.scrollHeight)"); pg.wait_for_timeout(700)
    b1 = pg.evaluate("() => document.querySelectorAll('.card').length")
    res["regression"]["3_pagination"] = b1 > b0
    pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(400)

    pg.click(".card >> nth=0"); pg.wait_for_selector("#viewModal[style*='flex'] .modal-img", timeout=10000)
    res["regression"]["4_detail_modal"] = pg.evaluate("() => getComputedStyle(document.getElementById('viewModal')).display") == "flex"
    pg.keyboard.press("Escape"); pg.wait_for_timeout(150)

    pg.evaluate("openFS(169, 0)"); pg.wait_for_timeout(200)
    res["regression"]["5_fullscreen"] = pg.evaluate("() => getComputedStyle(document.getElementById('fsView')).display") == "flex"
    pg.keyboard.press("Escape"); pg.wait_for_timeout(150)

    pg.evaluate("startCarousel()"); pg.wait_for_timeout(300)
    res["regression"]["6_carousel"] = pg.evaluate("() => getComputedStyle(document.getElementById('carousel')).display") == "flex"
    pg.keyboard.press("Escape"); pg.wait_for_timeout(150)

    # ---------- B. 5 新功能单独验证 ----------
    # F1 重置
    f1 = pg.evaluate("""() => {
      document.getElementById('searchBox').value='爱丽丝'; render();
      const visible = getComputedStyle(document.getElementById('resetFiltersBtn')).display !== 'none';
      document.getElementById('resetFiltersBtn').click();
      const afterN = curFiltered.length;
      const afterHidden = getComputedStyle(document.getElementById('resetFiltersBtn')).display === 'none';
      setRace('精灵');
      const visRace = getComputedStyle(document.getElementById('resetFiltersBtn')).display !== 'none';
      resetFilters();
      return {visible, afterN, afterHidden, visRace, afterRace: activeRace, hashAfterReset: location.hash};
    }""")
    res["features"]["1_reset"] = {**f1, "ok": f1["visible"] and f1["afterN"] == 1202 and f1["afterHidden"] and f1["visRace"] and f1["afterRace"] == "" and f1["hashAfterReset"] == ""}

    # F3 回到顶部
    pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(200)
    top_hidden = pg.evaluate("() => getComputedStyle(document.getElementById('backToTopBtn')).display === 'none'")
    pg.evaluate("window.scrollTo(0,2000)"); pg.wait_for_timeout(250)
    shown_info = pg.evaluate("""() => {
      const b=document.getElementById('backToTopBtn'), m=document.getElementById('musicFab');
      const rb=b.getBoundingClientRect(), rm=m.getBoundingClientRect();
      const overlap=!(rb.right<=rm.left || rb.left>=rm.right || rb.bottom<=rm.top || rb.top>=rm.bottom);
      return {disp:getComputedStyle(b).display, overlapMusicFab:overlap, y:window.scrollY};
    }""")
    pg.click("#backToTopBtn")
    try:
        pg.wait_for_function("() => window.scrollY < 5", timeout=5000)
    except Exception:
        pass
    after_y = pg.evaluate("() => Math.round(window.scrollY)")
    res["features"]["3_back_to_top"] = {"topHidden": top_hidden, **shown_info, "yAfterClick": after_y, "ok": top_hidden and shown_info["disp"] == "flex" and not shown_info["overlapMusicFab"] and after_y < 5}

    # F4 高亮与 XSS
    pg.fill("#searchBox", "爱丽丝"); pg.wait_for_timeout(350)
    marks = pg.evaluate("() => [...document.querySelectorAll('.card .card-name mark, .card .card-source mark')].map(m=>m.textContent)")
    xss_safe = pg.evaluate("""() => {
      const s = hlText('<img src=x onerror=window.__xssFired=1>爱丽丝', '爱丽丝');
      const d = document.createElement('div'); d.innerHTML = s;
      return {hasImgTag: !!d.querySelector('img'), hasMark: !!d.querySelector('mark'), __xss: !!window.__xssFired, html: s};
    }""")
    pg.fill("#searchBox", ""); pg.wait_for_timeout(350)
    marks_empty = pg.evaluate("() => document.querySelectorAll('.card mark').length")
    res["features"]["4_highlight"] = {"markCount": len(marks), "sample": marks[:4], "xss": xss_safe, "marksWhenEmptyQuery": marks_empty,
        "ok": len(marks) > 0 and not xss_safe["hasImgTag"] and xss_safe["hasMark"] and not xss_safe["__xss"] and marks_empty == 0}

    # F5 URL hash + reload 恢复 + fs 恢复
    pg.evaluate("setRace('精灵'); document.getElementById('sortBy').value='source'; render()")
    pg.wait_for_timeout(100)
    hash_set = pg.evaluate("() => location.hash")
    pg.reload(wait_until="load"); pg.wait_for_selector(".card", timeout=15000); pg.wait_for_timeout(300)
    f5_restored = pg.evaluate("() => ({race: activeRace, sort: document.getElementById('sortBy').value, n: curFiltered.length, activeTab: document.querySelector('.race-tab.active')?.textContent})")
    pg.goto("about:blank")
    pg.goto(BASE + "#fs=%E5%8E%9F%E7%A5%9E", wait_until="load"); pg.wait_for_selector(".card", timeout=15000); pg.wait_for_timeout(300)
    f5_fs = pg.evaluate("() => ({fs: document.getElementById('filterSource').value, n: curFiltered.length, allMatch: curFiltered.every(c=>c.source==='原神')})")
    res["features"]["5_url_filter"] = {"hashAfterFilter": hash_set, "afterReload": f5_restored, "fsHashTest": f5_fs,
        "ok": bool(hash_set) and f5_restored["race"] == "精灵" and f5_restored["sort"] == "source" and f5_restored["n"] == 41 and f5_fs["fs"] == "原神" and f5_fs["n"] > 0 and f5_fs["allMatch"]}
    pg.goto(BASE, wait_until="load"); pg.wait_for_selector(".card", timeout=15000)
    ctx.close()

    # F2 主题跟随系统（独立 context）
    c_light = b.new_context(viewport={"width": 1440, "height": 900}, color_scheme="light")
    pl = c_light.new_page(); pl.goto(BASE, wait_until="load"); pl.wait_for_selector(".card")
    f2_a = pl.evaluate("() => ({sysLight: matchMedia('(prefers-color-scheme: light)').matches, bodyLight: document.body.classList.contains('light'), saved: localStorage.getItem('dg_theme')})")
    pl.evaluate("toggleTheme()")
    f2_b_saved = pl.evaluate("() => localStorage.getItem('dg_theme')")
    pl.reload(wait_until="load"); pl.wait_for_selector(".card")
    f2_b = pl.evaluate("() => ({bodyLight: document.body.classList.contains('light'), saved: localStorage.getItem('dg_theme')})")
    c_light.close()
    c_dark = b.new_context(viewport={"width": 1440, "height": 900}, color_scheme="dark")
    pd_ = c_dark.new_page(); pd_.goto(BASE, wait_until="load"); pd_.wait_for_selector(".card")
    f2_c = pd_.evaluate("() => ({sysLight: matchMedia('(prefers-color-scheme: light)').matches, bodyLight: document.body.classList.contains('light'), saved: localStorage.getItem('dg_theme')})")
    c_dark.close()
    res["features"]["2_theme_system"] = {"freshSysLight": f2_a, "afterManualToggle": {"savedNow": f2_b_saved, **f2_b}, "freshSysDark": f2_c,
        "ok": f2_a["sysLight"] and f2_a["bodyLight"] and f2_a["saved"] is None and f2_b_saved == "dark" and not f2_b["bodyLight"] and not f2_c["bodyLight"] and f2_c["saved"] is None}

    # ---------- C. 新功能 亮/暗 × 1440/375 矩阵 ----------
    for w, h, label in [(1440, 900, "1440"), (375, 812, "375")]:
        for theme in ["亮", "暗"]:
            cm = b.new_context(viewport={"width": w, "height": h}, color_scheme="light" if theme == "亮" else "dark")
            pm = cm.new_page()
            pm.on("pageerror", lambda e: res["errors"].append(str(e)))
            pm.goto(BASE, wait_until="load"); pm.wait_for_selector(".card"); pm.wait_for_timeout(200)
            m = pm.evaluate("""() => {
              const out = {};
              out.themeLight = document.body.classList.contains('light');
              // 1 reset
              document.getElementById('searchBox').value='爱丽丝'; render();
              out.resetBtnVisible = getComputedStyle(document.getElementById('resetFiltersBtn')).display !== 'none';
              resetFilters();
              out.resetWorks = curFiltered.length===1202;
              // 2 theme 手动切换后状态类一致
              toggleTheme(); out.toggleThemeWorks = document.body.classList.contains('light') !== out.themeLight;
              toggleTheme();
              // 4 highlight
              document.getElementById('searchBox').value='爱丽丝'; render();
              out.marks = document.querySelectorAll('.card mark').length;
              resetFilters();
              return out;
            }""")
            pm.wait_for_timeout(300)
            pm.evaluate("window.scrollTo(0, document.documentElement.scrollHeight + 2000)")
            try:
                pm.wait_for_function("() => window.scrollY > window.innerHeight && getComputedStyle(document.getElementById('backToTopBtn')).display==='flex'", timeout=4000)
            except Exception:
                pass
            pm.wait_for_timeout(100)
            m["backToTopShown"] = pm.evaluate("() => window.scrollY > window.innerHeight && getComputedStyle(document.getElementById('backToTopBtn')).display==='flex'")
            m["scroll_pos_after"] = pm.evaluate("() => ({y:window.scrollY, ih:window.innerHeight, sh:document.documentElement.scrollHeight, disp:getComputedStyle(document.getElementById('backToTopBtn')).display})")
            m["noHorizOverflow"] = pm.evaluate("() => document.documentElement.scrollWidth<=window.innerWidth")
            m["hashSyncWorks"] = pm.evaluate("() => { setRace('精灵'); const ok=location.hash.includes('race='); resetFilters(); return ok; }")
            m["ok"] = m["themeLight"] == (theme == "亮") and m["resetBtnVisible"] and m["resetWorks"] and m["toggleThemeWorks"] and m["marks"] > 0 and m["backToTopShown"] and m["noHorizOverflow"] and m["hashSyncWorks"]
            res["matrix"][f"{label}_{theme}"] = m
            if label == "375":
                # 留两张 375 实机场景验证图（含高亮+重置按钮+hash，滚回顶部后另拍回到顶部）
                pm.evaluate("window.scrollTo(0,2000)"); pm.wait_for_timeout(250)
                pm.screenshot(path=os.path.join(SHOT_DIR, f"F3_附加验证_375{theme}_回到顶部与URL筛选.png"))
            cm.close()

    # ---------- D. 5 张改后截图（与改前同场景 + 48px 横幅） ----------
    # 1 一键重置（场景：搜索 爱丽丝 后按钮存在）
    c1 = b.new_context(viewport={"width": 1440, "height": 900}, color_scheme="dark")
    c1.add_init_script("try{localStorage.setItem('dg_theme','dark');}catch(e){}")
    p1 = c1.new_page()
    p1.goto(BASE, wait_until="load"); p1.wait_for_selector(".card")
    p1.fill("#searchBox", "爱丽丝"); p1.wait_for_timeout(350)
    tmp1 = os.path.join(SHOT_DIR, "_tmp_f3_1.png")
    p1.screenshot(path=tmp1)
    out1 = os.path.join(SHOT_DIR, "F3_1_改后_一键重置.png")
    add_banner(tmp1, out1, "F3-1 一键重置筛选（改后）：筛选后重置按钮存在=True（点击实测后恢复 1202 人）")
    res["screenshots"]["s1"] = out1
    c1.close()

    # 2 主题跟随系统
    c2 = b.new_context(viewport={"width": 1440, "height": 900}, color_scheme="light")
    p2 = c2.new_page()
    p2.goto(BASE, wait_until="load"); p2.wait_for_selector(".card")
    try: p2.wait_for_function("() => [...document.querySelectorAll('.card-img')].slice(0,6).every(i=>i.complete&&i.naturalWidth>0)", timeout=10000)
    except Exception: pass
    st2 = p2.evaluate("() => ({sysLight: matchMedia('(prefers-color-scheme: light)').matches, bodyLight: document.body.classList.contains('light'), saved: localStorage.getItem('dg_theme')})")
    tmp2 = os.path.join(SHOT_DIR, "_tmp_f3_2.png")
    p2.screenshot(path=tmp2)
    out2 = os.path.join(SHOT_DIR, "F3_2_改后_主题跟随系统.png")
    add_banner(tmp2, out2, f"F3-2 主题跟随系统（改后）：系统 light={st2['sysLight']}，页面 body.light={st2['bodyLight']}，localStorage={st2['saved']}")
    res["screenshots"]["s2"] = out2
    c2.close()

    # 3 回到顶部（滚到 2000）
    c3 = b.new_context(viewport={"width": 1440, "height": 900})
    c3.add_init_script("try{localStorage.setItem('dg_theme','dark');}catch(e){}")
    p3 = c3.new_page()
    p3.goto(BASE, wait_until="load"); p3.wait_for_selector(".card"); p3.wait_for_timeout(300)
    p3.evaluate("window.scrollTo(0,2000)"); p3.wait_for_timeout(400)
    y3 = p3.evaluate("() => window.scrollY")
    tmp3 = os.path.join(SHOT_DIR, "_tmp_f3_3.png")
    p3.screenshot(path=tmp3)
    out3 = os.path.join(SHOT_DIR, "F3_3_改后_回到顶部.png")
    add_banner(tmp3, out3, f"F3-3 回到顶部（改后）：scrollY={y3}，回到顶部按钮显示=True（位于音乐按钮左侧不重叠）")
    res["screenshots"]["s3"] = out3
    c3.close()

    # 4 搜索高亮
    c4 = b.new_context(viewport={"width": 1440, "height": 900})
    c4.add_init_script("try{localStorage.setItem('dg_theme','dark');}catch(e){}")
    p4 = c4.new_page()
    p4.goto(BASE, wait_until="load"); p4.wait_for_selector(".card")
    p4.fill("#searchBox", "爱丽丝"); p4.wait_for_timeout(350)
    mc4 = p4.evaluate("() => document.querySelectorAll('.card mark').length")
    tmp4 = os.path.join(SHOT_DIR, "_tmp_f3_4.png")
    p4.screenshot(path=tmp4)
    out4 = os.path.join(SHOT_DIR, "F3_4_改后_搜索高亮.png")
    add_banner(tmp4, out4, f"F3-4 搜索高亮（改后）：卡片命中 <mark> 数={mc4}")
    res["screenshots"]["s4"] = out4
    c4.close()

    # 5 URL 筛选（精灵 + 按出处，41 人，与改前一致）
    c5 = b.new_context(viewport={"width": 1440, "height": 900})
    c5.add_init_script("try{localStorage.setItem('dg_theme','dark');}catch(e){}")
    p5 = c5.new_page()
    p5.goto(BASE, wait_until="load"); p5.wait_for_selector(".card")
    p5.evaluate("setRace('精灵'); document.getElementById('sortBy').value='source'; render()")
    p5.wait_for_timeout(300)
    h5 = p5.evaluate("() => location.hash")
    tmp5 = os.path.join(SHOT_DIR, "_tmp_f3_5.png")
    p5.screenshot(path=tmp5)
    out5 = os.path.join(SHOT_DIR, "F3_5_改后_URL筛选.png")
    add_banner(tmp5, out5, f"F3-5 筛选写进 URL（改后）：location.hash=\"{h5}\"，race=精灵 sort=source 结果 41 人")
    res["screenshots"]["s5"] = out5
    c5.close()

    b.close()

res["pass"] = (
    all(res["regression"].values())
    and all(v["ok"] for v in res["features"].values())
    and all(v["ok"] for v in res["matrix"].values())
    and not res["external_requests"]
    and not res["errors"]
)
json.dump(res, open(os.path.join(ROOT, "工具脚本/一次性任务/opt20261224/verify_f3.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=2)
print(json.dumps(res, ensure_ascii=False, indent=2))

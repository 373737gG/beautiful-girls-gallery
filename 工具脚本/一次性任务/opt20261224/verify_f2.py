# -*- coding: utf-8 -*-
"""批次 F2 验证：6 路径回归 + 筛选判定不变 + 4 视口/主题改后截图。"""
import json, os
from playwright.sync_api import sync_playwright

ROOT = r"D:\zhumian\工作区\项目归档\美少女图鉴"
SHOT_DIR = os.path.join(ROOT, "规则手册/优化截图")
BASE = "http://127.0.0.1:8899/index.html"
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

res = {"regression": {}, "filter_checks": {}, "themes_mobile": {}, "errors": []}

with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME, headless=True, args=["--disable-gpu"])

    # 1) 6 路径回归（暗色桌面 1440）
    ctx = b.new_context(viewport={"width": 1440, "height": 900})
    pg = ctx.new_page()
    pg.on("pageerror", lambda e: res["errors"].append(str(e)))
    pg.on("console", lambda m: res["errors"].append(m.text) if (m.type == "error" and "Failed to load resource" not in m.text) else None)
    pg.goto(BASE, wait_until="load")
    pg.wait_for_selector(".card", timeout=15000)
    pg.wait_for_timeout(300)

    # ① 筛选 tab：点「龙族」再点「全部」
    pg.click('.race-tab:has-text("龙族")')
    pg.wait_for_timeout(150)
    race_n = pg.evaluate("() => curFiltered.length")
    pg.click('.race-tab:first-child')
    pg.wait_for_timeout(150)
    all_n = pg.evaluate("() => curFiltered.length")
    res["regression"]["1_filter_tab"] = {"race_n": race_n, "all_n": all_n, "ok": race_n == 72 and all_n == 1202}

    # ② 搜索
    pg.fill("#searchBox", "爱丽丝")
    pg.wait_for_timeout(350)
    s_n = pg.evaluate("() => curFiltered.length")
    pg.fill("#searchBox", "")
    pg.wait_for_timeout(350)
    res["regression"]["2_search"] = {"alice_n": s_n, "restored_n": pg.evaluate("() => curFiltered.length"), "ok": s_n == 31}

    # ③ 分页加载（滚到底触发哨兵 / loadMore）
    before_cards = pg.evaluate("() => document.querySelectorAll('.card').length")
    pg.evaluate("window.scrollTo(0, document.body.scrollHeight)")
    pg.wait_for_timeout(700)
    after_cards = pg.evaluate("() => document.querySelectorAll('.card').length")
    res["regression"]["3_pagination"] = {"before": before_cards, "after": after_cards, "ok": after_cards > before_cards}
    pg.evaluate("window.scrollTo(0,0)")

    # ④ 详情弹窗（点击卡片打开）
    pg.click(".card >> nth=0")
    pg.wait_for_selector("#viewModal[style*='flex'] .modal-img", timeout=10000)
    mv = pg.evaluate("() => ({name: document.querySelector('.modal-name').textContent.trim(), disp: getComputedStyle(document.getElementById('viewModal')).display})")
    res["regression"]["4_detail_modal"] = {"mv": mv, "ok": mv["disp"] == "flex"}
    pg.keyboard.press("Escape")
    pg.wait_for_timeout(150)

    # ⑤ 全屏看图
    pg.evaluate("openFS(169, 0)")
    pg.wait_for_timeout(250)
    fs_ok = pg.evaluate("() => ({disp: getComputedStyle(document.getElementById('fsView')).display, alt: document.getElementById('fsImg').alt, src: document.getElementById('fsImg').getAttribute('src')})")
    res["regression"]["5_fullscreen"] = {**fs_ok, "ok": fs_ok["disp"] == "flex" and "detail/" in fs_ok["src"]}
    pg.keyboard.press("Escape")
    pg.wait_for_timeout(150)

    # ⑥ 轮播
    pg.evaluate("startCarousel()")
    pg.wait_for_timeout(350)
    cr = pg.evaluate("() => ({disp: getComputedStyle(document.getElementById('carousel')).display, name: document.getElementById('carouselName').textContent})")
    res["regression"]["6_carousel"] = {**cr, "ok": cr["disp"] == "flex" and bool(cr["name"])}
    pg.keyboard.press("Escape")
    pg.wait_for_timeout(150)

    # 筛选判定不变抽测（与批次 C/D/F 基线值对照）
    fc = pg.evaluate("""() => {
      const out = {};
      const run = (q, race, sort) => {
        document.getElementById('searchBox').value = q;
        document.getElementById('sortBy').value = sort || 'id';
        activeRace = race || ''; activeTag = ''; activeSubType = ''; starFilter = false;
        render();
        return {n: curFiltered.length, firstIds: curFiltered.slice(0,5).map(c=>c.id)};
      };
      out.default = run('', '');
      out.alice = run('爱丽丝', '');
      out.elf = run('', '精灵', 'source');
      out.dragon_name = run('', '龙族', 'name');
      // 复位
      document.getElementById('searchBox').value = ''; document.getElementById('sortBy').value = 'id';
      activeRace = ''; render();
      return out;
    }""")
    res["filter_checks"] = fc
    ctx.close()

    # 2) 四组 UI 截图 + 375 横溢与明暗对比度检查
    for w, h, label in [(1440, 900, "1440"), (375, 812, "375")]:
        for theme in ["暗", "亮"]:
            ctx2 = b.new_context(viewport={"width": w, "height": h})
            ctx2.add_init_script(f"try{{localStorage.clear();localStorage.setItem('dg_theme','{'light' if theme=='亮' else 'dark'}');}}catch(e){{}}")
            pg2 = ctx2.new_page()
            pg2.on("pageerror", lambda e: res["errors"].append(str(e)))
            pg2.goto(BASE, wait_until="load")
            pg2.wait_for_selector(".card", timeout=15000)
            try:
                pg2.wait_for_function("() => [...document.querySelectorAll('.card-img')].slice(0,6).every(i=>i.complete && i.naturalWidth>0)", timeout=15000)
            except Exception:
                pass
            pg2.wait_for_timeout(400)
            path = os.path.join(SHOT_DIR, f"UI_改后_{label}_{theme}.png")
            pg2.screenshot(path=path)
            m = pg2.evaluate("""() => ({
              bodyLight: document.body.classList.contains('light'),
              innerW: window.innerWidth,
              scrollW: document.documentElement.scrollWidth,
              activeTabBg: getComputedStyle(document.querySelector('.race-tab.active')).backgroundImage,
              activeTabColor: getComputedStyle(document.querySelector('.race-tab.active')).color,
              primaryBg: getComputedStyle(document.querySelector('.btn-primary')).backgroundImage,
            })""")
            res["themes_mobile"][f"{label}_{theme}"] = m
            ctx2.close()

    b.close()

res["pass"] = (
    not res["errors"]
    and all(v["ok"] for v in res["regression"].values())
    and all(not v["activeTabBg"].startswith("linear-gradient") for v in res["themes_mobile"].values())
    and all(v["primaryBg"].startswith("linear-gradient") for v in res["themes_mobile"].values())
    and all(v["scrollW"] <= v["innerW"] for k, v in res["themes_mobile"].items() if k.startswith("375"))
    and res["filter_checks"]["alice"]["n"] == 31
    and res["filter_checks"]["elf"]["n"] == 41
    and res["filter_checks"]["default"]["n"] == 1202
)
json.dump(res, open(os.path.join(ROOT, "工具脚本/一次性任务/opt20261224/verify_f2.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=2)
print(json.dumps(res, ensure_ascii=False, indent=2))

# -*- coding: utf-8 -*-
import json, os, re
from playwright.sync_api import sync_playwright

ROOT = r"D:\zhumian\工作区\项目归档\美少女图鉴"
OUT = os.path.join(ROOT, "工具脚本/一次性任务/opt20261224")
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
BASE = "http://127.0.0.1:8899/index.html"

IMG_STATS = """() => {
  const imgs=[...document.querySelectorAll('img')];
  return {
    total: imgs.length,
    with_alt_attr: imgs.filter(i=>i.hasAttribute('alt')).length,
    nonempty_alt: imgs.filter(i=>(i.getAttribute('alt')||'').length>0).length,
    empty_alt_decorative: imgs.filter(i=>i.getAttribute('alt')==='' && i.getAttribute('role')==='presentation').length,
    missing_alt_sample: imgs.filter(i=>!i.hasAttribute('alt')).slice(0,5).map(i=>i.outerHTML.slice(0,120)),
  };
}"""

res = {"errors": [], "resource_404_urls": [], "checks": {}}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME, headless=True, args=["--disable-gpu"])
    ctx = b.new_context(viewport={"width": 1440, "height": 900})
    pg = ctx.new_page()
    pg.on("pageerror", lambda e: res["errors"].append(str(e)))
    pg.on("console", lambda m: res["errors"].append(m.text) if (m.type == "error" and "Failed to load resource" not in m.text) else None)
    pg.on("response", lambda r: res["resource_404_urls"].append(r.url) if r.status == 404 else None)
    pg.goto(BASE, wait_until="load")
    pg.wait_for_selector(".card", timeout=15000)
    res["checks"]["home_imgs"] = pg.evaluate(IMG_STATS)
    res["checks"]["dialog_role_count_dom"] = pg.evaluate("() => document.querySelectorAll('[role=dialog]').length")
    res["checks"]["pure_symbol_btns_without_aria"] = pg.evaluate("""() => {
      return [...document.querySelectorAll('button,[role=button]')].filter(el => {
        const t=(el.textContent||'').trim();
        return t && !/[\\u4e00-\\u9fa5A-Za-z0-9]/.test(t) && !(el.getAttribute('aria-label')||'').trim();
      }).map(el=>el.outerHTML.slice(0,100));
    }""")

    # 详情弹窗 + alt + Esc
    pg.evaluate("openView(169)")
    pg.wait_for_selector(".modal-img", timeout=10000)
    res["checks"]["modal_img_alt"] = pg.evaluate("() => document.querySelector('.modal-img').getAttribute('alt')")
    res["checks"]["modal_role_aria"] = pg.evaluate("() => { const m=document.getElementById('viewModal'); return {role:m.getAttribute('role'), ariaModal:m.getAttribute('aria-modal')}; }")
    pg.keyboard.press("Escape")
    pg.wait_for_timeout(150)
    res["checks"]["esc_closes_viewModal"] = pg.evaluate("() => document.getElementById('viewModal').style.display !== 'flex'")

    # 全屏 + fsNav alt 同步 + Esc
    pg.evaluate("openView(169); openFS(169, 0)")
    pg.wait_for_timeout(200)
    alt0 = pg.evaluate("() => document.getElementById('fsImg').getAttribute('alt')")
    pg.evaluate("fsNav(1, {stopPropagation(){}})")
    pg.wait_for_timeout(200)
    alt1 = pg.evaluate("() => document.getElementById('fsImg').getAttribute('alt')")
    res["checks"]["fs_alt_open_and_nav"] = [alt0, alt1]
    pg.keyboard.press("Escape")
    pg.wait_for_timeout(150)
    res["checks"]["esc_closes_fsView"] = pg.evaluate("() => document.getElementById('fsView').style.display !== 'flex'")
    pg.evaluate("closeModal('viewModal')")

    # 轮播 alt
    pg.evaluate("startCarousel()")
    pg.wait_for_timeout(300)
    res["checks"]["carousel_alt"] = pg.evaluate("() => document.getElementById('carouselImg').getAttribute('alt')")
    pg.keyboard.press("Escape")
    pg.wait_for_timeout(150)
    res["checks"]["esc_closes_carousel"] = pg.evaluate("() => document.getElementById('carousel').style.display !== 'flex'")

    # 生日弹窗装饰缩略图
    pg.evaluate("openBdayModal()")
    pg.wait_for_timeout(300)
    res["checks"]["bday_imgs"] = pg.evaluate(IMG_STATS)
    res["checks"]["bday_row_role"] = pg.evaluate("() => { const i=document.querySelector('.bday-row img'); return i ? {alt:i.getAttribute('alt'), role:i.getAttribute('role')} : null; }")
    pg.keyboard.press("Escape")
    pg.wait_for_timeout(100)

    # 拼图弹窗
    pg.evaluate("openCollage()")
    pg.wait_for_timeout(300)
    res["checks"]["collage_cover_imgs"] = pg.evaluate(IMG_STATS)
    pg.evaluate("openCollageChar(169)")
    pg.wait_for_timeout(200)
    res["checks"]["collage_sub_imgs"] = pg.evaluate(IMG_STATS)
    res["checks"]["collage_img_alt_sample"] = pg.evaluate("() => { const i=document.querySelector('#collageGrid img'); return i?i.getAttribute('alt'):null; }")
    pg.evaluate("closeModal('collageModal')")

    # 详情内历史缩略图 alt（先看几个再回看触发 history）
    pg.evaluate("openView(169); closeModal('viewModal'); openView(170); openView(169)")
    pg.wait_for_timeout(200)
    res["checks"]["history_imgs"] = pg.evaluate("() => { const im=[...document.querySelectorAll('.history-item img')]; return {n:im.length, allAlt:im.every(i=>i.hasAttribute('alt') && i.getAttribute('alt').length>0)}; }")
    pg.keyboard.press("Escape")

    # reduced-motion 计算样式验证
    ctx_rm = b.new_context(viewport={"width": 1440, "height": 900}, reduced_motion="reduce")
    pg_rm = ctx_rm.new_page()
    pg_rm.goto(BASE, wait_until="load")
    pg_rm.wait_for_selector(".card", timeout=15000)
    res["checks"]["reduced_motion_transition_ms"] = pg_rm.evaluate("() => getComputedStyle(document.querySelector('.btn')).transitionDuration")
    ctx_rm.close()

    # 375px 冒烟
    ctx2 = b.new_context(viewport={"width": 375, "height": 812})
    pg2 = ctx2.new_page()
    pg2.on("pageerror", lambda e: res["errors"].append(str(e)))
    pg2.goto(BASE, wait_until="load")
    pg2.wait_for_selector(".card", timeout=15000)
    res["checks"]["mobile_375_imgs"] = pg2.evaluate(IMG_STATS)
    ctx2.close()
    ctx.close()
    b.close()

res["resource_404_urls"] = sorted(set(res["resource_404_urls"]))
res["pass"] = (
    not res["errors"]
    and all(v["with_alt_attr"] == v["total"] for k, v in res["checks"].items() if isinstance(v, dict) and "with_alt_attr" in v)
    and not res["checks"]["pure_symbol_btns_without_aria"]
    and res["checks"]["esc_closes_viewModal"]
    and res["checks"]["esc_closes_fsView"]
    and res["checks"]["esc_closes_carousel"]
)
json.dump(res, open(os.path.join(OUT, "verify_p4.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=2)
print(json.dumps(res, ensure_ascii=False, indent=2))

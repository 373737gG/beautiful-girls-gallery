import json, time, os
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont

ROOT = r'D:/zhumian/工作区/项目归档/美少女图鉴'
OUT = os.path.join(ROOT, '规则手册', '优化截图')
CHROME = r'C:/Program Files\Google\Chrome\Application\chrome.exe'
BASE = 'http://127.0.0.1:8899/index.html'
HEAVY = [111, 51, 224]

def banner(path, text):
    im = Image.open(path).convert('RGB')
    c = Image.new('RGB', (im.width, im.height + 48), (13, 17, 23))
    c.paste(im, (0, 48))
    d = ImageDraw.Draw(c)
    f = ImageFont.truetype('C:/Windows/Fonts/msyh.ttc', 20)
    d.text((14, 12), text, font=f, fill=(88, 166, 255))
    c.save(path)

def first_img_ms(page):
    return page.evaluate('''() => new Promise(res => {
      const t0 = performance.now();
      const chk = () => {
        const im = document.querySelector('.card-img');
        if (im && im.complete && im.naturalWidth > 0) return res(performance.now());
        if (performance.now() - t0 > 15000) return res(-1);
        setTimeout(chk, 10);
      }; chk();
    })''')

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=CHROME, headless=True, args=['--disable-gpu'])
    res = {}
    # P5.5 4 combos
    for vp, w, h in [('1440', 1440, 900), ('375', 375, 812)]:
        for theme, tname in [('dark', '暗'), ('light', '亮')]:
            ctx = browser.new_context(viewport={'width': w, 'height': h}, device_scale_factor=1)
            ctx.add_init_script(f"try{{localStorage.clear();localStorage.setItem('dg_theme','{theme}');}}catch(e){{}}")
            page = ctx.new_page()
            page.goto(BASE, wait_until='load')
            page.wait_for_selector('.card', timeout=15000)
            page.wait_for_timeout(600)
            path = os.path.join(OUT, f'UI_改前_{vp}_{tname}.png')
            page.screenshot(path=path)
            ctx.close()

    # experience before: first image render time on 1440
    ctx = browser.new_context(viewport={'width': 1440, 'height': 900})
    page = ctx.new_page()
    t0 = time.perf_counter()
    page.goto(BASE, wait_until='domcontentloaded')
    ms_nav_to_dom = page.evaluate('performance.now()')
    page.wait_for_selector('.card', timeout=15000)
    fi = first_img_ms(page)
    res['first_img_after_nav_ms'] = round(fi, 1)
    res['domcontentloaded_ms'] = round(ms_nav_to_dom, 1)
    ctx.close()

    # 375px detail load time for top3 + 5 after later; measure here top3
    detail_times = {}
    detail_bytes = {}
    for cid in HEAVY:
        ctx = browser.new_context(viewport={'width': 375, 'height': 812})
        ctx.add_init_script("try{localStorage.clear();localStorage.setItem('dg_theme','dark');}catch(e){}")
        page = ctx.new_page()
        errs = []
        page.on('pageerror', lambda e: errs.append(str(e)))
        page.goto(BASE, wait_until='load')
        page.wait_for_selector('.card', timeout=15000)
        cdp = ctx.new_cdp_session(page)
        cdp.send('Network.clearBrowserCache')
        page.evaluate('performance.clearResourceTimings()')
        t = page.evaluate(f'''() => new Promise(res => {{
          const start = performance.now();
          openView({cid});
          const chk = () => {{
            const im = document.querySelector('.modal-img');
            if (im && im.complete && im.naturalWidth > 0) return res(performance.now() - start);
            if (performance.now() - start > 30000) return res(-1);
            setTimeout(chk, 15);
          }}; chk();
        }})''')
        page.wait_for_timeout(300)
        info = page.evaluate('''() => {
          const im = document.querySelector('.modal-img');
          const ents = performance.getEntriesByType('resource');
          const imgEnts = ents.filter(e => e.initiatorType === 'img' && e.startTime > 0);
          return {src: im ? im.currentSrc : '', nw: im ? im.naturalWidth : 0, nh: im ? im.naturalHeight : 0,
                  imgBytes: imgEnts.reduce((s,e)=>s+(e.encodedBodySize||0),0)};
        }''')
        shot = os.path.join(OUT, f'体验_改前_375_详情_{cid}.png')
        page.screenshot(path=shot)
        detail_times[str(cid)] = {'ms': round(t, 1), **info, 'page_errors': errs}
        ctx.close()
    res['detail_375'] = detail_times

    # P5.6 before states (1440 dark default)
    ctx = browser.new_context(viewport={'width': 1440, 'height': 900})
    page = ctx.new_page()
    page.goto(BASE, wait_until='load')
    page.wait_for_selector('.card', timeout=15000)
    # 1 reset
    page.evaluate("document.getElementById('searchBox').value='爱丽丝'; render();")
    page.wait_for_timeout(200)
    st1 = page.evaluate("() => ({hasReset: !!document.getElementById('resetFiltersBtn'), q: document.getElementById('searchBox').value})")
    p1 = os.path.join(OUT, 'F3_1_改前_一键重置.png'); page.screenshot(path=p1)
    banner(p1, f"F3-1 一键重置筛选（改前）：筛选后重置按钮存在={st1['hasReset']}（预期 False）")
    # 3 back to top (clear search first)
    page.evaluate("document.getElementById('searchBox').value=''; render(); window.scrollTo(0,1800);")
    page.wait_for_timeout(500)
    st3 = page.evaluate("() => ({y: window.scrollY, btn: !!document.getElementById('backToTopBtn')})")
    p3 = os.path.join(OUT, 'F3_3_改前_回到顶部.png'); page.screenshot(path=p3)
    banner(p3, f"F3-3 回到顶部（改前）：scrollY={st3['y']}，回到顶部按钮存在={st3['btn']}")
    # 4 highlight
    page.evaluate("window.scrollTo(0,0); document.getElementById('searchBox').value='爱丽丝'; render();")
    page.wait_for_timeout(300)
    st4 = page.evaluate("() => ({marks: document.querySelectorAll('.card-name mark, .card-source mark').length})")
    p4 = os.path.join(OUT, 'F3_4_改前_搜索高亮.png'); page.screenshot(path=p4)
    banner(p4, f"F3-4 搜索词高亮（改前）：卡片命中 <mark> 数={st4['marks']}")
    # 5 URL hash
    page.evaluate("setRace('精灵'); document.getElementById('searchBox').value='爱丽丝'; render();")
    page.wait_for_timeout(300)
    st5 = page.evaluate("() => ({hash: location.hash, count: curFiltered.length})")
    p5 = os.path.join(OUT, 'F3_5_改前_URL筛选.png'); page.screenshot(path=p5)
    banner(p5, f"F3-5 筛选写进 URL（改前）：location.hash=\"{st5['hash']}\"（空），当前筛选结果 {st5['count']} 人")
    res['p56_before_states'] = {'s1': st1, 's3': st3, 's4': st4, 's5': st5}
    ctx.close()

    # 2 theme follows system before
    ctx = browser.new_context(viewport={'width': 1440, 'height': 900}, color_scheme='light')
    page = ctx.new_page()
    page.goto(BASE, wait_until='load')
    page.wait_for_selector('.card', timeout=15000)
    st2 = page.evaluate("() => ({sysLight: matchMedia('(prefers-color-scheme: light)').matches, bodyLight: document.body.classList.contains('light'), saved: localStorage.getItem('dg_theme')})")
    p2 = os.path.join(OUT, 'F3_2_改前_主题跟随系统.png'); page.screenshot(path=p2)
    banner(p2, f"F3-2 主题跟随系统（改前）：系统 light={st2['sysLight']}，页面 body.light={st2['bodyLight']}，localStorage={st2['saved']}")
    res['p56_before_states']['s2'] = st2
    ctx.close()

    browser.close()
    json.dump(res, open(os.path.join(ROOT, '工具脚本', '一次性任务', 'opt20261224', 'browser_before.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print(json.dumps(res, ensure_ascii=False, indent=2))

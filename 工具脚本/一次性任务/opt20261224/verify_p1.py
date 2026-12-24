import json, os, re
from playwright.sync_api import sync_playwright
ROOT=r'D:/zhumian/工作区/项目归档/美少女图鉴'
CHROME=r'C:/Program Files\Google\Chrome\Application\chrome.exe'
BASE='http://127.0.0.1:8899/index.html'
html=open(os.path.join(ROOT,'index.html'),encoding='utf-8').read()
js=html[html.rindex('<script>')+8:html.rindex('</script>')]
open(os.path.join(ROOT,'工具脚本/一次性任务/opt20261224/check.js'),'w',encoding='utf-8').write(js)

res={'errors':[],'checks':{}}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CHROME,headless=True,args=['--disable-gpu'])
    ctx=b.new_context(viewport={'width':1440,'height':900})
    pg=ctx.new_page()
    pg.on('pageerror', lambda e: res['errors'].append(str(e)))
    pg.on('console', lambda m: res['errors'].append(m.text) if m.type=='error' else None)
    pg.goto(BASE,wait_until='load'); pg.wait_for_selector('.card',timeout=15000)
    # 1 modal detailURL + data-full
    res['checks']['modal']=pg.evaluate("() => { openView(169); currentImgIdx[169]=5; renderView(169); const im=document.querySelector('.modal-img'); return {src:im.getAttribute('src'), full:im.dataset.full}; }")
    pg.wait_for_function("() => {const im=document.querySelector('.modal-img'); return im && im.complete && im.naturalWidth>0;}")
    # 2 prefetch uses detailURL (inspect src of created Image via monkeypatch)
    res['checks']['prefetch']=pg.evaluate("() => { const orig=Image; const urls=[]; window.Image=function(){const im=new orig(); Object.defineProperty(im,'src',{set(v){urls.push(v);},get(){return im.getAttribute('src')||'';}}); return im;}; prefetchImgs(169); window.Image=orig; return urls; }")
    # 3 FS open & nav
    pg.evaluate("openFS(169,5)")
    pg.wait_for_function("() => {const im=document.getElementById('fsImg'); return im.complete && im.naturalWidth>0;}")
    res['checks']['fs_open']=pg.evaluate("() => ({src:document.getElementById('fsImg').getAttribute('src'), full:document.getElementById('fsImg').dataset.full, nw:document.getElementById('fsImg').naturalWidth})")
    pg.evaluate("fsNav(1,{stopPropagation(){}})")
    pg.wait_for_function("() => {const im=document.getElementById('fsImg'); return im.complete && im.naturalWidth>0;}")
    res['checks']['fs_nav']=pg.evaluate("() => ({src:document.getElementById('fsImg').getAttribute('src'), full:document.getElementById('fsImg').dataset.full})")
    pg.evaluate("closeFS(); closeModal('viewModal');")
    # 4 carousel
    pg.evaluate("startCarousel(); carouselShow();")
    pg.wait_for_function("() => {const im=document.getElementById('carouselImg'); return im.complete && im.naturalWidth>0;}")
    res['checks']['carousel']=pg.evaluate("() => ({src:document.getElementById('carouselImg').getAttribute('src'), full:document.getElementById('carouselImg').dataset.full})")
    pg.evaluate("stopCarousel()")
    # 5 fallback: point detail src to nonexistent detail file, should fall back to data-full original
    res['checks']['fallback']=pg.evaluate("""() => new Promise(done => {
      const im=document.createElement('img');
      im.dataset.full='images/'+data[0].images[0];
      im.onload=()=>done({ok:true, src:decodeURIComponent(im.currentSrc), fbk:im.dataset.fbk});
      im.onerror=()=>{ im.onerror=()=>done({ok:false}); im.src='images/detail/not_exist_9999.webp'; };
      im.src='images/detail/not_exist_9999.webp';
      document.body.appendChild(im);
    })""")
    res['checks']['fallback_detail_attr']=pg.evaluate("() => { openView(169); return true; }")
    ctx.close()

    # 375px open heaviest 5 chars + heaviest 5 single images, measure after
    heavy_ids=[111,51,224,119,194]
    ctx2=b.new_context(viewport={'width':375,'height':812})
    pg2=ctx2.new_page()
    pg2.on('pageerror', lambda e: res['errors'].append(str(e)))
    ctx2.add_init_script("try{localStorage.clear();localStorage.setItem('dg_theme','dark');}catch(e){}")
    pg2.goto(BASE,wait_until='load'); pg2.wait_for_selector('.card',timeout=15000)
    times5={}
    for cid in heavy_ids:
        cdp=ctx2.new_cdp_session(pg2); cdp.send('Network.clearBrowserCache')
        ms=pg2.evaluate(f'''(id) => new Promise(res => {{
          const s=performance.now();
          closeModal('viewModal');
          openView(id);
          const chk=()=>{{
            const im=document.querySelector('.modal-img');
            if(im && im.complete && im.naturalWidth>0) return res(performance.now()-s);
            if(performance.now()-s>20000) return res(-1);
            setTimeout(chk,10);
          }}; chk();
        }})''', cid)
        pg2.wait_for_timeout(200)
        shot=os.path.join(ROOT,f'规则手册/优化截图/体验_改后_375_详情_{cid}.png')
        pg2.screenshot(path=shot)
        times5[str(cid)]={'ms':round(ms,1), **pg2.evaluate("() => {const im=document.querySelector('.modal-img'); return {src:decodeURIComponent(im.currentSrc), nw:im.naturalWidth, nh:im.naturalHeight};}")}
    singles=[]
    for it in json.load(open(os.path.join(ROOT,'工具脚本/一次性任务/opt20261224/heavy5_single_before.json'),encoding='utf-8')):
        ms=pg2.evaluate(f'''(it) => new Promise(res => {{
          const s=performance.now();
          closeModal('viewModal');
          openView(it.id);
          currentImgIdx[it.id]=it.idx;
          renderView(it.id);
          const im=document.querySelector('.modal-img');
          const done=()=>res(performance.now()-s);
          if(im.complete && im.naturalWidth>0) done(); else im.addEventListener('load',done,{{once:true}});
        }})''', it)
        pg2.wait_for_timeout(200)
        info=pg2.evaluate("() => {const im=document.querySelector('.modal-img'); return {src:decodeURIComponent(im.currentSrc), nw:im.naturalWidth, nh:im.naturalHeight, px:im.naturalWidth*im.naturalHeight};}")
        shot=os.path.join(ROOT,f"规则手册/优化截图/体验_改后_375_最重单图_{it['id']}_{it['idx']}.png")
        pg2.screenshot(path=shot)
        singles.append({**it,'after_ms':round(ms,1),'after_nw':info['nw'],'after_nh':info['nh'],'after_src':info['src'],'after_px':info['px']})
    # 375 homepage screenshot after
    pg2.evaluate("closeModal('viewModal'); window.scrollTo(0,0);")
    pg2.screenshot(path=os.path.join(ROOT,'规则手册/优化截图/体验_改后_375_首页.png'))
    res['heavy5_375_detail_open']=times5
    res['heavy5_single_after']=singles
    ctx2.close()
    b.close()
json.dump(res,open(os.path.join(ROOT,'工具脚本/一次性任务/opt20261224/verify_p1.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=2)
print(json.dumps(res,ensure_ascii=False,indent=2))

# -*- coding: utf-8 -*-
"""批次 F3：P5.6 功能增强 5 项（一键重置、主题跟随系统、回到顶部、搜索高亮、筛选写 URL）。"""
import os, subprocess

ROOT = r"D:\zhumian\工作区\项目归档\美少女图鉴"
P = os.path.join(ROOT, "index.html")
text = open(P, encoding="utf-8", newline="").read()
assert "\r\n" not in text

REPL = [
    # CSS（追加在 prefers-reduced-motion 之前，仍在 <style> 内）
    ("@media (prefers-reduced-motion: reduce){",
     """mark{background:rgba(227,179,65,.38);color:inherit;padding:0 1px;border-radius:3px}
body.light mark{background:rgba(255,200,0,.5);color:inherit}
#backToTopBtn{position:fixed;right:66px;bottom:18px;width:36px;height:36px;border-radius:50%;border:1px solid var(--border);background:var(--bg2);color:var(--text);font-size:16px;cursor:pointer;z-index:399;box-shadow:var(--shadow-sm);display:none;align-items:center;justify-content:center;transition:border-color .15s,color .15s}
#backToTopBtn:hover{border-color:var(--accent);color:var(--accent)}
@media (prefers-reduced-motion: reduce){""", 1),

    # #1 重置按钮放进 toolbar（stats 之前）
    ('  <span class="stats" id="stats"></span>',
     '  <button type="button" class="btn btn-sm" id="resetFiltersBtn" style="display:none" onclick="resetFilters()">重置筛选</button>\n  <span class="stats" id="stats"></span>', 1),

    # #3 回到顶部按钮 DOM（放 music-fab 旁）
    ('<button class="music-fab" id="musicFab"',
     '<button type="button" id="backToTopBtn" title="回到顶部" aria-label="回到顶部" onclick="backToTop()">↑</button>\n<button class="music-fab" id="musicFab"', 1),

    # render() 内接入重置按钮显隐与 hash 同步（不碰原筛选判定条件）
    ("""  updateBdayBanner();
  renderGridPage();""",
     """  updateBdayBanner();
  updateResetBtn(q,fs,ft,sort);
  syncFilterHash();
  renderGridPage();""", 1),

    # #4 cardHtml 高亮接入（仅 name / source 两个模板字符串）
    ('<div class="card-name">${c.name}</div>',
     '<div class="card-name">${hlText(c.name, document.getElementById(\'searchBox\').value)}</div>', 1),
    ('<div class="card-source">${c.source}</div>',
     '<div class="card-source">${hlText(c.source, document.getElementById(\'searchBox\').value)}</div>', 1),

    # 主题跟随系统（无 dg_theme 时读系统，手动切换后 dg_theme 优先）
    ("if(localStorage.getItem('dg_theme')==='light') document.body.classList.add('light');",
     """(function initTheme(){
  const savedTheme=localStorage.getItem('dg_theme');
  const mq=window.matchMedia?window.matchMedia('(prefers-color-scheme: light)'):null;
  const sysLight=mq?mq.matches:false;
  if(savedTheme==='light' || (!savedTheme && sysLight)) document.body.classList.add('light');
  if(mq && mq.addEventListener){
    try{ mq.addEventListener('change', e=>{ if(!localStorage.getItem('dg_theme')) document.body.classList.toggle('light', e.matches); }); }catch(e){}
  }
})();""", 1),

    # 功能函数集中追加（放在 // ===== 快捷键 ===== 之前）
    ("// ===== 快捷键 =====",
     """// ===== P5.6 功能增强 =====
// 1 一键重置筛选（仅有筛选激活时显示）
function hasActiveFilters(q,fs,ft,sort){
  return !!(q || fs || ft || (sort && sort!=='id') || activeRace || activeSubType || activeTag || starFilter);
}
function updateResetBtn(q,fs,ft,sort){
  const b=document.getElementById('resetFiltersBtn');
  if(b) b.style.display=hasActiveFilters(q,fs,ft,sort)?'':'none';
}
function resetFilters(){
  document.getElementById('searchBox').value='';
  document.getElementById('filterSource').value='';
  document.getElementById('filterType').value='';
  document.getElementById('sortBy').value='id';
  activeRace=''; activeSubType=''; activeTag=''; starFilter=false;
  const sb=document.getElementById('starFilterBtn'); sb.style.background=''; sb.style.color='';
  render();
}
// 3 回到顶部（滚过一屏浮现，避开右下音乐按钮与面板）
function backToTop(){
  const reduce=window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  window.scrollTo({top:0, behavior:reduce?'auto':'smooth'});
}
window.addEventListener('scroll', ()=>{
  const b=document.getElementById('backToTopBtn');
  if(b) b.style.display=window.scrollY>window.innerHeight?'flex':'none';
}, {passive:true});
// 4 搜索词高亮（先切分原文，再逐段 HTML 转义，杜绝 XSS 与实体截断）
function hlEsc(s){
  return String(s==null?'':s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
}
function hlText(s, q){
  const str=String(s==null?'':s);
  const term=String(q||'').toLowerCase();
  if(!term) return hlEsc(str);
  const escQ=term.replace(/[.*+?^${}()|[\\]\\\\]/g,'\\\\$&');
  if(!escQ) return hlEsc(str);
  const re=new RegExp('('+escQ+')','gi');
  return str.split(re).map((part,i)=>i%2?'<mark>'+hlEsc(part)+'</mark>':hlEsc(part)).join('');
}
// 5 筛选写进 URL hash（replaceState 不刷历史；刷新 / 分享链接恢复）
function syncFilterHash(){
  try{
    const p=new URLSearchParams();
    const q=document.getElementById('searchBox').value;
    const fs=document.getElementById('filterSource').value;
    const ft=document.getElementById('filterType').value;
    const sort=document.getElementById('sortBy').value;
    if(q) p.set('q',q);
    if(fs) p.set('fs',fs);
    if(ft) p.set('ft',ft);
    if(sort && sort!=='id') p.set('sort',sort);
    if(activeRace) p.set('race',activeRace);
    if(activeSubType) p.set('sub',activeSubType);
    if(activeTag) p.set('tag',activeTag);
    if(starFilter) p.set('star','1');
    const qs=p.toString();
    window.history.replaceState(null,'',location.pathname+location.search+(qs?'#'+qs:''));
  }catch(e){}
}
function restoreFiltersFromHash(){
  try{
    if(!location.hash || location.hash.length<2) return;
    const p=new URLSearchParams(location.hash.slice(1));
    const setSel=(id,v)=>{ if(v==null) return; const el=document.getElementById(id); if(v && ![...el.options].some(o=>o.value===v)) el.appendChild(new Option(v,v)); el.value=v; };
    if(p.has('q')) document.getElementById('searchBox').value=p.get('q')||'';
    setSel('filterSource', p.get('fs'));
    setSel('filterType', p.get('ft'));
    setSel('sortBy', p.get('sort')||'id');
    if(p.has('race')) activeRace=p.get('race')||'';
    if(p.has('sub')) activeSubType=p.get('sub')||'';
    if(p.has('tag')) activeTag=p.get('tag')||'';
    if(p.get('star')==='1'){ starFilter=true; const sb=document.getElementById('starFilterBtn'); sb.style.background='var(--accent2)'; sb.style.color='#fff'; }
  }catch(e){}
}

// ===== 快捷键 =====""", 1),

    # 初始化首次 render 前恢复 hash 筛选
    ("requestAnimationFrame(()=>requestAnimationFrame(()=>{\n  render();",
     "requestAnimationFrame(()=>requestAnimationFrame(()=>{\n  restoreFiltersFromHash();\n  render();", 1),
]

for item in REPL:
    old, new = item[0], item[1]
    cnt = item[2] if len(item) > 2 else 1
    actual = text.count(old)
    assert actual == cnt, f"count {actual} != {cnt} for: {old[:100]!r}"
    text = text.replace(old, new)

# 正则字面量正确性二次确认（文件中应出现标准转义）
assert "term.replace(/[.*+?^${}()|[\\]\\\\]/g,'\\\\$&')" in text, "regex escape literal mismatch"

for w in ["待确认", "存疑", "未核实", "TODO"]:
    orig = open(P, encoding="utf-8").read().count(w)
    assert text.count(w) <= orig, w

open(P, "w", encoding="utf-8", newline="").write(text)
s0 = text.index("<script>") + 8
s1 = text.rindex("</script>")
chk = os.path.join(ROOT, "工具脚本/一次性任务/opt20261224/check_d.js")
open(chk, "w", encoding="utf-8", newline="\n").write(text[s0:s1])
r = subprocess.run(["node", "--check", chk], capture_output=True, text=True)
assert r.returncode == 0, r.stderr
print("F3 applied, node --check PASS")

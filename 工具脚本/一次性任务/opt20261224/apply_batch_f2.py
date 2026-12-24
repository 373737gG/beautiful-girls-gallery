# -*- coding: utf-8 -*-
"""批次 F2：P5.5 UI 审美打磨（仅改 <style> 内 CSS）。"""
import json, os, re, subprocess

ROOT = r"D:\zhumian\工作区\项目归档\美少女图鉴"
P = os.path.join(ROOT, "index.html")
raw = open(P, encoding="utf-8", newline="").read()
assert "\r\n" not in raw
css_start = raw.index("<style>") + len("<style>")
css_end = raw.index("</style>")
css = raw[css_start:css_end]
js_before = raw[css_end:]

REPL = [
    # #1 间距节奏（4 的倍数，横向桌面 24 / 移动 12）
    (".header{background:var(--header-bg);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);padding:14px 24px;",
     ".header{background:var(--header-bg);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);padding:12px 24px;"),
    (".race-bar{padding:14px 24px 4px;", ".race-bar{padding:12px 24px 4px;"),
    (".toolbar{padding:10px 24px;", ".toolbar{padding:8px 24px;"),
    (".card-info{padding:11px 13px 12px}", ".card-info{padding:12px}"),
    (".header{padding:10px 12px}", ".header{padding:8px 12px}"),
    (".race-bar{padding:10px 12px 2px;gap:6px}", ".race-bar{padding:8px 12px 4px;gap:6px}"),
    (".tag-bar{padding:4px 12px 10px;gap:5px}", ".tag-bar{padding:4px 12px 8px;gap:5px}"),
    # #2 字阶收敛（正文 11/12/13/14/17/22）与 card-name/card-source 层级
    (".header h1{font-size:20px;", ".header h1{font-size:22px;"),
    (".tag .sub-count{font-size:10px;", ".tag .sub-count{font-size:11px;"),
    (".card-source{font-size:14px;color:var(--text2);", ".card-source{font-size:13px;color:var(--text2);font-weight:400;"),
    (".card-tag{background:var(--bg);border:1px solid var(--border);color:var(--text2);padding:1px 7px;border-radius:999px;font-size:10px}",
     ".card-tag{background:var(--bg);border:1px solid var(--border);color:var(--text2);padding:1px 7px;border-radius:999px;font-size:11px}"),
    (".card.missing::after{content:'缺图/缺设定';position:absolute;top:32px;left:8px;background:var(--danger);color:#fff;padding:2px 8px;border-radius:999px;font-size:10px;",
     ".card.missing::after{content:'缺图/缺设定';position:absolute;top:32px;left:8px;background:var(--danger);color:#fff;padding:2px 8px;border-radius:999px;font-size:11px;"),
    (".tag-group-head .g-arrow{margin-left:3px;font-size:10px;", ".tag-group-head .g-arrow{margin-left:3px;font-size:11px;"),
    (".carousel-info{color:#fff;margin-top:16px;font-size:18px;", ".carousel-info{color:#fff;margin-top:16px;font-size:17px;"),
    (".collage-pickname{color:var(--accent);font-size:15px;", ".collage-pickname{color:var(--accent);font-size:14px;"),
    (".music-fab{position:fixed;right:18px;bottom:18px;width:36px;height:36px;border-radius:50%;border:1px solid var(--border);background:var(--bg2);color:var(--text);font-size:15px;",
     ".music-fab{position:fixed;right:18px;bottom:18px;width:36px;height:36px;border-radius:50%;border:1px solid var(--border);background:var(--bg2);color:var(--text);font-size:14px;"),
    # #3 渐变收敛（--grad-btn 仅 .btn-primary）
    (".race-tab.active{background:var(--grad-btn);color:#fff;border-color:transparent;box-shadow:0 2px 10px rgba(31,111,235,.35)}",
     ".race-tab.active{background:var(--accent-soft);color:var(--accent);border-color:var(--accent);box-shadow:none}"),
    (".tag.active{background:var(--grad-btn);color:#fff;border-color:transparent;box-shadow:0 2px 8px rgba(31,111,235,.3)}",
     ".tag.active{background:var(--accent-soft);color:var(--accent);border-color:var(--accent);box-shadow:none}"),
    (".gm-tag.sel{background:var(--grad-btn);color:#fff;border-color:transparent;box-shadow:0 2px 8px rgba(31,111,235,.3)}",
     ".gm-tag.sel{background:var(--accent-soft);color:var(--accent);border-color:var(--accent);box-shadow:none}"),
    # #4 圆角收敛（8 / 12 / 16 / 999 / 50%）
    (".card{background:var(--bg2);border:1px solid var(--border);border-radius:14px;", ".card{background:var(--bg2);border:1px solid var(--border);border-radius:12px;"),
    ("#imgSaveMenu{position:fixed;z-index:650;background:var(--bg2);border:1px solid var(--border);border-radius:10px;", "#imgSaveMenu{position:fixed;z-index:650;background:var(--bg2);border:1px solid var(--border);border-radius:12px;"),
    (".modal-img{width:100%;max-height:420px;object-fit:contain;border-radius:10px;", ".modal-img{width:100%;max-height:420px;object-fit:contain;border-radius:12px;"),
    (".history-item img{width:70px;height:90px;object-fit:cover;object-position:top center;border-radius:6px;", ".history-item img{width:70px;height:90px;object-fit:cover;object-position:top center;border-radius:8px;"),
    (".drop-zone{border:2px dashed var(--border);border-radius:10px;", ".drop-zone{border:2px dashed var(--border);border-radius:12px;"),
    ("kbd{background:var(--bg2);border:1px solid var(--border);border-bottom-width:2px;border-radius:5px;", "kbd{background:var(--bg2);border:1px solid var(--border);border-bottom-width:2px;border-radius:8px;"),
    (".gm-group{border:1px solid var(--border);border-radius:10px;", ".gm-group{border:1px solid var(--border);border-radius:12px;"),
    (".music-panel{position:fixed;right:18px;bottom:64px;width:240px;background:var(--bg2);border:1px solid var(--border);border-radius:14px;", ".music-panel{position:fixed;right:18px;bottom:64px;width:240px;background:var(--bg2);border:1px solid var(--border);border-radius:12px;"),
    (".bday-month-btn{padding:8px 4px;border-radius:10px;", ".bday-month-btn{padding:8px 4px;border-radius:8px;"),
    (".bday-row{display:flex;align-items:center;gap:12px;background:var(--bg);border:1px solid var(--border);border-radius:10px;", ".bday-row{display:flex;align-items:center;gap:12px;background:var(--bg);border:1px solid var(--border);border-radius:8px;"),
    # #5 hover 动效统一（卡片 -3px、按钮 -1px、scale≤1.06、.15s/.2s ease-out）
    ("transition:transform .25s ease,border-color .2s,box-shadow .25s;", "transition:transform .2s ease-out,border-color .15s ease-out,box-shadow .2s ease-out;"),
    (".card:hover{transform:translateY(-5px);", ".card:hover{transform:translateY(-3px);"),
    (".card-img{width:100%;height:100%;object-fit:cover;object-position:top center;transition:transform .4s ease}", ".card-img{width:100%;height:100%;object-fit:cover;object-position:top center;transition:transform .2s ease-out}"),
    (".card-star:hover{transform:scale(1.2);", ".card-star:hover{transform:scale(1.06);"),
    (".carousel-exit:hover{transform:scale(1.15)}", ".carousel-exit:hover{transform:scale(1.06)}"),
    (".fs-close:hover{transform:scale(1.15)}", ".fs-close:hover{transform:scale(1.06)}"),
    (".grid.list-view .card:hover{transform:translateY(-2px)}", ".grid.list-view .card:hover{transform:translateY(-1px)}"),
    ("  .header{transition:transform .3s ease}", "  .header{transition:transform .2s ease-out}"),
    # #7 375px 手机端：生日横幅不撑破横向视口，左右边距对齐 12px
    ("display:flex;align-items:center;gap:10px;transition:border-color .15s}\n.bday-banner:hover",
     "display:flex;align-items:center;gap:10px;overflow:hidden;transition:border-color .15s}\n.bday-banner:hover"),
    ("  .dash{padding:8px 12px;gap:10px;font-size:12px}",
     "  .dash{padding:8px 12px;gap:10px;font-size:12px}\n  .bday-banner{margin:0 12px}"),
]

for old, new in REPL:
    assert css.count(old) == 1, f"count={css.count(old)} for {old[:80]}"
    css = css.replace(old, new)

# 统计指标前后对比
old_css = raw[css_start:css_end]
def stats(c):
    radii = sorted(set(re.findall(r"border-radius:\s*([^;}{]+)", c)))
    return {
        "border_radii": radii,
        "font_sizes": sorted(set(int(x) for x in re.findall(r"font-size:\s*(\d+)px", c))),
        "grad_btn_refs": re.findall(r"[^{}]+\{[^{}]*--grad-btn[^{}]*\}", c),
        "hover_translates": sorted(set(re.findall(r":hover\{transform:translateY\((-?\d+)px\)", c))),
        "hover_scales": sorted(set(re.findall(r":hover\{transform:scale\(([\d.]+)\)", c))),
    }
st_before, st_after = stats(old_css), stats(css)

new_full = raw[:css_start] + css + js_before
# JS 段完全未动校验
assert raw[raw.index("<script>"):] == new_full[new_full.index("<script>"):]
open(P, "w", encoding="utf-8", newline="").write(new_full)

s0 = new_full.index("<script>") + 8
s1 = new_full.index("</script>")
chk = os.path.join(ROOT, "工具脚本/一次性任务/opt20261224/check_d.js")
open(chk, "w", encoding="utf-8", newline="\n").write(new_full[s0:s1])
r = subprocess.run(["node", "--check", chk], capture_output=True, text=True)
assert r.returncode == 0, r.stderr

out = {"css_lines_before": len(old_css.strip().split("\n")), "css_lines_after": len(css.strip().split("\n")), "before": st_before, "after": st_after, "node_check": "PASS"}
json.dump(out, open(os.path.join(ROOT, "工具脚本/一次性任务/opt20261224/f2_css_metrics.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=2)
print(json.dumps(out, ensure_ascii=False, indent=2))

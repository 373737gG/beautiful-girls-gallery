# -*- coding: utf-8 -*-
"""批次 E：P4 可访问性局部精确替换（alt / role / aria-label / prefers-reduced-motion）。"""
import json, os, re, subprocess

ROOT = r"D:\zhumian\工作区\项目归档\美少女图鉴"
P = os.path.join(ROOT, "index.html")
text = open(P, encoding="utf-8", newline="").read()
assert "\r\n" not in text

REPL = [
    # CSS prefers-reduced-motion
    ("</style>",
     "@media (prefers-reduced-motion: reduce){\n  *,*::before,*::after{transition-duration:.01ms!important;animation-duration:.01ms!important;scroll-behavior:auto!important}\n}\n</style>", 1),
    # 弹窗 role / aria-modal（5 个 modal-overlay）
    ('<div class="modal-overlay" id="viewModal" onclick="if(event.target===this)closeModal(\'viewModal\')">',
     '<div class="modal-overlay" id="viewModal" role="dialog" aria-modal="true" aria-label="角色详情" onclick="if(event.target===this)closeModal(\'viewModal\')">', 1),
    ('<div class="modal-overlay" id="bdayModal" onclick="if(event.target===this)closeModal(\'bdayModal\')">',
     '<div class="modal-overlay" id="bdayModal" role="dialog" aria-modal="true" aria-label="生日面板" onclick="if(event.target===this)closeModal(\'bdayModal\')">', 1),
    ('<div class="modal-overlay" id="editModal" onclick="if(event.target===this)closeModal(\'editModal\')">',
     '<div class="modal-overlay" id="editModal" role="dialog" aria-modal="true" aria-label="编辑角色" onclick="if(event.target===this)closeModal(\'editModal\')">', 1),
    ('<div class="modal-overlay" id="groupModal" onclick="if(event.target===this)closeModal(\'groupModal\')">',
     '<div class="modal-overlay" id="groupModal" role="dialog" aria-modal="true" aria-label="标签分组管理" onclick="if(event.target===this)closeModal(\'groupModal\')">', 1),
    ('<div class="modal-overlay" id="collageModal" onclick="if(event.target===this)closeModal(\'collageModal\')">',
     '<div class="modal-overlay" id="collageModal" role="dialog" aria-modal="true" aria-label="拼图选最爱" onclick="if(event.target===this)closeModal(\'collageModal\')">', 1),
    ('<div class="modal">', '<div class="modal">', 4),  # 计数确认（第 5 个弹窗为 collage-modal）
    ('<button class="modal-close" onclick="closeModal(\'viewModal\')">×</button>',
     '<button class="modal-close" aria-label="关闭弹窗" onclick="closeModal(\'viewModal\')">×</button>', 1),
    ('<button class="modal-close" onclick="closeModal(\'bdayModal\')">×</button>',
     '<button class="modal-close" aria-label="关闭弹窗" onclick="closeModal(\'bdayModal\')">×</button>', 1),
    ('<button class="modal-close" onclick="closeModal(\'editModal\')">×</button>',
     '<button class="modal-close" aria-label="关闭弹窗" onclick="closeModal(\'editModal\')">×</button>', 1),
    ('<button class="modal-close" onclick="closeModal(\'groupModal\')">×</button>',
     '<button class="modal-close" aria-label="关闭弹窗" onclick="closeModal(\'groupModal\')">×</button>', 1),
    # 全屏看图
    ('<div class="fs-view" id="fsView" onclick="if(event.target===this)closeFS()">',
     '<div class="fs-view" id="fsView" role="dialog" aria-modal="true" aria-label="全屏看图" onclick="if(event.target===this)closeFS()">', 1),
    ('<span class="fs-close" onclick="closeFS()">×</span>',
     '<span class="fs-close" role="button" aria-label="关闭全屏" onclick="closeFS()">×</span>', 1),
    ('<span class="fs-nav fs-prev" onclick="fsNav(-1,event)">‹</span>',
     '<span class="fs-nav fs-prev" role="button" aria-label="上一张图" onclick="fsNav(-1,event)">‹</span>', 1),
    ('<span class="fs-nav fs-next" onclick="fsNav(1,event)">›</span>',
     '<span class="fs-nav fs-next" role="button" aria-label="下一张图" onclick="fsNav(1,event)">›</span>', 1),
    ('<img id="fsImg">', '<img id="fsImg" alt="">', 1),
    # 音乐播放器纯符号按钮
    ('<button class="music-fab" id="musicFab" onclick="musicTogglePanel()" title="背景音乐">🎵</button>',
     '<button class="music-fab" id="musicFab" onclick="musicTogglePanel()" title="背景音乐" aria-label="背景音乐">🎵</button>', 1),
    ('<button onclick="musicNext(-1)" title="上一首">⏮</button>',
     '<button onclick="musicNext(-1)" title="上一首" aria-label="上一首">⏮</button>', 1),
    ('<button id="musicPlayBtn" onclick="musicTogglePlay()" title="播放/暂停">▶</button>',
     '<button id="musicPlayBtn" onclick="musicTogglePlay()" title="播放/暂停" aria-label="播放/暂停">▶</button>', 1),
    ('<button onclick="musicNext(1)" title="下一首">⏭</button>',
     '<button onclick="musicNext(1)" title="下一首" aria-label="下一首">⏭</button>', 1),
    # 轮播
    ('<div class="carousel" id="carousel">',
     '<div class="carousel" id="carousel" role="dialog" aria-modal="true" aria-label="轮播鉴赏">', 1),
    ('<span class="carousel-exit" onclick="stopCarousel()">×</span>',
     '<span class="carousel-exit" role="button" aria-label="退出轮播" onclick="stopCarousel()">×</span>', 1),
    ('<img id="carouselImg" src="">', '<img id="carouselImg" src="" alt="">', 1),
    # 生日行装饰缩略图
    ('<img src="${thumbURL(img)}" data-full="${resolveImg(img)}" loading="lazy" decoding="async" onerror="thumbFail(this)">`\n        :\'<div style="width:40px',
     '<img src="${thumbURL(img)}" data-full="${resolveImg(img)}" alt="" role="presentation" loading="lazy" decoding="async" onerror="thumbFail(this)">`\n        :\'<div style="width:40px', 1),
    # 卡片图与收藏星标
    ('<img class="card-img" src="${thumbURL(img)}" data-full="${resolveImg(img)}" loading="lazy" decoding="async" onerror="thumbFail(this)">',
     '<img class="card-img" src="${thumbURL(img)}" data-full="${resolveImg(img)}" alt="${esc(c.name)}" loading="lazy" decoding="async" onerror="thumbFail(this)">', 1),
    ('<button class="card-star ${c.star?\'on\':\'\'}" data-star-id="${c.id}"',
     '<button class="card-star ${c.star?\'on\':\'\'}" aria-label="${c.star?\'取消收藏\':\'收藏\'}" data-star-id="${c.id}"', 1),
    # 详情历史缩略图与主图
    ('<img src="${thumbURL(hi)}" data-full="${resolveImg(hi)}" loading="lazy" decoding="async" onerror="thumbFail(this)">',
     '<img src="${thumbURL(hi)}" data-full="${resolveImg(hi)}" alt="${esc(ch.name)}" loading="lazy" decoding="async" onerror="thumbFail(this)">', 1),
    ('<img class="modal-img" src="${img}" data-full="${resolveImg(c.images[idx])}" decoding="async" onclick="openFS(${id},${idx})" onerror="detailFail(this)">',
     '<img class="modal-img" src="${img}" data-full="${resolveImg(c.images[idx])}" alt="${esc(c.name)} 第${idx+1}张，共${n}张" decoding="async" onclick="openFS(${id},${idx})" onerror="detailFail(this)">', 1),
    ('<button class="card-star ${c.star?\'on\':\'\'}" style="background:none;border:none;font-size:22px;cursor:pointer"',
     '<button class="card-star ${c.star?\'on\':\'\'}" aria-label="${c.star?\'取消收藏\':\'收藏\'}" style="background:none;border:none;font-size:22px;cursor:pointer"', 1),
    # collage 两处
    ('<img src="${url}" loading="lazy" onerror="this.parentElement.classList.add(\'collage-fail\')">',
     '<img src="${url}" alt="${esc(c.name)} 第${i+1}张，共${c.images.length}张" loading="lazy" onerror="this.parentElement.classList.add(\'collage-fail\')">', 1),
    ('<img src="${cover}" loading="lazy" onerror="this.parentElement.classList.add(\'collage-fail\')">',
     '<img src="${cover}" alt="${esc(c.name)}" loading="lazy" onerror="this.parentElement.classList.add(\'collage-fail\')">', 1),
    # 动态 alt 同步：carouselShow / openFS / fsNav
    ("  ci.src=detailURL(c.images[e.idx]);",
     "  ci.src=detailURL(c.images[e.idx]);\n  ci.alt=`${c.name} 第${e.idx+1}张，共${c.images.length}张`;", 1),
    ("  fimg.src=detailURL(c.images[idx]);\n  openModalTracked('fsView');",
     "  fimg.src=detailURL(c.images[idx]);\n  fimg.alt=`${c.name} 第${idx+1}张，共${c.images.length}张`;\n  openModalTracked('fsView');", 1),
    ("  fimg.src=detailURL(c.images[idx]);\n  prefetchImgs(fsCharId);",
     "  fimg.src=detailURL(c.images[idx]);\n  fimg.alt=`${c.name} 第${idx+1}张，共${c.images.length}张`;\n  prefetchImgs(fsCharId);", 1),
]

for old, new, cnt in REPL:
    actual = text.count(old)
    assert actual == cnt, f"count mismatch ({actual}!={cnt}) for: {old[:90]}"
    text = text.replace(old, new)

# 红线禁词不新增
for w in ["待确认", "存疑", "未核实", "TODO"]:
    orig = open(P, encoding="utf-8").read().count(w)
    assert text.count(w) <= orig, f"forbidden word increased: {w}"

open(P, "w", encoding="utf-8", newline="").write(text)

# node --check
s0 = text.index("<script>") + len("<script>")
s1 = text.rindex("</script>")
js = text[s0:s1]
chk = os.path.join(ROOT, "工具脚本/一次性任务/opt20261224/check_d.js")
open(chk, "w", encoding="utf-8", newline="\n").write(js)
r = subprocess.run(["node", "--check", chk], capture_output=True, text=True)
assert r.returncode == 0, r.stderr

out = {
    "static_img_in_html_markup": len(re.findall(r"<img\b", text[text.index("<body"):text.index("<script>")])),
    "literal_img_tags_total_source": len(re.findall(r"<img\b", text)),
    "role_dialog": text.count('role="dialog"'),
    "aria_modal": text.count('aria-modal="true"'),
    "aria_label": text.count("aria-label="),
    "aria_or_role": len(re.findall(r"\b(?:aria-[\w-]+|role)=", text)),
    "reduced_motion": "@media (prefers-reduced-motion: reduce)" in text,
    "node_check": "PASS",
}
print(json.dumps(out, ensure_ascii=False))

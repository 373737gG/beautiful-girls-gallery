# -*- coding: utf-8 -*-
"""任务I：修7条图引用扩展名失效（.png→.webp）+ 升v105 + 一次性清陈旧dg_user diff
菲娜(id1395) race=人族 为用户手改，不回退（铁律5）。
每处替换 assert 命中数==1（经验库§2.1锚点替换纪律）。
"""
import io, sys

P = r"D:\zhumian\工作区\项目归档\美少女图鉴\index.html"
with io.open(P, 'r', encoding='utf-8') as f:
    t = f.read()

orig = t

# 1) 7条扩展名修复（文件名唯一，直接以 全名.png 为锚点）
pairs = [
    ("人族/鸣海兔亚_20261127_193321.png", "人族/鸣海兔亚_20261127_193321.webp"),
    ("人族/风见一姬_20261127_194357.png", "人族/风见一姬_20261127_194357.webp"),
    ("人族/神里绫华_20261127_200354.png", "人族/神里绫华_20261127_200354.webp"),
    ("魔女/爱丽丝·玛格特罗伊德_20261127_183820.png", "魔女/爱丽丝·玛格特罗伊德_20261127_183820.webp"),
    ("人族/珂莱塔_20261127_195532.png", "人族/珂莱塔_20261127_195532.webp"),
    ("魔法少女/克洛伊·冯·爱因兹贝伦_20261127_190622.png", "魔法少女/克洛伊·冯·爱因兹贝伦_20261127_190622.webp"),
    ("人族/丽娜_20261127_194931.png", "人族/丽娜_20261127_194931.webp"),
]
for old, new in pairs:
    cnt = t.count(old)
    assert cnt == 1, "锚点 %r 命中 %d 次（应为1）" % (old, cnt)
    t = t.replace(old, new, 1)

# 2) DATA_VERSION v104 → v105
old_v = "const DATA_VERSION = '20261128-v104';"
new_v = "const DATA_VERSION = '20261128-v105';"
assert t.count(old_v) == 1, "DATA_VERSION 锚点异常"
t = t.replace(old_v, new_v, 1)

# 3) 一次性清陈旧 dg_user diff（根因修复）
old_blk = """if(localStorage.getItem('dg_version') !== DATA_VERSION){
  localStorage.setItem('dg_version', DATA_VERSION);
}"""
new_blk = """if(!localStorage.getItem('dg_mig105')){
  // v105 一次性迁移（2026-11-28）：部分浏览器 dg_user diff 冻结着 11-27 转 webp 之前的旧 images 数组，
  // 每次开页 applyUserPatch 会把已失效的 .png 引用盖回数据并随保存写坏 index.html（自检15处差异的根因）。
  // 用户全部手改已随当日保存落盘 index.html，清 diff 零数据丢失。仅此一次；之后的 diff 不再清除。
  localStorage.setItem('dg_mig105','1');
  localStorage.removeItem(USER_KEY);
}
if(localStorage.getItem('dg_version') !== DATA_VERSION){
  localStorage.setItem('dg_version', DATA_VERSION);
}"""
assert t.count(old_blk) == 1, "迁移块锚点命中 %d 次" % t.count(old_blk)
t = t.replace(old_blk, new_blk, 1)

with io.open(P, 'w', encoding='utf-8', newline='') as f:
    f.write(t)

# 自证
import re
refs = re.findall(r'(人族|魔女|魔法少女)/[^"\']*?\.png', t)
bad = [r for r in re.findall(r'images:\[[^\]]*\]', t) if '.png' in r and ('_20261127_193321' in r or '_20261127_194357' in r or '_20261127_200354' in r or '_20261127_183820' in r or '_20261127_195532' in r or '_20261127_190622' in r or '_20261127_194931' in r)]
assert not bad, "仍有残留: %r" % bad
print("OK: 7 refs fixed, v105, migration inserted; bytes %d -> %d" % (len(orig.encode('utf-8')), len(t.encode('utf-8'))))

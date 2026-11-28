# -*- coding: utf-8 -*-
"""M-2 B10 入库：15人（さくらの雲3 + LOVELY×CATION 3 + Seira 1 + サヤガタリ 1 + 凸ラバース 4 + プラマイ 4）ids1593-1607 v114→v115"""
import os, re, shutil, hashlib

ROOT = r"D:\zhumian\工作区\项目归档\美少女图鉴"
CAND = os.path.join(ROOT, r"加角色工作区\20261128-任务IJK\_m2_B10_imgs")
HTML = os.path.join(ROOT, "index.html")

rows = [
 dict(id=1593, name="水神莲", source="さくらの雲＊スカアレットの恋", type="学生", cv="如月 たま", race="人族",
      desc="在浅草女校上学的下町少女，棕色及腰马尾配红发带；乖巧稳重，却被大正浪漫的风潮勾起了对恋爱与异性的好奇，一想到看男孩子就羞得满脸通红。",
      story="个人线围绕她被现代来的月城勾起的好奇心展开，讲述羞怯少女勇敢迈出的一步。",
      tags=["Galgame", "さくらの雲＊スカアレットの恋", "Cabbage Soft", "女学生", "棕发及腰马尾", "乖巧好奇"]),
 dict(id=1594, name="梅丽莎", source="さくらの雲＊スカアレットの恋", type="女仆", cv="花宮 すい", race="人族",
      desc="远子家雇佣的女仆，粉色及肩双马尾；自称正统维多利亚女仆、家务全能，红茶更是一绝，可会做的料理只有炸鱼薯条。",
      story="个人线讲述「正统女仆」之外渐渐露出的少女心，与主人家的日常越走越近。",
      tags=["Galgame", "さくらの雲＊スカアレットの恋", "Cabbage Soft", "维多利亚女仆", "粉发及肩双马尾", "自豪能干"]),
 dict(id=1595, name="所长", source="さくらの雲＊スカアレットの恋", type="侦探社长", cv="猫田 みけ", race="人族",
      desc="在帝都经营「樱桃侦探事务所」的英国人侦探，金发及腰、别着发珠；巴流术、小提琴、开锁样样精通，唯独账本上的赤字常年醒目。",
      story="个人线围绕委托与金钱攻防展开，讲述穷困侦探社的女社长的骄傲与软肋。",
      tags=["Galgame", "さくらの雲＊スカアレットの恋", "Cabbage Soft", "侦探社长", "金发及腰发珠", "精打细算"]),
 dict(id=1596, name="天濑优希", source="LOVELY×CATION", type="学生委员", cv="海乃 奏多", race="人族",
      desc="咲的同班同学，粉色长发扎成侧马尾；品学兼优运动全能的风云人物，学生会委员兼拉拉队，人气与家世都是顶级。",
      story="个人线讲述完美优等生卸下「受欢迎」的包袱、直面心意的过程。",
      tags=["Galgame", "LOVELY×CATION", "暁WORKS響", "优等生同学", "粉色侧马尾长发", "完美优等生"]),
 dict(id=1597, name="犬吠埼绫", source="LOVELY×CATION", type="游戏系后辈", cv="愛原 ちづる", race="人族",
      desc="咲的后辈，深紫色及肩马尾；总与他人保持距离、独自沉迷游戏的独狼系少女。（及肩马尾，边界收录）",
      story="个人线讲述游戏里的距离感一点点被融化的过程。",
      tags=["Galgame", "LOVELY×CATION", "暁WORKS響", "游戏系后辈", "深紫及肩马尾", "独狼 gamer"]),
 dict(id=1598, name="月冈三朝", source="LOVELY×CATION", type="体育教师", cv="まき いづみ", race="人族",
      desc="学校新任的体育教师兼游泳部顾问，金色及腰波浪长发；作为后辈兼教师双重身份登场，人气极高。",
      story="个人线讲述师生身份差之下，泳池边悄悄萌芽的恋情。",
      tags=["Galgame", "LOVELY×CATION", "暁WORKS響", "体育教师", "金色及腰波浪", "清爽大方"]),
 dict(id=1599, name="塞拉", source="ご主人様、セイラに夢みたいないちゃラブご奉仕", type="女仆", cv="花影 蛍", race="人族",
      desc="出现在春人梦中的女仆，紫色双辫垂至腰际；温柔娴静、侍奉周到，只在梦里守着主人的身边。",
      story="个人线围绕「梦中女仆」与现实的边界展开，讲述甜度超标的侍奉日常。",
      tags=["Galgame", "ご主人様、セイラに夢みたいないちゃラブご奉仕", "るび様を崇める会", "梦中女仆", "紫发双辫及腰", "温柔侍奉"]),
 dict(id=1600, name="苍樱沙耶", source="サヤガタリ -妖刀の約束-", type="刀灵", cv="楠木 ともり", race="精灵",
      desc="「サヤガタリ」的标题主角，白发长直的巫女风少女；沉静寡言，身上缠绕着与妖刀有关的因缘。",
      story="个人线围绕「妖刀之约」展开，讲述刀与人宿命相连的刀剑谭。",
      tags=["Galgame", "サヤガタリ -妖刀の約束-", "VISUAL ARTS", "刀灵", "白发长直", "沉静寡言"]),
 dict(id=1601, name="海漫华淡", source="ディメンション凸ラバース!!", type="热血后辈", cv="みたか りん", race="人族",
      desc="高节奏高张力的恋爱脑后辈，红发双马尾顶着活泼呆毛；恋爱真人秀的忠实观众，社交能力怪物级——理想型就住在隔壁的这波，她打算主动出击。",
      story="个人线讲述恋爱理论派后辈的实战初体验。",
      tags=["Galgame", "ディメンション凸ラバース!!", "CRYSTALiA", "邻居后辈", "红发双马尾呆毛", "高张力求爱"]),
 dict(id=1602, name="索菲亚·兰卡斯特", source="ディメンション凸ラバース!!", type="学生副会长", cv="葉月 ひかり", race="人族",
      desc="高傲的名门千金、学生会副会长，金发长直；好胜心强却有姐姐气质，看上谁就忍不住照顾谁——娘家似乎藏着某个秘密。",
      story="个人线围绕千金的自尊与家里的秘密展开。",
      tags=["Galgame", "ディメンション凸ラバース!!", "CRYSTALiA", "副会长千金", "金发长直", "高傲姐姐"]),
 dict(id=1603, name="崩月水仙", source="ディメンション凸ラバース!!", type="妹妹忍者", cv="しましまはかせ", race="人族",
      desc="主人公的妹妹兼助手，蓝灰渐变的长发垂至腰际；身形高挑模特身材，没有魔术师天赋却体能拔群。兄控到极点，却把爱意藏得滴水不漏。",
      story="个人线讲述「一切都有我在」的妹妹忍者悄悄溢出的真心。",
      tags=["Galgame", "ディメンション凸ラバース!!", "CRYSTALiA", "妹妹助手", "蓝灰渐变及腰", "隐形兄控"]),
 dict(id=1604, name="神宫蓝咲", source="プラマイウォーズ", type="学生", cv="遠野 そよぎ", race="人族",
      desc="神宫家的中间妹妹、千早的同班同学，蓝色及腰长直发；学业糟糕却是姐妹攻防战里最热闹的那一个。",
      story="个人线围绕神宫家姐妹与千早的胜负日常展开。",
      tags=["Galgame", "プラマイウォーズ", "ASa Project", "中间妹妹", "蓝发及腰", "热闹直率"]),
 dict(id=1605, name="神宫实乃璃", source="プラマイウォーズ", type="游戏系妹妹", cv="岡嶋 妙", race="人族",
      desc="神宫家的妹妹，粉色双马尾加多马尾造型；教室里最爱热闹、游戏时间比谁都长的元气担当。",
      story="个人线讲述胜负中毒的妹妹在恋爱里也绝不认输。",
      tags=["Galgame", "プラマイウォーズ", "ASa Project", "妹妹", "粉色多马尾", "元气好胜"]),
 dict(id=1606, name="神宫巴", source="プラマイウォーズ", type="转学生学姐", cv="桃山 いおん", race="人族",
      desc="转学而来的神宫家长姐，白发及腰；美貌与人气集于一身，也是姐妹攻防战中最强的一手。",
      story="个人线围绕转学生长姐的加入让战局升级的日常攻防。",
      tags=["Galgame", "プラマイウォーズ", "ASa Project", "转学生长姐", "白发及腰", "完美人气"]),
 dict(id=1607, name="喜多境子", source="プラマイウォーズ", type="双胞胎姐姐", cv="春河 あかり", race="人族",
      desc="千早的双胞胎姐姐，橙色及腰双马尾；喊弟弟「小千」，对靠近弟弟的女生一律亮红灯，偶尔还会反过来训一训神宫姐妹。",
      story="个人线讲述姐控双胞胎把「保护」变成「喜欢」的过程。",
      tags=["Galgame", "プラマイウォーズ", "ASa Project", "双胞胎姐姐", "橙发及腰双马尾", "重度姐控"]),
]

copied = 0
for r in rows:
    src = os.path.join(CAND, f"{r['name']}_1.jpg")
    dst_dir = os.path.join(ROOT, "images", r["race"])
    dst = os.path.join(dst_dir, f"{r['name']}_1.jpg")
    assert os.path.exists(src), f"缺图: {src}"
    if os.path.exists(dst):
        same = hashlib.md5(open(src,'rb').read()).hexdigest() == hashlib.md5(open(dst,'rb').read()).hexdigest()
        if not same:
            raise AssertionError(f"同名不同图: {dst}")
        continue
    shutil.copy2(src, dst)
    copied += 1
print(f"图片拷贝 {copied}/{len(rows)}")

lines = []
for r in rows:
    tags = ",".join(f'"{t}"' for t in r["tags"])
    lines.append(
        f'{{id:{r["id"]},name:"{r["name"]}",source:"{r["source"]}",type:"{r["type"]}",cv:"{r["cv"]}",race:"{r["race"]}",'
        f'desc:"{r["desc"]}",story:"{r["story"]}",images:["{r["race"]}/{r["name"]}_1.jpg"],tags:[{tags}]}},'
    )
block = "\n".join(lines) + "\n"

with open(HTML, "r", encoding="utf-8") as f:
    t = f.read()
m = re.search(r'\{id:1592,[^\n]*\},\n', t)
assert m and t.count(m.group(0)) == 1, "锚点 id:1592 未唯一命中"
t = t.replace(m.group(0), m.group(0) + block, 1)
old_v = "const DATA_VERSION = '20261128-v114';"
assert t.count(old_v) == 1
t = t.replace(old_v, "const DATA_VERSION = '20261128-v115';", 1)
with open(HTML, "w", encoding="utf-8", newline="") as f:
    f.write(t)
print(f"数据插入 {len(rows)} 行, v115")

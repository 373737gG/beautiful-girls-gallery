# -*- coding: utf-8 -*-
"""批次9入库：20人（Love×Holic 3 + Mama×Holic 2 + Pure×Holic 4 + うちの主 2 + 悠刻のファムファタル 5 + アルカナ・アルケミア 4）"""
import os, re, shutil, hashlib

ROOT = r"D:\zhumian\工作区\项目归档\美少女图鉴"
CAND = os.path.join(ROOT, r"加角色工作区\20261128-任务IJK\_batch9_imgs")
HTML = os.path.join(ROOT, "index.html")

rows = [
 dict(id=1573, name="苍江红音", source="Love×Holic ～魅惑の乙女と白濁カンケイ～", type="半吸血鬼", cv="ヒマリ", race="吸血鬼",
      desc="太一的同班同学，吸血鬼与雪女的混血；浅金长发配贝雷帽水手服，气质温婉又天真。因家教优渥对男性毫无戒心，误吻太一的一口血让他觉醒了「觉醒精」。",
      story="母亲命她以身体承接「觉醒精」，与太一的关系由此展开；个人线讲述教养良好的半吸血鬼第一次主动。",
      tags=["Galgame", "Love×Holic ～魅惑の乙女と白濁カンケイ～", "アトリエかぐや BARE&BUNNY", "同班同学", "浅金长发及腰", "天真温婉"]),
 dict(id=1574, name="鬼上铃鹿", source="Love×Holic ～魅惑の乙女と白濁カンケイ～", type="鬼族", cv="東 シヅ", race="魔族",
      desc="太一的学妹，鬼族名门鬼上家的千金；棕发及腰、红瞳生角，气质冷艳带刺。曾冷酷回绝太一的告白，实则傲娇不坦率。",
      story="在母亲夜叉授意下设法缠住太一，让鬼族独占「觉醒精」；个人线讲述冷面学妹从回绝到沦陷的转变。",
      tags=["Galgame", "Love×Holic ～魅惑の乙女と白濁カンケイ～", "アトリエかぐや BARE&BUNNY", "后辈大小姐", "棕发及腰红瞳生角", "冷艳傲娇"]),
 dict(id=1575, name="塞拉·A·仙贺", source="Love×Holic ～魅惑の乙女と白濁カンケイ～", type="龙娘", cv="手塚 りょうこ", race="龙族",
      desc="龙族之女，祖母与父亲是来自海外的龙，深肤色与异国气质醒目；白紫相间的高马尾及腰，额侧生角。性格大大咧咧不负责任，实则豪爽重情。",
      story="亚人里顶尖的龙族对「觉醒精」毫无兴趣，却对太一见倾心加入争夺战；个人线围绕离家出走的辣妹龙的直球恋爱。",
      tags=["Galgame", "Love×Holic ～魅惑の乙女と白濁カンケイ～", "アトリエかぐや BARE&BUNNY", "辣妹同级生", "白紫高马尾及腰", "豪爽直率"]),
 dict(id=1576, name="苍江舞冻", source="Mama×Holic ～魅惑のママと甘々カンケイ～", type="雪女", cv="綾音 まこ", race="魔族",
      desc="红音的母亲，雪女，三十七岁却年轻得不像人妻；蓝色及腰长直发。IDF 四议长之一、苍江家代理当主，强势精明又孩子气地争强好胜。",
      story="为唤醒昏迷的红音需要「万能 Holic 牛奶」，作为候选的她主动接近太一；个人线讲述人妻雪女的积极攻势。",
      tags=["Galgame", "Mama×Holic ～魅惑のママと甘々カンケイ～", "アトリエかぐや BARE&BUNNY", "人妻当主", "蓝直及腰长发", "强势主动"]),
 dict(id=1577, name="鬼上夜叉", source="Mama×Holic ～魅惑のママと甘々カンケイ～", type="鬼族", cv="榛名 れん", race="魔族",
      desc="铃鹿的母亲，鬼族；紫发长及脚踝、生角。鬼条集团总经理兼温泉旅馆老板娘，不当班时豪爽随和，为母时深情满满。",
      story="学生时代起就与舞冻是死对头，事事都要争个高下；把太一当准女婿溺爱，圣乳事件后这份感情全面爆发。",
      tags=["Galgame", "Mama×Holic ～魅惑のママと甘々カンケイ～", "アトリエかぐや BARE&BUNNY", "老板娘人妻", "紫发及踝生角", "豪爽宠溺"]),
 dict(id=1578, name="阿尔露", source="Pure×Holic ～純潔乙女と婚姻カンケイ！？～", type="独角兽娘", cv="風鈴 みすず", race="兽耳娘",
      desc="圣独角兽族的少女，额生独角、紫色丸子头垂及腰；本该选中纯洁无垢的男性作终身伴侣，不知为何却选定了太一。温婉端庄的大和抚子。",
      story="个人线讲述神圣独角兽族的婚约在纯情与使命之间的摇摆。",
      tags=["Galgame", "Pure×Holic ～純潔乙女と婚姻カンケイ！？～", "アトリエかぐや BARE&BUNNY", "婚约者", "紫发丸子头及腰独角", "温婉忠诚"]),
 dict(id=1579, name="阿斯特莱亚", source="Pure×Holic ～純潔乙女と婚姻カンケイ！？～", type="妖精", cv="和央 きりか", race="精灵",
      desc="妖精族的世界级名模，白发长直、碧色瞳、尖耳；美得令男性却步，却是族中第一个对主人公动心的。开朗直率、亲和力满点。",
      story="个人线讲述遥不可及的妖精名模为何独独向主人公敞开心扉。",
      tags=["Galgame", "Pure×Holic ～純潔乙女と婚姻カンケイ！？～", "アトリエかぐや BARE&BUNNY", "名模", "白发长直尖耳", "开朗亲和"]),
 dict(id=1580, name="哈托尔", source="Pure×Holic ～純潔乙女と婚姻カンケイ！？～", type="牛娘", cv="榎本 ねむ", race="兽耳娘",
      desc="圣牛族祭司兼族长，白发及腰、琥珀色瞳、头生牛角，小麦肤色身材丰腴。沉静温柔，但特殊能力让她只对命定之人动情。",
      story="个人线围绕「只对命定者动情」的能力与太一的相性展开。",
      tags=["Galgame", "Pure×Holic ～純潔乙女と婚姻カンケイ！？～", "アトリエかぐや BARE&BUNNY", "祭司族长", "白发及腰牛角", "沉静温柔"]),
 dict(id=1581, name="摩根·内凡", source="Pure×Holic ～純潔乙女と婚姻カンケイ！？～", type="魔术师", cv="冬峰 小鈴", race="魔女",
      desc="后辈们的导师，传闻寿命极长的大魔法师，两千年高龄；棕发长直、单眼眼罩。平日懒散，对感兴趣的事才会来劲，实则天才魔术师兼炼金术师。",
      story="个人线讲述千年惯例之外的新鲜事如何勾起大魔法师的兴致。",
      tags=["Galgame", "Pure×Holic ～純潔乙女と婚姻カンケイ！？～", "アトリエかぐや BARE&BUNNY", "导师", "棕发长直眼罩", "慵懒好奇"]),
 dict(id=1582, name="水无月爱瑠", source="うちの主は妖怪の常識を知らない", type="鬼族", cv="小波 すず", race="魔族",
      desc="鬼族的大小姐，黑发双辫及腰、红瞳生角，白皙娇小的身板总带着大小姐派头；嘴硬心软，被捉弄时最容易炸毛。",
      story="个人线讲述鬼族大小姐放下架子、坦率面对心意的过程。",
      tags=["Galgame", "うちの主は妖怪の常識を知らない", "あざらしそふと+1", "大小姐", "黑发双辫及腰生角", "傲娇"]),
 dict(id=1583, name="丹羽风薰", source="うちの主は妖怪の常識を知らない", type="魅魔", cv="橘 まお", race="魔族",
      desc="宅邸的魅魔女仆前辈，紫发波浪垂至腰际、身后拖着恶魔尾巴；干练强势，捉弄人是日常。家务万能，连吸尘器都挥得虎虎生风。",
      story="个人线讲述魅魔女仆的捉弄逐渐变成心动的过程。",
      tags=["Galgame", "うちの主は妖怪の常識を知らない", "あざらしそふと+1", "女仆前辈", "紫发波浪及腰魔尾", "强势促狭"]),
 dict(id=1584, name="玛丽戈尔德", source="悠刻のファムファタル", type="女仆", cv="花月 さや", race="人族",
      desc="馆内的客房女仆，金发及腰、绿瞳，谈吐温婉有礼；以侍奉客人为乐，无客可接时也会默默尽责，出身气质俨然名家千金。",
      story="主人公到来后有了用武之地，还因他的书稿开始涉猎小说；个人线讲述事事有求必应的客房女仆的真心。",
      tags=["Galgame", "悠刻のファムファタル", "Escu:de", "客房女仆", "金发及腰", "温婉有礼"]),
 dict(id=1585, name="迷迭香", source="悠刻のファムファタル", type="女仆", cv="乙倉 由依", race="人族",
      desc="馆里的女仆长，红发高马尾、青碧色瞳；社交圆滑八面玲珑，玩笑不断却守住分寸，谈判桌上的老练与外表完全不符。",
      story="主人不在时由她掌管馆中一切；个人线讲述女仆长可靠背后的俏皮一面。",
      tags=["Galgame", "悠刻のファムファタル", "Escu:de", "女仆长", "红发高马尾", "八面玲珑"]),
 dict(id=1586, name="薰衣草", source="悠刻のファムファタル", type="女仆", cv="霧島 はるな", race="人族",
      desc="负责全馆清扫与洗涤、兼管中庭的女仆，紫发紫瞳，女仆装由和服改造别具一格。寡言少语却好奇心旺盛，把中庭的植物当孩子疼。",
      story="个人线讲述对墙外世界满怀好奇的安静女仆与主人公的距离拉近。",
      tags=["Galgame", "悠刻のファムファタル", "Escu:de", "清扫女仆", "紫长发和风女仆装", "寡言好奇"]),
 dict(id=1587, name="黑百合", source="悠刻のファムファタル", type="女仆", cv="ヒマリ", race="人族",
      desc="掌管厨房的黑发女仆，姬发式低马尾垂至腰际、红瞳和风哥特装；和洋料理无所不能，还照管着薰衣草的花园。看似最年幼，年龄却藏着惊喜——本人毫不遮掩。",
      story="对电视与现代书一窍不通却熟读古典；个人线围绕她盯上主人公笔下的「故事」展开。",
      tags=["Galgame", "悠刻のファムファタル", "Escu:de", "主厨女仆", "黑发姬发式低马尾及腰", "元气神秘"]),
 dict(id=1588, name="阿玛丽莉丝", source="悠刻のファムファタル", type="女仆", cv="金松 由華", race="人族",
      desc="一身纯白装束的自封夜间看守人，只在日落后现身，白直发、琥珀色瞳。畏惧阳光、白天蛰居暗室，精通药学与占卜，还会替主人公留意身体状况。",
      story="个人线围绕夜之看守人的职责与畏惧阳光的缘由展开。",
      tags=["Galgame", "悠刻のファムファタル", "Escu:de", "夜间看守人", "白发长直", "神秘沉静"]),
 dict(id=1589, name="琉璃·P·特奥弗拉斯托斯", source="アルカナ・アルケミア", type="店主", cv="天知 遥", race="人族",
      desc="老铺炼金铺的年轻女主人，蓝发及腰、蓝瞳，一百四十四公分的小个子大姐姐。为复兴被时代冷落的炼金术四处奔走，对主人公是操碎了心的青梅竹马。",
      story="个人线讲述青梅竹马的店主与主人公一同重振炼金铺的日常。",
      tags=["Galgame", "アルカナ・アルケミア", "Lump of Sugar", "炼金店主", "蓝发及腰", "温柔操心"]),
 dict(id=1590, name="菲涅", source="アルカナ・アルケミア", type="人造人", cv="さとうてまり", race="机娘",
      desc="主人公一行意外造出的人造人少女，金发及腰、兽耳兽尾，紫瞳。温顺散漫又对万事好奇，毫无心机的亲和力人见人爱。如今住在琉璃处，作为炼金铺的看板娘帮忙看店。",
      story="个人线讲述意外诞生的看板娘在炼金铺里的日常与归属。",
      tags=["Galgame", "アルカナ・アルケミア", "Lump of Sugar", "看板娘", "金发及腰兽耳", "温顺好奇"]),
 dict(id=1591, name="春若叶音", source="アルカナ・アルケミア", type="炼金学徒", cv="歩 サラ", race="人族",
      desc="来学炼金术的认真后辈，紫发长直、蓝瞳，发间簪花；事事较真反被大家的性子摆布。自学成才却一次炼成也没成功过，为此和身材一样让她耿耿于怀。",
      story="个人线讲述屡败屡战的后辈学徒与主人公的炼金日常。",
      tags=["Galgame", "アルカナ・アルケミア", "Lump of Sugar", "后辈学徒", "紫发长直簪花", "认真较真"]),
 dict(id=1592, name="柳濑彩良", source="アルカナ・アルケミア", type="炼金术师", cv="おと町", race="人族",
      desc="一流炼金术师，橙发及肩、紫瞳；沉静成熟又促狭爱捉弄人，看上谁就逗谁。被琉璃的无理要求折腾着炼出一堆奇奇怪怪的东西。",
      story="个人线围绕冷静术师被搅进种种离谱委托的日常展开。",
      tags=["Galgame", "アルカナ・アルケミア", "Lump of Sugar", "一流术师", "橙发及肩", "沉静促狭"]),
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
m = re.search(r'\{id:1572,[^\n]*\},\n', t)
assert m and t.count(m.group(0)) == 1, "锚点 id:1572 未唯一命中"
t = t.replace(m.group(0), m.group(0) + block, 1)
old_v = "const DATA_VERSION = '20261128-v113';"
assert t.count(old_v) == 1
t = t.replace(old_v, "const DATA_VERSION = '20261128-v114';", 1)
with open(HTML, "w", encoding="utf-8", newline="") as f:
    f.write(t)
print(f"数据插入 {len(rows)} 行, v114")

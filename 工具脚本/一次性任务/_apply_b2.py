# -*- coding: utf-8 -*-
"""批次2入库：22人（甜蜜女友3+12の月のイヴ3+恋愛ルセット4+初恋1/1 5+ソレヨリノ前奏詩3+染红的街道4）"""
import os, re, shutil, io

ROOT = r"D:\zhumian\工作区\项目归档\美少女图鉴"
CAND = os.path.join(ROOT, r"加角色工作区\20261128-任务IJK\_batch2_imgs")
HTML = os.path.join(ROOT, "index.html")

rows = [
 dict(id=1422, name="上林圣", source="甜蜜女友", type="学姐", cv="真中 海", race="人族",
      desc="与主人公同居的学姐，棕色长直发配罕见的异色瞳；温婉之下藏着一股不服输的劲。初代甜蜜女友三线女主之一。",
      story="个人线讲述同居生活中两颗心越靠越近的过程；FD 甜蜜女友+ 另有婚后线。",
      tags=["Galgame", "甜蜜女友", "あざらしそふと", "学姐", "棕长发异色瞳", "温柔"]),
 dict(id=1423, name="星川小春", source="甜蜜女友", type="看板娘", cv="秋野 花", race="人族",
      desc="主人公打工地点的看板娘级后辈，腰部以上的茶色波浪发配上元气笑容；是店里最有人气的一道风景。",
      story="三线之一，个人线讲述后辈对前辈从仰慕到告白的心意落地。",
      tags=["Galgame", "甜蜜女友", "あざらしそふと", "看板娘", "茶色长波浪", "元气"]),
 dict(id=1424, name="高社纱雪", source="甜蜜女友", type="巫女大小姐", cv="木村 あやか", race="人族",
      desc="高社家的巫女大小姐，黑色及腰长发扎成侧马尾；仪态端庄却有出人意料的粘人一面。FD 中另有婚后线。",
      story="三线之一，个人线讲述大小姐放下矜持、认真谈一场恋爱的过程。",
      tags=["Galgame", "甜蜜女友", "あざらしそふと", "巫女大小姐", "黑发及腰侧马尾", "端庄"]),
 dict(id=1425, name="椎名瑞花", source="12月的EVE", type="主线女主", cv="山田 ゆな", race="人族",
      desc="椎名家的姐姐，粉色腰部波浪长发；队伍里最年长、身材也最出挑。性格松弛散漫，却在关键时刻靠得住。",
      story="开局选定后进入其个人线，讲述两人在十二月里的同居与相依。",
      tags=["Galgame", "12月的EVE", "minori", "主线女主", "粉发腰长波浪", "松弛感"]),
 dict(id=1426, name="椎名杏铃", source="12月的EVE", type="主线女主", cv="雪味 ちよこ", race="人族",
      desc="椎名家的妹妹，与姐姐正相反：功课不行、家务全能，活力满满的健康派。紫灰长发是她的标志。",
      story="开局选定后进入其个人线，讲述笨手笨脚却也全心全意的姐妹之恋。",
      tags=["Galgame", "12月的EVE", "minori", "主线女主", "紫灰长发", "元气"]),
 dict(id=1427, name="宇奈原由纪", source="12月的EVE", type="转学生", cv="楠原 ゆい", race="人族",
      desc="金发长直的元气转学生，来得突然、笑得灿烂；是本作三位可选女主中的第三位。",
      story="开局选定后进入其个人线，讲述转学生把主人公平淡的十二月搅出涟漪的故事。",
      tags=["Galgame", "12月的EVE", "minori", "转学生", "金发长直", "元气"]),
 dict(id=1428, name="键由枫花", source="与你相恋的恋爱Recette", type="同学", cv="和葉", race="人族",
      desc="主人公的同班同学，黑灰紫渐变色的长发编成双马尾，十分抓眼；喜欢草莓大福，课余总在找好吃的。",
      story="四人无顺序锁的路线之一，通关全部四人后回收完整后日谈。",
      tags=["Galgame", "与你相恋的恋爱Recette", "UNiSONSHIFT", "同学", "渐变编发双马尾", "吃货"]),
 dict(id=1429, name="大园柚姬", source="与你相恋的恋爱Recette", type="大小姐", cv="風音", race="人族",
      desc="生徒会里的大小姐，金粉色的长发华丽又柔软；嗜甜如命，却从没亲手做过点心。",
      story="四人无顺序锁的路线之一，个人线从「一起做点心」开始。",
      tags=["Galgame", "与你相恋的恋爱Recette", "UNiSONSHIFT", "大小姐", "金粉超长发", "嗜甜"]),
 dict(id=1430, name="白咲美绘瑠", source="与你相恋的恋爱Recette", type="糕点师", cv="みる", race="人族",
      desc="法日混血的天才糕点师，甜点制作无师自通，考试常年全校第一；同时是理事长的女儿。唯一缺点：能躺着绝不站着。",
      story="四人无顺序锁的路线之一，讲述天才少女懒得动心、却还是动了心的故事。",
      tags=["Galgame", "与你相恋的恋爱Recette", "UNiSONSHIFT", "糕点师", "淡紫超长双马尾", "天才懒人"]),
 dict(id=1431, name="橘乃乃花", source="与你相恋的恋爱Recette", type="青梅竹马", cv="みたか りん", race="人族",
      desc="面包店家的青梅竹马，粉色长发元气满满；做起点心来专注力惊人，床头永远堆着少女漫画。",
      story="四人无顺序锁的路线之一，讲述青梅竹马「想成为恋人」的一小步。",
      tags=["Galgame", "与你相恋的恋爱Recette", "UNiSONSHIFT", "青梅竹马", "粉长发", "元气"]),
 dict(id=1432, name="真加边碧", source="初恋1/1", type="学生会长", cv="一色 ヒカル", race="人族",
      desc="星奏学院的学生会长、主人公的学姐；如同漫画里走出来的无缺点优等生，举止端正又不失温和，自带令人仰望的气场。白色及腰长直发。",
      story="三主线之一，个人线讲述完美学姐卸下「会长面具」的恋爱。",
      tags=["Galgame", "初恋1/1", "tone work's", "学生会长", "白发及腰长直", "优等生"]),
 dict(id=1433, name="森野雪乃", source="初恋1/1", type="青梅竹马", cv="小倉 結衣", race="人族",
      desc="主人公的青梅竹马兼图书委员，橙色长发半扎成双马尾；温柔到能把周围人烘得暖暖的，是少女漫画的重度爱好者。",
      story="三主线之一，讲述青梅竹马间那份「近在身边反而说不出口」的心意。",
      tags=["Galgame", "初恋1/1", "tone work's", "青梅竹马", "橙发半扎双马尾", "温柔"]),
 dict(id=1434, name="鸫崎摩耶", source="初恋1/1", type="问题学生", cv="真中 海", race="人族",
      desc="主人公的同班同学，标准的三无系少女；迟到早退是日常，全校公认的问题学生。曾是小有名气的天才童星。",
      story="从 SAVE 分歧进入的个人线，讲述三无少女重新对世界亮起灯的过程。",
      tags=["Galgame", "初恋1/1", "tone work's", "问题学生", "棕长发", "三无"]),
 dict(id=1435, name="藤川瑠奈", source="初恋1/1", type="青梅竹马", cv="桃井 いちご", race="人族",
      desc="低一年级的小青梅竹马，粉色及肩短发配一根呆毛；因小时候受主人公照顾而一直仰慕着他，怎么看都藏不住心事。",
      story="三主线之一，讲述小个子女生的、比谁都认真的初恋。",
      tags=["Galgame", "初恋1/1", "tone work's", "青梅竹马", "粉发及肩呆毛", "仰慕"]),
 dict(id=1436, name="月岛叶", source="初恋1/1", type="前篮球部王牌", cv="夏野 こおり", race="人族",
      desc="主人公的同班同学，曾是篮球部的王牌；因要帮衬家里而搁置了部活。红色及肩短发扎一侧小马尾，好胜又爱逞强。",
      story="从 SAVE 分歧进入的个人线，讲述重新站上球场的心意与恋爱。",
      tags=["Galgame", "初恋1/1", "tone work's", "前篮球部王牌", "红发及肩侧马尾", "好胜"]),
 dict(id=1437, name="姬野永远", source="ソレヨリノ前奏詩", type="优等生", cv="くすはら ゆい", race="人族",
      desc="主人公的同班优等生，不想与任何人交心；唯独她的心，主人公读不出来。黑发及腰的长直发衬得她疏离而安静。",
      story="最终周解锁的真结局线（永遠线），是整部作品的核心。",
      tags=["Galgame", "ソレヨリノ前奏詩", "minori", "优等生", "黑长直", "读不到心"]),
 dict(id=1438, name="佐仓井真响", source="ソレヨリノ前奏詩", type="青梅竹马", cv="春田 花音", race="人族",
      desc="主人公的青梅竹马，性格开朗率直，男女之间都吃得开；棕长发扎起的马尾是她活力的标志。",
      story="一周目可选的个人线之一，讲述青梅竹马之间「早就该说出口」的那句话。",
      tags=["Galgame", "ソレヨリノ前奏詩", "minori", "青梅竹马", "棕长发马尾", "开朗"]),
 dict(id=1439, name="都筑遥", source="ソレヨリノ前奏詩", type="人气后辈", cv="日向 美紅", race="人族",
      desc="校内人气数一数二的后辈，亲和爱笑、男生缘极佳；其实一直被病痛缠绕，仍在笑着撑住每一天。淡紫色及腰长发。",
      story="一周目可选的个人线之一，讲述笑着的人身后那条看不见的线。",
      tags=["Galgame", "ソレヨリノ前奏詩", "minori", "人气后辈", "淡紫及腰长发", "强颜欢笑"]),
 dict(id=1440, name="长濑凑", source="染红的街道", type="义妹", cv="水沢 光", race="人族",
      desc="主人公准一的妹妹，低一年级的高中生；家务万能、成绩优异，毒舌起来毫不留情，棕色长发扎成侧马尾。",
      story="个人线讲述兄妹间从日常斗嘴到正视心意的过程。",
      tags=["Galgame", "染红的街道", "feng", "义妹", "棕侧马尾长发", "毒舌"]),
 dict(id=1441, name="雾生司", source="染红的街道", type="青梅竹马", cv="本山 美奈", race="人族",
      desc="准一同班的青梅竹马，新闻部部员；性格活泼、好奇心旺盛，八卦消息永远比谁都灵通。",
      story="个人线讲述最爱凑热闹的她，第一次认真对待自己的心事。",
      tags=["Galgame", "染红的街道", "feng", "青梅竹马", "棕发侧马尾", "活泼"]),
 dict(id=1442, name="橘美琴", source="染红的街道", type="网球部前辈", cv="佐本 二厘", race="人族",
      desc="三年级的网球部前辈，红棕色长发扎成元气双马尾；路线需通关其他女主线后解禁。",
      story="解禁型个人线，讲述看似洒脱的前辈其实也有放不下的那颗心。",
      tags=["Galgame", "染红的街道", "feng", "网球部前辈", "红棕双马尾长发", "洒脱"]),
 dict(id=1443, name="片桐优姬", source="染红的街道", type="未婚妻", cv="風音", race="人族",
      desc="因父辈安排与主人公缔结婚约的转学生大小姐；灰发及肩，美貌出众却因此屡遭纠缠——与准一的相遇正是从解围开始的。",
      story="主线女主角，个人线为最后进入的優姫线；讲述政治婚约如何变成真心相恋。",
      tags=["Galgame", "染红的街道", "feng", "未婚妻", "灰发及肩", "大小姐"]),
]

copied = 0
for r in rows:
    src = os.path.join(CAND, f"{r['name']}_1.jpg")
    dst_dir = os.path.join(ROOT, "images", r["race"])
    dst = os.path.join(dst_dir, f"{r['name']}_1.jpg")
    assert os.path.exists(src), f"缺图: {src}"
    assert not os.path.exists(dst), f"已存在: {dst}"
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

with io.open(HTML, "r", encoding="utf-8") as f:
    t = f.read()
m = re.search(r'\{id:1421,[^\n]*\},\n', t)
assert m and t.count(m.group(0)) == 1, "锚点 id:1421 未唯一命中"
t = t.replace(m.group(0), m.group(0) + block, 1)
old_v = "const DATA_VERSION = '20261128-v106';"
assert t.count(old_v) == 1
t = t.replace(old_v, "const DATA_VERSION = '20261128-v107';", 1)
with io.open(HTML, "w", encoding="utf-8", newline="") as f:
    f.write(t)
print(f"数据插入 {len(rows)} 行, v107")

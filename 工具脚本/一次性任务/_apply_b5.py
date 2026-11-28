# -*- coding: utf-8 -*-
"""批次5入库：23人（Rewrite5+琉璃色5+月东日西5+秽翼5+鬼捉本体3；鬼捉FD鈴鹿无VNDB条目且官网失效→待确认）"""
import os, re, shutil, io

ROOT = r"D:\zhumian\工作区\项目归档\美少女图鉴"
CAND = os.path.join(ROOT, r"加角色工作区\20261128-任务IJK\_batch5_imgs")
HTML = os.path.join(ROOT, "index.html")

rows = [
 dict(id=1487, name="神户小鸟", source="Rewrite", type="风纪委员", cv="斎藤 千和", race="人族",
      desc="主人公的同班同学兼风纪委员，棕色双麻花辫；天然呆与毒舌并存的背地里有超乎常人的行动力，书包里永远装着谜之道具。",
      story="最初开放的个人线（小鳥ルート），讲述两个人一起守护「日常」的约定。",
      tags=["Galgame", "Rewrite", "Key", "风纪委员", "棕发双麻花辫及腰", "天然呆"]),
 dict(id=1488, name="千里朱音", source="Rewrite", type="学生会长", cv="喜多村 英梨", race="魔女",
      desc="超行政组织的学生会长，淡棕色超长发；全校无人敢惹的「学生会支配者」，实则是身怀异能的最强人物。",
      story="通关四线后解锁的个人线，讲述研究会的真相与她背负的孤独。",
      tags=["Galgame", "Rewrite", "Key", "学生会长", "淡棕超长发", "强势"]),
 dict(id=1489, name="中津静流", source="Rewrite", type="主人公同班", cv="すずき けいこ", race="人族",
      desc="金发及腰双马尾的少女，左眼戴着眼罩；性格温柔乖巧，身世却是全作最沉重的那个。",
      story="通关四线后解锁的个人线（静流ルート），讲述她想「像普通人一样生活」的心愿。",
      tags=["Galgame", "Rewrite", "Key", "同班同学", "金发双马尾及腰眼罩", "温柔"]),
 dict(id=1490, name="此花露西娅", source="Rewrite", type="班长", cv="朝樹 りさ", race="人族",
      desc="自封的班长，紫黑色及腰长发扎成单马尾；阳光乐天的表象下，藏着无法碰触他人的诅咒。",
      story="通关四线后解锁的个人线（ルチアルート），讲述诅咒少女第一次被「碰到」的瞬间。",
      tags=["Galgame", "Rewrite", "Key", "班长", "紫黑单马尾及腰", "阳光"]),
 dict(id=1491, name="凤千早", source="Rewrite", type="同班同学", cv="篠宮 沙弥", race="人族",
      desc="主人公的同班同学，橙红色及腰长直发；「难以接近的美人」，实则因家族武学而活成了机器人，笑点独特得惊人。",
      story="最初开放的个人线之一（ちはやルート），讲述武学少女学会把心交给别人。",
      tags=["Galgame", "Rewrite", "Key", "同班同学", "橙红长直及腰", "面瘫"]),
 dict(id=1492, name="鹰见泽菜月", source="更胜黎明前的琉璃色", type="神社女儿", cv="氷青", race="人族",
      desc="鹰见泽神社的女儿，棕色及腰长发；主人公的同班同学，家里经营神社兼咖啡店，元气且爱操心。",
      story="本体四线之一（菜月ルート），讲述神社少女与月来客的日常恋爱。",
      tags=["Galgame", "更胜黎明前的琉璃色", "AUGUST", "神社女儿", "棕发及腰", "元气"]),
 dict(id=1493, name="穗积纱耶香", source="更胜黎明前的琉璃色", type="大小姐", cv="黒河 奈美", race="人族",
      desc="同班的大小姐，金棕长发编成发辫垂过胸口；温柔娴静，对主人公的理解比谁都深。",
      story="本体四线之一（さやかルート），讲述大小姐的两难与真心。",
      tags=["Galgame", "更胜黎明前的琉璃色", "AUGUST", "大小姐", "金棕编发长发", "娴静"]),
 dict(id=1494, name="莉丝莉特·诺艾尔", source="更胜黎明前的琉璃色", type="神秘少女", cv="伊藤 静", race="人族",
      desc="寄宿在主人公家的神秘少女，金色超长发；来历成谜、言语稀少，是全作最深处的关键人物。",
      story="全女主线通关后解锁的隐藏线（リースルート），讲述她真正的名字与归处。",
      tags=["Galgame", "更胜黎明前的琉璃色", "AUGUST", "神秘少女", "金色超长发", "寡言"]),
 dict(id=1495, name="埃丝特尔·弗蕾西亚", source="更胜黎明前的琉璃色", type="谜之公主", cv="佐本 二厘", race="人族",
      desc="粉紫色超长发的谜之公主，路线属家用机版与 PC 复刻版（Brighter than dawning blue）追加；天真烂漫，身份与月球史息息相关。",
      story="复刻版追加线（エステルルート），讲述她与达哉跨越身份的约定。",
      tags=["Galgame", "更胜黎明前的琉璃色", "AUGUST", "谜之公主", "粉紫超长发", "天真"]),
 dict(id=1496, name="辛西娅·马格里特", source="更胜黎明前的琉璃色～Moonlight Cradle～", type="FD新增女主", cv="遠野 そよぎ", race="人族",
      desc="FD「Moonlight Cradle」新增女主，金色长发；在与主人公的再会中走出属于自己的那条路。",
      story="FD 新增个人线（シンシアルート），讲述新生活里重新发芽的恋情。",
      tags=["Galgame", "更胜黎明前的琉璃色～Moonlight Cradle～", "AUGUST", "FD新增女主", "金色长发", "明朗"]),
 dict(id=1497, name="天崎美琴", source="月は東に日は西に", type="转学生", cv="", race="人族",
      desc="某天从天而降的转学生，红色双马尾垂到腰际；性格乐天爱甜食，天文部的灵魂人物，身世是全作最大的谜。（PC 原版无配音记录）",
      story="六条路线之一（美琴ルート），讲述坠入日常的少女与守护她的日常。",
      tags=["Galgame", "月は東に日は西に", "AUGUST", "转学生", "红色双马尾及腰", "乐天"]),
 dict(id=1498, name="藤枝保奈美", source="月は東に日は西に", type="青梅竹马", cv="", race="人族",
      desc="每天来叫主人公起床的青梅竹马，浅棕色长发垂过胸口；料理达人，把「照顾他」活成了习惯。（PC 原版无配音记录）",
      story="六条路线之一（保奈美ルート），讲述青梅竹马想从「习惯」变成「恋爱」。",
      tags=["Galgame", "月は東に日は西に", "AUGUST", "青梅竹马", "浅棕长发过胸", "照顾人"]),
 dict(id=1499, name="涩垣茉理", source="月は東に日は西に", type="表妹", cv="", race="人族",
      desc="主人公的表妹，金色及腰双马尾；元气满满满脑子打工，家里蹲着两个「不省心」的大人，反而是她在撑起家。（PC 原版无配音记录）",
      story="六条路线之一（茉理ルート），讲述可靠表妹偶尔也想撒娇。",
      tags=["Galgame", "月は東に日は西に", "AUGUST", "表妹", "金色双马尾及腰", "可靠"]),
 dict(id=1500, name="野乃原结", source="月は東に日は西に", type="班主任", cv="", race="人族",
      desc="主人公的班主任，身材娇小得像学生，棕色长发；被学生们疼爱着的「迷你老师」，天文部顾问。（PC 原版无配音记录）",
      story="六条路线之一（結ルート），讲述学生与老师跨越身份的恋爱。",
      tags=["Galgame", "月は東に日は西に", "AUGUST", "班主任", "棕长发娇小", "被疼爱"]),
 dict(id=1501, name="仁科恭子", source="月は東に日は西に", type="保健医", cv="", race="人族",
      desc="学校的年轻保健医，棕色长发通常盘起；爱捉弄人的大姐姐，与柚子是挚友。（PC 原版无配音记录）",
      story="六条路线之一（恭子ルート），讲述校医室里开始的、不那么「卫生」的恋爱。",
      tags=["Galgame", "月は東に日は西に", "AUGUST", "保健医", "棕长发盘发", "爱捉弄人"]),
 dict(id=1502, name="菲奥奈·希尔瓦莉亚", source="秽翼的尤斯蒂娅", type="翼狩队队长", cv="橘 桜", race="天使",
      desc="翼狩队的年轻队长，浅金长发垂过胸口；纪律严明的天使一族，把职责看得比什么都重，却在诺瓦斯的尘埃里学会怀疑规则。",
      story="六条路线之一（フィオネルート），讲述秩序的守护者面对秩序的裂缝。",
      tags=["Galgame", "秽翼的尤斯蒂娅", "AUGUST", "翼狩队队长", "浅金长发过胸", "纪律"]),
 dict(id=1503, name="艾莉丝·芙洛拉莉亚", source="秽翼的尤斯蒂娅", type="娼馆区医生", cv="篠宮 聖美", race="人族",
      desc="娼馆区的医生，浅棕及腰长发；温柔的诊疗背后是背负了太多生死的疲惫，是『不净街区』里少有的干净的人。",
      story="六条路线之一（エリスルート），讲述在绝望之地互相取暖的两颗心。",
      tags=["Galgame", "秽翼的尤斯蒂娅", "AUGUST", "医生", "浅棕及腰长发", "疲惫温柔"]),
 dict(id=1504, name="柯蕾特·安娜斯塔西娅", source="秽翼的尤斯蒂娅", type="圣女", cv="遠野 そよぎ", race="人族",
      desc="第 29 代圣女，银白超长发；公开场合被称作「イレーヌ」， VNDB 记名コレット——两个名字是同一个人。被供奉也囚禁着的信仰象征。",
      story="六条路线之一（イレーヌ＝コレットルート），讲述圣女作为「人」的那一面。",
      tags=["Galgame", "秽翼的尤斯蒂娅", "AUGUST", "圣女", "银白超长发", "被囚禁者"]),
 dict(id=1505, name="拉薇莉亚", source="秽翼的尤斯蒂娅", type="圣女侍女", cv="桐谷 華", race="人族",
      desc="侍奉圣女的侍女，粉紫色过肩及胸长发；忠厚温顺，把一生都押在了主人的轮椅旁。",
      story="六条路线之一（ラヴィリアルート），讲述侍女自己的、从未说出口的愿望。",
      tags=["Galgame", "秽翼的尤斯蒂娅", "AUGUST", "圣女侍女", "粉紫及胸长发", "忠厚"]),
 dict(id=1506, name="莉西亚·德·诺瓦斯·尤莉", source="秽翼的尤斯蒂娅", type="公主", cv="海老原 柚葉", race="人族",
      desc="诺瓦斯·尤莉家的公主，金色及腰双马尾；高傲任性却直率可爱，把凯伊姆当作「专属仆人」使唤着使唤着就当了真。",
      story="六条路线之一（リシアルート），讲述落难的公主与她的「仆人」。",
      tags=["Galgame", "秽翼的尤斯蒂娅", "AUGUST", "公主", "金色双马尾及腰", "高傲直率"]),
 dict(id=1507, name="吉备津宫灯", source="おにごっこ！", type="桃太郎末裔", cv="岡嶋 妙", race="人族",
      desc="桃太郎末裔「鬼讨伐队」的一员，黑紫色超长直发；认真要强的队长气质，把驱鬼当作毕生使命——直到目标变成了身边的他。",
      story="四线之一（灯ルート），讲述驱鬼少女与「鬼」的宿命翻转。",
      tags=["Galgame", "おにごっこ！", "ALcot", "桃太郎末裔", "黑紫超长直", "认真要强"]),
 dict(id=1508, name="西园寺乙女", source="おにごっこ！", type="乙姬末裔", cv="北見 六花", race="人族",
      desc="乙姬末裔的千金，银白超长发；温婉大气的大小姐，龙宫一族的立场让她与灯针锋相对。",
      story="通关三线后解锁的个人线（乙女ルート），讲述两族之争下的恋人心意。",
      tags=["Galgame", "おにごっこ！", "ALcot", "乙姬末裔", "银白超长发", "温婉"]),
 dict(id=1509, name="住吉暮叶", source="おにごっこ！", type="一寸法師末裔", cv="青葉 りんご", race="人族",
      desc="一寸法師末裔的金发及腰双马尾少女，社团里最小的存在；怕生爱哭，却有着谁也比不了的一颗真心。",
      story="四线之一（暮葉ルート），讲述胆小学生鼓起勇气的那一场「捉迷藏」。",
      tags=["Galgame", "おにごっこ！", "ALcot", "一寸法師末裔", "金色双马尾及腰", "怕生"]),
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
m = re.search(r'\{id:1486,[^\n]*\},\n', t)
assert m and t.count(m.group(0)) == 1, "锚点 id:1486 未唯一命中"
t = t.replace(m.group(0), m.group(0) + block, 1)
old_v = "const DATA_VERSION = '20261128-v109';"
assert t.count(old_v) == 1
t = t.replace(old_v, "const DATA_VERSION = '20261128-v110';", 1)
with io.open(HTML, "w", encoding="utf-8", newline="") as f:
    f.write(t)
print(f"数据插入 {len(rows)} 行, v110")

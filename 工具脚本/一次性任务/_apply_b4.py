# -*- coding: utf-8 -*-
"""批次4入库：20人（Kin'iro Loveriche 5+黄昏のシンセミラ 4+Aikotoba 1+彼女と俺と恋人と。6+お姉さん×SHUFFLE！4）"""
import os, re, shutil, io

ROOT = r"D:\zhumian\工作区\项目归档\美少女图鉴"
CAND = os.path.join(ROOT, r"加角色工作区\20261128-任务IJK\_batch4_imgs")
HTML = os.path.join(ROOT, "index.html")

rows = [
 dict(id=1467, name="埃罗伊娜·迪·卡巴列罗·伊丝塔", source="Kin'iro Loveriche", type="骑士", cv="あじ 秋刀魚", race="人族",
      desc="侍奉希尔维娅的近卫骑士，昵称「艾露」；金色及腰双麻花辫配马术服，武艺冠绝全校却是个生活白痴。讨厌黄段子，谁敢拿她名字开玩笑就当场炸毛。",
      story="金色ラブリッチェ五线之一（エル线），讲述守护公主的骑士第一次想为自己挥剑。",
      tags=["Galgame", "Kin'iro Loveriche", "SAGA PLANETS", "骑士", "金色双麻花辫及腰", "正直"]),
 dict(id=1468, name="栗生茜", source="Kin'iro Loveriche", type="田径部后辈", cv="土屋 粘", race="人族",
      desc="田径部的元气后辈，红紫色及腰双马尾；莽撞又容易紧张，一被施压就「呜哇啊」地败下阵来，是宿舍公认的吉祥物。",
      story="五线之一（茜线），讲述冒失后辈用尽全力的一场恋爱。",
      tags=["Galgame", "Kin'iro Loveriche", "SAGA PLANETS", "田径部后辈", "红紫双马尾及腰", "元气"]),
 dict(id=1469, name="希尔维娅·勒·克鲁斯克劳恩·索尔提雷修·西苏亚", source="Kin'iro Loveriche", type="公主", cv="猫村 ゆき", race="人族",
      desc="北欧王国索尔提雷修的公主，昵称「希尔维」；金色及腰长发编着优雅的发髻。对日本文化全信全收，坚信忍者与武士遍地走，还是世界闻名的钢琴家。",
      story="五线之首（シルヴィア线），讲述远离王座的公主在日本找到真心归宿。",
      tags=["Galgame", "Kin'iro Loveriche", "SAGA PLANETS", "公主", "金色及腰姬发盘发", "天然"]),
 dict(id=1470, name="僧间理亚", source="Kin'iro Loveriche", type="不良学姐", cv="小鳥居 夕花", race="人族",
      desc="声名在外的暴走族学姐，金发及肩、叼着烟翘课是天职；毒舌厌世，只有愿者才敢靠近。另一个身份，是隐姓埋名的传奇歌姬「玛丽亚·毕晓普」。",
      story="五线之一（理亜线，GT-FD 揭开 TRUE 端），讲述用叛逆武装自己的少女被人读懂的故事。",
      tags=["Galgame", "Kin'iro Loveriche", "SAGA PLANETS", "不良学姐", "金发及肩", "毒舌"]),
 dict(id=1471, name="卡米娜尔·勒·普尔泰亚·索尔提雷修·西苏亚", source="Kin'iro Loveriche -Golden Time-", type="FD新增女主", cv="秋野 花", race="人族",
      desc="希尔维娅的妹妹、索尔提雷修第十王女，昵称「米娜」；白色及腰双麻花辫配女仆裙，毒舌又认真，以「配得上姐姐」为行动纲领。",
      story="FD「-Golden Time-」新增路线的主角（After+Bridal 结构），讲述紧绷的第十王女学会把姐姐的位置换成恋人的位置。",
      tags=["Galgame", "Kin'iro Loveriche -Golden Time-", "SAGA PLANETS", "FD新增女主", "白色及腰双麻花辫", "毒舌认真"]),
 dict(id=1472, name="银子", source="黄昏のシンセミラ", type="主线女主", cv="芹園 みや", race="人族",
      desc="被指婚与主人公进行一个月试婚对象的她，银白色及腰波浪长发、紫瞳；巫女双子之姐，沉静温和，把家族的期待默默扛在肩上。",
      story="愚者之馆攻略七线之一（銀子END），讲述试婚一个月里从陌生到真心的变化。",
      tags=["Galgame", "黄昏のシンセミラ", "Applique", "主线女主", "银白及腰波浪长发", "沉静"]),
 dict(id=1473, name="皆神沙久耶", source="黄昏のシンセミラ", type="义妹", cv="平山 紗弥", race="人族",
      desc="主人公的妹妹辈（沙久耶），黑色姬发式及腰长发；胆小内向，却在那年夏天的山村怪异事件里表现出惊人的柔软与坚强。",
      story="七线之一（沙久耶END1/2），其线延伸出全作 TRUE 的「禁忌之药线」。",
      tags=["Galgame", "黄昏のシンセミラ", "Applique", "义妹", "黑姬发式及腰", "胆小坚强"]),
 dict(id=1474, name="南户朱音", source="黄昏のシンセミラ", type="路线角色", cv="芹沢 せいら", race="人族",
      desc="棕色长发的朱音，在山村怪谈里与主人公相识的女性；成熟从容，是夏天里唯一显得「正常」的人。",
      story="七线之一（朱音END），讲述怪谈之夏里一段安静的恋情。",
      tags=["Galgame", "黄昏のシンセミラ", "Applique", "路线角色", "棕长发", "成熟"]),
 dict(id=1475, name="高见沙智子", source="黄昏のシンセミラ", type="路线角色", cv="青葉 りんご", race="人族",
      desc="棕色长发遮住半只眼的沙智子，小村里神秘的年上女性；总是一副睡不醒的样子，却对村里的往事知道得太多。",
      story="七线之一（沙智子END），讲述她与「禁忌之药」传说的距离。",
      tags=["Galgame", "黄昏のシンセミラ", "Applique", "路线角色", "棕红长发遮眼刘海", "神秘"]),
 dict(id=1476, name="木下卯月", source="Aikotoba", type="义妹", cv="実羽 ゆうき", race="人族",
      desc="主人公的妹妹，黑色及腰长直发；本作唯一女主。「アイコトバ」（悄悄话）是她与哥哥之间最短的约定。",
      story="单线单女主，讲述兄妹二人在圣诞季互诉衷肠的短篇恋歌。",
      tags=["Galgame", "Aikotoba", "あざらしそふと+1", "义妹", "黑长直", "单女主"]),
 dict(id=1477, name="美萩野绫乃", source="彼女と俺と恋人と。", type="同居少女", cv="奏雨", race="人族",
      desc="被主人公舍身救下的少女，黑色姬发式及腰长发；此后她搬进主人公的破公寓，包揽三餐家务，一心一意地想报答这份恩情。",
      story="六条路线之一（綾乃END），讲述「报恩」与「恋爱」的分界线被越擦越模糊。",
      tags=["Galgame", "彼女と俺と恋人と。", "PULLTOP LATTE", "同居少女", "黑姬发式及腰", "一心一意"]),
 dict(id=1478, name="德吉优子", source="彼女と俺と恋人と。", type="青梅竹马", cv="美月", race="人族",
      desc="主人公的青梅竹马，棕色长卷发元气满满；嘴上嫌弃他的邋遢，手上却把照顾他的活全包了。",
      story="六条路线之一（優子END），讲述青梅竹马从「照顾」到「想被照顾」的转身。",
      tags=["Galgame", "彼女と俺と恋人と。", "PULLTOP LATTE", "青梅竹马", "棕长卷发", "元气"]),
 dict(id=1479, name="白兔筑紫", source="彼女と俺と恋人と。", type="亲友", cv="百瀬 ぽこ", race="人族",
      desc="绫乃的亲友，红色及肩双马尾活力四射；直率仗义，最先察觉绫乃与主人公之间氛围的人。",
      story="六条路线之一（つくしEND），讲述仗义少女自己也会心动的事实。",
      tags=["Galgame", "彼女と俺と恋人と。", "PULLTOP LATTE", "亲友", "红发及肩双马尾", "直率"]),
 dict(id=1480, name="小泽见千景", source="彼女と俺と恋人と。", type="年上房客", cv="遠野 そよぎ", race="人族",
      desc="陣富荘的年上房客，紫灰色长直发慵懒迷人；自理能力约等于零，却总能在关键时刻说出最温柔的话。",
      story="六条路线之一（千景END），讲述年上房客与房东男孩之间的依赖反转。",
      tags=["Galgame", "彼女と俺と恋人と。", "PULLTOP LATTE", "年上房客", "紫灰长直", "慵懒"]),
 dict(id=1481, name="美萩野小乃花", source="彼女と俺と恋人と。", type="妹妹辈", cv="小倉 結衣", race="人族",
      desc="绫乃的妹妹，比姐姐小三岁；棕发团子配贝雷帽，元气十足。对姐姐的恩人抱有超出敬意的好感。",
      story="六条路线之一（小乃花END），讲述元气妹妹笨拙又直白的追求。",
      tags=["Galgame", "彼女と俺と恋人と。", "PULLTOP LATTE", "妹妹辈", "棕发团子双马尾", "元气"]),
 dict(id=1482, name="松上须须木", source="彼女と俺と恋人と。", type="义妹", cv="藤咲 ウサ", race="人族",
      desc="主人公的妹妹（すすき），黑色及腰长直发配蓝丝带；动画追加版自带其个人线（原版为初回特典 DLC 线）。",
      story="动画追加版新增路线（すすきEND），讲述妹妹藏在日常背后的心意。",
      tags=["Galgame", "彼女と俺と恋人と。", "PULLTOP LATTE", "义妹", "黑长直蓝丝带", "安静"]),
 dict(id=1483, name="佐藤爱栞", source="お姉さん×SHUFFLE！", type="温柔长女", cv="倉下 みすじ", race="人族",
      desc="佐藤家的长女，灰棕色及腰长直发；温柔文静、母性满点，是朋友们的姐姐里最会照顾人的一个。",
      story="四女主各两 END（愛栞END1/2）+共通ハーレムEND，讲述温柔姐姐的恋爱两面。",
      tags=["Galgame", "お姉さん×SHUFFLE！", "アトリエかぐや HonkyTonk Pumpkin", "温柔长女", "灰棕及腰长直", "母性"]),
 dict(id=1484, name="佐藤三玖", source="お姉さん×SHUFFLE！", type="傲娇次女", cv="今谷 皆美", race="人族",
      desc="佐藤家的次女，棕色长发傲娇满分；嘴上不饶人，END2 里却有着比谁都大胆的展开。",
      story="四女主各两 END（三玖END1/2 含妊娠结局）+共通ハーレムEND。",
      tags=["Galgame", "お姉さん×SHUFFLE！", "アトリエかぐや HonkyTonk Pumpkin", "傲娇次女", "棕长发", "傲娇"]),
 dict(id=1485, name="铃木伽纯", source="お姉さん×SHUFFLE！", type="朋友的姐姐", cv="青井 美海", race="人族",
      desc="鈴木家的姐姐，黑色及腰长直发；安静内敛，眼镜后（按画风解读为细长眼）的目光总是落在别处。",
      story="四女主各两 END（伽純END1/2）+共通ハーレムEND。",
      tags=["Galgame", "お姉さん×SHUFFLE！", "アトリエかぐや HonkyTonk Pumpkin", "朋友的姐姐", "黑长直", "内敛"]),
 dict(id=1486, name="高桥依步季", source="お姉さん×SHUFFLE！", type="朋友的姐姐", cv="佐倉 もも花", race="人族",
      desc="高橋家的姐姐，红色及腰马尾活力逼人；豪爽爱笑，是四姐妹里最像哥哥的那一个。",
      story="四女主各两 END（依歩季END1/2）+共通ハーレムEND。",
      tags=["Galgame", "お姉さん×SHUFFLE！", "アトリエかぐや HonkyTonk Pumpkin", "朋友的姐姐", "红发马尾及腰", "豪爽"]),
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
m = re.search(r'\{id:1466,[^\n]*\},\n', t)
assert m and t.count(m.group(0)) == 1, "锚点 id:1466 未唯一命中"
t = t.replace(m.group(0), m.group(0) + block, 1)
old_v = "const DATA_VERSION = '20261128-v108';"
assert t.count(old_v) == 1
t = t.replace(old_v, "const DATA_VERSION = '20261128-v109';", 1)
with io.open(HTML, "w", encoding="utf-8", newline="") as f:
    f.write(t)
print(f"数据插入 {len(rows)} 行, v109")

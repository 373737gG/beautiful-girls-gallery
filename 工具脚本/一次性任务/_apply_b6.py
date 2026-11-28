# -*- coding: utf-8 -*-
"""批次6入库：22人（樱之诗5+夏空4+废村6+はてなきそら3+doinaka1+FallenBNW3）"""
import os, re, shutil, io

ROOT = r"D:\zhumian\工作区\项目归档\美少女图鉴"
CAND = os.path.join(ROOT, r"加角色工作区\20261128-任务IJK\_batch6_imgs")
HTML = os.path.join(ROOT, "index.html")

rows = [
 dict(id=1510, name="御樱稟", source="サクラノ詩", type="画家少女", cv="萌花ちょこ", race="人族",
      desc="主人公的同级生，红棕色超长双马尾配红丝带；画家世家的少女，笔触大胆得与她的外表形成反差。",
      story="第一顺位的个人线（稟线），10 周年版另含其专属后日谈；讲述两个人在画布前互相救赎。",
      tags=["Galgame", "サクラノ詩", "枕", "画家少女", "红棕超长双马尾", "大胆"]),
 dict(id=1511, name="鸟谷真琴", source="サクラノ詩", type="美术部长", cv="五行 なずな", race="人族",
      desc="美术部部长，粉发挽成丸子头、侧边的发束垂及肩；刀子嘴豆腐心，嘴上嫌弃直哉却总在关键时刻站出来。",
      story="第一顺位的个人线之一（真琴线），讲述毒舌部长坦诚心意的曲折。",
      tags=["Galgame", "サクラノ詩", "枕", "美术部长", "粉发丸子头及肩", "刀子嘴"]),
 dict(id=1512, name="氷川里奈", source="サクラノ詩", type="同学", cv="藤森 ゆき奈", race="人族",
      desc="体弱多病的同学，银白超长发安静得像月光；与主人公的相遇始于一次代课。",
      story="第二顺位的个人线（里奈线），讲述病弱少女想把「今天」留住的心情。",
      tags=["Galgame", "サクラノ詩", "枕", "同学", "银白超长发", "病弱"]),
 dict(id=1513, name="川内野优美", source="サクラノ詩", type="同学", cv="大花 どん", race="人族",
      desc="黑发双马尾的同学，性格认真要强；家里经营着川内野神社，传统气质与她的少女心意外合拍。",
      story="第二顺位的个人线（優美线），10 周年版含其专属后日谈。",
      tags=["Galgame", "サクラノ詩", "枕", "同学", "黑发双马尾及腰", "认真"]),
 dict(id=1514, name="夏目雫", source="サクラノ詩", type="谜之少女", cv="早瀬 ゃょぃ", race="人族",
      desc="突然出现在主人公面前的谜之少女，金白色的及腰长发；言语稀少、来历成谜，如同夏目家过去的回声。",
      story="第三顺位的个人线（雫线），讲述埋在夏目家历史里的那段心结。",
      tags=["Galgame", "サクラノ詩", "枕", "谜之少女", "金白及腰长发", "谜样"]),
 dict(id=1515, name="远野恋", source="夏空のペルセウス", type="实妹", cv="楠原 ゆい", race="人族",
      desc="主人公的实妹，黑色及腰长直发安静乖巧；作为转学生与哥哥进入同一所学校，日常里带着一点小心翼翼。",
      story="四线之一（恋END），讲述兄妹在夏空下重新确认彼此的位置。",
      tags=["Galgame", "夏空のペルセウス", "minori", "实妹", "黑长直及腰", "乖巧"]),
 dict(id=1516, name="皆川翠", source="夏空のペルセウス", type="远亲学姐", cv="立花 あおい", race="人族",
      desc="主人公的远亲，红橙色长双马尾；天真烂漫、直球式粘人，是家里唯一敢怼哥哥的人。",
      story="四线之一（翠END），讲述元气远亲的正面攻势。",
      tags=["Galgame", "夏空のペルセウス", "minori", "远亲", "红橙长双马尾", "天真"]),
 dict(id=1517, name="菱田菖蒲", source="夏空のペルセウス", type="前辈", cv="桜井 美鈴", race="人族",
      desc="可靠的学姐前辈，棕色长双马尾端庄大气；传统大和抚子式的温柔，但骨子里相当固执。",
      story="四线之一（あやめEND），讲述温柔前辈的固执与柔软。",
      tags=["Galgame", "夏空のペルセウス", "minori", "前辈", "棕长双马尾", "端庄"]),
 dict(id=1518, name="泽渡透香", source="夏空のペルセウス", type="末位解锁女主", cv="市川 ひなこ", race="人族",
      desc="其余三人通关后才会显出真身的少女，棕色及腰长发；安静地注视着一切，是夏空之谜的最后一块拼图。",
      story="末位解锁的个人线（透香END），是全作真结局的所在。",
      tags=["Galgame", "夏空のペルセウス", "minori", "末位解锁女主", "棕及腰长发", "谜样"]),
 dict(id=1519, name="加贺美朱理", source="廃村少女", type="转学生", cv="風鈴 みすず", race="人族",
      desc="突然转入姬香村学校的学姐，黑紫色及腰长直；侦探气质的悬疑小说家，把村子当作取材地，却越挖越深。",
      story="三大主线之一（朱理END），讲述侦探少女与村之谜的正面碰撞。",
      tags=["Galgame", "廃村少女", "Escu:de", "转学生", "黑紫及腰长直", "侦探气质"]),
 dict(id=1520, name="笼女", source="廃村少女", type="谜之巫女", cv="御苑生 メイ", race="人族",
      desc="姬香村供奉的谜之少女，银白及踝超长直发配红瞳；从不离开村子，被称作「籠女」——笼中之女。",
      story="三大主线之一（籠女END，最终路线），讲述笼中之女的真实名字。",
      tags=["Galgame", "廃村少女", "Escu:de", "谜之巫女", "银白及踝超长直", "笼中之女"]),
 dict(id=1521, name="八云梓", source="廃村少女", type="义妹", cv="乙倉 由依", race="人族",
      desc="主人公无血缘的义妹，棕色长双马尾；学年第一的优等生，把兄长管得服服帖帖。",
      story="三大主线之一（梓END），讲述优等生妹妹藏在严格背后的依赖。",
      tags=["Galgame", "廃村少女", "Escu:de", "义妹", "棕长双马尾", "优等生"]),
 dict(id=1522, name="艾玛·A·药师院", source="廃村少女", type="幼驯染", cv="金松 由花", race="人族",
      desc="医生家的大小姐兼主人公的幼驯染，金色长发配女仆风洋装；贯通中西的大小姐做派，对主人公的照顾无微不至。",
      story="副线之一（エマEND），讲述千金小姐在这场村中异闻里的选择。",
      tags=["Galgame", "廃村少女", "Escu:de", "幼驯染", "金色长发", "大小姐"]),
 dict(id=1523, name="刑部澪", source="廃村少女", type="部长", cv="波野 夏花", race="人族",
      desc="神秘研究部部长，紫黑色及腰长发；气场强大的学姐，把「畏鬼」传说当成毕生课题。",
      story="副线之一（澪END），讲述学姐的执念被解开的时刻。",
      tags=["Galgame", "廃村少女", "Escu:de", "部长", "紫黑及腰长发", "气场强大"]),
 dict(id=1524, name="乌野燕", source="廃村少女", type="毒舌后辈", cv="赤月 ゆむ", race="人族",
      desc="社团的后辈，棕色双马尾垂过肩胸；毒舌又胆小，嘴上把主人公贬得一文不值，行动上却最靠得住。",
      story="副线之一（つばめEND），讲述毒舌后辈口嫌体正直的全程。",
      tags=["Galgame", "廃村少女", "Escu:de", "毒舌后辈", "棕双马尾及胸", "毒舌"]),
 dict(id=1525, name="广濑美咲", source="はてなきそら", type="护士", cv="中家 志穂", race="人族",
      desc="大洲ヶ丘综合病院的护士，墨绿色及腰长直；温柔可靠，是新米医师身边最稳的存在。",
      story="四条路线之一（美咲END），讲述医院日常里生长出的恋情。",
      tags=["Galgame", "はてなきそら", "あんく", "护士", "墨绿及腰长直", "温柔可靠"]),
 dict(id=1526, name="杉浦绫", source="はてなきそら", type="医学生", cv="佐倉詩襟", race="人族",
      desc="医学生，蓝紫色及腰双马尾；毒舌直率的性格下是过硬的专业能力，医院里的「刺头前辈」。",
      story="两条个人 END 的路线之一（綾END1/2），讲述毒舌医学生的柔软面。",
      tags=["Galgame", "はてなきそら", "あんく", "医学生", "蓝紫双马尾及腰", "毒舌"]),
 dict(id=1527, name="柿崎诗音", source="はてなきそら", type="戴婚约项链的女性", cv="風音", race="人族",
      desc="脖颈上戴着婚约项链的谜之女性，棕发及肩侧扎；温柔微笑的背后，是一段说不出口的过去。",
      story="四条路线之一（詩音END），讲述项链的重量与她的选择。",
      tags=["Galgame", "はてなきそら", "あんく", "戴婚约项链的女性", "棕发及肩侧扎", "温柔"]),
 dict(id=1528, name="妹来あすみ", source="痴情哥哥与病弱妹妹的乡间生活", type="病弱妹妹", cv="天知 遥", race="人族",
      desc="为了疗养移居乡下古民家的病弱实妹，黑色长直马尾；肺弱的身体和一心一意粘着哥哥的性子形成反差。",
      story="育成+多结局的唯一女主路线，讲述兄妹在乡间的疗养日常开出恋之花。",
      tags=["Galgame", "痴情哥哥与病弱妹妹的乡间生活", "Whisp", "病弱妹妹", "黑长直马尾", "粘人"]),
 dict(id=1529, name="莉莉", source="Fallen / Brand New World", type="女仆", cv="夏和小", race="人族",
      desc="突然投奔酒场的从顺女仆，银白及腰长发；温和驯顺、任劳任怨，是沦落世界里的一抹亮色。",
      story="主线互动对象（ふれあいシーン系统），讲述废墟世界里相依为命的主仆。",
      tags=["Galgame", "Fallen / Brand New World", "パルティア教団", "女仆", "银白及腰长直", "从顺"]),
 dict(id=1530, name="亨丽埃塔", source="Fallen / Brand New World", type="裁缝铺店主", cv="皆月 恋", race="人族",
      desc="郊外裁缝铺的店主、佣兵友人，金色及肩发干练利落；手艺人脾气，接活看心情，收钱很公道。",
      story="支线亲密对象之一（有专属 H 场景，VNDB 角色页为据），讲述佣兵与裁缝娘的战后日常。",
      tags=["Galgame", "Fallen / Brand New World", "パルティア教団", "裁缝铺店主", "金发及肩", "干练"]),
 dict(id=1531, name="莎伦", source="Fallen / Brand New World", type="路地里少女", cv="花杜 めい", race="人族",
      desc="在路地里讨生活的少女，深棕色及腰长发配小麦色肌肤；嘴硬心软，把温柔都藏在毒舌后面。",
      story="支线亲密对象之一（有专属 H 场景，VNDB 角色页为据），讲述地府巷里互相搭救的两人。",
      tags=["Galgame", "Fallen / Brand New World", "パルティア教団", "路地里少女", "深棕及腰长发", "嘴硬心软"]),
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
m = re.search(r'\{id:1509,[^\n]*\},\n', t)
assert m and t.count(m.group(0)) == 1, "锚点 id:1509 未唯一命中"
t = t.replace(m.group(0), m.group(0) + block, 1)
old_v = "const DATA_VERSION = '20261128-v110';"
assert t.count(old_v) == 1
t = t.replace(old_v, "const DATA_VERSION = '20261128-v111';", 1)
with io.open(HTML, "w", encoding="utf-8", newline="") as f:
    f.write(t)
print(f"数据插入 {len(rows)} 行, v111")

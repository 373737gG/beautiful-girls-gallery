# -*- coding: utf-8 -*-
"""M-2 B11 入库：22人（紅緒祀 1 + CloverDay's 5 + 顔のない月 2 + LOVEPICAL 5 + てんぷれ 4 + 出会5分 5）ids1608-1629 v115→v116"""
import os, re, shutil, hashlib

ROOT = r"D:\zhumian\工作区\项目归档\美少女图鉴"
CAND = os.path.join(ROOT, r"加角色工作区\20261128-任务IJK\_m2_B11_imgs")
HTML = os.path.join(ROOT, "index.html")

rows = [
 dict(id=1608, name="红绪祀", source="花束を君に贈ろう-Kinsenka-", type="诅咒之女", cv="石見 舞菜香", race="人族",
      desc="生于祓魔名门红绪家、被家族诅咒紧紧缚住的少女，银白长发及腰；因过去的变故封闭心扉，双眼常闭、不言不动，唯有被人牵着才挪步，宛如精致的人偶。",
      story="个人线围绕家族诅咒的解除与重新打开的心扉展开。",
      tags=["Galgame", "花束を君に贈ろう-Kinsenka-", "Frontwing", "诅咒之女", "银白及腰长发", "无口人偶"]),
 dict(id=1609, name="加贺美碧瑠", source="Clover Day's", type="天才画家", cv="北見 六花", race="人族",
      desc="优人的青梅竹马、光瑠的双胞胎姐姐，白色及腰波浪双马尾配蓝宝石般的眼眸；说话平调、我行我素，周身缠绕着不可思议的气场。为十年前的「约定」回到日本，而目标竟是——优人的贞操？！",
      story="个人线围绕十年前的约定与天才画家的心事展开。",
      tags=["Galgame", "Clover Day's", "ALcot", "天才画家", "白色及腰双马尾", "我行我素"]),
 dict(id=1610, name="加贺美光瑠", source="Clover Day's", type="人气模特", cv="北見 六花", race="人族",
      desc="碧瑠的镜像双胞胎妹妹，白色长发盘成发辫发髻；中性魅力的人气模特，能说会道八面玲珑——唯独对男性一律冷眼，对碧瑠的爱则超出了姐妹的边界。",
      story="个人线讲述护姐狂魔的独占欲如何长成真正的爱。",
      tags=["Galgame", "Clover Day's", "ALcot", "人气模特", "白色盘发长发", "护姐厭男"]),
 dict(id=1611, name="龙胆燕", source="Clover Day's", type="演剧部同学", cv="遠野 そよぎ", race="人族",
      desc="演剧部的同班同学、虎吉的双胞胎妹妹，粉色及腰波浪长发；笑容温柔待人真挚，校内人气堪比偶像——却因胆小不自信，台上台下都放不开。",
      story="个人线讲述不敢登台的偶像少女在主人公面前第一次放开自己。",
      tags=["Galgame", "Clover Day's", "ALcot", "演剧部同学", "粉色及腰波浪", "胆小温柔"]),
 dict(id=1612, name="鹰仓杏铃", source="Clover Day's", type="义妹", cv="桐谷 華", race="人族",
      desc="优人的继妹、杏璃的双胞胎姐姐，英日混血的金色天成马尾垂至腰际；开朗爱撒娇，一碰到成人话题就满脸通红——对哥哥的心意，或许不止是妹妹。",
      story="个人线讲述义妹把「喜欢哥哥」说出口的那一步。",
      tags=["Galgame", "Clover Day's", "ALcot", "义妹", "金色及腰马尾", "开朗脸红"]),
 dict(id=1613, name="结桥泉", source="Clover Day's", type="打工同学", cv="くすはら ゆい", race="人族",
      desc="燕的挚友，单亲家庭出身、靠打工撑起家计的同班同学，棕色及肩短发；外表可爱内里泼辣，嘴硬逞强实则胆小，自称是优人的「对手」。（及肩，边界收录）",
      story="个人线讲述嘴上最凶的对手最先缴械投降。",
      tags=["Galgame", "Clover Day's", "ALcot", "打工同学", "棕色及肩短发", "嘴硬心软"]),
 dict(id=1614, name="仓木铃菜", source="顔のない月", type="巫女", cv="", race="人族",
      desc="仓木家现任巫女、浩一的未婚妻，黑色姬发式低马尾垂至腰际；阴气深重的大小姐，温室里长大的花朵，对直来直去的浩一先是满心反感。",
      story="一个月的家主考验期里，「月待之仪」的真相与两人的关系一同揭开。",
      tags=["Galgame", "顔のない月", "ROOT", "巫女未婚妻", "黑色姬发式低马尾及腰", "阴郁大小姐"]),
 dict(id=1615, name="仓木由利子", source="顔のない月", type="未亡人当主", cv="", race="人族",
      desc="仓木家未亡人、铃菜的生母兼当家，及腰马尾配和服身姿；神秘而丰腴的大和抚子，把浩一迎进家门另有深意。",
      story="个人线围绕仓木家的仪式与这位当主隐藏的目的展开。",
      tags=["Galgame", "顔のない月", "ROOT", "未亡人当主", "及腰马尾和服", "神秘抚子"]),
 dict(id=1616, name="近江希未", source="LOVEPICAL-POPPY！", type="咖啡店学姐", cv="猫田 みけ", race="人族",
      desc="星尘宿舍人人仰慕的完美学姐，粉色及肩侧编发；端庄之下藏着不输任何人的意志，以及一个与宿舍宿管（男）有关的童年约定——这次她打算用勇气和魅力让他注意到。（及肩，边界收录）",
      story="个人线讲述重逢后的学姐如何把暗恋变成告白。",
      tags=["Galgame", "LOVEPICAL-POPPY！", "SMEE", "完美学姐", "粉色及肩侧编发", "暗恋勇气"]),
 dict(id=1617, name="八乙女凉花", source="LOVEPICAL-POPPY！", type="义妹", cv="森谷 こころ", race="人族",
      desc="火灾后失去家、搬进星尘宿舍的妹妹，蓝色及腰长发；「不用把我当小孩子宠」嘴上这么说，兄控的本性却怎么也藏不住。",
      story="个人线讲述同屋檐下的兄妹从依赖走向对等的爱。",
      tags=["Galgame", "LOVEPICAL-POPPY！", "SMEE", "义妹", "蓝色及腰长发", "口嫌兄控"]),
 dict(id=1618, name="衣川美卯", source="LOVEPICAL-POPPY！", type="网红同学", cv="葉月 ひかり", race="人族",
      desc="Inshta 上最火的新晋网红，黑色及腰长发配猫耳兜帽；滤镜与粉丝数背后，是个渴望被关注、自尊心易碎的小恶魔——宿管的完全不为所动让她铆足了劲。",
      story="个人线讲述网红少女卸下人设、直面自我的过程。（VNDB 记有墨镜特征，属游戏内变装，默认立绘无）",
      tags=["Galgame", "LOVEPICAL-POPPY！", "SMEE", "网红同学", "黑色及腰猫耳兜帽", "小恶魔"]),
 dict(id=1619, name="寿珠祈", source="LOVEPICAL-POPPY！", type="宿舍会长", cv="原 ぽぽ子", race="人族",
      desc="星尘宿舍的完美会长，金发编辫长及脚踝；勤奋端庄一丝不苟，却因个子小娃娃脸总被当小孩看待——其实她并不讨厌被宠。",
      story="个人线讲述会长在「被照顾」这件事上逐渐缴械。",
      tags=["Galgame", "LOVEPICAL-POPPY！", "SMEE", "宿舍会长", "金发编辫及踝", "娃娃脸反差"]),
 dict(id=1620, name="冈井蒲公英", source="LOVEPICAL-POPPY！", type="咖啡店辣妹", cv="月白 まひる", race="人族",
      desc="宿舍里我行我素的辣妹，蓝紫渐变双马尾配浓眉天线；跟谁都自来熟，还给宿管起了「麻麻琳」的外号，天真脱线让人讨厌不起来。",
      story="个人线讲述辣妹的随心所欲慢慢变成认真。",
      tags=["Galgame", "LOVEPICAL-POPPY！", "SMEE", "元气辣妹", "蓝紫渐变双马尾", "天真脱线"]),
 dict(id=1621, name="藤宫凛音", source="てんぷれっ！！", type="班长", cv="遥 そら", race="人族",
      desc="一本正经的风纪班长，黑色长发盘成丸子头；见到别人打情骂俏就喊「不知廉耻！」——实则是个幻想与主人公各种场景的隐藏恋爱脑，认定这个轻浮男生需要全程监督。",
      story="个人线讲述风纪班长的监督慢慢变成了独占欲。",
      tags=["Galgame", "てんぷれっ！！", "CIRCUS", "风纪班长", "黑色丸子头长发", "隐藏恋爱脑"]),
 dict(id=1622, name="恋祝星七", source="てんぷれっ！！", type="青梅竹马大姐姐", cv="花澤 さくら", race="人族",
      desc="爱护备至的青梅竹马大姐姐，粉色及腰波浪发盘成发髻；家务满分、校内公认的理想姐姐——唯独对主人公过度保护加肢体接触过了头。",
      story="个人线讲述「大姐姐」的溺爱里悄悄变质的感情。",
      tags=["Galgame", "てんぷれっ！！", "CIRCUS", "青梅竹马", "粉色及腰波浪发髻", "过度保护"]),
 dict(id=1623, name="古坂未依", source="てんぷれっ！！", type="无表情女仆", cv="歩 サラ", race="人族",
      desc="无表情的女仆，紫色及腰双马尾；为调查主人玛织的意中人而转入学校，声称「只是想证明你不配」，却因忠于主人的心意渐渐软化。随身带着「女仆七宝」的秘密道具。",
      story="个人线围绕尽职女仆的考验与逐渐松动的心防展开。",
      tags=["Galgame", "てんぷれっ！！", "CIRCUS", "女仆", "紫色及腰双马尾", "无表情忠于主"]),
 dict(id=1624, name="樱井诗央", source="てんぷれっ！！", type="毒舌义妹", cv="秋野 花", race="人族",
      desc="母亲再婚后成为主人公义妹的少女，橙色及肩双马尾；料理水平堪称灭绝级灾难，嘴上嫌弃「别拿哥哥当挡箭牌」，心里却还记得儿时的婚约。（及肩，边界收录）",
      story="个人线讲述义妹在「家人」与「恋人」的夹缝里整理心事。",
      tags=["Galgame", "てんぷれっ！！", "CIRCUS", "义妹", "橙色及肩双马尾", "毒舌别扭"]),
 dict(id=1625, name="光井琉璃", source="出会って5分は俺のもの！", type="优等生同学", cv="桃山 いおん", race="人族",
      desc="悠真的同班同学兼损友，蓝色及腰双马尾加侧马尾；全班第一个被阿特罗波斯之表「照顾」的人，与胡桃是死党。",
      story="个人线讲述被时间停止恶作剧开头的两人如何弄假成真。",
      tags=["Galgame", "出会って5分は俺のもの！", "Hulotte", "损友同学", "蓝色及腰双马尾", "机灵损友"]),
 dict(id=1626, name="山吹诺亚", source="出会って5分は俺のもの！", type="混血后辈", cv="春乃 いろは", race="人族",
      desc="樱良的挚友，金发及腰侧马尾；英日混血，时不时蹦出英文单词，对樱良照护得无微不至，还会替她挡掉搭讪的男生。",
      story="个人线讲述守护挚友的后辈自己的心事被看见。",
      tags=["Galgame", "出会って5分は俺のもの！", "Hulotte", "混血后辈", "金色及腰侧马尾", "忠诚守护"]),
 dict(id=1627, name="柊白亚", source="出会って5分は俺のもの！", type="占卜师同学", cv="月野 きいろ", race="人族",
      desc="把阿特罗波斯之表交给悠真的三年级学姐，白发双辫长及脚踝；悠真的表妹兼占卜师，与佳音同班，身上满是不可思议的气息。",
      story="个人线围绕表之起源与占卜师表妹的预知展开。",
      tags=["Galgame", "出会って5分は俺のもの！", "Hulotte", "占卜师学姐", "白发双辫及踝", "不可思议系"]),
 dict(id=1628, name="东云梓", source="出会って5分は俺のもの！", type="校医护士", cv="花園 めい", race="人族",
      desc="保健室的护士小姐，棕色及肩波浪双马尾；温和从容，过去曾与樱良在康复医院相识。（及肩，边界收录）",
      story="个人线讲述偷来的五分钟如何变成真正的关系。",
      tags=["Galgame", "出会って5分は俺のもの！", "Hulotte", "保健护士", "棕色及肩波浪双马尾", "温柔从容"]),
 dict(id=1629, name="黑濑樱良", source="出会って5分は俺のもの！", type="大和抚子义妹", cv="明羽 杏子", race="人族",
      desc="悠真的妹妹、诺亚的挚友，黑色波浪双马尾垂至腰际；数年前的事故伤了双腿、行走不能太久，在康复医院与梓相识，身上有着大和抚子般的温柔。",
      story="个人线讲述哥哥的悔恨与妹妹想传达的心意。",
      tags=["Galgame", "出会って5分は俺のもの！", "Hulotte", "抚子义妹", "黑色波浪双马尾及腰", "温柔坚强"]),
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
m = re.search(r'\{id:1607,[^\n]*\},\n', t)
assert m and t.count(m.group(0)) == 1, "锚点 id:1607 未唯一命中"
t = t.replace(m.group(0), m.group(0) + block, 1)
old_v = "const DATA_VERSION = '20261128-v115';"
assert t.count(old_v) == 1
t = t.replace(old_v, "const DATA_VERSION = '20261128-v116';", 1)
with open(HTML, "w", encoding="utf-8", newline="") as f:
    f.write(t)
print(f"数据插入 {len(rows)} 行, v116")

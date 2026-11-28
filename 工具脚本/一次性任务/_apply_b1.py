# -*- coding: utf-8 -*-
"""批次1入库：23人（GM5+PriministAr7+PureMarriage4+突然恋人5+图谋不轨2）
- 锚点替换插入 DEFAULT_DATA 尾部（assert 命中数==1）
- 图片从批次夹拷贝到 images/<race>/
- DATA_VERSION v105→v106
"""
import json, os, re, shutil, io

ROOT = r"D:\zhumian\工作区\项目归档\美少女图鉴"
CAND = os.path.join(ROOT, r"加角色工作区\20261128-任务IJK\_batch1_imgs")
HTML = os.path.join(ROOT, "index.html")

rows = [
 dict(id=1399, name="一条寺透子", source="Golden Marriage", type="大小姐", cv="上原 あおい", race="人族",
      desc="一条寺家资产继承人，正牌千金大小姐却因父母管教零花钱少得可怜；自幼因两家商务往来与主人公相识，是多年青梅竹马。常年宅在家里打游戏，是不折不扣的家里蹲系大小姐，说起游戏来头头是道。",
      story="主线六女主之一，个人线讲述宅家透子为珍藏的约定走出房间，与青梅竹马一路走向婚约；FD「Jewel Days」收录其 After Story 与 Bridal Night 后日谈。",
      tags=["Galgame", "Golden Marriage", "ensemble", "大小姐", "红棕长波浪发", "宅女"]),
 dict(id=1400, name="天谷玲", source="Golden Marriage", type="小提琴手", cv="夏野 こおり", race="人族",
      desc="立志成为音乐家的中提琴少女，对自己的才华与将来有着近乎绝对的自信；因手头拮据专挑有钱人施展魅力，却在主人公面前屡屡吃瘪。粉金色及腰双马尾是她最显眼的标志。",
      story="主线六女主之一，个人线描绘她从「猎金计划」失败到真心动摇的过程；FD 收录其 After Story 与 Bridal Night。",
      tags=["Galgame", "Golden Marriage", "ensemble", "小提琴手", "粉金超长双马尾", "自信过剩"]),
 dict(id=1401, name="春日野紫子", source="Golden Marriage", type="学生会长", cv="有栖川 みや美", race="人族",
      desc="品学兼优的学生会长，学校里公认的美少女偶像；双亲都是医生，虽非大富大贵，却因一身贵族气质被称作大小姐。性格大方优雅，是瑠璃的挚友。",
      story="主线六女主之一，个人线讲述完美会长在婚约话题下的少女心事；FD 收录其 After Story 与 Bridal Night。",
      tags=["Galgame", "Golden Marriage", "ensemble", "学生会长", "金发钻头卷长直", "优雅"]),
 dict(id=1402, name="玛莉卡·冯·维特尔斯巴赫", source="Golden Marriage", type="公主", cv="香山 いちご", race="人族",
      desc="主人公母方的表亲，北欧君主制的正牌王位继承人。自幼与主人公一同玩耍，亲密程度甚至超过亲兄妹，喜爱巧克力冰淇淋，一口一个「兄长大人」。",
      story="本体需官方期间限定配布的攻略补丁解锁其路线；FD「Jewel Days」正式收录（After「Blooming Heart」+Bridal Night「Fortune」）。",
      tags=["Galgame", "Golden Marriage", "ensemble", "公主", "紫白长发姬发式", "天然"]),
 dict(id=1403, name="岛影瑠璃", source="Golden Marriage", type="学姐", cv="田中 理々", race="人族",
      desc="工读与学业双重意义上的学姐，正直可靠、乐于助人，连不讲理的对话也会认真听完；但生起气来相当可怕。以成为完美的淑女为目标，是众女孩中最有少女心的一位。",
      story="主线六女主之一，个人线讲述她向淑女之路迈出的那一步；FD 收录其 After Story 与 Bridal Night。",
      tags=["Galgame", "Golden Marriage", "ensemble", "学姐", "黑长马尾", "认真"]),
 dict(id=1404, name="枝那森千里", source="PriministAr", type="手工部员", cv="松山 紗香", race="人族",
      desc="手工部唯一坚持到最后的部员，安静少言却说话直来直去，近乎不会拐弯；对主人公的心意同样坦诚到底。银白及腰长直发，垂肩的刘海衬得她格外安静。",
      story="主线女主，个人线讲述她想让「留在他身边」的心情开花结果；FHD 版同捆 MiniFanDisc 收录两人同居数年后的求婚后日谈。",
      tags=["Galgame", "PriministAr", "HOOKSOFT", "手工部员", "银白及腰长直", "老实"]),
 dict(id=1405, name="继花三澄", source="PriministAr", type="学院小姐", cv="有栖川 みや美", race="人族",
      desc="外貌出众、全科优等的前届「南苗野学院小姐」，其实是被姐姐擅自替她报名参赛的。认真又善良，唯一的烦恼是笑不太出来。",
      story="主线女主之一，个人线描绘不会微笑的三澄学会把心情写在脸上的过程；通关后解锁其姐流々子的路线。",
      tags=["Galgame", "PriministAr", "HOOKSOFT", "学院小姐", "黑长直", "认真"]),
 dict(id=1406, name="木仓汐路", source="PriministAr", type="保镖", cv="青葉 りんご", race="人族",
      desc="大小姐由芽的贴身保镖，严于律己、有时保护欲过剩；对男人没兴趣，却很享受捉弄抖M男生的乐趣。信条是「大小姐的幸福就是我的幸福」，忠诚度爆表。",
      story="主线女主之一，个人线讲述铁壁保镖面对爱情时的防护网失守。",
      tags=["Galgame", "PriministAr", "HOOKSOFT", "保镖", "金发长双马尾", "忠诚"]),
 dict(id=1407, name="桐理翼", source="PriministAr", type="下级生", cv="岩﨑 春奈", race="人族",
      desc="无忧无虑的下级生天才少女，想做什么都能做到极致，出众的美貌让同级女生又羡又妒。已被视为下届学院小姐的头号候选。",
      story="主线女主之一，个人线讲述天才少女第一次尝到「做不到」的滋味。",
      tags=["Galgame", "PriministAr", "HOOKSOFT", "下级生", "粉发长直", "天才"]),
 dict(id=1408, name="继花流々子", source="PriministAr", type="学姐", cv="藤咲 ウサ", race="人族",
      desc="外表是理想的学姐范本，性格却与之完全相反；英语笔试成绩优秀、发音却一塌糊涂。全校闻名的捣蛋鬼，热衷捉弄别人看反应，还爱给人起外号。",
      story="三澄线通关后解锁的路线，讲述问题学姐与主人公的猫鼠游戏如何变成真心。",
      tags=["Galgame", "PriministAr", "HOOKSOFT", "学姐", "紫蓝高马尾", "爱捉弄人"]),
 dict(id=1409, name="比古咲花连", source="PriministAr", type="追加女主", cv="奏雨", race="人族",
      desc="委员长气质的追加女主，蓝紫色及腰长发扎着黑丝带。FHD 重制版内置 2014 年官方攻略补丁的追加路线，通关つばさ线后解锁。",
      story="FHD 内置的追加个人线，讲述一板一眼的委员长在恋爱里学会按自己的心意行动。",
      tags=["Galgame", "PriministAr", "HOOKSOFT", "追加女主", "蓝紫长直黑丝带", "一本正经"]),
 dict(id=1410, name="驹萱野", source="PriministAr", type="单身妈妈", cv="小林 桂子", race="人族",
      desc="面包店打工的单身妈妈，小糸的继母。温柔又可靠，把女儿和店都照顾得井井有条；本篇中是不可攻略的存在。",
      story="MiniFanDisc 千里＆萱野 Ver. 为其新增可攻后日谈线（FHD 重制版同捆收录），讲述这段跨越身份的恋爱开花结果。",
      tags=["Galgame", "PriministAr", "HOOKSOFT", "单身妈妈", "棕长发", "温柔"]),
 dict(id=1411, name="星丘圆香", source="Pure Marriage～红线物语～", type="青梅竹马", cv="藤乃 理香", race="人族",
      desc="与主人公桃真一起长大的青梅竹马，好到情同兄妹，双方都是恋爱白纸。当桃真因一纸婚约与赛莉卡凑成一对时，她的态度骤然生变，嘴上别扭个不停。",
      story="「まどか編」专属路线，讲述青梅竹马跨过「兄妹感」这一关的恋爱。",
      tags=["Galgame", "Pure Marriage～红线物语～", "Lass Pixy", "青梅竹马", "金发及腰下长直", "傲娇"]),
 dict(id=1412, name="广原·D·赛莉卡", source="Pure Marriage～红线物语～", type="大小姐", cv="夢月 やみ", race="魔族",
      desc="一直憧憬着像长发公主的王子那样造访自己的主人公；深宅千金，初次与外界对话便是与桃真相识。半魔血统，水蓝色的超大波浪长发一垂到腿。",
      story="「セリカ編」专属路线，讲述与世隔绝的大小姐第一次把心交给窗外的王子。",
      tags=["Galgame", "Pure Marriage～红线物语～", "Lass Pixy", "大小姐", "水蓝超长大波浪", "深宅"]),
 dict(id=1413, name="花咲樱", source="Pure Marriage～红线物语～", type="义妹", cv="広深 香菜", race="人族",
      desc="主人公桃真的妹妹，明明最喜欢撒娇，近几年却刻意疏远哥哥、摆出冷淡态度。冷静聪明的酷妹，在被迫旁观哥哥挑选未婚妻时，真心话终于藏不住。",
      story="「さくら編」专属路线，讲述傲娇妹妹的「撒娇攻防战」。",
      tags=["Galgame", "Pure Marriage～红线物语～", "Lass Pixy", "义妹", "棕长发", "傲娇"]),
 dict(id=1414, name="库莉琳", source="Pure Marriage～红线物语～", type="使魔猫娘", cv="杏 花", race="兽耳娘",
      desc="赛莉卡的猫变化的人形使魔，黑长直配猫耳；爱主人爱到骨子里，谁敢伤她主人一根手指，就用尖爪伺候谁。",
      story="「ネコミミ编」（クリフォトミニアフター）专属路线，经由选择肢「库里琳是本命！」进入。",
      tags=["Galgame", "Pure Marriage～红线物语～", "Lass Pixy", "使魔猫娘", "黑长直猫耳", "护主"]),
 dict(id=1415, name="鹿目蕾娜", source="突然＊恋人", type="模特", cv="森谷 実園", race="人族",
      desc="一边上学一边活跃于多本杂志的在读模特，把恋爱也用上全力去表达；兼具孩子的甜美与大人的气场。对工作认真到绝不服输。",
      story="个人线讲述模特少女在工作与恋爱之间的两头奔波；FD「Geki Icha After Story」为两人吵吵闹闹的婚后热恋篇。",
      tags=["Galgame", "突然＊恋人", "SMEE", "模特", "金发及腰+团子双髻", "认真"]),
 dict(id=1416, name="北大路可怜", source="突然＊恋人", type="同学", cv="北見 六花", race="人族",
      desc="与主人公同社团的大学同学，自尊心极强、最恨被人指手画脚；那副逞强其实是掩饰不坦率的铠甲。绿色超长马尾是她跑步时的旗号。",
      story="个人线讲述不坦率的两人从冤家到互相告白。",
      tags=["Galgame", "突然＊恋人", "SMEE", "同学", "绿发超长马尾", "傲娇"]),
 dict(id=1417, name="鸣濑咲", source="突然＊恋人", type="气象预报员", cv="月野 きいろ", race="人族",
      desc="28 岁的气象预报员，出身全员高学历的名门家庭；气质高洁反而把旁人吓退，接触后才知道是个认真过头的天然呆，而且恋爱经验为零。",
      story="个人线讲述「零恋爱经验」的天气预报员笨拙又郑重的恋爱。",
      tags=["Galgame", "突然＊恋人", "SMEE", "气象预报员", "金发及腰+侧马尾", "大和抚子"]),
 dict(id=1418, name="小鸟游亚子", source="突然＊恋人", type="义妹", cv="羽鳥 いち", race="人族",
      desc="教科书级别的「贤妻良母型」义妹，与主人公从小形影不离、好得像一个人；在外人面前孩子气，人前实则相当可靠。",
      story="个人线讲述「全能妹妹」在恋爱里第一次卸下「可靠」的包袱。",
      tags=["Galgame", "突然＊恋人", "SMEE", "义妹", "粉橙及肩发", "治愈"]),
 dict(id=1419, name="月野真白", source="突然＊恋人", type="服务生", cv="恋羽 もこ", race="人族",
      desc="住在隔壁的同龄怪咖少女，船上餐厅 Leviathan 的服务生；沉默寡言却意外地擅长待客。兴趣是游戏和看电视，标准的室内派。",
      story="个人线讲述三无少女用自己独特的方式表达「最喜欢」。",
      tags=["Galgame", "突然＊恋人", "SMEE", "服务生", "白发及肩", "三无"]),
 dict(id=1420, name="帝堂白雪", source="图谋不轨的恋爱", type="大小姐", cv="鈴谷 まや", race="人族",
      desc="日本屈指可数的名门帝道家千金，好静怕生，对谁都只回以冷淡短句；喜好花草、读书，以及（自称）可爱的玩偶。白发及腰下的长波浪是她的招牌。",
      story="主线单线推进，通关解锁 18 禁 After Story（白雪/希乃/两人组合的 H 场景）；个人线讲述两个「想利用对方」的人先动了真心。",
      tags=["Galgame", "图谋不轨的恋爱", "Campus", "大小姐", "白发及腰下波浪", "三无"]),
 dict(id=1421, name="佐仓希乃", source="图谋不轨的恋爱", type="女仆", cv="秋野 花", race="人族",
      desc="白雪的贴身女仆兼后辈，金发及腰下的长发编成侧辫。忠诚能干，把大小姐的一切都打理妥帖。",
      story="主线单线推进，After Story 收录其个人 H 场景与两人组合场景；讲述女仆在主仆与恋爱之间的抉择。",
      tags=["Galgame", "图谋不轨的恋爱", "Campus", "女仆", "金发及腰下侧辫", "忠诚"]),
]

# ---- 1) 拷贝图片 ----
copied = 0
for r in rows:
    src = os.path.join(CAND, f"{r['name']}_1.jpg")
    dst_dir = os.path.join(ROOT, "images", r["race"])
    os.makedirs(dst_dir, exist_ok=True)
    dst = os.path.join(dst_dir, f"{r['name']}_1.jpg")
    assert os.path.exists(src), f"缺图: {src}"
    assert not os.path.exists(dst), f"已存在: {dst}"
    shutil.copy2(src, dst)
    copied += 1
print(f"图片拷贝 {copied}/{len(rows)}")

# ---- 2) 组装数据行并插入 ----
def js_str(s):
    return s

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

# 锚点：最后一条数据行（id:1398）
m = re.search(r'\{id:1398,[^\n]*\},\n', t)
assert m and t.count(m.group(0)) == 1, "锚点 id:1398 行未唯一命中"
t = t.replace(m.group(0), m.group(0) + block, 1)

# DATA_VERSION v105 -> v106
old_v = "const DATA_VERSION = '20261128-v105';"
assert t.count(old_v) == 1
t = t.replace(old_v, "const DATA_VERSION = '20261128-v106';", 1)

with io.open(HTML, "w", encoding="utf-8", newline="") as f:
    f.write(t)
print(f"数据插入 {len(rows)} 行, v106")

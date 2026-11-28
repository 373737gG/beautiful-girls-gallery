# -*- coding: utf-8 -*-
"""批次3入库：23人（執事が姫5+CureMateClub4+ニライ1+桜ロンド5[祐里短发淘汰]+アリア6+アリアFD2）"""
import os, re, shutil, io

ROOT = r"D:\zhumian\工作区\项目归档\美少女图鉴"
CAND = os.path.join(ROOT, r"加角色工作区\20261128-任务IJK\_batch3_imgs")
HTML = os.path.join(ROOT, "index.html")

rows = [
 dict(id=1444, name="阿梅莉亚·罗丝·布雷廷厄姆", source="執事が姫（あるじ）を選ぶとき", type="公主", cv="かわしま りの", race="人族",
      desc="五蔷薇的领袖，出身名门的公主大小姐；金色及踝的超长直发是她的旗帜。作为被侍奉的「主人」之一，气质高贵却意外地好相处。",
      story="「アメリア様に仕える」分岐的路线主角，讲述执事候补与大小姐之间的主仆恋。",
      tags=["Galgame", "執事が姫（あるじ）を選ぶとき", "PeasSoft", "公主", "金发及踝超长直", "高贵"]),
 dict(id=1445, name="一乘寺由良", source="執事が姫（あるじ）を選ぶとき", type="财阀千金", cv="真中 海", race="人族",
      desc="一乘寺财阀的千金，粉色双马尾活泼亮眼；财阀家的大小姐习惯要什么有什么，却对执事的工作格外认真。",
      story="由良END 的路线主角，讲述千金与执事双向奔赴的恋爱。",
      tags=["Galgame", "執事が姫（あるじ）を選ぶとき", "PeasSoft", "财阀千金", "粉发双马尾及腰", "活泼"]),
 dict(id=1446, name="桂之宫沙耶", source="執事が姫（あるじ）を選ぶとき", type="大小姐", cv="夏野 こおり", race="人族",
      desc="桂之宫家的大小姐，黑色及腰双马尾；端庄冷艳，是五蔷薇中公认最「难伺候」的一位——也因此最让执事们成长。",
      story="「沙耶様に仕える」分岐的路线主角，讲述高岭之花被真心融化的过程。",
      tags=["Galgame", "執事が姫（あるじ）を選ぶとき", "PeasSoft", "大小姐", "黑发双马尾及腰", "冷艳"]),
 dict(id=1447, name="真姬·戈尔德·维恩贝格", source="執事が姫（あるじ）を選ぶとき", type="演员家千金", cv="一色 ヒカル", race="人族",
      desc="演员世家出身的千金，黑色低马尾垂到脚踝；带着演艺人家的自信与好胜，戏里戏外都拿捏得恰到好处。",
      story="真姫END 的路线主角，讲述聚光灯外那个真实的她。",
      tags=["Galgame", "執事が姫（あるじ）を選ぶとき", "PeasSoft", "演员家千金", "黑发低马尾及踝", "好胜"]),
 dict(id=1448, name="贝罗妮卡·卢本施塔特", source="執事が姫（あるじ）を選ぶとき", type="修女服大小姐", cv="青葉 りんご", race="人族",
      desc="德国出身的大小姐，常年一袭修女服，白色及腰双麻花辫衬得她圣洁又神秘；寡言少语，心思却细腻。",
      story="「ベロニカ様に仕える」分岐的路线主角，讲述沉默的大小姐把心里话交给执事的过程。",
      tags=["Galgame", "執事が姫（あるじ）を選ぶとき", "PeasSoft", "修女服大小姐", "白发双麻花辫及腰", "寡言"]),
 dict(id=1449, name="高岭艾莉娜", source="Cure Mate Club", type="店主大小姐", cv="計名 さや香", race="人族",
      desc="Cure Mate Club 的店主，高岭家的大小姐；金色双马尾活力四射，生意头脑与任性程度成正比。",
      story="四条个人线之一（エリナEND），讲述社团活动中与店主的欢喜冤家式恋爱。",
      tags=["Galgame", "Cure Mate Club", "あてゅ・わぁくす", "店主大小姐", "金发双马尾及腰", "元气"]),
 dict(id=1450, name="藤沢绫音", source="Cure Mate Club", type="部员服务生", cv="中家 志穂", race="人族",
      desc="俱乐部部员，店内服务生之一；红色及腰长发配元气笑容，是最会照顾人的那一个。",
      story="四条个人线之一（綾音END），讲述服务生与常客之间日久生情。",
      tags=["Galgame", "Cure Mate Club", "あてゅ・わぁくす", "部员服务生", "红发及腰", "会照顾人"]),
 dict(id=1451, name="长谷部巴", source="Cure Mate Club", type="学生服务生", cv="水純 なな歩", race="人族",
      desc="在店里打工的学生，蓝发长发；内向安静，却总能在不经意间说出戳心的话。好感度优先级最高的一位。",
      story="四条个人线之一（巴END），讲述慢热少女一点点打开心扉。",
      tags=["Galgame", "Cure Mate Club", "あてゅ・わぁくす", "学生服务生", "蓝长发", "慢热"]),
 dict(id=1452, name="玛莉·隆德尔斯塔特·海恩布罗姆", source="Cure Mate Club", type="异国公主", cv="奥山 歩", race="人族",
      desc="异国来的公主，橙紫双色及腰长发华贵夺目；礼节满分、常识离线，在异国他乡闹出不少笑话。",
      story="四条个人线之一（マリィEND），讲述公主在异国的第一个真心朋友。",
      tags=["Galgame", "Cure Mate Club", "あてゅ・わぁくす", "异国公主", "橙紫双色及腰长发", "常识离线"]),
 dict(id=1453, name="海咲", source="遥かなるニライカナイ", type="家出少女", cv="遥 そら", race="人族",
      desc="被主人公收留的家出少女，隐藏着姓氏的大小姐；黑色及腰长发，安静地学着与这个世界相处。",
      story="本作唯一的路线（无选项单线），讲述少女在冲绳的海风里重新出发、并与主人公相恋。",
      tags=["Galgame", "遥かなるニライカナイ", "Navel", "家出少女", "黑发及腰", "安静"]),
 dict(id=1454, name="天司凉香", source="桜舞う乙女のロンド", type="大小姐", cv="ヒマリ", race="人族",
      desc="气质高雅的大小姐，深蓝及腰长直发配白伞，走路带风；难以接近的外表下藏着意外柔软的一面。",
      story="五条个人线之一（涼香线），讲述冷面大小姐的矜持被春天融化。",
      tags=["Galgame", "桜舞う乙女のロンド", "ensemble", "大小姐", "深蓝及腰长直", "高雅"]),
 dict(id=1455, name="新垣若菜", source="桜舞う乙女のロンド", type="元气女主", cv="上原 あおい", race="人族",
      desc="橙色双马尾的元气女主，嗓门和笑容一样大；行动永远先于思考，是社团里最吵也最暖的存在。",
      story="五条个人线之一（若菜线），讲述笨拙直球少女的正面突击式恋爱。",
      tags=["Galgame", "桜舞う乙女のロンド", "ensemble", "元气女主", "橙发双马尾及腰", "直球"]),
 dict(id=1456, name="小峰真奈美", source="桜舞う乙女のロンド", type="青梅竹马", cv="桜川 未央", race="人族",
      desc="邻家的青梅竹马，粉色长发扎成侧马尾；温吞慢性子，唯独对主人公的事格外上心。",
      story="五条个人线之一（まなみ线），讲述慢半拍的青梅竹马终于追上心事。",
      tags=["Galgame", "桜舞う乙女のロンド", "ensemble", "青梅竹马", "粉发长侧马尾", "温吞"]),
 dict(id=1457, name="门胁樱", source="桜舞う乙女のロンド", type="金发大小姐", cv="白月 かなめ", race="人族",
      desc="金发及腰的大小姐，名字与樱花般相称；优雅娴静，是学院里人气与品行双收的存在。",
      story="ロンド/冬桜 系列的个人线之一（桜线；如属 FD 冬桜 则注明），讲述大小姐踏出主动一步的故事。",
      tags=["Galgame", "桜舞う乙女のロンド", "ensemble", "大小姐", "金发及腰", "娴静"]),
 dict(id=1458, name="江利原美月", source="桜舞う乙女のロンド", type="神秘学姐", cv="有栖川 みや美", race="人族",
      desc="发色黑白相间的神秘学姐，及肩发挑染出独特的层次感；言谈轻浮，眼神里却藏着别人读不懂的东西。",
      story="五条个人线之一（美月线），讲述轻浮学姐卸下伪装的瞬间。",
      tags=["Galgame", "桜舞う乙女のロンド", "ensemble", "神秘学姐", "黑白挑染及肩发", "轻浮"]),
 dict(id=1459, name="城崎奏", source="乙女が奏でる恋のアリア", type="主女主", cv="鈴谷 まや", race="人族",
      desc="アリア篇的主女主，青蓝色及腰长波浪；温柔娴静又带一点天然，是让女装入学的主人公最先破防的存在。",
      story="七条个人线之一（奏线），全篇剧情的核心起点。",
      tags=["Galgame", "乙女が奏でる恋のアリア", "ensemble", "主女主", "青蓝及腰长波浪", "天然"]),
 dict(id=1460, name="辉堂枫", source="乙女が奏でる恋のアリア", type="大小姐", cv="剣吉 明日香", race="人族",
      desc="辉堂家的大小姐，黑色及腰长发扎成一丝不苟的马尾；规矩、自持、绝不逾矩——直到遇见那个人。",
      story="七条个人线之一（楓线），讲述大小姐第一次为谁打破规矩。",
      tags=["Galgame", "乙女が奏でる恋のアリア", "ensemble", "大小姐", "黑发及腰马尾", "自持"]),
 dict(id=1461, name="二之宫美琴", source="乙女が奏でる恋のアリア", type="大小姐辈", cv="橘 まお", race="人族",
      desc="蓝色及腰长发的美琴，气质大方、待人亲切；FD 里还有专属的「私も召しませ」追加路线。",
      story="七条个人线之一（美琴线）+FD 追加路线，讲述端庄学姐的两副面孔。",
      tags=["Galgame", "乙女が奏でる恋のアリア", "ensemble", "大小姐辈", "蓝发及腰", "大方"]),
 dict(id=1462, name="西条绫香", source="乙女が奏でる恋のアリア", type="学姐", cv="円 志乃", race="人族",
      desc="西条家的姐姐，红色双马尾张扬夺目；嘴硬心软的典型，与妹妹希实凑成一对反差姐妹。",
      story="七条个人线之一（綾香线），讲述毒舌学姐的真心话大冒险。",
      tags=["Galgame", "乙女が奏でる恋のアリア", "ensemble", "学姐", "红发双马尾及腰", "嘴硬心软"]),
 dict(id=1463, name="西条希实", source="乙女が奏でる恋のアリア", type="妹妹辈", cv="羽鳥 いち", race="人族",
      desc="西条家的妹妹，橙色及腰波浪发；与姐姐一样不服输，比赛谁先迈出那一步是姐妹俩的日常。",
      story="七条个人线之一（希実线），讲述妹妹辈悄悄超车的恋爱。",
      tags=["Galgame", "乙女が奏でる恋のアリア", "ensemble", "妹妹辈", "橙发及腰波浪", "不服输"]),
 dict(id=1464, name="雪代小鸟", source="乙女が奏でる恋のアリア", type="学妹", cv="桐谷 華", race="人族",
      desc="棕色长发的温软学妹，说话轻声细语；看似柔弱，认定的事却比谁都执拗。",
      story="七条个人线之一（ことり线）+FD 与夕阳的ハーレムルート，讲述小动物系学妹的固执一面。",
      tags=["Galgame", "乙女が奏でる恋のアリア", "ensemble", "学妹", "棕长发", "外柔内执"]),
 dict(id=1465, name="久远佳", source="乙女が奏でる恋のアリア～君に捧げるエンコード～", type="FD新增女主", cv="かわしま りの", race="人族",
      desc="FD「君に捧げるエンコード」新增的女主，银白及腰长发气质出尘；在 After 世界观里登场并获得独立路线。",
      story="FD 新增的个人线主角，讲述她在众人的 After 之后属于自己的那段恋曲。",
      tags=["Galgame", "乙女が奏でる恋のアリア～君に捧げるエンコード～", "ensemble", "FD新增女主", "银白及腰长直", "出尘"]),
 dict(id=1466, name="如月夕阳", source="乙女が奏でる恋のアリア～君に捧げるエンコード～", type="后辈", cv="上原 あおい", race="人族",
      desc="粉发双马尾的小后辈，元气满满、粘人属性全开；FD 的「ことりと夕陽のハーレムルート」中与学妹一同登场。",
      story="FD ハーレムルート的角色之一，讲述小后辈加倍攻势的甜蜜修罗场。",
      tags=["Galgame", "乙女が奏でる恋のアリア～君に捧げるエンコード～", "ensemble", "后辈", "粉发双马尾及肩", "粘人"]),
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
m = re.search(r'\{id:1443,[^\n]*\},\n', t)
assert m and t.count(m.group(0)) == 1, "锚点 id:1443 未唯一命中"
t = t.replace(m.group(0), m.group(0) + block, 1)
old_v = "const DATA_VERSION = '20261128-v107';"
assert t.count(old_v) == 1
t = t.replace(old_v, "const DATA_VERSION = '20261128-v108';", 1)
with io.open(HTML, "w", encoding="utf-8", newline="") as f:
    f.write(t)
print(f"数据插入 {len(rows)} 行, v108")

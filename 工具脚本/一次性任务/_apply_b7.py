# -*- coding: utf-8 -*-
"""批次7入库：20人（天结8[ベリアル无VNDB条目→待确认]+乙女理论FD3+少女领域3+恋骑士6）"""
import os, re, shutil, io

ROOT = r"D:\zhumian\工作区\项目归档\美少女图鉴"
CAND = os.path.join(ROOT, r"加角色工作区\20261128-任务IJK\_batch7_imgs")
HTML = os.path.join(ROOT, "index.html")

rows = [
 dict(id=1532, name="菲雅", source="天結いキャッスルマイスター", type="缘结神", cv="沢澤 砂羽", race="天使",
      desc="自称缘结之神的少女，白色及腰长直发配一根呆毛；自大又怕寂寞，是城堡建设与羁绊仪式的核心。H 回想格数全作最多。",
      story="主线女主，贯穿 A/B/EX 三大分歧；讲述失忆的天縁神与主人公主导的建国与羁绊。",
      tags=["Galgame", "天結いキャッスルマイスター", "Eushully", "缘结神", "白色及腰长直呆毛", "自大怕寂寞"]),
 dict(id=1533, name="基斯尼尔·卡格莉", source="天結いキャッスルマイスター", type="客将剑士", cv="神代 岬", race="人族",
      desc="竜鰐騎士团三等客将，深蓝长发扎成双马尾；严于律己的剑士，对骑士道近乎偏执地恪守。",
      story="官方女主之一，个人事件线讲述剑士在战火与恋心之间的取舍。",
      tags=["Galgame", "天結いキャッスルマイスター", "Eushully", "客将剑士", "深蓝双马尾", "骑士道"]),
 dict(id=1534, name="伊欧尔", source="天結いキャッスルマイスター", type="猫兽人暗杀者", cv="青梅 ゆづる", race="兽耳娘",
      desc="猫兽人暗杀者，灰蓝色长发配兜帽；沉默寡言，出手干净利落，把任务看得比命重。",
      story="官方女主之一，个人事件线讲述暗杀者第一次想为谁而活。",
      tags=["Galgame", "天結いキャッスルマイスター", "Eushully", "暗杀者", "灰蓝长发兜帽", "沉默"]),
 dict(id=1535, name="米凯尤", source="天結いキャッスルマイスター", type="见习魔法师", cv="ほたる", race="兽耳娘",
      desc="伊欧尔的家人，白色长发配猫耳；见习魔法师，天真软萌，第四章红緋火口事件后开启专属 H 事件。",
      story="官方女主之一，讲述小猫兽人把主人公当成「最重要的人」的成长。",
      tags=["Galgame", "天結いキャッスルマイスター", "Eushully", "见习魔法师", "白发猫耳", "天真"]),
 dict(id=1536, name="莉修恩泽莉·劳罗索", source="天結いキャッスルマイスター", type="双盾姬", cv="愛 遥花", race="人族",
      desc="ラウロソ领主「双盾姫」，红棕色长发束起即披甲上阵；贵族的骄傲与领主的担当并存。",
      story="官方女主之一，讲述领主小姐在攻防之间开出的恋心。",
      tags=["Galgame", "天結いキャッスルマイスター", "Eushully", "领主", "红棕长发", "骄傲担当"]),
 dict(id=1537, name="罗泽琳·弗兰", source="天結いキャッスルマイスター", type="操灵师", cv="榊要", race="人族",
      desc="操霊师，灰白及腰姬发式配多条细辫；身边常有玩偶相伴，语调幽幽，职业是让亡者说话。",
      story="官方女主之一，讲述操灵师把「无法传达的话」送达的旅程。",
      tags=["Galgame", "天結いキャッスルマイスター", "Eushully", "操灵师", "灰白姬发式细辫", "幽幽"]),
 dict(id=1538, name="岚燐结骑", source="天結いキャッスルマイスター", type="上位精灵", cv="月野 きいろ", race="精灵",
      desc="结骑四姐弟中唯一的女性，风之上位精灵；金色及腰双马尾，性子烈得像风本身。第五章条件下开启专属 H 事件。",
      story="精灵线的核心角色，讲述风之精灵与凡人缔结羁绊的代价。",
      tags=["Galgame", "天結いキャッスルマイスター", "Eushully", "上位精灵", "金色及腰双马尾", "烈性"]),
 dict(id=1539, name="佛尔纽斯", source="天結いキャッスルマイスター", type="魔神", cv="小林 由依", race="魔族",
      desc="所罗门七十二柱魔神之一，金色及腰长发罩着魔导铠甲与假面；EX 路线胜利后加入阵营并开启 H 场景。",
      story="EX 路线的追加角色，讲述魔神与人类缔结契约之外的那份私情。",
      tags=["Galgame", "天結いキャッスルマイスター", "Eushully", "魔神", "金色长发魔铠", "威压"]),
 dict(id=1540, name="布莉叶特·尼可莱特·普兰凯特", source="乙女理論とその後の周辺 -Belle Epoque-", type="法国大小姐", cv="清水 愛", race="人族",
      desc="法国贵族普兰凯特家的大小姐，橙粉色长直发侧扎；月乙巴黎篇的女主，在本 FD 中迎来 ANOTHER STORY 与 After 双线。",
      story="FD 主线（ブリュエットEND1/END2），讲述巴黎的恋人在之后的日子里更进一步。",
      tags=["Galgame", "乙女理論とその後の周辺 -Belle Epoque-", "Navel", "法国大小姐", "橙粉长直侧扎", "贵族"]),
 dict(id=1541, name="大藏理沙奈", source="乙女理論とその後の周辺 -Belle Epoque-", type="异母妹", cv="又吉 愛", race="人族",
      desc="主人公大蔵裕史的异母妹，紫色长发姬发式；重度家里蹲，只在哥哥面前才肯开口。",
      story="After 篇个人线（りそなEND），讲述家里蹲妹妹走出房门的第一步。",
      tags=["Galgame", "乙女理論とその後の周辺 -Belle Epoque-", "Navel", "异母妹", "紫长发姬发式", "家里蹲"]),
 dict(id=1542, name="梅莉·林奇", source="乙女理論とその後の周辺 -Belle Epoque-", type="时装学生", cv="後藤 麻衣", race="人族",
      desc="来自美国的孤儿、时装学校的学生，金色及腰波浪发编成双辫；元气率直，梦想成为顶尖设计师。",
      story="After 篇个人线（メリルEND），讲述追梦少女在异国抓住的那只手。",
      tags=["Galgame", "乙女理論とその後の周辺 -Belle Epoque-", "Navel", "时装学生", "金色及腰波浪双辫", "追梦"]),
 dict(id=1543, name="贵船柚子", source="オトメ＊ドメイン", type="新闻部长", cv="上田 朱音", race="人族",
      desc="女子学院新闻部部长、主人公的舍友，黑色及腰波浪双马尾；活泼八卦，洞察力却是全学院第一。",
      story="三条攻略线之一（柚子END），讲述新闻部长的独家头条只有一条：他的心意。",
      tags=["Galgame", "オトメ＊ドメイン", "ぱれっと", "新闻部长", "黑色及腰波浪双马尾", "洞察力"]),
 dict(id=1544, name="大垣雏田", source="オトメ＊ドメイン", type="图书委员", cv="姫川 あいり", race="人族",
      desc="低年级的学妹兼图书委员，金色及腰长发侧扎；重度中二病，自称「深渊的监视者」，日常戴隐形眼镜。",
      story="三条攻略线之一（ひなたEND），讲述中二病的台词里藏着的真心。",
      tags=["Galgame", "オトメ＊ドメイン", "ぱれっと", "图书委员", "金色及腰侧扎", "中二病"]),
 dict(id=1545, name="西园寺风莉", source="オトメ＊ドメイン", type="理事长", cv="杏 花", race="人族",
      desc="学院的理事长兼监护人，粉白色及腰长直双马尾；年幼却稳重，把主人公的一切安排得明明白白。",
      story="三条攻略线之一（風莉END），讲述小理事长的恋爱「经营案」。",
      tags=["Galgame", "オトメ＊ドメイン", "ぱれっと", "理事长", "粉白及腰长直双马尾", "早熟稳重"]),
 dict(id=1546, name="艾尔希亚·哈文斯", source="恋騎士 Purely☆Kiss", type="骑士青梅竹马", cv="一色 ヒカル", race="人族",
      desc="王国骑士、主人公的青梅竹马，金色及腰长发配一根呆毛；成绩与剑术双优，唯独对恋爱一窍不通。",
      story="四条初期线之一（エルシアEND），讲述骑士与「想去守护的人」。",
      tags=["Galgame", "恋騎士 Purely☆Kiss", "EFFORDOM SOFT", "骑士青梅竹马", "金色及腰长发呆毛", "一本正经"]),
 dict(id=1547, name="狮堂真奈", source="恋騎士 Purely☆Kiss", type="财阀大小姐", cv="ひなき 藍", race="人族",
      desc="财阀千金，黑褐色及腰姬发式；自尊心强、行动力更强，把主人公当成第一竞争对手。",
      story="四条初期线之一（真奈END），讲述大小姐承认「想赢」变成「想在一起」。",
      tags=["Galgame", "恋騎士 Purely☆Kiss", "EFFORDOM SOFT", "财阀大小姐", "黑褐及腰姬发式", "自尊心"]),
 dict(id=1548, name="风间明莉", source="恋騎士 Purely☆Kiss", type="奖学金生", cv="小倉 結衣", race="人族",
      desc="靠奖学金入学的同级生，粉色长双马尾；家境清贫却从不服输，打工与学业两头烧。",
      story="四条初期线之一（明莉END），讲述不肯低头少女的第一次求助。",
      tags=["Galgame", "恋騎士 Purely☆Kiss", "EFFORDOM SOFT", "奖学金生", "粉色长双马尾", "要强"]),
 dict(id=1549, name="藤守由宇", source="恋騎士 Purely☆Kiss", type="跳级义妹", cv="雪都 さお梨", race="人族",
      desc="主人公的义妹，紫色及腰长直发；跳级入学的小恶魔系天才，把哥哥玩弄于股掌之间。",
      story="四条初期线之一（由宇END），讲述天才妹妹认真起来的那场恋爱。",
      tags=["Galgame", "恋騎士 Purely☆Kiss", "EFFORDOM SOFT", "跳级义妹", "紫色及腰长直", "小恶魔"]),
 dict(id=1550, name="贝尔纳黛特·维尔布鲁格", source="恋騎士 Purely☆Kiss", type="公主", cv="大花 どん", race="人族",
      desc="ヴィルブルグ王国的公主，银白色及腰波浪发；幼态外表下是货真价实的王族威严，任意 END 后解锁路线。",
      story="解锁型个人线（ベルナデットEND），讲述小公主的大恋爱。",
      tags=["Galgame", "恋騎士 Purely☆Kiss", "EFFORDOM SOFT", "公主", "银白及腰波浪", "王族威严"]),
 dict(id=1551, name="国中佳织", source="恋騎士 Purely☆Kiss", type="Esquire队前辈", cv="楠 鈴音", race="人族",
      desc="Esquire 队的前辈兼导师，棕色及腰辫发；可靠沉稳，把新人的一切都看在眼里——包括那份不敢说的在意。",
      story="解锁型个人线（佳織END），讲述前辈导师走下讲台的瞬间。",
      tags=["Galgame", "恋騎士 Purely☆Kiss", "EFFORDOM SOFT", "前辈导师", "棕色及腰辫发", "沉稳可靠"]),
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
m = re.search(r'\{id:1531,[^\n]*\},\n', t)
assert m and t.count(m.group(0)) == 1, "锚点 id:1531 未唯一命中"
t = t.replace(m.group(0), m.group(0) + block, 1)
old_v = "const DATA_VERSION = '20261128-v111';"
assert t.count(old_v) == 1
t = t.replace(old_v, "const DATA_VERSION = '20261128-v112';", 1)
with io.open(HTML, "w", encoding="utf-8", newline="") as f:
    f.write(t)
print(f"数据插入 {len(rows)} 行, v112")

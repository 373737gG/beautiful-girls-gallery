# -*- coding: utf-8 -*-
"""批次8入库：21人（ぬきたし2 6[穗乃香/麻沙音立绘短发淘汰]+死神の接吻2+流る星1+めくいろ3+祝福の鐘4+恋がさくころ5）"""
import os, re, shutil, io

ROOT = r"D:\zhumian\工作区\项目归档\美少女图鉴"
CAND = os.path.join(ROOT, r"加角色工作区\20261128-任务IJK\_batch8_imgs")
HTML = os.path.join(ROOT, "index.html")

rows = [
 dict(id=1552, name="渡会雏见", source="住在拔作岛上的贫乳应该怎么办？2", type="NLNS王牌", cv="飴川 紫乃", race="人族",
      desc="NLNS 的王牌成员，粉白色及腰长发活泼夺目；N1 主线女主，到 N2 依然是最吵闹也最拼的那一个。",
      story="本篇「渡会ヒナミAfter」+ 免费ヒナミアペンド收录其线（含 H）。",
      tags=["Galgame", "住在拔作岛上的贫乳应该怎么办？2", "Qruppo", "NLNS王牌", "粉白及腰长发", "元气"]),
 dict(id=1553, name="片桐七濑", source="住在拔作岛上的贫乳应该怎么办？2", type="剑士女主", cv="柳 ひとみ", race="人族",
      desc="片桐家的剑士女主，金发及腰；挥刀时的气势与「拔作岛」的日常反差极大。",
      story="「片桐奈々瀬After」收录其线（含 H）。",
      tags=["Galgame", "住在拔作岛上的贫乳应该怎么办？2", "Qruppo", "剑士女主", "金发及腰", "帅气"]),
 dict(id=1554, name="冷泉院桐香", source="住在拔作岛上的贫乳应该怎么办？2", type="学生会长", cv="花澤 さくら", race="人族",
      desc="学生会长，腰长以上的长发平日盘起；冷厉的处罚执行者，实际背负着岛上的秘密。",
      story="本篇「冷泉院桐香」路线收录其线（含 H）。",
      tags=["Galgame", "住在拔作岛上的贫乳应该怎么办？2", "Qruppo", "学生会长", "长发盘发", "冷厉"]),
 dict(id=1555, name="纠川礼", source="住在拔作岛上的贫乳应该怎么办？2", type="学生会副长", cv="水野 七海", race="人族",
      desc="学生会副长，绿色及腰长发；冷静毒舌的谋士型角色，NLNS 的作战参谋。",
      story="本篇「糺川礼」路线收录其线（含 H）。",
      tags=["Galgame", "住在拔作岛上的贫乳应该怎么办？2", "Qruppo", "学生会副长", "绿色及腰长发", "冷静毒舌"]),
 dict(id=1556, name="那贺伊波", source="住在拔作岛上的贫乳应该怎么办？2", type="DLC追加女主", cv="藍沢 夏癒", race="人族",
      desc="淳之介的同校后辈，粉色及肩侧马尾；本篇中是不可攻略配角，经由 BOOTH 付费 DLC「ススコルートアペンド」（本地已含补丁）获得完整路线。",
      story="DLC 追加路线（ススコルート），讲述后辈的反攻作战。",
      tags=["Galgame", "住在拔作岛上的贫乳应该怎么办？2", "Qruppo", "DLC追加女主", "粉色及肩侧马尾", "后辈"]),
 dict(id=1557, name="仙波光姬", source="住在拔作岛上的贫乳应该怎么办？2", type="出岛巫女", cv="伊ヶ崎 綾香", race="人族",
      desc="出岛的案内役巫女，粉色腰长以上长发；VNDB 角色页记载其性行为特征，属本篇内 H 场景参与者（无独立路线，配角型收录附注）。",
      story="无独立路线的配角型 H 角色，仅在 N2 登场。",
      tags=["Galgame", "住在拔作岛上的贫乳应该怎么办？2", "Qruppo", "出岛巫女", "粉色腰长以上", "神秘"]),
 dict(id=1558, name="天宫雫", source="死神の接吻は別離の味", type="义妹", cv="五行 なずな", race="人族",
      desc="主人公的义妹，黑色及腰长直；安静少言，把对哥哥的依赖藏在日常的沉默里。",
      story="三线之一（雫END，关键选项「店里的工作优先」）。",
      tags=["Galgame", "死神の接吻は別離の味", "ALcot シトラス", "义妹", "黑色及腰长直", "安静"]),
 dict(id=1559, name="琥珀", source="死神の接吻は別離の味", type="死神少女", cv="夏野 こおり", race="魔族",
      desc="与主人公同居的死神少女，银白长发扎成双马尾；最终线女主，她的「吻」即是离别的味道。（库内第三枚同名异角色，race 挂靠魔族以区分图路径）",
      story="最终线（琥珀END，前两线通关后解锁），讲述死神学会留恋人间。",
      tags=["Galgame", "死神の接吻は別離の味", "ALcot シトラス", "死神少女", "银白双马尾", "最终线"]),
 dict(id=1560, name="米科托", source="流る星 -a wish star-", type="自称神明", cv="小倉 結衣", race="人族",
      desc="自称「カミサマ」的 Albino 少女，白发及腰以上；唯一女主，线性剧情里与主人公许下愿望的存在。",
      story="本篇含 H 场景与 Unlockable Epilogue（VNDB 标签为据），讲述流星之夜的约定。",
      tags=["Galgame", "流る星 -a wish star-", "NANACAN", "自称神明", "白发及腰以上", "天然"]),
 dict(id=1561, name="蓝原诗音", source="絆きらめく恋いろは！", type="婚约者后辈", cv="藤崎 紗矢香", race="人族",
      desc="主人公的婚约者后辈，粉色及腰双马尾；名门藍原家的软萌少女，剑术倒是一点不含糊。",
      story="四线之一（しおんルート），讲述政治婚约变成真恋爱。",
      tags=["Galgame", "絆きらめく恋いろは！", "CRYSTALiA", "婚约者后辈", "粉色及腰双马尾", "软萌"]),
 dict(id=1562, name="芙莉洁亚·戈德史皮德", source="絆きらめく恋いろは！", type="海外武器商千金", cv="ヒマリ", race="人族",
      desc="海外武器商戈德史皮德家的千金，金色及腰长发盘成团子；混血大小姐，说日语时总带点奇怪的腔调。",
      story="四线之一（フリージアルート），讲述武器商千金的「试剑式恋爱」。",
      tags=["Galgame", "絆きらめく恋いろは！", "CRYSTALiA", "武器商千金", "金色及腰团子发", "混血大小姐"]),
 dict(id=1563, name="上和泉樱夜", source="絆きらめく恋いろは！", type="剑士表姐", cv="蓬 かすみ", race="人族",
      desc="主人公的表姐、上和泉家剑士，紫黑色及腰长发扎成高马尾；嘴硬手辣的完美主义者，最终解锁的路线。",
      story="最终解锁的个人线（桜夜ルート，EX 场景 SAYA-EX），讲述最强剑士的软肋。",
      tags=["Galgame", "絆きらめく恋いろは！", "CRYSTALiA", "剑士表姐", "紫黑高马尾及腰", "完美主义"]),
 dict(id=1564, name="北园纱夜", source="祝福の鐘の音は、桜色の風と共に。", type="学姐", cv="咲 ゆたか", race="人族",
      desc="外表幼态的学姐，银白色及腰长发扎成侧马尾；软糯的外表与学姐的从容形成反差萌。",
      story="四条女主路线之一（紗夜ルート）。",
      tags=["Galgame", "祝福の鐘の音は、桜色の風と共に。", "Studio Ryokucha", "学姐", "银白及腰侧马尾", "反差萌"]),
 dict(id=1565, name="西九条奏音", source="祝福の鐘の音は、桜色の風と共に。", type="钢琴后辈", cv="西野 みく", race="人族",
      desc="钢琴少女后辈，蓝色长马尾；指尖的旋律是她最好的自我介绍。",
      story="四条女主路线之一（奏音ルート）。",
      tags=["Galgame", "祝福の鐘の音は、桜色の風と共に。", "Studio Ryokucha", "钢琴后辈", "蓝色长马尾", "琴心"]),
 dict(id=1566, name="凤玛莉亚", source="祝福の鐘の音は、桜色の風と共に。", type="傲娇表妹", cv="五行 なずな", race="人族",
      desc="主人公的表妹兼婚约者，粉色双马尾及腰；典型傲娇，婚约是家族安排——嘴上抗拒身体却很诚实。",
      story="四条女主路线之一（まりあルート，最终线）。",
      tags=["Galgame", "祝福の鐘の音は、桜色の風と共に。", "Studio Ryokucha", "傲娇表妹", "粉色双马尾及腰", "傲娇"]),
 dict(id=1567, name="东云丽", source="祝福の鐘の音は、桜色の風と共に。", type="元气同级生", cv="桜川 未央", race="人族",
      desc="同级的元气少女，黑色长发双马尾；笑容满分行动力满分，是社团里带气氛的那一个。",
      story="四条女主路线之一（うららルート）。",
      tags=["Galgame", "祝福の鐘の音は、桜色の風と共に。", "Studio Ryokucha", "元气同级生", "黑色双马尾长发", "元气"]),
 dict(id=1568, name="浅叶小奈美", source="恋がさくころ桜どき", type="义妹", cv="上原 あおい", race="人族",
      desc="主人公的义妹，银白色长双马尾；撒娇与腹黑之间自由切换的家里蹲妹妹。",
      story="四条无解锁线之一（こなみルート）。",
      tags=["Galgame", "恋がさくころ桜どき", "ぱれっと", "义妹", "银白长双马尾", "腹黑"]),
 dict(id=1569, name="一之濑美樱", source="恋がさくころ桜どき", type="巫女同级生", cv="綾部 結花", race="人族",
      desc="神社的巫女、主人公的同级生，橙棕发双马尾及肩；温柔稳重，与姐姐美夕一起守着神社。",
      story="四条无解锁线之一（美桜ルート）。",
      tags=["Galgame", "恋がさくころ桜どき", "ぱれっと", "巫女同级生", "橙棕双马尾及肩", "温柔"]),
 dict(id=1570, name="神凤杏", source="恋がさくころ桜どき", type="学生会长学姐", cv="夏峰 いろは", race="人族",
      desc="学生会长学姐，紫灰色及腰波浪长发；成熟优雅、八面玲珑，夜里却有着另一个身份。",
      story="四条无解锁线之一（杏ルート）；其夜之人格艾蕾欧诺拉另列一条。",
      tags=["Galgame", "恋がさくころ桜どき", "ぱれっと", "学生会长学姐", "紫灰及腰波浪", "成熟优雅"]),
 dict(id=1571, name="缇娜", source="恋がさくころ桜どき", type="死神使妖精", cv="咲智 ゆん", race="人族",
      desc="死神使的妖精少女，白粉色长发；童话般的身形里装着古老的灵魂，ティナルート需先通关杏线。",
      story="无选项剧情线（ティナルート，杏线通关后解锁）。",
      tags=["Galgame", "恋がさくころ桜どき", "ぱれっと", "死神使妖精", "白粉长发", "童话感"]),
 dict(id=1572, name="艾蕾欧诺拉", source="恋がさくころ桜どき", type="夜之人格", cv="風音", race="人族",
      desc="神鳳杏的夜之人格、真正的死神使，银白超长发波浪；与杏同一身体的双重人格（VNDB 角色页记载其性行为特征，配角型 H 收录附注）。",
      story="无独立路线，登场于本篇相关 H 场景；收录时与杏共用身份设定备注。",
      tags=["Galgame", "恋がさくころ桜どき", "ぱれっと", "夜之人格", "银白超长发波浪", "妖艳"]),
]

copied = 0
for r in rows:
    src = os.path.join(CAND, f"{r['name']}_1.jpg")
    dst_dir = os.path.join(ROOT, "images", r["race"])
    dst = os.path.join(dst_dir, f"{r['name']}_1.jpg")
    assert os.path.exists(src), f"缺图: {src}"
    if os.path.exists(dst):
        import hashlib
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

with io.open(HTML, "r", encoding="utf-8") as f:
    t = f.read()
m = re.search(r'\{id:1551,[^\n]*\},\n', t)
assert m and t.count(m.group(0)) == 1, "锚点 id:1551 未唯一命中"
t = t.replace(m.group(0), m.group(0) + block, 1)
old_v = "const DATA_VERSION = '20261128-v112';"
assert t.count(old_v) == 1
t = t.replace(old_v, "const DATA_VERSION = '20261128-v113';", 1)
with io.open(HTML, "w", encoding="utf-8", newline="") as f:
    f.write(t)
print(f"数据插入 {len(rows)} 行, v113")

# -*- coding: utf-8 -*-
"""应用组A抽检确凿错修正（9处）+ 茜特菈莉部落名（官方专名）。"""
import io
P = 'index.html'
s = io.open(P, encoding='utf-8').read()
fixes = [
    # 1269 斯卡蒂 瞳色
    ('desc:"白发金瞳的阿戈尔深海猎人', 'desc:"白发红瞳的阿戈尔深海猎人'),
    # 1275 阿蒂拉 绰号
    ('story:"史实中踏碎西罗马的「神祖之鞭」', 'story:"史实中踏碎西罗马的「神之鞭」（上帝之鞭）'),
    # 1278 星井美希 Project Fairy 成员
    ('与千早、贵音组成「Project Fairy」', '与四条贵音、我那霸响组成「Project Fairy」'),
    # 1285 埃吉尔 瞳色（desc两处）
    ('desc:"白发红瞳的铁血科研大型巡洋舰，黑甲赤瞳如战场女神。', 'desc:"白发金瞳的铁血科研大型巡洋舰，黑甲金瞳如战场女神。'),
    # 1292 识之律者 篇章
    ('desc:"银灰长发红瞳的少女，崩坏3往世乐土篇章的人气角色。', 'desc:"银灰长发红瞳的少女，崩坏3主线第二十章（4.6版本）觉醒的识之律者。'),
    # 1295 阿尔泰尔 CV+瞳色
    ('type:"军服公主",cv:"悠木碧",race:"人族",desc:"银白长发绿瞳的军服少女', 'type:"军服公主",cv:"丰崎爱生",race:"人族",desc:"银白长发、外圈红内圈蓝瞳孔的军服少女'),
    # 1296 布伦希尔德 CV
    ('name:"布伦希尔德",source:"Fate/Grand Order",type:"Lancer",cv:"堀江由衣"', 'name:"布伦希尔德",source:"Fate/Grand Order",type:"Lancer",cv:"泽城美雪"'),
    # 1297 阿尔托莉雅·卡斯特 发瞳色
    ('desc:"白发粉瞳、身披法袍的术之阿尔托莉雅', 'desc:"金发绿瞳、身披法袍的术之阿尔托莉雅'),
    # 318 红叶谷希美 身份（张冠李戴：惧学的是男主贯井响）
    ('desc:"《天使的3P!》三人组之一，贝斯手。因身体原因无法上学的少女，在废弃的教堂里与同伴用音乐连结彼此，组成乐队「Baby\'s breath」。"', 'desc:"《天使的3P!》三人组之一，贝斯手，城见台小学的学生；在废弃的教堂里与同伴用音乐连结彼此，组成乐队「Baby\'s breath」。"'),
    # 1273 茜特菈莉 部落名（官方中文专名=烟谜主）
    ('隶属夜风智者一脉。', '隶属烟谜主一脉。'),
    ('实则是夜风智者中最可靠的支柱之一。', '实则是烟谜主中最可靠的支柱之一。'),
]
applied = 0
for old, new in fixes:
    cnt = s.count(old)
    assert cnt == 1, 'anchor cnt=%d: %s' % (cnt, old[:50])
    s = s.replace(old, new, 1)
    applied += 1
io.open(P, 'w', encoding='utf-8').write(s)
print('applied', applied, 'fixes')

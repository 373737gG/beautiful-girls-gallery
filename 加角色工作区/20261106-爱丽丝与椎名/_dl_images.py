# -*- coding: utf-8 -*-
# 下载 AniList 立绘 → 转 RGB JPG（RGBA 合白底）→ images/<race>/<名>_1.jpg → PIL verify
import json, os, io, urllib.request

BASE = os.path.dirname(os.path.abspath(__file__))
PROJ = r'D:\zhumian\工作区\项目归档\美少女图鉴'
detail = json.load(io.open(os.path.join(BASE, '_cand/detail.json'), encoding='utf-8'))

# (anilist_id, CN名, race, type) —— name 即落盘文件名，与数据行一致
PLAN = [
    (75450,  '爱丽丝·滋贝鲁库',      '人族',   '整合骑士'),
    (13836,  '爱丽丝',               '魔族',   '连锁·血染黑兔'),
    (88956,  '薙切爱丽丝',           '人族',   '分子料理'),
    (132921, '爱丽丝·伦德罗特',      '人族',   '女仆'),
    (382,    '爱丽丝·卡罗尔',        '人族',   '领航员'),
    (155191, '如月爱丽丝',           '机娘',   '高性能安卓'),
    (50227,  '爱丽丝·卡塔雷特',      '人族',   '英国转学生'),
    (388244, '爱丽丝',               '人族',   '童谣Master'),   # Fate/EXTRA Last Encore
    (7610,   '瑞城爱丽丝',           '人族',   '初中生'),
    (42564,  '爱丽丝·布兰奇',        '人族',   '富商千金'),
    (201420, '爱丽丝·斯塔尔吉亚',    '人族',   '兄控妹妹'),
    (25342,  '希里爱丽丝',           '人族',   '小学生'),
    (75222,  '四叶爱丽丝',           '人族',   'Cure Rosetta'),
    (12356,  '爱丽丝·盖哈比奇',      '人族',   '双重人格'),
    (663,    '爱丽丝·L·马尔维恩',    '人族',   '贵族军官'),
    (18037,  '爱丽丝·利德尔',        '人族',   '梦游少女'),
    (161265, '爱丽丝·斯韦恩',        '魔女',   '魔法士'),
    (309484, '爱丽丝·汪德兰',        '人族',   '冒险者'),
    (315385, '爱丽丝蕾特·德拉库尔',  '吸血鬼', '纯血魔法天才'),
    (163254, '黑羽爱丽丝',           '人族',   '国民偶像'),
    (757,    '爱丽丝·盖恩斯巴勒',    '人族',   '古代种'),
    (35253,  '椎名真由理',           '人族',   '嘟嘟噜'),
    (163518, '椎名日和',             '人族',   '文学少女'),
    (24506,  '椎名枝里',             '人族',   '忍者系'),
    (302091, '椎名立希',             '人族',   '鼓手'),
    (126104, '椎名篝',               '人族',   '未来来客'),
    (39755,  '椎名京',               '人族',   '元气委员长'),
    (26150,  '椎名真冬',             '人族',   '学生会计'),
    (26032,  '椎名深夏',             '人族',   '武斗派'),
    (298577, '椎名紬',               '人族',   '中二病'),
    (89515,  '椎名杏子',             '人族',   '普通少女'),
    (487,    '椎名由夜',             '人族',   '巫女医'),
    (13758,  '椎名观月',             '人族',   '学生会长'),
    (995,    '椎名桜子',             '人族',   '图书委员'),
]

from PIL import Image
report = []
for aid, cn, race, typ in PLAN:
    d = detail.get(str(aid))
    if not d:
        report.append((cn, 'NO-DETAIL')); continue
    url = (d.get('image') or {}).get('large')
    if not url:
        report.append((cn, 'NO-IMAGE')); continue
    dst_dir = os.path.join(PROJ, 'images', race)
    os.makedirs(dst_dir, exist_ok=True)
    dst = os.path.join(dst_dir, f'{cn}_1.jpg')
    if os.path.exists(dst) and os.path.getsize(dst) > 5000:
        report.append((cn, 'SKIP-EXISTS')); continue
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        raw = urllib.request.urlopen(req, timeout=40).read()
        im = Image.open(io.BytesIO(raw))
        im.load()
        if im.mode in ('RGBA', 'LA', 'P'):
            im = im.convert('RGBA')
            bg = Image.new('RGB', im.size, (255, 255, 255))
            bg.paste(im, mask=im.split()[-1])
            im = bg
        else:
            im = im.convert('RGB')
        if max(im.size) > 1600:  # 控制体积
            r = 1600 / max(im.size)
            im = im.resize((int(im.width*r), int(im.height*r)), Image.LANCZOS)
        im.save(dst, 'JPEG', quality=90)
        v = Image.open(dst); v.verify()
        report.append((cn, f'OK {os.path.getsize(dst)//1024}KB {im.width}x{im.height}'))
    except Exception as e:
        report.append((cn, f'ERR {e}'))
for cn, st in report:
    print(f'{cn:<14} {st}', flush=True)
print('done', sum(1 for _, s in report if s.startswith(('OK', 'SKIP'))), '/', len(PLAN))

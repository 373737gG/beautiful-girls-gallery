# -*- coding: utf-8 -*-
"""批次 D：按子批精确局部替换 index.html 对应行字段并自检（不整文件重写数据结构）。"""
import os, sys, json, re, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_d_payload as P

ROOT = r'D:\zhumian\工作区\项目归档\美少女图鉴'
sys.path.insert(0, ROOT)
import server

IDX = os.path.join(ROOT, 'index.html')
STORY_DOC = os.path.join(ROOT, '台账', 'story补全来源.md')
TODO_DOC = os.path.join(ROOT, '台账', '待确认清单.md')
OPT = os.path.join(ROOT, '工具脚本', '一次性任务', 'opt20261224')

PART_ORDER = ['d1', 'd2', 'd3', 'd4', 'd5', 'd6']
CHUNKS = [P.MISSING_STORY_40[i:i+10] for i in range(0, 40, 10)]

def apply_part(part):
    raw = open(IDX, encoding='utf-8').read()
    lines = raw.splitlines(True)
    old_data = server.parse_default_data(raw)
    old_byid = {c['id']: c for c in old_data}
    expected_changes = {}

    if part == 'd1':
        for cid, v in P.CV.items():
            expected_changes[cid] = {'cv': v}
        for cid, v in P.DESC.items():
            expected_changes.setdefault(cid, {})['desc'] = v
    elif part in ('d2', 'd3', 'd4', 'd5'):
        chunk = CHUNKS[int(part[1]) - 2]
        for cid in chunk:
            expected_changes[cid] = {'story': P.STORIES[cid]}
    elif part == 'd6':
        for cid, v in P.TAGS.items():
            expected_changes[cid] = {'tags': v}
        for cid in (1236, 1249):
            expected_changes.setdefault(cid, {})['story'] = P.STORIES[cid]
    else:
        raise SystemExit('bad part ' + part)

    found = set()
    out_lines = []
    for ln in lines:
        m = re.match(r'^\{id:(\d+),', ln)
        if not m or int(m.group(1)) not in expected_changes:
            out_lines.append(ln)
            continue
        cid = int(m.group(1))
        found.add(cid)
        body = ln.rstrip('\n')
        nl = '\n' if ln.endswith('\n') else ''
        if cid in P.CV and 'cv' in expected_changes[cid]:
            assert ',cv:' not in body, f'{cid} already has cv key'
            assert body.endswith('},'), body[-30:]
            body = body[:-2] + ',cv:' + json.dumps(P.CV[cid], ensure_ascii=False) + '},'
        if cid in P.DESC and 'desc' in expected_changes[cid]:
            old_seg = 'desc:' + json.dumps(old_byid[cid]['desc'], ensure_ascii=False)
            assert body.count(old_seg) == 1, f'desc seg count fail {cid}'
            body = body.replace(old_seg, 'desc:' + json.dumps(P.DESC[cid], ensure_ascii=False), 1)
        if cid in P.TAGS and 'tags' in expected_changes[cid]:
            assert 'tags:[]' in body, f'tags not empty {cid}'
            assert body.count('tags:[]') == 1
            body = body.replace('tags:[]', 'tags:' + json.dumps(P.TAGS[cid], ensure_ascii=False), 1)
        if 'story' in expected_changes[cid]:
            st_val = json.dumps(P.STORIES[cid], ensure_ascii=False)
            if 'story' in old_byid[cid]:
                assert old_byid[cid]['story'] == ''
                assert body.count('story:""') == 1
                body = body.replace('story:""', 'story:' + st_val, 1)
            else:
                assert body.endswith('},'), body[-30:]
                body = body[:-2] + ',story:' + st_val + '},'
        out_lines.append(body + nl)

    assert found == set(expected_changes), (found, set(expected_changes))
    new_raw = ''.join(out_lines)
    new_data = server.parse_default_data(new_raw)
    new_byid = {c['id']: c for c in new_data}

    # 结构完整性断言
    assert len(new_data) == 1202 and len(new_byid) == 1202
    assert max(new_byid) == 1629
    changed_ids = {i for i in old_byid if old_byid[i] != new_byid.get(i)}
    assert changed_ids == set(expected_changes), (changed_ids, set(expected_changes))
    for cid in expected_changes:
        o, n = old_byid[cid], new_byid[cid]
        for k in set(o) | set(n):
            if k in expected_changes[cid]:
                continue
            assert k in o and k in n and o[k] == n[k], f'unexpected field change id={cid} key={k}'
        for k in expected_changes[cid]:
            if k == 'desc':
                assert n['desc'].startswith(o['desc'])
            elif k == 'story':
                assert o.get('story', '') == '' and n['story'] == P.STORIES[cid]
            elif k == 'cv':
                assert 'cv' not in o and n['cv'] == P.CV[cid]
            elif k == 'tags':
                assert o['tags'] == [] and n['tags'] == P.TAGS[cid]
    for kw in ('待确认', '存疑', '未核实', 'TODO'):
        assert new_raw.count(kw) <= raw.count(kw), f'forbidden kw {kw}'

    open(IDX, 'w', encoding='utf-8', newline='').write(new_raw)

    # 来源文件累计写入
    cum_stories = []
    for p in PART_ORDER[1:PART_ORDER.index(part) + 1] if part != 'd1' else []:
        if p in ('d2', 'd3', 'd4', 'd5'):
            cum_stories.extend(CHUNKS[int(p[1]) - 2])
    if part == 'd6':
        cum_stories.extend([1236, 1249])
    cum_stories = sorted(set(cum_stories))
    write_story_doc(cum_stories, include_cv=(part in PART_ORDER[:]), include_desc=(part != 'd1' or True), applied_cv_d1=True)

    if part == 'd1':
        add_todo_entries([
            ('#241', 'P2.2 CV 留空备案（id 93 蕾米莉亚·斯卡蕾特）：任务书 P2.2 明确「原作官方游戏无固定CV，别硬补」。东方 Project 原作游戏与官方资料确无固定角色配音，故未添加 `cv` 字段，维持缺 cv 状态并在此留档。'),
            ('#242', 'P2.2 CV 查不到留空备案（id 92 瓦雷莉·采佩什）：《恶魔高校D×D》现有动画声优列表（Anibase/BTVA/维基卡司表）均无该角色条目，Fandom 角色页未列 CV；检索到的 `dmrenwu` 页面把「樱井浩美」与利维坦后代简介混拼，属不可靠拼接文本不予采用。按任务书「查不到留空」未补 cv。'),
        ])
    if part == 'd6':
        add_todo_entries([
            ('#243', 'P2.1 补 story 时发现 desc 与官方简介冲突（id 1004 叶曦）：desc 写「与恋人季小萱相守」，但 B 站漫画官方简介（https://manga.bilibili.com/detail/mc30762 ）与萌百（https://zh.moegirl.org.cn/叶曦 ）所示主要关系角色为李照（服装设计师志愿）、白小桃、孙芝雅，未见「季小萱」。按红线 1 未改 desc；story 依据官方简介与萌百撰写，未写未核实的「季小萱」。'),
            ('#244', 'P2.1 补 story 时发现 desc 疑似混入其他角色设定（id 1264 椎名樱子）：desc 写「学园统合图书委员兼图书馆探检部成员，绰号书店，与绫濑夕映同室」，与百度百科（https://baike.baidu.com/view/980893.htm ）及 Fandom 资料中椎名樱子（17号、啦啦队三人组、喜欢卡拉OK与猫）不符，图书委员/「书店」更接近同作品其他图书类角色设定。按红线 1 未改 desc；story 按樱子可靠资料撰写。'),
            ('#245', 'P2.1 补 story 时发现 desc 身份/人名表述差异（id 440 读卖栞）：desc 写「浅村悠太的同班同学…绫濑沙织」，萌百（https://zh.moegirl.org.cn/%E8%AF%BB%E5%8D%96%E6%A0%9E ）记为「月之宫女子大学学生、悠太打工书店的前辈」，同行好友名写作「沙季」。按红线 1 未改 desc；story 只写双方来源均一致的书店日常与送礼情节。另 id 1237 寄住「九条忍家」对应萌百「大宫忍」（同一人不同译名），不影响正文。'),
            ('#246', 'P2.3 顺带发现 cv 疑点（id 89 红玛利亚，未改 cv）：库内 cv 为「名冢佳织」，百度百科（https://wapbaike.baidu.com/view/1624155.htm ）与搜狗百科均记动画配音为「中原麻衣」。因任务书 P2.2 未列 id 89、本轮不越界改已有 cv，留此备查。'),
        ])

    # node --check
    scripts = re.findall(r'<script>(.*?)</script>', new_raw, re.S)
    assert len(scripts) == 1
    js_path = os.path.join(OPT, 'check_d.js')
    open(js_path, 'w', encoding='utf-8').write(scripts[0])
    r = subprocess.run(['node', '--check', js_path], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr

    # 统计剩余缺口
    missing_story_now = [c['id'] for c in new_data if 'story' not in c]
    empty_story_now = [c['id'] for c in new_data if c.get('story') == '']
    missing_cv_now = [c['id'] for c in new_data if 'cv' not in c]
    short_desc = [c['id'] for c in new_data if len(c.get('desc', '')) < 20]
    empty_tags = [c['id'] for c in new_data if c.get('tags') == []]
    print(json.dumps({
        'part': part, 'changed_count': len(changed_ids), 'changed_ids': sorted(changed_ids),
        'missing_story_keys': len(missing_story_now), 'empty_story_strings': len(empty_story_now),
        'missing_cv_keys': len(missing_cv_now), 'missing_cv_ids': missing_cv_now,
        'desc_lt20': short_desc, 'empty_tags': empty_tags, 'node_check': 'PASS'
    }, ensure_ascii=False))

def write_story_doc(story_ids, include_cv=True, include_desc=True, applied_cv_d1=True):
    byid = {c['id']: c for c in server.parse_default_data(open(IDX, encoding='utf-8').read())}
    rows = [
        '# 批次 D · P2.1 story 补全来源台账',
        '',
        '- 日期：2026-12-24',
        '- 任务书依据：《优化任务书-20261224.md》§3.2.1（2–4 句第三人称剧情概述、不复述 desc、逐条附来源 URL）。',
        '- 说明：40 个原本缺少 `story` 字段的条目按 id 升序在本文件列出来源；另 2 个原本 `story:""` 空串条目（1236、1249）亦按授权补空并在表中列出。',
        '',
        '## 一、story 来源（id / 角色 / 来源链接）',
        '',
        '| id | 角色 | 来源链接 |',
        '|---|---|---|',
    ]
    for cid in sorted(story_ids):
        urls = P.STORY_SOURCES[cid]
        cell = '<br>'.join(urls)
        rows.append(f'| {cid} | {byid[cid]["name"]} | {cell} |')
    if include_cv and applied_cv_d1:
        rows += [
            '',
            '## 二、P2.2 补 CV 来源（共 7 条；id 92、93 按规则留空记入待确认清单 #242 / #241）',
            '',
            '| id | 角色 | 补入 cv | 来源链接 |',
            '|---|---|---|---|',
        ]
        for cid in sorted(P.CV):
            rows.append(f'| {cid} | {byid[cid]["name"]} | {P.CV[cid]} | {P.CV_SOURCES[cid]} |')
    if include_desc:
        rows += [
            '',
            '## 三、P2.3 短 desc 扩写与 P2.4 空 tags 补齐依据',
            '',
            '- id 54 西施 desc 扩写参考（服饰/色系/龙珠与青龙特效/展示背景）：' + P.DESC_SOURCES[54],
            '- id 89 红玛利亚 desc 扩写参考（远房亲戚、Level B、体弱与血液交易、猫头鹰视野）：' + P.DESC_SOURCES[89],
            '- id 36 / 57 / 59 / 108 / 228 / 229 空 tags 仅使用库内既有 tag 词（写入前已按全库 tag 词表校验词频 > 0，未造新词）。',
        ]
    open(STORY_DOC, 'w', encoding='utf-8', newline='').write('\n'.join(rows) + '\n')

def add_todo_entries(items):
    t = open(TODO_DOC, encoding='utf-8').read().rstrip('\n')
    added = []
    for tag, body in items:
        if tag in t:
            continue
        added.append(f'- {tag} {body}')
    if added:
        if '\n## ' not in t or '## 2026-12-24 全站优化批' not in t:
            t += '\n\n## 2026-12-24 全站优化批（P2.1–P2.4 数据补齐待确认，编号续排）\n'
        t += '\n\n' + '\n'.join(added) + '\n'
        open(TODO_DOC, 'w', encoding='utf-8', newline='').write(t)

if __name__ == '__main__':
    apply_part(sys.argv[1])

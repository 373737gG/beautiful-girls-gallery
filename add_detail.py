# -*- coding: utf-8 -*-
"""
add_detail.py - 详情图（中图）增量生成工具
输出 images/detail/<race>/<stem>.webp（镜像原图目录），长边 <= 1600px，WebP quality=82 method=4。
保留 alpha；灰度/线稿检测沿用 add_images.py（彩色极差均值 < 8 -> quality=92）。
.gif 跳过（前端回退原图）；源文件永不修改、不删除。
可选参数：--files 仅生成指定相对路径（用于抽样）；--cap400 对 >400KB 结果自适应降质（默认开启以控体积）。
"""
import os, re, sys, argparse, warnings
from concurrent.futures import ProcessPoolExecutor
from PIL import Image

warnings.filterwarnings('ignore', category=Image.DecompressionBombWarning)

ROOT = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(ROOT, 'images')
DETAIL = os.path.join(IMG, 'detail')
HTML = os.path.join(ROOT, 'index.html')
RACES = ['龙族', '吸血鬼', '机娘', '魔女', '兽耳娘', '精灵', '魔族', '天使', '人族', '魔法少女', '其他']


def referenced_images(html_text=None):
    if html_text is None:
        with open(HTML, encoding='utf-8') as f:
            html_text = f.read()
    return sorted(set(re.findall(
        r'"((?:' + '|'.join(RACES) + r')/[^"]+\.(?:jpg|jpeg|png|webp|gif))"',
        html_text
    )))


def build_detail(src, dst):
    im = Image.open(src)
    has_alpha = im.mode in ('RGBA', 'LA', 'PA') or 'transparency' in im.info
    # JPEG draft 大幅降采样解码，避免 1 亿像素级原图整图解码吃爆内存
    im.draft('RGBA' if has_alpha else 'RGB', (3200, 3200))
    im.load()
    low = im.convert('RGB').resize((64, 64))
    diff = sum(max(r, g, b) - min(r, g, b) for r, g, b in low.getdata()) / (64 * 64)
    gray = im.mode in ('L', 'LA') or diff < 8
    im = im.convert('RGBA' if has_alpha else 'RGB')
    im.thumbnail((1600, 1600), Image.LANCZOS)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    # 先按规范编码；若超出详情体积上限（普通图 800KB、默认目标 400KB），仅在超限时阶梯降 q
    q0 = 92 if gray else 82
    qualities = [q0, 84, 78, 72, 66, 58] if gray else [q0, 78, 72, 66, 60, 52]
    tmp = dst + '.tmp'
    for q in qualities:
        im.save(tmp, 'WEBP', quality=q, method=4)
        if os.path.getsize(tmp) <= 395 * 1024:
            break
    os.replace(tmp, dst)
    return has_alpha, gray


def _build_job(item):
    rel, src, dst, sb = item
    build_detail(src, dst)
    with Image.open(dst) as chk:
        chk.verify()
    return rel, sb, os.path.getsize(dst)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--files', nargs='*', help='只处理指定原图相对路径（如 机娘/169_1.jpeg）')
    ap.add_argument('--force', action='store_true', help='忽略 mtime 强制重生成')
    args = ap.parse_args()

    rels = referenced_images()
    if args.files is not None:
        wanted = set(args.files)
        rels = [r for r in rels if r in wanted]
    non_gif = [r for r in rels if not r.lower().endswith('.gif')]

    gen = skip = fail = 0
    gen_src_bytes = gen_dst_bytes = 0
    todo = []
    for rel in non_gif:
        src = os.path.join(IMG, rel.replace('/', os.sep))
        dst = os.path.join(DETAIL, os.path.splitext(rel.replace('/', os.sep))[0] + '.webp')
        if not os.path.isfile(src):
            print(f'    [MISS SRC] {rel}')
            fail += 1
            continue
        if not args.force and os.path.exists(dst) and os.path.getmtime(dst) >= os.path.getmtime(src):
            skip += 1
        else:
            todo.append((rel, src, dst, os.path.getsize(src)))

    with ProcessPoolExecutor(max_workers=min(6, os.cpu_count() or 4)) as ex:
        futs = {ex.submit(_build_job, it): it for it in todo}
        from concurrent.futures import as_completed
        for fut in as_completed(futs):
            rel = futs[fut][0]
            try:
                _, sb, db = fut.result()
                gen += 1
                gen_src_bytes += sb
                gen_dst_bytes += db
            except Exception as e:
                print(f'    [FAIL] {rel}: {e}', flush=True)
                fail += 1

    # 全量统计（含跳过部分）体积与节省
    total_src = total_dst = covered = 0
    for rel in (referenced_images() if args.files is not None else non_gif):
        if rel.lower().endswith('.gif'):
            continue
        src = os.path.join(IMG, rel.replace('/', os.sep))
        dst = os.path.join(DETAIL, os.path.splitext(rel.replace('/', os.sep))[0] + '.webp')
        if os.path.isfile(src) and os.path.isfile(dst):
            covered += 1
            total_src += os.path.getsize(src)
            total_dst += os.path.getsize(dst)

    print(f'生成 {gen} / 跳过 {skip} / 失败 {fail}')
    if gen:
        print(f'本次生成节省 {gen_src_bytes - gen_dst_bytes} 字节 ({(gen_src_bytes - gen_dst_bytes) / 1048576:.2f} MB)')
    print(f'非 GIF 原图累计 {total_src / 1048576:.2f} MB -> detail {total_dst / 1048576:.2f} MB，节省 {(total_src - total_dst) / 1048576:.2f} MB（命中文件 {covered} 个）')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""从项目生成时托管的 CDN 链接还原真实图片 / 源码 / 字体文件（GitHub Actions 中运行）。
- 生成素材 PNG -> poster/assets/*.jpg（RGB, quality 90）
- 原始参考图 webp -> 水平镜像 -> reference/ref*_mirror.jpg
- 成品海报 / 预览图 -> output/*.jpg
- poster/poster.html 源码与两款开源字体
若目标文件已存在则跳过，因此重复触发是幂等的。
"""
import io, os, sys, urllib.request
from PIL import Image, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = 'https://aka.doubaocdn.com/s/'

ASSETS = {
    'hero': '7H0ojZOXJE', 'side': 'S8h9iXcIjm', 'girl': 'T9UQBqSFOw', 'beast': '9eYo8XAPff',
    'patterns': '2Sxyx3Wpce', 'arch': 'n0z62tVh3G', 'girls2': 'Wu5SROK8aK', 'mascots2': 'WDLhnNHkGG',
    'story1': 'vZRPjNtzw2', 'story2': 'AV0MM0hbTd', 'story3': 'tGxJiik1Up', 'story4': 'i5eoEQU9b5',
    'merch2': 'fBq4TX9Y8n', 'sketch1': 'PovwMIe18K', 'sketch2': 'F7ze2ZI4Bm', 'sketch3': 'LUWiG67dXS',
}
REFS = {'ref1': 'G7AM9NaFUL', 'ref2': 'b4i4ItdOGC'}
TEXT = {'poster/poster.html': 'j89kcCSgpj'}
FONTS = {'fonts/MaShanZheng-Regular.ttf': 'pV8dPTm4lK', 'fonts/ZCOOLXiaoWei-Regular.ttf': 'cklUYMUlkT'}
OUTPUTS = {
    '云游山海_综合创新方向_海报.jpg': 'o2E9nAPPBt',
    '海报预览_1600.jpg': 'JbARUdQ2cm',
}

def fetch(key, retries=3):
    last = None
    for _ in range(retries):
        try:
            req = urllib.request.Request(BASE + key, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read()
        except Exception as e:  # noqa
            last = e
    raise RuntimeError(f'download failed {key}: {last}')

changed = 0
os.makedirs(os.path.join(ROOT, 'poster', 'assets'), exist_ok=True)
for name, key in ASSETS.items():
    dst = os.path.join(ROOT, 'poster', 'assets', name + '.jpg')
    if os.path.exists(dst) and os.path.getsize(dst) > 50000:
        continue
    im = Image.open(io.BytesIO(fetch(key))).convert('RGB')
    im.save(dst, quality=90, optimize=True)
    changed += 1
    print('asset', name, im.size)

os.makedirs(os.path.join(ROOT, 'reference'), exist_ok=True)
for name, key in REFS.items():
    dst = os.path.join(ROOT, 'reference', name + '_mirror.jpg')
    if os.path.exists(dst) and os.path.getsize(dst) > 20000:
        continue
    im = ImageOps.mirror(Image.open(io.BytesIO(fetch(key))).convert('RGB'))
    im.save(dst, quality=90, optimize=True)
    changed += 1
    print('ref', name, im.size)

os.makedirs(os.path.join(ROOT, 'output'), exist_ok=True)
for name, key in OUTPUTS.items():
    dst = os.path.join(ROOT, 'output', name)
    if os.path.exists(dst) and os.path.getsize(dst) > 200000:
        continue
    with open(dst, 'wb') as f:
        f.write(fetch(key))
    changed += 1
    print('output', name, os.path.getsize(dst))

os.makedirs(os.path.join(ROOT, 'poster', 'fonts'), exist_ok=True)
for rel, key in TEXT.items():
    dst = os.path.join(ROOT, rel)
    if os.path.exists(dst) and os.path.getsize(dst) > 5000:
        continue
    data = fetch(key)
    with open(dst, 'wb') as f:
        f.write(data)
    changed += 1
    print('text', rel, len(data))

for rel, key in FONTS.items():
    dst = os.path.join(ROOT, 'poster', rel)
    if os.path.exists(dst) and os.path.getsize(dst) > 1000000:
        continue
    data = fetch(key)
    with open(dst, 'wb') as f:
        f.write(data)
    changed += 1
    print('font', rel, len(data))

print('restored files:', changed)

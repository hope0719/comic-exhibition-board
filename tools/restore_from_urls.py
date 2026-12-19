#!/usr/bin/env python3
"""从项目生成时托管的 CDN 链接还原真实图片 / 源码 / 字体文件（GitHub Actions 中运行）。
若目标文件已存在则跳过，因此重复触发是幂等的。
"""
import io, os, sys, time, urllib.request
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
# 键为相对仓库根目录的路径
FILES = {
    'poster/poster.html': 'j89kcCSgpj',
    'poster/fonts/MaShanZheng-Regular.ttf': 'pV8dPTm4lK',
    'poster/fonts/ZCOOLXiaoWei-Regular.ttf': 'cklUYMUlkT',
}
OUTPUTS = {
    '云游山海_综合创新方向_海报.jpg': 'o2E9nAPPBt',
    '海报预览_1600.jpg': 'JbARUdQ2cm',
}

def fetch(key, retries=3, timeout=40):
    last = None
    for i in range(retries):
        t0 = time.time()
        try:
            req = urllib.request.Request(BASE + key, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                data = r.read()
            print(f'  fetched {key} {len(data)} bytes in {time.time()-t0:.1f}s', flush=True)
            return data
        except Exception as e:  # noqa
            last = e
            print(f'  retry {key}: {e}', flush=True)
            time.sleep(2)
    raise RuntimeError(f'download failed {key}: {last}')

changed = 0
failed = []

ensure_dir = lambda *parts: os.makedirs(os.path.join(ROOT, *parts), exist_ok=True)

ensure_dir('poster', 'assets')
for name, key in ASSETS.items():
    dst = os.path.join(ROOT, 'poster', 'assets', name + '.jpg')
    if os.path.exists(dst) and os.path.getsize(dst) > 50000:
        continue
    try:
        im = Image.open(io.BytesIO(fetch(key))).convert('RGB')
        im.save(dst, quality=90, optimize=True)
        changed += 1
        print('asset', name, im.size, flush=True)
    except Exception as e:
        failed.append(('asset', name, str(e)))

ensure_dir('reference')
for name, key in REFS.items():
    dst = os.path.join(ROOT, 'reference', name + '_mirror.jpg')
    if os.path.exists(dst) and os.path.getsize(dst) > 20000:
        continue
    try:
        im = ImageOps.mirror(Image.open(io.BytesIO(fetch(key))).convert('RGB'))
        im.save(dst, quality=90, optimize=True)
        changed += 1
        print('ref', name, im.size, flush=True)
    except Exception as e:
        failed.append(('ref', name, str(e)))

ensure_dir('output')
for name, key in OUTPUTS.items():
    dst = os.path.join(ROOT, 'output', name)
    if os.path.exists(dst) and os.path.getsize(dst) > 200000:
        continue
    try:
        with open(dst, 'wb') as f:
            f.write(fetch(key))
        changed += 1
        print('output', name, os.path.getsize(dst), flush=True)
    except Exception as e:
        failed.append(('output', name, str(e)))

for rel, key in FILES.items():
    dst = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    min_size = 5000 if rel.endswith('.html') else 1000000
    if os.path.exists(dst) and os.path.getsize(dst) > min_size:
        continue
    try:
        data = fetch(key)
        with open(dst, 'wb') as f:
            f.write(data)
        changed += 1
        print('file', rel, len(data), flush=True)
    except Exception as e:
        failed.append(('file', rel, str(e)))

print('restored files:', changed, 'failed:', len(failed), flush=True)
for f in failed:
    print('FAILED', f, flush=True)
if failed:
    sys.exit(1)

#!/usr/bin/env python3
"""下载海报所需开源字体到 poster/fonts/（备用；仓库已包含这两款字体）。
Ma Shan Zheng / ZCOOL XiaoWei 来自 Google Fonts（SIL OFL 1.1）。
Noto Serif CJK SC（思源宋体）需系统安装：Debian/Ubuntu `apt install fonts-noto-cjk`。
"""
import os, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DST = os.path.join(ROOT, 'poster', 'fonts')
os.makedirs(DST, exist_ok=True)

FONTS = {
    'MaShanZheng-Regular.ttf': 'https://github.com/google/fonts/raw/main/ofl/mashanzheng/MaShanZheng-Regular.ttf',
    'ZCOOLXiaoWei-Regular.ttf': 'https://github.com/google/fonts/raw/main/ofl/zcoolxiaowei/ZCOOLXiaoWei-Regular.ttf',
}
for name, url in FONTS.items():
    dst = os.path.join(DST, name)
    if os.path.exists(dst) and os.path.getsize(dst) > 100000:
        print('exists', name); continue
    print('downloading', name)
    urllib.request.urlretrieve(url, dst)
    print('  ->', os.path.getsize(dst), 'bytes')
print('noto-serif-cjk: apt install fonts-noto-cjk  # /usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc')

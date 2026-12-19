#!/usr/bin/env python3
"""（备用工具）若仓库内存在 *.b64 文本，本脚本可将其还原为同名二进制文件：
   *.jpg.b64      -> *.jpg
   *.gz.b64       -> 解压并去掉 .gz.b64 后缀（如 poster.html.gz.b64 -> poster.html）
当前仓库图片已由 GitHub Actions 还原为真实 *.jpg，无需运行本脚本。
用法: python3 tools/decode_assets.py
"""
import base64, gzip, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
count = 0
for dp, dirs, fns in os.walk(ROOT):
    dirs[:] = [d for d in dirs if d not in ('.git', 'tools', '__pycache__')]
    for fn in sorted(fns):
        if not fn.endswith('.b64'):
            continue
        src = os.path.join(dp, fn)
        with open(src, 'r', encoding='ascii') as f:
            raw = base64.b64decode(''.join(f.read().split()))
        if fn.endswith('.gz.b64'):
            raw = gzip.decompress(raw)
            dst = src[:-7]
        else:
            dst = src[:-4]
        with open(dst, 'wb') as f:
            f.write(raw)
        count += 1
        print('decoded', os.path.relpath(dst, ROOT), len(raw), 'bytes')
print('done, total', count)

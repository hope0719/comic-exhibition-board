#!/usr/bin/env python3
"""维护脚本：把 SKILL.md 中的仓库结构说明同步为“素材已真实存在于仓库”的最终形态（幂等）。"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(ROOT, 'SKILL.md')
s = open(p, encoding='utf-8').read()
OLD_STRUCT = """├─ poster/
│  ├─ poster.html                ← 可编辑源码（1600×3268 CSS 稿）
│  ├─ render.py                  ← Chromium 无头渲染脚本
│  ├─ assets/                    ← 16 张生成素材（*.jpg.b64，解码后即用）
│  └─ fonts/README.md
├─ reference/                    ← 原始翻拍镜像图、放大裁片、坐标网格图（*.jpg.b64）
├─ output/                       ← 高清成品海报 + 预览图（*.jpg.b64）
└─ tools/
   ├─ decode_assets.py           ← 一键把 *.b64 还原为真实图片文件
   └─ fetch_fonts.py             ← 下载开源中文字体"""
NEW_STRUCT = """├─ poster/
│  ├─ poster.html                ← 可编辑源码（1600×3268 CSS 稿）
│  ├─ render.py                  ← Chromium 无头渲染脚本
│  ├─ assets/                    ← 16 张生成素材 JPG（hero / side / girl / beast / patterns / arch / girls2 / mascots2 / story1–4 / merch2 / sketch1–3）
│  └─ fonts/                     ← Ma Shan Zheng、ZCOOL XiaoWei 字体 + README
├─ reference/                    ← 原始翻拍镜像图 ref1_mirror.jpg、ref2_mirror.jpg
├─ output/                       ← 高清成品海报（3200×6536）+ 预览图
└─ tools/
   ├─ restore_from_urls.py       ← 从托管链接一键还原全部图片 / 源码 / 字体
   └─ fetch_fonts.py             ← 备用：从 Google Fonts 下载开源字体"""
OLD_NOTE = "> 说明：受 GitHub 连接器仅支持文本方式上传所限，仓库内所有二进制图片以 `.jpg.b64`（Base64 文本）存放；克隆后运行 `python3 tools/decode_assets.py` 即可还原为 `*.jpg`，然后 `python3 poster/render.py out.png 2` 重新出图。"
NEW_NOTE = "> 仓库已包含全部图片、字体与成品图；克隆后直接 `python3 poster/render.py out.png 2` 即可重新出图（需本机安装 Chromium、Playwright 与思源宋体 Noto Serif CJK SC，见 `poster/fonts/README.md`）。"
changed = False
for a, b in [(OLD_STRUCT, NEW_STRUCT), (OLD_NOTE, NEW_NOTE)]:
    if a in s:
        s = s.replace(a, b); changed = True
if changed:
    open(p, 'w', encoding='utf-8').write(s)
    print('SKILL.md synced')
else:
    print('SKILL.md already up to date')

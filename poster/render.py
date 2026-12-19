from playwright.sync_api import sync_playwright
import os, sys

# 用法: python3 render.py <输出图片路径> [倍率=1]
out = sys.argv[1] if len(sys.argv) > 1 else 'poster_out.png'
scale = float(sys.argv[2]) if len(sys.argv) > 2 else 1

HERE = os.path.dirname(os.path.abspath(__file__))
HTML = os.path.join(HERE, 'poster.html')
WIDTH, HEIGHT = 1600, 3268  # 必须与 poster.html 中 #poster 的宽高一致

with sync_playwright() as p:
    b = p.chromium.launch(
        executable_path='/usr/local/bin/chromium',
        args=['--no-sandbox', '--allow-file-access-from-files', '--font-render-hinting=none'],
    )
    pg = b.new_page(viewport={'width': WIDTH, 'height': HEIGHT}, device_scale_factor=scale)
    pg.goto('file://' + HTML)
    pg.wait_for_timeout(2500)
    pg.screenshot(path=out, full_page=True)
    b.close()
print('saved', out)

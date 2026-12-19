# 字体说明

海报使用三款开源中文字体：

| 文件 | 字体 | 用途 | 许可 |
|---|---|---|---|
| `MaShanZheng-Regular.ttf` | 马善政毛笔楷书 Ma Shan Zheng | 主标题「云游山海」 | SIL Open Font License 1.1 |
| `ZCOOLXiaoWei-Regular.ttf` | 站酷小薇 ZCOOL XiaoWei | 副标题、竖排小字、故事名 | SIL Open Font License 1.1 |
| — | 思源宋体 Noto Serif CJK SC | 分区标题、正文、图注（Linux 系统路径 `/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc`） | SIL Open Font License 1.1 |

`poster.html` 里的字体引用名：`'MaShan'`、`'XiaoWei'`、`'Song'`。前两款已随仓库放在本目录；也可用 `python3 tools/fetch_fonts.py` 重新下载。

> ⚠️ ZCOOL XiaoWei 缺少「回」字，文案中避免使用含「回」的词，否则会渲染成黑块。

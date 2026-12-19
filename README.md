# 漫画展板 · Comic Exhibition Board

> 把一张翻拍、镜像、模糊的国风展板照片，重制成一张构图一致、文字可读的高清设计展板；并把整套元素、风格、理念沉淀为可复用的 Skill。

参考实现：**《云游山海 · 综合创新方向》**（青绿山水 × 东方幻想 × 文创衍生），CSS 稿 1600×3268，成品 3200×6536。

![成品海报预览](output/海报预览_1600.jpg)

## 仓库里有什么

| 路径 | 内容 |
|---|---|
| [`SKILL.md`](SKILL.md) | **核心 Skill**：何时用、设计理念、元素清单、风格规范、文案规范、6 步制作流程、用户反馈对照表、常见坑、复刻 Checklist |
| [`docs/design-guide.md`](docs/design-guide.md) | 元素 / 设计风格 / 设计理念详解 + 版式坐标表 + 配色字体速查 |
| [`docs/prompt-templates.md`](docs/prompt-templates.md) | 16 张素材的 AI 生成提示词模板 |
| [`poster/poster.html`](poster/poster.html) | 可编辑海报源码（纯 HTML+CSS 绝对定位，注释分区） |
| [`poster/render.py`](poster/render.py) | Playwright + Chromium 无头渲染脚本（1× / 2×） |
| [`poster/assets/`](poster/assets) | 生成素材 16 张 JPG：山水主视觉、侧景、少女、灵兽、纹样、建筑、三视图、三灵宠、故事 ×4、文创展台、线稿 ×3 |
| [`poster/fonts/`](poster/fonts) | 开源字体 Ma Shan Zheng、ZCOOL XiaoWei 及说明 |
| [`reference/`](reference) | 用户提供的原始参考图（已水平镜像校正） |
| [`output/`](output) | 高清成品海报（3200×6536）与预览图 |
| [`tools/`](tools) | `restore_from_urls.py` 从托管链接还原全部素材；`fetch_fonts.py` 备用下载字体 |

## 重新出图

```bash
pip install playwright pillow && playwright install chromium   # 或使用系统 Chromium 并改 render.py 路径
python3 poster/render.py poster/out.png 2                       # 2 倍渲染 → 3200×6536
```

依赖：Chromium、Playwright、思源宋体 Noto Serif CJK SC（Linux：`apt install fonts-noto-cjk`）。

## 设计一句话

**一卷山水，自上而下讲故事**：青绿山水为骨、东方幻想为魂、留白为气、短句为注；同一只圆徽、同一抹金笔、同一套青绿藕粉暖金，从主视觉贯穿到文创与推演。

## 六个分区

| 序号 | 分区 | 关键词 |
|---|---|---|
| 01 | 设计说明 | 文化来源 · 一段 5–6 行短文 |
| 02 | 核心元素融合 | 提取角色 / 灵兽图腾 / 纹样提取 / 建筑元素（四栏） |
| 03 | 角色设定 | 主角三视图 + 伙伴三灵（与 02 标题同高，右侧栏） |
| 04 | 系列故事插画 | 春山 · 初行 / 玉峡 · 寻瀑 / 夜灯 · 归处 / 沧海 · 观曦 |
| 05 | 文创衍生 | 长条木展台 + 7 个品类胶囊 |
| 06–09 | 设计推演 | 草图构思 / 线稿推演 / 场景线稿 / 色彩定稿 |

## 生成素材一览

| | | | |
|---|---|---|---|
| <img src="poster/assets/girl.jpg" width="200"> | <img src="poster/assets/beast.jpg" width="200"> | <img src="poster/assets/patterns.jpg" width="200"> | <img src="poster/assets/arch.jpg" width="200"> |
| 提取角色 | 灵兽图腾 | 纹样提取 | 建筑元素 |
| <img src="poster/assets/girls2.jpg" width="200"> | <img src="poster/assets/mascots2.jpg" width="200"> | <img src="poster/assets/merch2.jpg" width="200"> | <img src="poster/assets/side.jpg" width="200"> |
| 主角三视图 | 伙伴三灵 | 文创展台 | 侧景山水 |
| <img src="poster/assets/story1.jpg" width="200"> | <img src="poster/assets/story2.jpg" width="200"> | <img src="poster/assets/story3.jpg" width="200"> | <img src="poster/assets/story4.jpg" width="200"> |
| 春山 · 初行 | 玉峡 · 寻瀑 | 夜灯 · 归处 | 沧海 · 观曦 |
| <img src="poster/assets/sketch1.jpg" width="200"> | <img src="poster/assets/sketch2.jpg" width="200"> | <img src="poster/assets/sketch3.jpg" width="200"> | <img src="poster/assets/hero.jpg" width="200"> |
| 草图构思 | 线稿推演 | 场景线稿 | 主视觉山水 |

## 安装为 Skill

把 `SKILL.md` 放入你的 skills 目录即可（例如 `skills/comic-exhibition-board/SKILL.md`）。

## 许可与素材说明

- 展板设计稿、生成素材、参考图均来自本项目制作过程，仅供学习与个人作品集使用。
- 字体（Ma Shan Zheng、ZCOOL XiaoWei）为 SIL Open Font License 开源字体。

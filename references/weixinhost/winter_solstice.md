# 冬至·暖汤（`winter_solstice`）

| 项 | 内容 |
|---|---|
| 模板 ID | `winter_solstice` |
| 名称 | 冬至·暖汤 |
| 分类 | 节日节气 |
| 主色 | `#9C4A2B` |
| 适用 | 米白陶棕，适合节气科普与餐饮推文 |
| 成品 HTML | `references/weixinhost/html/winter_solstice.html` |
| 原文 Markdown | `references/weixinhost/md/winter_solstice.md` |
| 体量 | 23,920 字符 · 60 个 section · 1 张表 · 2 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#D8B48F` | 18 | 描边×18 |
| `#9C4A2B` | 15 | 底色×1 / 文字×9 / 描边×5 |
| `#3A2B23` | 14 | 文字×14 |
| `#6E3420` | 4 | 文字×4 |
| `#FFFFFF` | 3 | 底色×3 |
| `#F4E8D8` | 3 | 底色×3 |
| `#F6E3CF` | 2 | 底色×2 |
| `#FAF4EA` | 2 | 底色×2 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 为什么冬至要吃点热乎的
02. 小馆冬至限定，一碗暖到心里
03. 节气限定菜单与供应时间

## 套用方式

1. 读 `references/weixinhost/html/winter_solstice.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。

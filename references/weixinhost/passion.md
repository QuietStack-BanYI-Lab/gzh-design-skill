# 活力促销（`passion`）

| 项 | 内容 |
|---|---|
| 模板 ID | `passion` |
| 名称 | 活力促销 |
| 分类 | 活动营销 |
| 主色 | `#ffc548` |
| 适用 | 明黄撞色，适合促销活动与情绪表达 |
| 成品 HTML | `references/weixinhost/html/passion.html` |
| 原文 Markdown | `references/weixinhost/md/passion.md` |
| 体量 | 9,128 字符 · 41 个 section · 0 张表 · 0 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#333333` | 7 | 文字×7 |
| `RGB(255, 197, 72)` | 3 | 底色×3 |
| `#FFC548` | 3 | 底色×3 |
| `#2E2200` | 3 | 文字×3 |
| `RGB(40, 40, 40)` | 2 | 文字×2 |
| `#FFFFFF` | 1 | 底色×1 |
| `RGB(255, 255, 255)` | 1 | 文字×1 |
| `RGBA(255, 247, 153, 0.9)` | 1 | 底色×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 带一件你愿意讲述的作品
02. 在交流中遇见新想法
03. 给自己一个开始的机会

## 套用方式

1. 读 `references/weixinhost/html/passion.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。

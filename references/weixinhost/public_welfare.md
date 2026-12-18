# 公益志愿（`public_welfare`）

| 项 | 内容 |
|---|---|
| 模板 ID | `public_welfare` |
| 名称 | 公益志愿 |
| 分类 | 行业专业 |
| 主色 | `#C44536` |
| 适用 | 暖红生态青，适合企业公益与志愿招募 |
| 成品 HTML | `references/weixinhost/html/public_welfare.html` |
| 原文 Markdown | `references/weixinhost/md/public_welfare.md` |
| 体量 | 20,941 字符 · 41 个 section · 1 张表 · 1 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#B5DBD3` | 15 | 描边×15 |
| `#2E3433` | 14 | 文字×14 |
| `#FFFFFF` | 8 | 底色×8 |
| `#236D62` | 8 | 文字×5 / 描边×3 |
| `#EBF6F3` | 3 | 底色×3 |
| `#C44536` | 2 | 文字×2 |
| `#3C9688` | 2 | 描边×2 |
| `#4D3B37` | 2 | 文字×2 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 一次弯腰，让街区环境变得更明亮
02. 每一份善意，都有清晰透明的去向
03. 志愿岗位分工与时间安排

## 套用方式

1. 读 `references/weixinhost/html/public_welfare.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。

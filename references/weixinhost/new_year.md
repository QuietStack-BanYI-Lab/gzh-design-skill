# 元旦·红金（`new_year`）

| 项 | 内容 |
|---|---|
| 模板 ID | `new_year` |
| 名称 | 元旦·红金 |
| 分类 | 节日节气 |
| 主色 | `#C81E1E` |
| 适用 | 红金喜庆，适合跨年祝福与新年寄语 |
| 成品 HTML | `references/weixinhost/html/new_year.html` |
| 原文 Markdown | `references/weixinhost/md/new_year.md` |
| 体量 | 20,276 字符 · 55 个 section · 1 张表 · 2 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#F6D5CC` | 15 | 描边×15 |
| `#333333` | 14 | 文字×14 |
| `#C81E1E` | 8 | 底色×3 / 文字×4 / 描边×1 |
| `#FFFFFF` | 7 | 底色×4 / 文字×3 |
| `#E5B54F` | 2 | 描边×2 |
| `#FFF4F0` | 2 | 底色×2 |
| `#FFF0EB` | 2 | 底色×1 / 描边×1 |
| `#4A2C2A` | 2 | 文字×2 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 给旧年做一个温和收尾
02. 安排一次不赶时间的假期出行
03. 新年第一周的轻盈节奏

## 套用方式

1. 读 `references/weixinhost/html/new_year.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。

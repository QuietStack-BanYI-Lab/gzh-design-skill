# 活动回顾（`event_recap`）

| 项 | 内容 |
|---|---|
| 模板 ID | `event_recap` |
| 名称 | 活动回顾 |
| 分类 | 活动营销 |
| 主色 | `#5E4F7A` |
| 适用 | 雾紫胶片，适合活动回顾与会议纪要 |
| 成品 HTML | `references/weixinhost/html/event_recap.html` |
| 原文 Markdown | `references/weixinhost/md/event_recap.md` |
| 体量 | 26,351 字符 · 59 个 section · 1 张表 · 5 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#B8AECB` | 15 | 描边×15 |
| `#2F2B36` | 14 | 文字×14 |
| `#5E4F7A` | 10 | 底色×1 / 文字×7 / 描边×2 |
| `#43385A` | 9 | 底色×1 / 文字×8 |
| `#FFFFFF` | 5 | 底色×3 / 文字×2 |
| `#ECE3EE` | 5 | 底色×5 |
| `#C9A2A0` | 4 | 底色×1 / 描边×3 |
| `#F6F3F8` | 3 | 底色×3 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 上午：新版本发布
02. 下午：圆桌对谈与用户共创
03. 会议纪要与后续安排

## 套用方式

1. 读 `references/weixinhost/html/event_recap.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。

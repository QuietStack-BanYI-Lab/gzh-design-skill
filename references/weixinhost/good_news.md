# 喜报战报（`good_news`）

| 项 | 内容 |
|---|---|
| 模板 ID | `good_news` |
| 名称 | 喜报战报 |
| 分类 | 活动营销 |
| 主色 | `#B52222` |
| 适用 | 红金星芒，适合周年庆典与业绩喜报 |
| 成品 HTML | `references/weixinhost/html/good_news.html` |
| 原文 Markdown | `references/weixinhost/md/good_news.md` |
| 体量 | 21,017 字符 · 50 个 section · 1 张表 · 1 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#E9C98B` | 19 | 描边×19 |
| `#332825` | 14 | 文字×14 |
| `#B52222` | 10 | 底色×1 / 文字×5 / 描边×4 |
| `#FFFBF3` | 7 | 底色×7 |
| `#D49A2A` | 4 | 描边×4 |
| `#FFFFFF` | 3 | 底色×3 |
| `#5C3A22` | 2 | 文字×2 |
| `#FFF8E6` | 1 | 文字×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 攻坚重点项目，跑出交付加速度
02. 荣耀属于每一位并肩作战的伙伴
03. 本季度核心里程碑成果一览

## 套用方式

1. 读 `references/weixinhost/html/good_news.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。

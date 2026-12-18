# 心理疗愈（`mind_healing`）

| 项 | 内容 |
|---|---|
| 模板 ID | `mind_healing` |
| 名称 | 心理疗愈 |
| 分类 | 人文干货 |
| 主色 | `#3E6B5C` |
| 适用 | 鼠尾草绿，适合心理科普与情绪成长 |
| 成品 HTML | `references/weixinhost/html/mind_healing.html` |
| 原文 Markdown | `references/weixinhost/md/mind_healing.md` |
| 体量 | 21,062 字符 · 49 个 section · 1 张表 · 1 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#C8DDD5` | 19 | 描边×19 |
| `#2F3A36` | 14 | 文字×14 |
| `#F4F8F6` | 7 | 底色×7 |
| `#3E6B5C` | 7 | 文字×7 |
| `#6A9A8B` | 6 | 描边×6 |
| `#FFFFFF` | 3 | 底色×3 |
| `#40574F` | 2 | 文字×2 |
| `#9A8FB8` | 1 | 描边×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 为什么越想“别焦虑”，心里反而越慌
02. 允许自己有低能量时段，也是力量
03. 常见情绪信号与温和应对方式

## 套用方式

1. 读 `references/weixinhost/html/mind_healing.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。

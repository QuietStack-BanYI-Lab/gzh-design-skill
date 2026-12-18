# 医护科普（`medical_care`）

| 项 | 内容 |
|---|---|
| 模板 ID | `medical_care` |
| 名称 | 医护科普 |
| 分类 | 行业专业 |
| 主色 | `#18758C` |
| 适用 | 医护青蓝，适合医院门诊与健康科普 |
| 成品 HTML | `references/weixinhost/html/medical_care.html` |
| 原文 Markdown | `references/weixinhost/md/medical_care.md` |
| 体量 | 16,837 字符 · 39 个 section · 1 张表 · 1 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#C8E3EC` | 17 | 描边×17 |
| `#2A333B` | 14 | 文字×14 |
| `#18758C` | 7 | 底色×1 / 文字×6 |
| `#F3FAFC` | 6 | 底色×6 |
| `#6BB3DC` | 5 | 描边×5 |
| `#FFFFFF` | 4 | 底色×3 / 文字×1 |
| `#2B4352` | 2 | 文字×2 |
| `#8CD0E3` | 1 | 描边×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 居家舒缓咽喉不适的实用方法
02. 哪些信号提示需要尽快前往门诊
03. 常见咽喉症状与建议处理对照

## 套用方式

1. 读 `references/weixinhost/html/medical_care.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。

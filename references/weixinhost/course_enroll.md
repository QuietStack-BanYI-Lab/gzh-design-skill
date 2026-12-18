# 课程招生（`course_enroll`）

| 项 | 内容 |
|---|---|
| 模板 ID | `course_enroll` |
| 名称 | 课程招生 |
| 分类 | 活动营销 |
| 主色 | `#2E4BA8` |
| 适用 | 藏蓝琥珀票券，适合训练营与课程招生 |
| 成品 HTML | `references/weixinhost/html/course_enroll.html` |
| 原文 Markdown | `references/weixinhost/md/course_enroll.md` |
| 体量 | 24,476 字符 · 71 个 section · 1 张表 · 4 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#24345C` | 24 | 文字×18 / 描边×6 |
| `#D5E1EF` | 15 | 描边×15 |
| `#2A3142` | 13 | 文字×13 |
| `#FFFFFF` | 10 | 底色×10 |
| `#D8473C` | 5 | 文字×3 / 描边×2 |
| `#FFE38A` | 4 | 底色×4 |
| `#DCE4EF` | 1 | 描边×1 |
| `#E9EEF6` | 1 | 描边×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 这门课适合谁
02. 课程安排
03. 报名信息

## 套用方式

1. 读 `references/weixinhost/html/course_enroll.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。

# 秋日·落叶（`autumn`）

| 项 | 内容 |
|---|---|
| 模板 ID | `autumn` |
| 名称 | 秋日·落叶 |
| 分类 | 节日节气 |
| 主色 | `#c06423` |
| 适用 | 深秋橙叶，适合秋季活动与温暖叙事 |
| 成品 HTML | `references/weixinhost/html/autumn.html` |
| 原文 Markdown | `references/weixinhost/md/autumn.md` |
| 体量 | 10,425 字符 · 44 个 section · 0 张表 · 0 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#333333` | 7 | 文字×7 |
| `#A8521B` | 5 | 底色×3 / 文字×2 |
| `#C0642308` | 5 | 底色×5 |
| `#FFFFFF` | 4 | 底色×1 / 文字×3 |
| `RGBA(168,82,27,0.18)` | 3 | 描边×3 |
| `RGB(253, 251, 247)` | 1 | 底色×1 |
| `RGB(238, 172, 117)` | 1 | 描边×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 把故事带到桌边
02. 认真听完，再慢慢回应
03. 给这个秋天留个注脚

## 套用方式

1. 读 `references/weixinhost/html/autumn.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。

# 萌趣日常（`cute`）

| 项 | 内容 |
|---|---|
| 模板 ID | `cute` |
| 名称 | 萌趣日常 |
| 分类 | 人文干货 |
| 主色 | `#FF7C24` |
| 适用 | 暖橙气泡，适合轻松可爱的日常表达 |
| 成品 HTML | `references/weixinhost/html/cute.html` |
| 原文 Markdown | `references/weixinhost/md/cute.md` |
| 体量 | 10,355 字符 · 46 个 section · 0 张表 · 0 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#333333` | 7 | 文字×7 |
| `#FF7C2408` | 5 | 底色×5 |
| `#FFF1E0` | 3 | 底色×3 |
| `#FFB067` | 3 | 描边×3 |
| `#A3480C` | 3 | 文字×3 |
| `#FFFFFF` | 1 | 底色×1 |
| `RGB(255, 124, 36)` | 1 | 底色×1 |
| `RGB(255, 255, 255)` | 1 | 文字×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 第一封信，寄给慢吞吞的朋友
02. 第二封信，寄给总是帮忙的朋友
03. 还有一封，留给自己

## 套用方式

1. 读 `references/weixinhost/html/cute.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。

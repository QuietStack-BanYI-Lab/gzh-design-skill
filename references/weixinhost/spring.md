# 春日·花信（`spring`）

| 项 | 内容 |
|---|---|
| 模板 ID | `spring` |
| 名称 | 春日·花信 |
| 分类 | 节日节气 |
| 主色 | `#BD4630` |
| 适用 | 暖橙花枝，适合春季上新与生活方式 |
| 成品 HTML | `references/weixinhost/html/spring.html` |
| 原文 Markdown | `references/weixinhost/md/spring.md` |
| 体量 | 9,367 字符 · 34 个 section · 0 张表 · 0 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#333333` | 6 | 文字×6 |
| `#F6C1C1` | 3 | 描边×3 |
| `#B2402B` | 3 | 文字×3 |
| `#6E3A2D` | 2 | 文字×2 |
| `#FFFFFF` | 1 | 底色×1 |
| `#FFD9DF` | 1 | 描边×1 |
| `#BD4630` | 1 | 文字×1 |
| `#F3BEB2` | 1 | 描边×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 先让空气流动
02. 给常用物品换个位置
03. 留一点空白

## 套用方式

1. 读 `references/weixinhost/html/spring.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。

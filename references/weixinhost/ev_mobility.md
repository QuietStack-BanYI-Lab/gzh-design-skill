# 新能源·智行（`ev_mobility`）

| 项 | 内容 |
|---|---|
| 模板 ID | `ev_mobility` |
| 名称 | 新能源·智行 |
| 分类 | 行业专业 |
| 主色 | `#0B57D0` |
| 适用 | 钛银激光蓝光轨，适合新能源车评与智驾 |
| 成品 HTML | `references/weixinhost/html/ev_mobility.html` |
| 原文 Markdown | `references/weixinhost/md/ev_mobility.md` |
| 体量 | 25,181 字符 · 66 个 section · 1 张表 · 4 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#D5DFEC` | 19 | 描边×19 |
| `#0B57D0` | 18 | 文字×17 / 描边×1 |
| `#242E3F` | 13 | 文字×13 |
| `#121826` | 9 | 文字×7 / 描边×2 |
| `#EEF3F9` | 7 | 底色×7 |
| `#C8D8EE` | 5 | 描边×5 |
| `#FFFFFF` | 2 | 底色×2 |
| `#F7F9FC` | 1 | 底色×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 核心实测数据
02. 续航与智驾拆解
03. 冬季长途出行建议

## 套用方式

1. 读 `references/weixinhost/html/ev_mobility.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。

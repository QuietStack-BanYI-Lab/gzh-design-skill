# 几何拼贴（`memphis_pop`）

| 项 | 内容 |
|---|---|
| 模板 ID | `memphis_pop` |
| 名称 | 几何拼贴 |
| 分类 | 生活种草 |
| 主色 | `#2B2D5C` |
| 适用 | 马卡龙几何，适合社群活动与潮流生活 |
| 成品 HTML | `references/weixinhost/html/memphis_pop.html` |
| 原文 Markdown | `references/weixinhost/md/memphis_pop.md` |
| 体量 | 21,754 字符 · 57 个 section · 1 张表 · 5 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#2B2D5C` | 39 | 底色×1 / 文字×16 / 描边×22 |
| `#2A2B45` | 14 | 文字×14 |
| `#FFF0B3` | 5 | 底色×5 |
| `#FFFFFF` | 4 | 底色×3 / 文字×1 |
| `#FFB8C9` | 3 | 底色×3 |
| `#FFFBF2` | 3 | 底色×3 |
| `#C8B6FF` | 3 | 描边×3 |
| `#3B3D63` | 2 | 文字×2 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 本周玩什么：三个快乐角落
02. 第一次来？这样玩最省心
03. 活动时间和报名方式

## 套用方式

1. 读 `references/weixinhost/html/memphis_pop.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。

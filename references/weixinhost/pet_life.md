# 萌宠生活（`pet_life`）

| 项 | 内容 |
|---|---|
| 模板 ID | `pet_life` |
| 名称 | 萌宠生活 |
| 分类 | 生活种草 |
| 主色 | `#B85314` |
| 适用 | 奶杏暖橘，适合宠物日记与养宠科普 |
| 成品 HTML | `references/weixinhost/html/pet_life.html` |
| 原文 Markdown | `references/weixinhost/md/pet_life.md` |
| 体量 | 21,936 字符 · 49 个 section · 1 张表 · 1 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#F2CFA3` | 22 | 描边×22 |
| `#3C3028` | 14 | 文字×14 |
| `#FFF9F0` | 6 | 底色×6 |
| `#B85314` | 5 | 文字×5 |
| `#FFFFFF` | 4 | 底色×4 |
| `#7A4A24` | 2 | 文字×2 |
| `#5E422C` | 2 | 文字×2 |
| `#F6C688` | 1 | 描边×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 掉毛季别慌，勤梳比频繁洗澡更有效
02. 肠胃敏感期，饮食微调要循序渐进
03. 猫咪与狗狗换季照护重点对比

## 套用方式

1. 读 `references/weixinhost/html/pet_life.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。

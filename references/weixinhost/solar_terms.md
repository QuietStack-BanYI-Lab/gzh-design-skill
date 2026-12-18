# 节气·日晷（`solar_terms`）

| 项 | 内容 |
|---|---|
| 模板 ID | `solar_terms` |
| 名称 | 节气·日晷 |
| 分类 | 节日节气 |
| 主色 | `#2E5B57` |
| 适用 | 黛青日晷，二十四节气通用 |
| 成品 HTML | `references/weixinhost/html/solar_terms.html` |
| 原文 Markdown | `references/weixinhost/md/solar_terms.md` |
| 体量 | 27,711 字符 · 54 个 section · 1 张表 · 5 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#2E5B57` | 19 | 底色×1 / 文字×9 / 描边×9 |
| `#2A302D` | 14 | 文字×14 |
| `#B9CBC3` | 14 | 描边×14 |
| `#1F403D` | 7 | 文字×7 |
| `#E1EBE5` | 5 | 底色×5 |
| `#FFFFFF` | 3 | 底色×3 |
| `#EEF2EC` | 2 | 底色×2 |
| `#F6F3EA` | 2 | 底色×1 / 文字×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 大寒是什么时候
02. 书房节气活动预告
03. 节气知识小卡

## 套用方式

1. 读 `references/weixinhost/html/solar_terms.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。

# 企业招聘（`recruitment`）

| 项 | 内容 |
|---|---|
| 模板 ID | `recruitment` |
| 名称 | 企业招聘 |
| 分类 | 活动营销 |
| 主色 | `#1F4FA8` |
| 适用 | 蓝黄商务卡，适合社招校招与雇主品牌 |
| 成品 HTML | `references/weixinhost/html/recruitment.html` |
| 原文 Markdown | `references/weixinhost/md/recruitment.md` |
| 体量 | 18,843 字符 · 44 个 section · 1 张表 · 1 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#CFDDF3` | 19 | 描边×19 |
| `#2B2F36` | 14 | 文字×14 |
| `#FFFFFF` | 5 | 底色×4 / 文字×1 |
| `#1F4FA8` | 5 | 底色×1 / 文字×3 / 描边×1 |
| `#F5B324` | 5 | 底色×1 / 描边×4 |
| `#FFFDF7` | 3 | 底色×3 |
| `#1B6EC2` | 3 | 文字×3 |
| `#F5F8FE` | 3 | 底色×3 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 为什么选择星海数科
02. 我们在寻找这样的同行者
03. 本期热招岗位一览

## 套用方式

1. 读 `references/weixinhost/html/recruitment.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。

# 美妆护肤（`beauty_skincare`）

| 项 | 内容 |
|---|---|
| 模板 ID | `beauty_skincare` |
| 名称 | 美妆护肤 |
| 分类 | 生活种草 |
| 主色 | `#9E4B43` |
| 适用 | 豆沙粉细框，适合美妆护肤与好物种草 |
| 成品 HTML | `references/weixinhost/html/beauty_skincare.html` |
| 原文 Markdown | `references/weixinhost/md/beauty_skincare.md` |
| 体量 | 18,284 字符 · 48 个 section · 1 张表 · 1 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#F2D2CA` | 15 | 描边×15 |
| `#3A3130` | 14 | 文字×14 |
| `#9E4B43` | 7 | 文字×7 |
| `#FFFFFF` | 6 | 底色×6 |
| `#F4A596` | 6 | 描边×6 |
| `#FDEEEB` | 4 | 底色×4 |
| `#FFF6F4` | 3 | 底色×3 |
| `#4D3D3B` | 2 | 文字×2 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 为什么换季时越“猛药”越容易翻车
02. 底妆服帖不卡粉的妆前细节
03. 不同肤质换季单品挑选速查

## 套用方式

1. 读 `references/weixinhost/html/beauty_skincare.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。

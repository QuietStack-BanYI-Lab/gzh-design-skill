# 主题索引与选择决策表

> 本表由 `scripts/template_import.py` 从 `references/templates/registry.json` 生成，勿手改；选型入口见 `references/templates/catalog.md`。

本表是主题信息的**单一来源**。工作流第 1 步据此向用户展示选项，第 2 步据"组件库文件"列读取对应库，下划线标记时据"正文下划线 CSS"列取值。

每个主题的**英文标识**（用于产物命名 `{中文名}({标识}).html`、Agent 引用）= "组件库文件"列去掉 `theme-` 前缀与 `.md` 后缀。展示给用户仍用中文名。

## 已注册主题

| 主题 | 主色 | 适用场景 | 组件库文件 | 正文下划线 CSS |
|------|------|---------|-----------|---------------|
| 摸鱼绿 | `#059669` | 教程、测评、清单、工具盘点（卡片丰富、信息密度高，默认推荐） | `references/theme-moyu-green.md` | `border-bottom:2px solid #A7F3D0;font-weight:600;` |
| 红白色系 | `#DC2626` | 深度分析、观点、力量感话题（经典编辑风，编号章节+引言卡+签名区，红色克制点睛） | `references/theme-red-white.md` | `border-bottom:2px solid #FECACA;font-weight:600;` |
| 石墨极简风 | `#52525B` | 设计、科技评论、专业观点、高端品牌（极简克制、留白理性、全灰阶） | `references/theme-graphite-minimal.md` | `border-bottom:2px solid #52525B;font-weight:600;` |
| 留白禅意风 | `#4A5D52` | 禅意冥想、极简生活、深度随笔、艺术留白（呼吸感最强） | `references/theme-zen-whitespace.md` | `border-bottom:1.5px solid #B5C8BC;font-weight:500;` |
| 摸鱼票据风 | `#059669` | 测评、工具对比、创意评测（票据/门票视觉隐喻，星级评分+编号+硬阴影卡片） | `references/theme-moyu-ticket.md` | `border-bottom:2px solid #A7F3D0;font-weight:600;` |
| 橄榄手记 | `#1E1F23` | 内刊手记、深度评测、案例复盘、系统性说明文档（编辑部内刊质感，分节形式多样，信息密度偏高） | `references/theme-olive-journal.md` | `border-bottom:2px solid #ed7b2f;font-weight:600;` |
| 琥珀橘色系 | `#EA580C` | 活力热情、创意盘点、产品宣传、活动推广（明快温暖，杂志感） | `references/theme-amber-orange.md` | `border-bottom:2px solid #EA580C;font-weight:600;` |
| 焦糖棕知性风 | `#B45309` | 深度思考、读书随笔、咖啡馆氛围、观点长文（知性书卷气） | `references/theme-caramel-brown.md` | `border-bottom:2px solid #B45309;font-weight:600;` |
| 卡片笔记风 | `#6366F1` | 知识整理、读书笔记、清单体、方法论拆解、教程盘点（卡片化结构，清单友好） | `references/theme-card-notes.md` | `border-bottom:2px solid #C7D2FE;font-weight:600;color:#111827;` |
| 奶油暖阳风 | `#E8A87C` | 温暖治愈、生活随笔、轻杂志、情感与成长话题（大圆角暖调） | `references/theme-cream-warmth.md` | `border-bottom: 2px solid #EDD5B8;font-weight: 600;color: #5C4A3A;` |
| 数据信息图风 | `#0891B2` | 数据复盘、年度报告、增长分析、指标对比（KPI 卡+进度条+柱状图） | `references/theme-data-infographic.md` | `border-bottom:2px solid #06B6D4;font-weight:600;color:#0F172A;` |
| 杂志特稿风 | `#A87C4F` | 深度特稿、人物访谈、文学评论、品牌故事（衬线印刷质感） | `references/theme-editorial-feature.md` | `border-bottom:2px solid #A87C4F;font-weight:600;color:#1A1A1A;` |
| 绿色科技风 | `#10B981` | 产品评测、科技资讯、工具实测、结构化杂志稿（Hero 卡+Case 标签） | `references/theme-emerald-tech.md` | `border-bottom:2px solid #10B981;` |
| 黑白灰色系 | `#1A1A1A` | 高端编辑风、极简观点、品牌内刊、黑白视觉（银灰下划线，墨黑锚点） | `references/theme-mono-black.md` | `border-bottom:2px solid #D1D5DB;font-weight:600;` |
| 青石板极简风 | `#475569` | 理性评论、建筑感设计、商务观点、无彩色高端稿 | `references/theme-slate-minimal.md` | `border-bottom:2px solid #475569;font-weight:600;` |
| 赤陶科技风 | `#B05A3C` | 科技期刊、温润产品稿、案例复盘（暖灰+赤陶点缀，Hero/CTA 结构） | `references/theme-terracotta-tech.md` | `border-bottom:2px solid #D6D3D1;font-weight:600;` |

## 选择建议

- **用户选择制**：用户没指定主题时，把本表全部主题列给用户选（中文名 + 适用场景），不替用户定；最贴合题材的主题可标"（推荐）"放第一位。
- 全自动模式（用户明说"直接排"）才自动选：默认第一行主题，题材明显契合其它主题时选契合项并在交付时说明理由。
- 同一篇文章只用一套主题，不混搭。

## 下划线色值的权威性

正文关键词下划线一律用上表"正文下划线 CSS"列的值。组件库里可能有浅色下划线变体，那是可选样式；**正文关键词标记以本表为单一权威来源**，避免双轨。

## 新主题登记流程

1. 把主题组件库写入 `references/theme-{英文标识}.md`（格式要求见 SKILL.md「添加新主题的规范」）。
2. 在上表登记一行；首个/最常用主题放第一行作为默认推荐。
3. 跑 `python3 scripts/component_lint.py .` 确认 0 ERROR。

> 用户想要全新风格时，可走 `references/theme-generator.md` 的自定义主题生成流程：按偏好/参考图生成区块库（预览存 `assets/theme-previews/`），确认后转标准主题库并按上面流程登记。

## 另一条线：成品模板库（75 套）

上表内置主题是「组件库 + 自动排版」。若用户要的是**现成版式的成品壳**（节日推文、活动招募、会员礼遇、影评票根、播客笔记、企业简报等强版式场景），改走 `references/templates/catalog.md` 里 `kind=shell` 的 75 套成品模板：每套含可直接粘贴的完整 HTML + 色板 + 结构大纲。两套体系互斥，一篇文只走一条。

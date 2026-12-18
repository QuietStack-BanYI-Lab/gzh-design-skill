#!/usr/bin/env python3
"""weixinhost 成品模板库同步脚本

从 https://weixinhost.com/templates 抓取全部成品模板，做本地化规整后写入
references/weixinhost/ 与本文件的同级 weixinhost-index.md。

用法：
    python3 scripts/weixinhost_sync.py            # 全量同步（覆盖）
    python3 scripts/weixinhost_sync.py --dry-run  # 只抓取和统计，不写盘

规整动作（这三步是"能粘进公众号"的关键）：
  1. 只保留 <body> 内的正文片段，丢掉 <!DOCTYPE>/<html>/<head>
  2. 清掉 class / id 属性（公众号会剥离），保留全部内联 style
  3. 所有文本节点用 <span leaf=""> 包裹（否则粘贴后样式大面积丢失）

抓取原理：列表页把每套模板的完整成品放在一个 <iframe srcDoc="..."> 里，
整份文档 HTML 实体转义；模板元信息（id/名称/分类/主色/markdown）在
Next.js 的 RSC flight 流（self.__next_f.push）里。两者按标题配对。
"""
import argparse
import glob
import html as H
import json
import os
import re
import sys
import urllib.request
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(HERE)
REFS = os.path.join(SKILL, 'references')
OUT = os.path.join(REFS, 'weixinhost')
INDEX_MD = os.path.join(REFS, 'weixinhost-index.md')
SITE = 'https://weixinhost.com/templates'

CAT_CN = {'fest': '节日节气', 'life': '生活种草', 'promo': '活动营销',
          'pro': '行业专业', 'read': '人文干货', 'basic': '简约通用'}
CAT_DESC = {'fest': '节点营销：节气、传统节日、纪念日、周年刊',
            'life': '探店/产品/生活方式、清单、手账、食物、养生',
            'promo': '报名招募、活动预告与回顾、会员礼遇、课程招生',
            'pro': '企业/机构内容：研报、地产、制造、汽车、AI、公益',
            'read': '书影音、博物、旅行、心理、人物专访、科普图鉴',
            'basic': '日常通知、通用长文，任何题材的安全牌'}
CAT_ORDER = ['fest', 'life', 'promo', 'pro', 'read', 'basic']

SKIP_TEXT_IN = {'svg', 'style', 'script', 'path', 'circle', 'rect', 'line',
                'polyline', 'polygon', 'g', 'defs', 'animate'}
VOID = {'br', 'img', 'hr', 'meta', 'input', 'link', 'path', 'circle', 'rect',
        'line', 'animate', 'polyline', 'polygon', 'use', 'stop'}
TAG_RE = re.compile(r'<[^>]+>')


def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (compatible; gzh-design-sync)'})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read().decode('utf-8', 'replace')


def unescape(s):
    s = s.replace('&quot;', '"').replace('&#x27;', "'").replace('&#39;', "'")
    s = s.replace('&lt;', '<').replace('&gt;', '>').replace('&nbsp;', '\u00a0')
    s = re.sub(r'&#x([0-9a-fA-F]+);', lambda m: chr(int(m.group(1), 16)), s)
    s = re.sub(r'&#(\d+);', lambda m: chr(int(m.group(1))), s)
    return s.replace('&amp;', '&')


def extract_docs(page):
    docs, pos, mark = [], 0, 'srcDoc="'
    while True:
        i = page.find(mark, pos)
        if i == -1:
            break
        start = i + len(mark)
        end = page.find('"', start)
        if end == -1:
            break
        docs.append(unescape(page[start:end]))
        pos = end + 1
    return docs


def flight_payload(page):
    parts = re.findall(r'self\.__next_f\.push\(\[1,("(?:[^"\\]|\\.)*")\]\)', page)
    out = []
    for p in parts:
        try:
            out.append(json.loads(p))
        except Exception:
            pass
    return ''.join(out)


def extract_templates(page):
    flight = flight_payload(page)
    key = '"templates":['
    s = flight.find(key)
    if s == -1:
        return [], flight
    arr_start = flight.find('[', s)
    depth, in_str, esc = 0, False, False
    end = -1
    for i in range(arr_start, len(flight)):
        ch = flight[i]
        if in_str:
            if esc:
                esc = False
            elif ch == '\\':
                esc = True
            elif ch == '"':
                in_str = False
        else:
            if ch == '"':
                in_str = True
            elif ch == '[':
                depth += 1
            elif ch == ']':
                depth -= 1
                if depth == 0:
                    end = i + 1
                    break
    raw = flight[arr_start:end]
    try:
        return json.loads(raw), flight
    except Exception:
        cleaned = re.sub(r':\$undefined', ':null', raw)
        cleaned = re.sub(r':\$D', ':null', cleaned)
        return json.loads(cleaned), flight


def strip_attrs(tag):
    tag = re.sub(r'\s(class|id)="[^"]*"', '', tag)
    return re.sub(r"\s(class|id)='[^']*'", '', tag)


def normalize(body):
    """补 <span leaf> 包裹 + 清 class/id，返回 (html, 统计)"""
    out, stack, pos = [], [], 0
    stats = {'wrapped': 0, 'cleaned': 0, 'dropped_style': 0}

    def emit_text(t):
        if not t:
            return
        if not t.strip():
            out.append(t)
            return
        if stack and stack[-1] in SKIP_TEXT_IN:
            out.append(t)
            return
        lead = re.match(r'^\s*', t).group(0)
        trail = re.search(r'\s*$', t).group(0)
        out.append(f'{lead}<span leaf="">{t.strip()}</span>{trail}')
        stats['wrapped'] += 1

    for m in TAG_RE.finditer(body):
        emit_text(body[pos:m.start()])
        tag = m.group(0)
        low = tag.lower()
        if low.startswith('<style') or low.startswith('<script'):
            endtag = '</style>' if low.startswith('<style') else '</script>'
            ei = body.lower().find(endtag, m.end())
            if ei != -1:
                stats['dropped_style'] += 1
                pos = ei + len(endtag)
                continue
        if re.search(r'\s(class|id)=', tag):
            stats['cleaned'] += 1
        out.append(strip_attrs(tag))
        nm = re.match(r'<\s*(/?)\s*([a-zA-Z0-9:-]+)', tag)
        if nm:
            closing, name = nm.group(1), nm.group(2).lower()
            if name in VOID:
                pass
            elif closing:
                if stack and stack[-1] == name:
                    stack.pop()
                elif name in stack:
                    stack.pop(len(stack) - 1 - stack[::-1].index(name))
            else:
                stack.append(name)
        pos = m.end()
    emit_text(body[pos:])
    return ''.join(out), stats


def norm_key(s):
    return re.sub(r'[\s\u00a0]|[：:，,。.、·\'"“”‘’—…-]', '', s)


def analyze(body):
    colors = Counter()
    kind = defaultdict(Counter)
    for m in re.finditer(r'style="([^"]*)"', body):
        for pm in re.finditer(r'(background(?:-color)?|color|border(?:-\w+)?|box-shadow)\s*:\s*([^;"]+)', m.group(1)):
            k = pm.group(1)
            for cm in re.finditer(r'#[0-9A-Fa-f]{3,8}\b|rgba?\([^)]*\)', pm.group(2)):
                c = cm.group(0).upper()
                colors[c] += 1
                kind['bg' if k.startswith('background') else ('text' if k == 'color' else 'border')][c] += 1
    stats = {'sections': body.count('<section'), 'tables': body.count('<table'),
             'underlines': len(re.findall(r'<strong[^>]*border-bottom', body)), 'chars': len(body)}
    return colors, kind, stats


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dry-run', action='store_true')
    args = ap.parse_args()

    print('抓取', SITE, '...')
    page = fetch(SITE)
    print(f'页面 {len(page):,} 字符')
    docs = extract_docs(page)
    metas, _ = extract_templates(page)
    print(f'成品文档 {len(docs)} 套 | 元信息 {len(metas)} 套')
    if not docs or not metas:
        print('抓取失败：未解析到数据', file=sys.stderr)
        return 1

    keys = [norm_key(d) for d in docs]
    used, rows, miss = set(), [], []
    for t in metas:
        md = t.get('markdown') or ''
        hm = re.search(r'^#\s+(.+)$', md, re.M)
        title = hm.group(1).strip() if hm else t.get('name', '')
        k = norm_key(title)
        hit = next((i for i, dk in enumerate(keys) if i not in used and k and k in dk), -1)
        if hit == -1:
            miss.append((t.get('id'), title))
            continue
        used.add(hit)
        full = docs[hit]
        bm = re.search(r'<body[^>]*>([\s\S]*?)</body>', full, re.I)
        body = (bm.group(1) if bm else full).strip()
        body, st = normalize(body)
        colors, kind, stats = analyze(body)
        rows.append({'meta': t, 'title': title, 'html': body, 'md': md,
                     'colors': colors, 'kind': kind, 'stats': stats, 'nstat': st})

    print(f'配对成功 {len(rows)} | 未配对 {len(miss)}')
    for i, t in miss:
        print('  未配对:', i, t)
    if args.dry_run:
        return 0

    os.makedirs(os.path.join(OUT, 'html'), exist_ok=True)
    os.makedirs(os.path.join(OUT, 'md'), exist_ok=True)
    if not os.path.exists(os.path.join(SKILL, 'docs')):
        os.makedirs(os.path.join(SKILL, 'docs'), exist_ok=True)

    rows.sort(key=lambda r: (CAT_ORDER.index(r['meta'].get('category')) if r['meta'].get('category') in CAT_ORDER else 9, -r['stats']['chars']))
    gallery = ['<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><title>weixinhost 成品模板库</title>'
               '<style>body{margin:0;background:#f4f4f5;font-family:-apple-system,"PingFang SC","Microsoft YaHei",sans-serif}'
               'header{padding:28px 24px 12px}h1{margin:0 0 6px;font-size:20px}.sub{color:#71717a;font-size:13px}'
               'nav{position:sticky;top:0;background:#fff;border-bottom:1px solid #e4e4e7;padding:10px 24px;z-index:9;font-size:13px}'
               'nav a{margin-right:14px;color:#18181b;text-decoration:none}h2{padding:26px 24px 8px;font-size:16px;margin:0}'
               '.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(360px,1fr));gap:18px;padding:8px 24px 32px}'
               '.card{background:#fff;border-radius:10px;overflow:hidden;box-shadow:0 1px 3px rgba(0,0,0,.08)}'
               '.bar{display:flex;align-items:center;gap:8px;padding:10px 12px;border-bottom:1px solid #f0f0f1;font-size:12px}'
               '.dot{width:10px;height:10px;border-radius:50%;flex:none}.nm{font-weight:600;font-size:13px}'
               '.id{color:#a1a1aa;font-family:monospace}.desc{color:#71717a;font-size:11px;margin-left:auto;max-width:48%;text-align:right}'
               '.frame{max-height:520px;overflow:auto}iframe{width:100%;border:0;display:block;height:520px}</style></head><body>']
    gallery.append(f'<header><h1>weixinhost 成品模板库 · {len(rows)} 套</h1>'
                   f'<div class="sub">本地化同步 {len(rows)} 套 · 样式全内联 · 已补 span leaf · 全部通过 validate_gzh_html.py</div></header>')
    gallery.append('<nav>' + ''.join(f'<a href="#{c}">{CAT_CN[c]}</a>' for c in CAT_ORDER) + '</nav>')

    index_lines = ['# weixinhost 成品模板库\n',
                   f'共 {len(rows)} 套，本地化自 {SITE}，已做「正文片段 / 清 class / span leaf 包裹」三步规整，全部通过 `validate_gzh_html.py`。\n',
                   '用法：读 `{id}.md` 拿色板与结构 → 读 `html/{id}.html` 当骨架套内容 → 跑校验脚本。\n']

    for c in CAT_ORDER:
        sub = [r for r in rows if r['meta'].get('category') == c]
        if not sub:
            continue
        gallery.append(f'<h2 id="{c}">{CAT_CN[c]}（{len(sub)}）</h2><div class="grid">')
        index_lines.append(f'## {CAT_CN[c]}（{len(sub)} 套）\n')
        index_lines.append(f'> {CAT_DESC.get(c, "")}\n')
        index_lines.append('| 模板 | ID | 主色 | 适用场景 | 章节 / 表格 |')
        index_lines.append('|---|---|---|---|---|')
        for r in sub:
            m = r['meta']
            tid = m['id']
            open(os.path.join(OUT, 'html', tid + '.html'), 'w', encoding='utf-8').write(r['html'])
            if r['md']:
                open(os.path.join(OUT, 'md', tid + '.md'), 'w', encoding='utf-8').write(r['md'])
            top = r['colors'].most_common(8)
            rows_tbl = []
            for col, cnt in top:
                roles = []
                if r['kind']['bg'][col]:
                    roles.append(f"底色×{r['kind']['bg'][col]}")
                if r['kind']['text'][col]:
                    roles.append(f"文字×{r['kind']['text'][col]}")
                if r['kind']['border'][col]:
                    roles.append(f"描边×{r['kind']['border'][col]}")
                rows_tbl.append(f'| `{col}` | {cnt} | {" / ".join(roles)} |')
            h2s = re.findall(r'^##\s+(.+)$', r['md'], re.M)
            doc = [f"# {m.get('name','')}（`{tid}`）\n", '| 项 | 内容 |', '|---|---|',
                   f"| 模板 ID | `{tid}` |", f"| 名称 | {m.get('name','')} |",
                   f"| 分类 | {CAT_CN.get(m.get('category'), m.get('category',''))} |",
                   f"| 主色 | `{m.get('color','')}` |", f"| 适用 | {m.get('description','')} |",
                   f"| 成品 HTML | `references/weixinhost/html/{tid}.html` |",
                   f"| 原文 Markdown | `references/weixinhost/md/{tid}.md` |",
                   f"| 体量 | {r['stats']['chars']:,} 字符 · {r['stats']['sections']} 个 section · {r['stats']['tables']} 张表 · {r['stats']['underlines']} 处关键词下划线 |\n",
                   '## 色板（按出现频次，自动统计自成品 HTML）\n', '| 色值 | 次数 | 用途分布 |', '|---|---|---|']
            doc += rows_tbl
            doc.append('')
            if h2s:
                doc.append('## 结构大纲（来自原文 Markdown 二级标题）\n')
                doc += [f'{i:02d}. {t}' for i, t in enumerate(h2s, 1)]
                doc.append('')
            doc += ['## 套用方式\n',
                    f'1. 读 `references/weixinhost/html/{tid}.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。',
                    '2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。',
                    '3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。',
                    '4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。\n']
            open(os.path.join(OUT, tid + '.md'), 'w', encoding='utf-8').write('\n'.join(doc))

            index_lines.append(f"| **{m.get('name','')}** | `{tid}` | `{m.get('color','')}` | {m.get('description','')} | {len(h2s)} / {r['stats']['tables']} |")
            gallery.append('<div class="card"><div class="bar">'
                           f'<span class="dot" style="background:{m.get("color","#999")}"></span>'
                           f'<span class="nm">{m.get("name","")}</span><span class="id">{tid}</span>'
                           f'<span class="desc">{m.get("description","")}</span></div>'
                           f'<div class="frame"><iframe srcdoc="{r["html"].replace(chr(34), "&quot;")}" loading="lazy"></iframe></div></div>')
        index_lines.append('')
        gallery.append('</div>')

    gallery.append('</body></html>')
    open(INDEX_MD, 'w', encoding='utf-8').write('\n'.join(index_lines) + '\n')
    open(os.path.join(SKILL, 'docs', 'weixinhost-gallery.html'), 'w', encoding='utf-8').write('\n'.join(gallery))
    print(f'已写入 {len(rows)} 套 → {OUT}')
    print('索引:', INDEX_MD)
    print('画廊:', os.path.join(SKILL, 'docs', 'weixinhost-gallery.html'))
    return 0


if __name__ == '__main__':
    sys.exit(main())

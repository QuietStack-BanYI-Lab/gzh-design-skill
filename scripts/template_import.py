#!/usr/bin/env python3
"""模板注册表导入器（唯一入口）

以前每导入一批模板就新开一份索引（10 套组件库一份、75 套成品壳又一份），
索引和登记流程都分裂。本脚本把这些收敛成一份注册表：

    references/templates/registry.json   ← 唯一事实来源（所有模板，不分批次来源）
    references/templates/catalog.md      ← 由注册表生成的人读总索引（Agent 选型入口）
    references/theme-index.md            ← 由注册表生成的主题速查（保留原有正文，只换表格）

两条互斥的模板体系用 kind 区分，但**登记在一处、选型走一个入口**：

    kind = theme   组件库型（从零生成，references/theme-*.md）
    kind = shell   成品壳型（替换内容，references/weixinhost/**）

用法：
    python3 scripts/template_import.py all               # 全量：迁移主题 + 抓取成品壳 + 重建索引
    python3 scripts/template_import.py themes             # 只把 references/theme-*.md 入册
    python3 scripts/template_import.py weixinhost         # 抓取 weixinhost 并入册（--offline 用本地文件）
    python3 scripts/template_import.py catalog            # 只重建 catalog.md 与 theme-index.md

所有子命令都是幂等的：按 id 覆盖更新，重复跑不会产生重复行；新批次只追加差异。
"""
import argparse
import datetime
import json
import shutil
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(HERE)
REFS = os.path.join(SKILL, 'references')
TPL_DIR = os.path.join(REFS, 'templates')
REGISTRY = os.path.join(TPL_DIR, 'registry.json')
CATALOG = os.path.join(TPL_DIR, 'catalog.md')
THEME_INDEX = os.path.join(REFS, 'theme-index.md')
SHELL_DIR = os.path.join(REFS, 'weixinhost')
SHELL_INDEX = os.path.join(SHELL_DIR, 'template-index.json')
TODAY = datetime.date.today().isoformat()

CAT_ORDER = ['fest', 'life', 'promo', 'pro', 'read', 'basic']
CAT_CN = {'fest': '节日节气', 'life': '生活种草', 'promo': '活动营销',
          'pro': '行业专业', 'read': '人文干货', 'basic': '简约通用',
          'theme': '组件库主题'}
CAT_DESC = {'fest': '节点营销：节气、传统节日、纪念日、周年刊',
            'life': '探店/产品/生活方式、清单、手账、食物、养生',
            'promo': '报名招募、活动预告与回顾、会员礼遇、课程招生',
            'pro': '企业/机构内容：研报、地产、制造、汽车、AI、公益',
            'read': '书影音、博物、旅行、心理、人物专访、科普图鉴',
            'basic': '日常通知、通用长文，任何题材的安全牌',
            'theme': '从零生成的长文排版，组件库 + 自动编号 + 关键词下划线'}


# ---------------------------------------------------------------- registry io

def load_registry():
    if os.path.exists(REGISTRY):
        with open(REGISTRY, encoding='utf-8') as f:
            data = json.load(f)
    else:
        data = {'version': 1, 'updated': TODAY, 'batches': [], 'entries': []}
    data.setdefault('entries', [])
    data.setdefault('batches', [])
    return data


def save_registry(data):
    os.makedirs(TPL_DIR, exist_ok=True)
    data['updated'] = TODAY
    # 保留入册顺序：theme-index 第一行是默认推荐主题，不能被排序打乱
    with open(REGISTRY, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write('\n')


def upsert(data, entry, batch):
    """按 id 覆盖更新，返回 'new' / 'updated' / 'unchanged'"""
    entry.setdefault('batch', batch)
    entry.setdefault('addedAt', TODAY)
    for i, old in enumerate(data['entries']):
        if old['id'] == entry['id'] and old['kind'] == entry['kind']:
            merged = dict(old)
            merged.update(entry)
            merged['addedAt'] = old.get('addedAt', TODAY)      # 保留首次入册日期
            probe = {k: v for k, v in merged.items() if k != 'updatedAt'}
            base = {k: v for k, v in old.items() if k != 'updatedAt'}
            if json.dumps(probe, sort_keys=True) == json.dumps(base, sort_keys=True):
                return 'unchanged'
            merged['updatedAt'] = TODAY
            data['entries'][i] = merged
            return 'updated'
    data['entries'].append(entry)
    return 'new'


def touch_batch(data, name, note=''):
    for b in data['batches']:
        if b['name'] == name:
            b['syncedAt'] = TODAY
            if note:
                b['note'] = note
            return
    data['batches'].append({'name': name, 'addedAt': TODAY, 'syncedAt': TODAY, 'note': note})


# ---------------------------------------------------------------- themes

def parse_theme_rows():
    """从现有 theme-index.md 表格读取主题元数据"""
    if not os.path.exists(THEME_INDEX):
        return []
    rows = []
    for line in open(THEME_INDEX, encoding='utf-8'):
        s = line.strip()
        if not s.startswith('|') or s.startswith('|---') or s.startswith('| 主题') or s.startswith('|------'):
            continue
        cells = [c.strip() for c in s.strip('|').split('|')]
        if len(cells) < 5:
            continue
        name, primary, usage, path, underline = cells[:5]
        m = re.search(r'theme-([\w-]+)\.md', path)
        if not m:
            continue
        tid = m.group(1)
        color = re.search(r'#[0-9A-Fa-f]{3,8}', primary)
        rows.append({
            'id': tid,
            'name': re.sub(r'[*`]', '', name),
            'kind': 'theme',
            'category': 'theme',
            'desc': usage,
            'primary': color.group(0).upper() if color else '',
            'primary_label': re.sub(r'[`]', '', primary).strip(),
            'underline': re.sub(r'[`]', '', underline).strip(),
            'entry': f'references/theme-{tid}.md',
            'assets': {},
        })
    return rows


def ingest_themes(data):
    stats = {'new': 0, 'updated': 0, 'unchanged': 0}
    rows = parse_theme_rows()
    for r in rows:
        if not os.path.exists(os.path.join(SKILL, r['entry'])):
            print(f'  ! 跳过（组件库缺失）: {r["id"]}')
            continue
        stats[upsert(data, r, 'builtin-themes')] += 1
    touch_batch(data, 'builtin-themes', 'theme-*.md 组件库型主题')
    print(f'主题入册: 新增 {stats["new"]}，更新 {stats["updated"]}，未变 {stats["unchanged"]}')
    return stats


# ---------------------------------------------------------------- shells

def ingest_weixinhost(data, offline=False):
    if not offline:
        sys.path.insert(0, HERE)
        try:
            import weixinhost_sync
            print('抓取 weixinhost ...')
            weixinhost_sync.main.__globals__['__name__'] = '__main__'
            argv = sys.argv
            sys.argv = ['weixinhost_sync.py']
            try:
                weixinhost_sync.main()
            finally:
                sys.argv = argv
        except SystemExit:
            pass
        except Exception as e:
            print(f'  ! 抓取失败，改用本地文件：{e}')

    if not os.path.exists(SHELL_INDEX):
        print('  ! 没有本地成品壳索引，跳过（先跑 weixinhost 同步）')
        return {'new': 0, 'updated': 0, 'unchanged': 0}

    shells = json.load(open(SHELL_INDEX, encoding='utf-8'))
    stats = {'new': 0, 'updated': 0, 'unchanged': 0}
    for s in shells:
        tid = s['id']
        if not os.path.exists(os.path.join(SHELL_DIR, 'html', tid + '.html')):
            print(f'  ! 跳过（成品缺失）: {tid}')
            continue
        entry = {
            'id': tid,
            'name': s['name'],
            'kind': 'shell',
            'category': s.get('cat') or s.get('category') or 'basic',
            'desc': s.get('desc') or s.get('description', ''),
            'primary': s.get('color', '').upper(),
            'underline': '',
            'entry': f'references/weixinhost/{tid}.md',
            'assets': {
                'html': f'references/weixinhost/html/{tid}.html',
                'md': f'references/weixinhost/md/{tid}.md',
            },
            'stats': {'chars': s.get('chars', 0), 'tables': s.get('tables', 0)},
        }
        stats[upsert(data, entry, 'weixinhost')] += 1
    touch_batch(data, 'weixinhost', 'weixinhost.com/templates 成品壳')
    print(f'成品壳入册: 新增 {stats["new"]}，更新 {stats["updated"]}，未变 {stats["unchanged"]}')
    return stats


# ---------------------------------------------------------------- catalog

def entry_cell(e):
    """表格里的一行，两类 kind 共用列，空值写 —"""
    if e['kind'] == 'theme':
        usage = e.get('desc', '')
    else:
        usage = e.get('desc', '')
    stat = e.get('stats') or {}
    size = f"{stat['chars']:,}" if stat.get('chars') else '—'
    return f"| **{e['name']}** | `{e['id']}` | `{e.get('primary','—')}` | {usage} | {size} |"


def build_catalog(data):
    L = []
    ents = data['entries']
    themes = [e for e in ents if e['kind'] == 'theme']
    shells = [e for e in ents if e['kind'] == 'shell']
    L.append('# 模板总索引（选型入口）\n')
    L.append(f'全部 {len(ents)} 套模板登记在 `references/templates/registry.json`，本文件由 '
             f'`scripts/template_import.py catalog` 生成，**手改会被覆盖**。\n')
    L.append('两种 kind，用途不同、互斥使用：\n')
    L.append('| kind | 是什么 | 怎么用 | 数量 |')
    L.append('|---|---|---|---|')
    L.append(f'| `theme` | 组件库型：设计变量 + 组件 + 骨架 + 配方表 | 从零生成，读组件库按配方装配 | {len(themes)} |')
    L.append(f'| `shell` | 成品壳型：已排好的完整正文片段 | 读成品 HTML 当骨架，替换内容 | {len(shells)} |')
    L.append('')
    L.append('## 先判断走哪条\n')
    L.append('| 用户需求 | 走哪条 |')
    L.append('|---|---|')
    L.append('| 长文、教程、观点、评测，要自动编号与关键词下划线 | `theme` |')
    L.append('| 节日推文、活动招募、会员礼遇、票根/播客/像素等强版式 | `shell` |')
    L.append('| 校园通知、日常长文、无强风格要求 | 两者皆可，优先 `shell` 的简约通用 |')
    L.append('')
    L.append('## shell：成品壳（按题材分组）\n')
    for c in CAT_ORDER:
        sub = [e for e in shells if e['category'] == c]
        if not sub:
            continue
        L.append(f'### {CAT_CN[c]}（{len(sub)} 套）\n')
        L.append(f'> {CAT_DESC[c]}\n')
        L.append('| 模板 | ID | 主色 | 适用场景 | 正文字符数 |')
        L.append('|---|---|---|---|---|')
        L.extend(entry_cell(e) for e in sub)
        L.append('')
    L.append('## theme：组件库主题\n')
    L.append(f'> {CAT_DESC["theme"]}\n')
    L.append('| 主题 | ID | 主色 | 适用场景 | 正文字符数 |')
    L.append('|---|---|---|---|---|')
    L.extend(entry_cell(e) for e in themes)
    L.append('')
    L.append('## 新增一批模板\n')
    L.append('不要再新建索引文件。把内容放到位后跑一条命令，注册表与索引自动更新：\n')
    L.append('```bash')
    L.append('python3 scripts/template_import.py themes          # 新增/改动 references/theme-*.md')
    L.append('python3 scripts/template_import.py weixinhost      # 同步并合并 weixinhost 成品壳')
    L.append('python3 scripts/template_import.py catalog         # 只重建索引')
    L.append('```')
    L.append('')
    L.append('## 批次记录\n')
    L.append('| 批次 | 首次入册 | 最近同步 | 说明 |')
    L.append('|---|---|---|---|')
    for b in data['batches']:
        L.append(f"| `{b['name']}` | {b.get('addedAt','—')} | {b.get('syncedAt','—')} | {b.get('note','')} |")
    L.append('')
    with open(CATALOG, 'w', encoding='utf-8') as f:
        f.write('\n'.join(L))
    print(f'索引已生成: {CATALOG}（theme {len(themes)} / shell {len(shells)}）')


def build_theme_index(data):
    """保留 theme-index.md 原有正文，只替换表格行，保证旧引用不断"""
    themes = [e for e in data['entries'] if e['kind'] == 'theme']
    header = '| 主题 | 主色 | 适用场景 | 组件库文件 | 正文下划线 CSS |'
    divider = '|------|------|---------|-----------|---------------|'
    new_rows = [f"| {e['name']} | `{e.get('primary','')}` | {e.get('desc','')} | `{e['entry']}` | `{e.get('underline','')}` |"
                for e in themes]
    if os.path.exists(THEME_INDEX):
        lines = open(THEME_INDEX, encoding='utf-8').read().splitlines()
    else:
        lines = ['# 主题索引与选择决策表', '', '## 已注册主题', '', header, divider]
    out, i, replaced = [], 0, False
    while i < len(lines):
        if lines[i].strip() == header:
            out.extend([header, divider])
            out.extend(new_rows)
            replaced = True
            i += 1
            while i < len(lines) and lines[i].strip().startswith('|'):
                i += 1
            continue
        out.append(lines[i])
        i += 1
    if not replaced:
        out.extend(['', '## 已注册主题', '', header, divider] + new_rows)
    note = '> 本表由 `scripts/template_import.py` 从 `references/templates/registry.json` 生成，勿手改；选型入口见 `references/templates/catalog.md`。'
    if note not in out:
        for idx, line in enumerate(out):
            if line.startswith('# '):
                out.insert(idx + 1, '\n' + note)
                break
    with open(THEME_INDEX, 'w', encoding='utf-8') as f:
        f.write('\n'.join(out) + '\n')
    print(f'主题速查已更新: {THEME_INDEX}（{len(themes)} 套）')


# ---------------------------------------------------------------- 可视化选型台

GALLERY = os.path.join(SKILL, 'docs', 'template-gallery.html')

GALLERY_TPL = r'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>公众号模板选型台 · __COUNT__ 套</title>
<style>
*{box-sizing:border-box}
body{margin:0;background:#f5f6f8;color:#1b1d22;font:14px/1.55 -apple-system,"PingFang SC","Microsoft YaHei",sans-serif}
.bar{position:sticky;top:0;z-index:9;background:rgba(245,246,248,.92);backdrop-filter:blur(12px);border-bottom:1px solid #e4e6eb;padding:14px 20px}
.bar h1{margin:0 0 10px;font-size:17px;letter-spacing:.2px}
.bar h1 small{font-weight:400;color:#71757e;margin-left:8px;font-size:12px}
.row{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
.row+.row{margin-top:8px}
.tab,.chip{border:1px solid #dfe2e8;background:#fff;color:#3b3f47;border-radius:999px;padding:5px 13px;font-size:13px;cursor:pointer;transition:.15s}
.tab:hover,.chip:hover{border-color:#b9bec8}
.tab.on{background:#1b1d22;border-color:#1b1d22;color:#fff}
.chip.on{background:#eef1ff;border-color:#9aa6ef;color:#2f3ba8;font-weight:600}
input[type=search]{flex:1;min-width:200px;max-width:320px;border:1px solid #dfe2e8;border-radius:10px;padding:7px 12px;font-size:13px;outline:none;background:#fff}
input[type=search]:focus{border-color:#9aa6ef}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(272px,1fr));gap:18px;padding:20px}
.card{background:#fff;border:1px solid #e7e9ee;border-radius:14px;overflow:hidden;display:flex;flex-direction:column;transition:.18s}
.card:hover{box-shadow:0 6px 24px rgba(20,25,40,.10);transform:translateY(-2px)}
.thumb{height:430px;background:#f0f1f4;overflow:hidden;position:relative}
.thumb iframe{width:100%;height:100%;border:0;background:#fff;display:block}
.thumb .ph{height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;color:#9aa0ab;font-size:12px}
.swatch{height:150px;display:flex}
.swatch i{flex:1}
.meta{padding:12px 14px 14px;border-top:1px solid #f0f1f4}
.name{font-weight:600;font-size:15px;display:flex;align-items:center;gap:8px}
.dot{width:11px;height:11px;border-radius:50%;flex:0 0 auto;box-shadow:0 0 0 3px rgba(0,0,0,.05)}
.id{font:12px/1.5 ui-monospace,SFMono-Regular,Menlo,monospace;color:#8a8f99;margin-top:3px}
.desc{color:#5a5f6a;font-size:12.5px;margin-top:7px;min-height:34px}
.foot{display:flex;align-items:center;justify-content:space-between;margin-top:10px;gap:8px}
.tag{font-size:11.5px;color:#71757e;background:#f4f5f7;border-radius:6px;padding:3px 7px}
.copy{border:1px solid #dfe2e8;background:#fff;border-radius:8px;padding:5px 11px;font-size:12.5px;cursor:pointer;color:#2f3ba8}
.copy:hover{background:#eef1ff;border-color:#9aa6ef}
.copy.ok{background:#e8f7ee;border-color:#8fd6a8;color:#1e7a44}
.empty{padding:60px 20px;text-align:center;color:#9aa0ab}
footer{padding:24px;color:#9aa0ab;font-size:12px;text-align:center}
</style>
</head>
<body>
<div class="bar">
  <h1>公众号模板选型台<small>__COUNT__ 套 · 点卡片上的「复制 id」告诉我选哪套</small></h1>
  <div class="row" id="tabs">
    <button class="tab on" data-kind="all">全部 __COUNT__</button>
    <button class="tab" data-kind="shell">成品壳 __SHELLS__<span style="opacity:.6">（套壳改字）</span></button>
    <button class="tab" data-kind="theme">组件库 __THEMES__<span style="opacity:.6">（从零生成）</span></button>
    <input type="search" id="q" placeholder="搜索名称 / id / 场景关键词…">
  </div>
  <div class="row" id="chips"></div>
</div>
<div class="grid" id="grid"></div>
<div class="empty" id="empty" hidden>没有匹配的模板</div>
<footer>由 <code>scripts/template_import.py catalog</code> 从 <code>references/templates/registry.json</code> 生成 · 勿手改</footer>
<script id="data" type="application/json">__DATA__</script>
<script>
const DATA = JSON.parse(document.getElementById('data').textContent);
const CATS = __CATS__;
const grid = document.getElementById('grid');
const chips = document.getElementById('chips');
const empty = document.getElementById('empty');
const q = document.getElementById('q');
let kind = 'all', cat = 'all', kw = '';

chips.innerHTML = CATS.map(c => `<button class="chip on" data-cat="${c[0]}">${c[1]}</button>`).join('');
document.querySelectorAll('#chips .chip').forEach(b => b.onclick = () => {
  cat = b.dataset.cat;
  document.querySelectorAll('#chips .chip').forEach(x => x.classList.toggle('on', x === b));
  render();
});
document.querySelectorAll('#tabs .tab').forEach(b => b.onclick = () => {
  kind = b.dataset.kind;
  document.querySelectorAll('#tabs .tab').forEach(x => x.classList.toggle('on', x === b));
  render();
});
q.oninput = () => { kw = q.value.trim().toLowerCase(); render(); };

const io = new IntersectionObserver(es => {
  es.forEach(en => {
    if (!en.isIntersecting) return;
    const c = en.target, id = c.dataset.id;
    io.unobserve(c);
    const html = window.SHELL_HTML[id];
    const box = c.querySelector('.thumb');
    if (html) {
      const f = document.createElement('iframe');
      f.setAttribute('scrolling', 'yes');
      f.srcdoc = html;
      box.innerHTML = '';
      box.appendChild(f);
    }
  });
}, { rootMargin: '300px' });

window.SHELL_HTML = {};
DATA.forEach(d => { if (d.html) window.SHELL_HTML[d.id] = d.html; });

function render() {
  const list = DATA.filter(d =>
    (kind === 'all' || d.kind === kind) &&
    (cat === 'all' || d.category === cat) &&
    (!kw || (d.name + ' ' + d.id + ' ' + d.desc).toLowerCase().includes(kw))
  );
  empty.hidden = list.length > 0;
  grid.innerHTML = list.map(d => {
    const thumb = d.kind === 'shell'
      ? `<div class="thumb"><div class="ph">滚动到此处加载预览…</div></div>`
      : `<div class="swatch">${d.dots.map(c => `<i style="background:${c}"></i>`).join('')}</div>`;
    const stat = d.kind === 'shell' ? `${d.chars.toLocaleString()} 字` : '组件库';
    return `<article class="card" data-id="${d.id}">
      ${thumb}
      <div class="meta">
        <div class="name"><span class="dot" style="background:${d.primary}"></span>${d.name}</div>
        <div class="id">${d.id}</div>
        <div class="desc">${d.desc}</div>
        <div class="foot">
          <span class="tag">${d.kind === 'shell' ? d.clabel : '从零装配'} · ${stat}</span>
          <button class="copy" data-copy="${d.id}">复制 id</button>
        </div>
      </div>
    </article>`;
  }).join('');
  grid.querySelectorAll('.card').forEach(c => { if (c.querySelector('.thumb')) io.observe(c); });
  grid.querySelectorAll('.copy').forEach(b => b.onclick = async () => {
    try { await navigator.clipboard.writeText(b.dataset.copy); }
    catch (e) {
      const t = document.createElement('textarea');
      t.value = b.dataset.copy; document.body.appendChild(t); t.select();
      document.execCommand('copy'); t.remove();
    }
    const old = b.textContent; b.textContent = '已复制'; b.classList.add('ok');
    setTimeout(() => { b.textContent = old; b.classList.remove('ok'); }, 1200);
  });
}
render();
</script>
</body>
</html>
'''


def build_gallery(data):
    """按注册表生成可视化选型台，shell 的成品 HTML 内嵌，滚动到视口才渲染。"""
    items, cats = [], []
    for e in data['entries']:
        rec = {'id': e['id'], 'name': e['name'], 'kind': e['kind'],
               'category': e.get('category') or 'theme', 'desc': e.get('desc', ''),
               'primary': e.get('primary', '#888')}
        rec['clabel'] = CAT_CN.get(rec['category'], '组件库')
        rec['chars'] = (e.get('stats') or {}).get('chars', 0)
        if e['kind'] == 'shell':
            p = os.path.join(SKILL, (e.get('assets') or {}).get('html', ''))
            rec['html'] = open(p, encoding='utf-8').read() if os.path.exists(p) else ''
            rec['dots'] = []
        else:
            rec['html'] = ''
            rec['dots'] = [e.get('primary', '#888'), e.get('primary_label') or '#EFEFEF',
                           '#FFFFFF', e.get('primary', '#888'), '#E9E9EC']
        items.append(rec)
    if any(i['kind'] == 'shell' for i in items):
        cats = [[c, CAT_CN[c]] for c in CAT_ORDER]
    payload = json.dumps(items, ensure_ascii=False).replace('</', '<\\/')
    n_shell = sum(1 for i in items if i['kind'] == 'shell')
    html = (GALLERY_TPL.replace('__DATA__', payload)
            .replace('__CATS__', json.dumps([['all', '全部题材']] + cats, ensure_ascii=False))
            .replace('__COUNT__', str(len(items)))
            .replace('__SHELLS__', str(n_shell))
            .replace('__THEMES__', str(len(items) - n_shell)))
    os.makedirs(os.path.dirname(GALLERY), exist_ok=True)
    with open(GALLERY, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f'选型台已生成: {GALLERY}（{len(items)} 套，{os.path.getsize(GALLERY) // 1024} KB）')


# --------------------------------------------------------------- 静态 API（给 HiAgent 等云端智能体）

API_DIR = os.path.join(SKILL, 'docs', 'api')
PAGES_BASE = os.environ.get('GZH_PAGES_BASE', 'https://quietstack-banyi-lab.github.io/gzh-design-skill')


def build_api(data):
    """把注册表发布成静态 JSON 接口：/api/index.json 列表，/api/t-{id}.json 单条详情。

    Pages 直接托管，云端智能体用 HTTP GET 取，不需要跑服务。
    """
    os.makedirs(API_DIR, exist_ok=True)
    # 清空旧的：既有扁平 t-{id}.json，也有目录式 t/{id}/index.json
    for old in os.listdir(API_DIR):
        p = os.path.join(API_DIR, old)
        if os.path.isfile(p) and old.endswith('.json'):
            os.remove(p)
        elif os.path.isdir(p):
            shutil.rmtree(p)
    items = []
    for e in data['entries']:
        items.append({
            'id': e['id'], 'name': e['name'], 'kind': e['kind'],
            'category': e.get('category') or 'theme',
            'categoryCN': CAT_CN.get(e.get('category'), '组件库'),
            'primary': e.get('primary', ''), 'desc': e.get('desc', ''),
            'chars': (e.get('stats') or {}).get('chars', 0),
            # 目录式路径：/api/t/{id}/index.json —— 路径参数独占整段，符合 OpenAPI 规范，导入器不会拒
            'detail': f'api/t/{e["id"]}/index.json',
            'gallery': f'{PAGES_BASE}/template-gallery.html',
        })
        detail = dict(items[-1])
        detail['underline'] = e.get('underline', '')
        detail['batch'] = e.get('batch', '')
        detail['addedAt'] = e.get('addedAt', '')
        # 说明（色板 / 结构大纲 / 套用要点）
        entry_path = os.path.join(SKILL, e.get('entry', ''))
        detail['spec'] = open(entry_path, encoding='utf-8').read() if os.path.exists(entry_path) else ''
        if e['kind'] == 'shell':
            html_path = os.path.join(SKILL, (e.get('assets') or {}).get('html', ''))
            detail['html'] = open(html_path, encoding='utf-8').read() if os.path.exists(html_path) else ''
            detail['howto'] = '把用户内容替换进同结构的 section，样式串/色值/section 层级原样保留，只换文字与数据。'
        else:
            lib_path = os.path.join(SKILL, e.get('entry', ''))
            detail['library'] = open(lib_path, encoding='utf-8').read() if os.path.exists(lib_path) else ''
            detail['html'] = ''
            detail['howto'] = '组件库型（theme）：按 spec 的配方表选组件，从零装配生成整篇 HTML，不要直接套用。'
        with open(os.path.join(API_DIR, f't-{e["id"]}.json'), 'w', encoding='utf-8') as f:
            json.dump(detail, f, ensure_ascii=False, indent=1)
        # 同时写目录式路径，供 OpenAPI 插件按 {id} 参数取
        sub = os.path.join(API_DIR, 't', e['id'])
        os.makedirs(sub, exist_ok=True)
        with open(os.path.join(sub, 'index.json'), 'w', encoding='utf-8') as f:
            json.dump(detail, f, ensure_ascii=False, indent=1)
    index = {'count': len(items), 'theme': sum(1 for i in items if i['kind'] == 'theme'),
             'shell': sum(1 for i in items if i['kind'] == 'shell'),
             'updated': TODAY, 'gallery': f'{PAGES_BASE}/template-gallery.html',
             'categories': [[c, CAT_CN[c]] for c in CAT_ORDER],
             'items': items}
    with open(os.path.join(API_DIR, 'index.json'), 'w', encoding='utf-8') as f:
        json.dump(index, f, ensure_ascii=False, indent=1)
    print(f'静态 API 已生成: {API_DIR}（index.json + {len(items)} 个详情）')


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=['all', 'themes', 'weixinhost', 'catalog', 'gallery', 'api'])
    ap.add_argument('--offline', action='store_true', help='成品壳不联网，直接用本地文件')
    args = ap.parse_args()

    data = load_registry()
    if args.cmd in ('all', 'themes'):
        ingest_themes(data)
    if args.cmd in ('all', 'weixinhost'):
        ingest_weixinhost(data, offline=args.offline)
    save_registry(data)
    if args.cmd in ('all', 'themes', 'weixinhost', 'catalog', 'gallery', 'api'):
        build_catalog(data)
        build_theme_index(data)
        build_gallery(data)
        build_api(data)
    n_theme = sum(1 for e in data['entries'] if e['kind'] == 'theme')
    n_shell = sum(1 for e in data['entries'] if e['kind'] == 'shell')
    print(f'注册表: {len(data["entries"])} 条（theme {n_theme} / shell {n_shell}）')
    return 0


if __name__ == '__main__':
    sys.exit(main())

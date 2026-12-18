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


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=['all', 'themes', 'weixinhost', 'catalog'])
    ap.add_argument('--offline', action='store_true', help='成品壳不联网，直接用本地文件')
    args = ap.parse_args()

    data = load_registry()
    if args.cmd in ('all', 'themes'):
        ingest_themes(data)
    if args.cmd in ('all', 'weixinhost'):
        ingest_weixinhost(data, offline=args.offline)
    save_registry(data)
    if args.cmd in ('all', 'themes', 'weixinhost', 'catalog'):
        build_catalog(data)
        build_theme_index(data)
    n_theme = sum(1 for e in data['entries'] if e['kind'] == 'theme')
    n_shell = sum(1 for e in data['entries'] if e['kind'] == 'shell')
    print(f'注册表: {len(data["entries"])} 条（theme {n_theme} / shell {n_shell}）')
    return 0


if __name__ == '__main__':
    sys.exit(main())

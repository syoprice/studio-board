#!/usr/bin/env python3
"""Build the studio board page from boards/*.md.

    python tools/build.py            -> dist/index.html (one self-contained page, every board)
    python tools/build.py --check    -> parse only; exit 1 on a malformed board

Board format (one Markdown file per project, see README.md):
    # Project name
    Free text lines (shown under the title)
    ## Column name
    - Card title #tag — optional note
"""
import json, re, sys, html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COLUMNS = ['Next', 'Doing', 'Backlog', 'Done']   # display order; any other ## heading is an error
CARD = re.compile(r'^-\s+(?P<title>.+?)(?P<tags>(?:\s+#[\w-]+)*)(?:\s+[—-]\s+(?P<note>.+))?$')


def parse(path):
    name, about, cols, col, errs = path.stem, [], {c: [] for c in COLUMNS}, None, []
    for n, raw in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
        line = raw.rstrip()
        if not line:
            continue
        if line.startswith('# '):
            name = line[2:].strip()
        elif line.startswith('## '):
            col = line[3:].strip()
            if col not in cols:
                errs.append(f'{path.name}:{n}: unknown column "{col}" (use {", ".join(COLUMNS)})')
                col = None
        elif line.startswith('- '):
            m = CARD.match(line)
            if not m or col is None:
                errs.append(f'{path.name}:{n}: card outside a column or unreadable: {line}')
                continue
            cols[col].append({'title': m['title'].strip(),
                              'tags': [t[1:] for t in m['tags'].split()],
                              'note': (m['note'] or '').strip()})
        elif col is None:
            about.append(line)
        else:
            errs.append(f'{path.name}:{n}: text inside a column must be a "- " card: {line}')
    return {'id': path.stem, 'name': name, 'about': about, 'columns': cols}, errs


def main():
    boards, errs = [], []
    for p in sorted((ROOT / 'boards').glob('*.md')):
        b, e = parse(p)
        boards.append(b)
        errs += e
    for e in errs:
        print('ERROR', e)
    if errs:
        sys.exit(1)
    total = sum(len(c) for b in boards for c in b['columns'].values())
    print(f'{len(boards)} boards, {total} cards')
    if '--check' in sys.argv:
        return
    data = json.dumps({'boards': boards, 'columns': COLUMNS}, ensure_ascii=False).replace('<', '\\u003c')
    page = (ROOT / 'tools' / 'page.html').read_text(encoding='utf-8').replace('/*DATA*/null', data)
    out = ROOT / 'dist' / 'index.html'
    out.parent.mkdir(exist_ok=True)
    out.write_text(page, encoding='utf-8')
    print('wrote', out.relative_to(ROOT))


if __name__ == '__main__':
    main()

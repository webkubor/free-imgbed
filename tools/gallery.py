#!/usr/bin/env python3
"""Generate one gallery block for README and VitePress. Standard library only."""
import argparse
import html
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = 'https://img.webkubor.online/brand/'
START = '<!-- logo-gallery:start -->'
END = '<!-- logo-gallery:end -->'
TARGETS = ('README.md', 'docs/guide/logo-gallery.md')
spec = importlib.util.spec_from_file_location('check_brand', ROOT / 'tools/check-brand.py')
contract = importlib.util.module_from_spec(spec)
spec.loader.exec_module(contract)


def entries(manifests=None):
    if manifests is None:
        manifests = contract.load_manifests()
    return sorted((m['id'], m['asset'], m['darkAsset'])
                  for m in manifests if m['status'] == 'ready')


def build(site_theme=False):
    manifests = contract.load_manifests()
    organizations = {m['id'] for m in manifests if m.get('kind') == 'organization'}
    public_sites = {m['id']: m['sourceRepo'] for m in manifests if m['sourceRepo'].startswith('https://')}
    behavior = '随站内主题切换深浅版本' if site_theme else '随系统主题切换深浅版本'
    lines = [START, '', '## 🖼 项目 logo 墙', '',
             f'标识直接读取 R2 图床的固定地址，{behavior}。', '']
    if site_theme:
        lines.extend(['<style>',
                      '.brand-gallery-dark { display: none !important; }',
                      '.dark .brand-gallery-light { display: none !important; }',
                      '.dark .brand-gallery-dark { display: inline-block !important; }',
                      '</style>', ''])
    organization_rows = []
    project_rows = []
    for id_, asset, dark in entries(manifests):
        slug = html.escape(id_)
        source_url = f'{BASE}{slug}/logo.svg'
        image = f'<img src="{source_url}" width="120" height="120" alt="{html.escape(id_)} logo">'
        if dark:
            dark_url = f'{BASE}{slug}/logo-dark.svg'
            if site_theme:
                image = image.replace('<img ', '<img class="brand-gallery-light" ', 1)
                image += f'<img class="brand-gallery-dark" src="{dark_url}" width="120" height="120" alt="{slug} logo">'
            else:
                image = f'<picture><source media="(prefers-color-scheme: dark)" srcset="{dark_url}">{image}</picture>'
        if id_ in organizations:
            organization_rows.append(f'| [{id_}](https://github.com/{id_}) | {image} | `{asset}` |')
        else:
            project = slug
            if id_ in public_sites:
                address = html.escape(public_sites[id_])
                project = f'[{slug}]({address})'
                image = f'<a href="{address}">{image}</a>'
            project_rows.append(f'| {project} | {image} | `{asset}` |')
    if organization_rows:
        heading = '### GitHub 组织 {#github-organizations}' if site_theme else '### GitHub 组织'
        lines.extend([heading, '', '| 组织 | 标识 | 文件 |', '|---|---|---|', *organization_rows, ''])
    heading = '### 项目标识 {#project-logos}' if site_theme else '### 项目标识'
    lines.extend([heading, '', '| 项目 | 标识 | 文件 |', '|---|---|---|', *project_rows])
    lines.extend(['', END])
    return '\n'.join(lines)


def replace_block(text, block):
    if START not in text and END not in text:
        return text.rstrip() + '\n\n' + block + '\n'
    if text.count(START) != 1 or text.count(END) != 1:
        raise ValueError('gallery markers must appear exactly once')
    before, rest = text.split(START)
    _, after = rest.split(END)
    return before + block + after


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    stale = []
    for name in TARGETS:
        block = build(site_theme=name.startswith('docs/'))
        path = ROOT / name
        current = path.read_text(encoding='utf-8')
        updated = replace_block(current, block)
        if args.check:
            if START not in current or updated != current:
                stale.append(name)
        elif updated != current:
            path.write_text(updated, encoding='utf-8')
    if stale:
        print('FAIL gallery stale: ' + ', '.join(stale) + '; run tools/gallery.sh')
        return 1
    print(('PASS gallery freshness' if args.check else 'PASS gallery generated')
          + ': README.md + docs/guide/logo-gallery.md; ' + str(len(entries())) + ' brands')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())

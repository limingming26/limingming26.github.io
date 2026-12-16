#!/usr/bin/env python3
"""Render publication lists and related-paper links from the shared paper records."""

import argparse
import html
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
START = '<!-- BEGIN GENERATED PAPERS -->'
END = '<!-- END GENERATED PAPERS -->'
RELATED_LIST = re.compile(
    r'(<ul class="research-links" data-group="([a-z0-9-]+)">).*?</ul>', re.DOTALL
)


def related_link(record):
    """Keep the original title and punctuation, without the citation's final period."""
    citation = html.unescape(re.sub(r'<[^>]+>', '', record['citation_html']))
    match = re.search(r'“(.+)”', citation)
    if not match:
        raise ValueError(f'Missing quoted title for {record["id"]}')
    title = html.escape(match.group(1).removesuffix('.'), quote=False)
    return f'<li><a href="publications.html#{record["id"]}">{title}</a></li>'


def render_metadata(record):
    """Keep the visible DOI in sync with the citation, including on the homepage."""
    meta = record['meta_html']
    match = re.search(r'href="https://doi\.org/(10\.[^"]+)"', record['citation_html'])
    if match:
        doi = html.escape(match.group(1))
        label = f'<a class="paper-doi" href="https://doi.org/{doi}">doi.org/{doi}</a>'
    elif record.get('pending_doi'):
        label = f'<span class="paper-doi">doi.org/{html.escape(record["pending_doi"])}</span>'
    else:
        return meta
    return meta.removesuffix('</p>').rstrip() + ' ' + label + '</p>'


def render_entry(record, homepage=False):
    citation = record['citation_html']
    if homepage:
        citation = re.sub(r'</?a\b[^>]*>', '', citation)
    parts = [f'<li id="{record["id"]}">', citation, render_metadata(record)]
    if record.get('summary_html'):
        parts.append(record['summary_html'])
    return '\n'.join(parts + ['</li>'])


def render_list(ids, records, labelledby=None):
    label = f' aria-labelledby="{labelledby}"' if labelledby else ''
    return '\n'.join([f'<ol class="publication-list"{label}>',
                      *(render_entry(records[i], homepage=labelledby is not None) for i in ids),
                      '</ol>'])


def render_home(data, records):
    out = ['<section id="selected-research">', '<h2>Selected Research</h2>',
           '<p class="note manuscript-note">Manuscript drafts are available <a href="mailto:Mingming.Li@uibk.ac.at">by email</a>.</p>']
    for group in data['homepage_groups']:
        for alias in group.get('aliases', []):
            out.append(f'<span id="{alias}" aria-hidden="true"></span>')
        out.append(f'<h3 id="{group["id"]}">{html.escape(group["title"])}</h3>')
        out.append(render_list(group['papers'], records, group['id']))
    out.extend(['<p class="note">* Corresponding author.</p>',
                '<p class="all-papers"><a href="publications.html">All papers</a></p>', '</section>'])
    return '\n'.join(out)


def render_publications(data, records):
    out = ['<nav class="section-links" aria-label="Publication sections">']
    for section in data['publication_sections']:
        out.append(f'<a href="#{section["id"]}">{html.escape(section["nav_title"])}</a>')
    out.extend(['</nav>', '<p class="note">* Corresponding author.</p>'])
    for section in data['publication_sections']:
        out.append(f'<section id="{section["id"]}">')
        for alias in section.get('aliases', []):
            out.append(f'<span id="{alias}" aria-hidden="true"></span>')
        out.append(f'<h2>{html.escape(section["title"])}</h2>')
        for group in section['groups']:
            for alias in group.get('aliases', []):
                out.append(f'<span id="{alias}" aria-hidden="true"></span>')
            if group.get('title'):
                out.append(f'<h3 class="publication-group-title">{html.escape(group["title"])}</h3>')
            out.append(render_list(group['papers'], records))
        out.append('</section>')
    return '\n'.join(out)


def build(check=False):
    data = json.loads((ROOT / 'papers.json').read_text())
    records = {record['id']: record for record in data['papers']}
    if len(records) != len(data['papers']):
        raise ValueError('Duplicate paper IDs in papers.json')
    listed = [i for section in data['publication_sections'] for group in section['groups'] for i in group['papers']]
    selected = [i for group in data['homepage_groups'] for i in group['papers']]
    if len(listed) != len(set(listed)) or set(listed) != set(records):
        raise ValueError('Each paper must appear exactly once in Publications')
    if len(selected) != len(set(selected)) or not set(selected).issubset(records):
        raise ValueError('Invalid homepage selection')
    groups = data['related_papers']
    used = set()

    def render_related(match):
        opening, key = match.groups()
        ids = groups[key]
        if key in used or not ids or len(ids) != len(set(ids)) or not set(ids).issubset(records):
            raise ValueError(f'Invalid related papers group: {key}')
        used.add(key)
        return '\n'.join([opening, *(related_link(records[i]) for i in ids), '</ul>'])

    pages = {}
    for name, body in [('index.html', render_home(data, records)),
                       ('publications.html', render_publications(data, records))]:
        path = ROOT / name
        current = path.read_text()
        if current.count(START) != 1 or current.count(END) != 1:
            raise ValueError(f'Missing or duplicate generation markers in {name}')
        before, tail = current.split(START)
        _, after = tail.split(END)
        pages[path] = before + START + '\n' + body + '\n' + END + after
    for name in ('research.html', 'project.html'):
        path = ROOT / name
        pages[path] = RELATED_LIST.sub(render_related, path.read_text())
    if used != set(groups):
        raise ValueError(f'Missing related paper lists: {set(groups) - used}')
    for path, updated in pages.items():
        if check:
            if path.read_text() != updated:
                raise SystemExit(f'{path.name} is stale; run python3 scripts/build_papers.py')
        else:
            path.write_text(updated)
    print(f'{len(records)} records; {len(selected)} selected papers; generated pages {"verified" if check else "updated"}.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    build(parser.parse_args().check)

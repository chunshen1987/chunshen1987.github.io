"""Sync content/publications/ with the INSPIRE-HEP literature records of one author.

Usage (from the repository root):  python3 scripts/import_inspire.py [inspire-author-id]
Requires PyYAML.
Existing bundles (matched by arXiv id) keep their featured image, `featured` flag,
`awards`, `tags` and custom links; bibliographic metadata is refreshed from INSPIRE.
"""
import html, json, os, re, sys, urllib.request
import yaml

AUTHOR_ID = sys.argv[1] if len(sys.argv) > 1 else '1279546'   # inspirehep.net/authors/<id>
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIELDS = ('titles,authors.full_name,author_count,collaborations,arxiv_eprints,dois,'
          'publication_info,document_type,abstracts,preprint_date,earliest_date,'
          'control_number,refereed')
URL = (f'https://inspirehep.net/api/literature?q=authors.recid:{AUTHOR_ID}'
       f'&size=1000&sort=mostrecent&fields={FIELDS}')
PUB = os.path.join(REPO, 'content', 'publications')
MAX_AUTHORS = 10      # longer author lists are abbreviated
SHOW_AUTHORS = 5
q = lambda s: json.dumps(s, ensure_ascii=False)

def strip_markup(s):
    s = re.sub(r'<[^>]+>', '', s)
    return ' '.join(html.unescape(s).split())

def pick(items, key):
    """Prefer the arXiv-sourced variant (plain LaTeX) over publisher MathML."""
    if not items:
        return ''
    for it in items:
        if it.get('source', '').lower() == 'arxiv':
            return strip_markup(it[key])
    return strip_markup(items[0][key])

def person(full_name):
    if ',' in full_name:
        last, first = [x.strip() for x in full_name.split(',', 1)]
        return f'{first} {last}'
    return full_name.strip()

def journal(pi):
    t = re.sub(r'\.(?=\S)', '. ', pi['journal_title']).rstrip('.')
    return t

def date_of(m):
    d = m.get('earliest_date') or m.get('preprint_date') or '1900'
    parts = (d.split('-') + ['01', '01'])[:3]
    return '-'.join(parts)

def load_existing(path):
    s = open(path).read()
    fm = s.split('---')[1]
    return yaml.safe_load(fm)

with urllib.request.urlopen(URL, timeout=120) as resp:
    hits = json.load(resp)['hits']['hits']
existing = {d for d in os.listdir(PUB) if os.path.isdir(os.path.join(PUB, d))}
written, created = set(), []

for h in hits:
    m = h['metadata']
    recid = m['control_number']
    arxiv = m['arxiv_eprints'][0]['value'] if m.get('arxiv_eprints') else None
    slug = arxiv or f'inspire-{recid}'
    d = os.path.join(PUB, slug)
    old = load_existing(os.path.join(d, 'index.md')) if slug in existing else {}

    # Authors
    names = [person(a['full_name']) for a in m.get('authors', [])]
    names = ['Chun Shen' if n in ('Chun Shen', 'C. Shen') else n for n in names]
    collab = [c['value'] for c in m.get('collaborations', [])]
    n_auth = m.get('author_count', len(names))
    if collab and n_auth > MAX_AUTHORS:
        authors = [f'{collab[0]} Collaboration']
    elif n_auth > MAX_AUTHORS:
        authors = names[:SHOW_AUTHORS] + ['et al.']
    else:
        authors = names

    # Type
    dt = (m.get('document_type') or ['article'])[0]
    pinfo = [p for p in (m.get('publication_info') or []) if p.get('journal_title')]
    if dt == 'conference paper':
        ptype = 'paper-conference'
    elif dt == 'book chapter':
        ptype = 'chapter'
    elif dt == 'proceedings':
        ptype = 'book'
    elif dt == 'thesis':
        ptype = 'thesis'
    else:
        ptype = 'article-journal' if pinfo else 'article'

    dois = [x['value'] for x in (m.get('dois') or [])]
    title = pick(m.get('titles'), 'title')
    abstract = pick(m.get('abstracts'), 'value')

    L = ['---', f'title: {q(title)}', 'authors:'] + [f'  - {q(a)}' for a in authors]
    L += [f'date: "{date_of(m)}"', f'publication_types: ["{ptype}"]']
    if pinfo:
        pi = pinfo[0]
        L += ['publication:', f'  name: {q(journal(pi))}']
        if pi.get('journal_volume'):
            L += [f'  volume: {q(pi["journal_volume"])}']
        pages = pi.get('artid') or pi.get('page_start')
        if pages:
            L += [f'  pages: {q(pages)}']
    L += [f'peer_reviewed: {"true" if m.get("refereed") else "false"}']
    if old.get('awards'):
        L += ['awards:'] + ['  - ' + '\n    '.join(f'{k}: {q(v)}' for k, v in a.items())
                            for a in old['awards']]
    if abstract:
        L += [f'abstract: {q(abstract)}']
    if old.get('tags'):
        L += ['tags:'] + [f'  - {q(t)}' for t in old['tags']]
    L += [f'featured: {"true" if old.get("featured") else "false"}', 'hugoblox:', '  ids:',
          f'    inspire: "{recid}"']
    if arxiv:
        L += [f'    arxiv: "{arxiv}"']
    if dois:
        L += [f'    doi: {q(dois[0])}']
    links = [l for l in (old.get('links') or [])
             if not (dois and l.get('type') == 'custom')]   # DOI now covers the journal link
    links.append({'type': 'custom', 'url': f'https://inspirehep.net/literature/{recid}',
                  'label': 'INSPIRE'})
    L += ['links:']
    for l in links:
        L += ['  - ' + '\n    '.join(f'{k}: {q(v)}' for k, v in l.items())]
    L += ['---', '']

    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.md'), 'w').write('\n'.join(L))
    written.add(slug)
    if slug not in existing:
        created.append(slug)

orphans = sorted(existing - written)
print(f'records: {len(hits)}  updated: {len(written) - len(created)}  new: {len(created)}')
print('existing bundles not on INSPIRE (left untouched):', orphans)

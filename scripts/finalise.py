"""Finish generated publication metadata without rewriting maintained instructions."""
from pathlib import Path
from html import escape
import json
import hashlib
from site_config import BASE, SITE_TITLE, EDITION, PUBLISHED_ON

R = Path(__file__).resolve().parents[1]
EXCLUDED = {'.git', '_site', 'dist', 'node_modules'}

def public_html():
    return sorted(
        path for path in R.rglob('*.html')
        if not EXCLUDED.intersection(path.relative_to(R).parts)
    )

for path in public_html():
    content = path.read_text(encoding='utf-8')
    if 'assets/refinements.css' not in content:
        content = content.replace('</head>', '<link rel="stylesheet" href="assets/refinements.css"></head>', 1)
    path.write_text(content, encoding='utf-8')

files = [path for path in public_html() if path.name != '404.html']
urls = [
    BASE + ('' if path.relative_to(R).as_posix() == 'index.html' else path.relative_to(R).as_posix())
    for path in files
] if BASE else []
sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
sitemap += ''.join('<url><loc>' + escape(url) + '</loc></url>' for url in urls)
(R / 'sitemap.xml').write_text(sitemap + '</urlset>\n', encoding='utf-8')

sources = json.loads((R / 'content/sources.json').read_text(encoding='utf-8'))
documents = sources['documents']
present = sum((R / item['path']).exists() for item in documents)
missing = [item['original_name'] for item in documents if not (R / item['path']).exists()]
artwork = json.loads((R / 'content/artwork.json').read_text(encoding='utf-8'))
heroes = sum(bool(item.get('path')) for item in artwork)

# README, AGENTS and current-direction remain maintained source files.
status = {
    'title': SITE_TITLE,
    'edition': EDITION,
    'date': PUBLISHED_ON,
    'site_url': BASE or None,
    'chapters': 12,
    'html_pages': len(files) + 1,
    'heroes': heroes,
    'source_records': len(documents),
    'originals_present': present,
    'missing_originals': missing,
    'project_links': len(sources['links']),
    'plan_sha256': hashlib.sha256((R / 'content/plan.md').read_bytes()).hexdigest(),
}
(R / 'content/publication-status.json').write_text(json.dumps(status, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(f'Finished working edition {EDITION}: {present} of {len(documents)} exact original files present.')
if not BASE:
    print('SITE_URL is unset. Canonical URLs and sitemap publication are withheld.')

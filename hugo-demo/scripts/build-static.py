#!/usr/bin/env python3
"""Build the Hugo site into the repository's existing static-site structure."""
from pathlib import Path
from urllib.parse import urljoin, urlsplit, urlunsplit, unquote
import posixpath
import re
import shutil
import subprocess
import tempfile

root = Path(__file__).resolve().parents[2]
site = root / 'hugo-demo'
pages = { '': 'index.html', **{f'{slug}/': f'pages/{slug}.html' for slug in ('accommodatie', 'contact', 'cursussen', 'impressie', 'inschrijven', 'over-ons')} }
attribute = re.compile(r'\b(href|src)="([^"]*)"')
assets = set()

with tempfile.TemporaryDirectory(prefix='seal-static-') as tmp:
    build = Path(tmp)
    subprocess.run(['hugo', '--source', str(site), '--destination', str(build)], check=True)
    for route, destination in pages.items():
        source = build / route / 'index.html'
        document = source.read_text(encoding='utf-8')
        def rewrite(match):
            value = match.group(2)
            if value.startswith('#'):
                return match.group(0)
            target = urlsplit(urljoin('https://site.invalid/' + route, value))
            if target.hostname != 'site.invalid':
                return match.group(0)
            path = unquote(target.path).lstrip('/')
            if path in pages:
                mapped = pages[path]
            elif path.startswith('images/'):
                assets.add(path)
                mapped = 'images/seal-demo/' + path[len('images/'):]
            elif path == 'css/seal.css':
                assets.add(path)
                mapped = 'styles/seal-demo.css'
            elif path == 'js/impressie.js':
                assets.add(path)
                mapped = 'scripts/seal-demo-impressie.js'
            else:
                raise ValueError(f'Onbekend lokaal doel in {source}: {value}')
            relative = posixpath.relpath(mapped, posixpath.dirname(destination) or '.')
            result = urlunsplit(('', '', relative, target.query, target.fragment))
            return f'{match.group(1)}="{result}"'
        document = attribute.sub(rewrite, document)
        output = root / destination
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(document, encoding='utf-8')
    for path in sorted(assets):
        if path.startswith('images/'):
            destination = root / 'images/seal-demo' / path[len('images/'):]
        elif path == 'css/seal.css':
            destination = root / 'styles/seal-demo.css'
        else:
            destination = root / 'scripts/seal-demo-impressie.js'
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(build / path, destination)
    print(f'{len(pages)} pagina’s en {len(assets)} bestanden gegenereerd.')

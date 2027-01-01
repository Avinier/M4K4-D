"""Write three-servos.html from template.html and servos.json.

Run extract.py first if servos.json is missing."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
html = (HERE / 'template.html').read_text()
assert html.count('__DATA__') == 1
html = html.replace('__DATA__', (HERE / 'servos.json').read_text())
(HERE / 'three-servos.html').write_text(html)
print(f'written three-servos.html, {len(html) / 1e6:.2f} MB')

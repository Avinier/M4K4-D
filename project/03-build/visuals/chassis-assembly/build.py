"""Write chassis-assembly.html from template.html and chassis.json (run extract.py first)."""
from pathlib import Path
HERE = Path(__file__).resolve().parent
data = (HERE / 'chassis.json').read_text()
assert '</script' not in data
html = (HERE / 'template.html').read_text().replace('__DATA__', data, 1)
(HERE / 'chassis-assembly.html').write_text(html)
print(f'written chassis-assembly.html, {len(html) / 1e6:.2f} MB')

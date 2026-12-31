"""Write chassis-assembly.html from template.html and chassis.json (run extract.py first)."""
from pathlib import Path
HERE = Path(__file__).resolve().parent
# The page is published as one complete document (publish_files wants the doctype).
HEAD = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
        '<style>:root{color-scheme:light;box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}'
        'html{scroll-padding-top:env(safe-area-inset-top,0px)}body{margin:0;padding:0}img{max-width:100%}[hidden]{display:none!important}</style></head><body>\n')
data = (HERE / 'chassis.json').read_text()
assert '</script' not in data
html = HEAD + (HERE / 'template.html').read_text().replace('__DATA__', data, 1) + '</body></html>\n'
(HERE / 'chassis-assembly.html').write_text(html)
print(f'written chassis-assembly.html, {len(html) / 1e6:.2f} MB')

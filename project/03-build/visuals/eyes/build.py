"""Put the head's real moves (bench/mpy/expressions.py) into the eye preview page. Writes eyes.html next to this file."""
import ast
import json
from pathlib import Path

here = Path(__file__).parent
tree = ast.parse((here / '../../bench/mpy/expressions.py').read_text())
found = {}
for node in tree.body:
    if isinstance(node, ast.Assign) and getattr(node.targets[0], 'id', '') in ('MOVES', 'SOFT'):
        found[node.targets[0].id] = eval(compile(ast.Expression(node.value), 'expressions.py', 'eval'), {'__builtins__': {}})
page = (here / 'template.html').read_text()
for name, empty in (('MOVES', '{}'), ('SOFT', '[]')):
    spot = '/*%s*/%s' % (name, empty)
    assert page.count(spot) == 1, name
    page = page.replace(spot, json.dumps(found[name], separators=(',', ':')))
(here / 'eyes.html').write_text(page)
print('eyes.html,', len(found['MOVES']), 'moves')

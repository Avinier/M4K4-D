"""Write driver-mounting.html from template.html and the chassis page's CAD meshes.

Run ../chassis-assembly/extract.py first if ../chassis-assembly/chassis.json is missing."""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
KEEP = {'front', 'rear', 'carrier', 'podseat', 'casterbase', 'casterhousing', 'casterball', 'scr_j04', 'keel', 'shoe', 'imuped',
        'scr_imu', 'ins_driver', 'ins_plate', 'motor', 'motorenc', 'shaft', 'scr_face', 'scr_driver', 'fuseshelf'}
LEFT = {'housing', 'plug', 'cap', 'scr_cap'}   # only the left side is centred again on this page
src = json.loads((HERE.parent / 'chassis-assembly' / 'chassis.json').read_text())
parts = [p for p in src['parts'] if p['k'] in KEEP or (p['k'] in LEFT and '_L' in p['n'])]
missing = (KEEP | LEFT) - {p['k'] for p in parts}
assert not missing, missing
html = (HERE / 'template.html').read_text().replace('__DATA__', json.dumps({'parts': parts}), 1)
(HERE / 'driver-mounting.html').write_text(html)
print(f'written driver-mounting.html, {len(parts)} parts, {len(html) / 1e6:.2f} MB')

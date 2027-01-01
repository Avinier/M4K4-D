"""Write first-drive.html from template.html and the chassis page's CAD meshes.

Run ../chassis-assembly/extract.py first if ../chassis-assembly/chassis.json is missing."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
KEEP = {'front', 'rear', 'carrier', 'podseat', 'casterbase', 'casterhousing', 'casterball', 'scr_j04', 'keel', 'shoe', 'imuped', 'scr_imu',
        'ins_driver', 'ins_plate', 'motor', 'motorenc', 'shaft', 'scr_face', 'scr_driver', 'scr_keel', 'scr_shoe', 'scr_pod', 'lid', 'scr_lid', 'nosecap',
        'tubplate', 'scr_tub', 'hatch', 'scr_hatch', 'rim', 'tyre', 'ring', 'hubcap', 'housing'}
src = json.loads((HERE.parent / 'chassis-assembly' / 'chassis.json').read_text())
parts = [p for p in src['parts'] if p['k'] in KEEP]
missing = KEEP - {p['k'] for p in parts}
assert not missing, missing
html = (HERE / 'template.html').read_text().replace('__DATA__', json.dumps({'parts': parts}), 1)
(HERE / 'first-drive.html').write_text(html)
print(f'written first-drive.html, {len(parts)} parts, {len(html) / 1e6:.2f} MB')

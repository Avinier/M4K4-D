"""Write battery.html from template.html, the chassis page's CAD meshes and the tray meshes.

Needs ../chassis-assembly/chassis.json and battery.json (run the two extract.py scripts first)."""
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
tray = json.loads((HERE / 'battery.json').read_text())
html = (HERE / 'template.html').read_text().replace('__DATA__', json.dumps({'parts': parts, 'tray': tray['parts']}), 1)
(HERE / 'battery.html').write_text(html)
print(f'written battery.html, {len(parts)} + {len(tray["parts"])} parts, {len(html) / 1e6:.2f} MB', tray['facts'])

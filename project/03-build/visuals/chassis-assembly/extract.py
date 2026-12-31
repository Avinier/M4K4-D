"""Tessellate the chassis parts from the droid CAD for the chassis assembly page (about 1.5 min).

Run with the repo venv from anywhere:
    .venv/bin/python project/03-build/visuals/chassis-assembly/extract.py
then build the page:
    python3 project/03-build/visuals/chassis-assembly/build.py

It reads the final/v1 droid tree (every droid edit applied), keeps the chassis parts by CAD label,
adds the D-071 alignment plug in both housings, and writes chassis.json (gitignored) in the CAD
frame: X forward, Y left, Z up, millimetres, ground at Z 0.
"""
import os, sys, re, json, base64, time
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
os.environ.setdefault("MAKAD_RELIEF_SERIAL", "1")
R = str(HERE.parents[1])
for p in [f'{R}/01-chassis/v1/cad', f'{R}/02-body/v1/cad', f'{R}/final/v1/cad', f'{R}/03-head/v1/cad']:
    sys.path.insert(0, p)
os.chdir(f'{R}/final/v1/cad')
import module_checks as C

T0 = time.time()
def log(m): print(f'[{time.time()-T0:.0f}s] {m}', flush=True)

entry, tree, leaves = C.droid_tree(with_modules=True)
log('tree')

# (regex on the CAD label, part key). First match wins. Anything unmatched is left out.
RULES = [
    (r'CHASSIS_FRAME_FRONT_MODULE', 'front'),
    (r'CHASSIS_FRAME_REAR_MODULE', 'rear'),
    (r'AXLE_MOTOR_CARRIER_([LR])', 'carrier'),
    (r'J04_RAIL_INSERT_M3_.*', 'ins_j04'),
    (r'J04_CARRIER_SCREW_M3X8_.*', 'scr_j04'),
    (r'J11A_BOSS_INSERT_M3_\d', 'ins_hatch'),
    (r'J11A_HATCH_SCREW_M3X6_\d', 'scr_hatch'),
    (r'BATTERY_TUB_BOTTOM_HATCH', 'hatch'),
    (r'DRIVER_POST_INSERT_M25_\d', 'ins_driver'),
    (r'DRIVER_SCREW_M25X6_\d', 'scr_driver'),
    (r'TUB_BAY_DECK_INSERT_M3X[46]_\d', 'ins_tub'),
    (r'TUB_BAY_PLATE_M3X[68]_SCREW_\d', 'scr_tub'),
    (r'TUB_BAY_MODULE_PLATE', 'tubplate'),
    (r'J13_DECK_INSERT_M4X8_\d', 'ins_m4'),
    (r'IMU_ADAPTER_MPU6050_CRADLE', 'imuped'),
    (r'M7_J15A_M2X6_THREAD_FORMING_SCREW_\d', 'scr_imu'),
    (r'M7_CABLE_TIE_2P5', 'imutie'),
    (r'M7_MPU6050_BREAKOUT_BOARD_UNMEASURED|M7_MPU6050_QFN24|M7_VHB_FOAM_PAD', 'imuboard'),
    (r'MAIN_FUSE_SHELF', 'fuseshelf'),
    (r'PACK_ATOF_FUSE_HOLDER_ENVELOPE', 'fuseholder'),
    (r'AXLE_PLATE_INSERT_M3_.*', 'ins_plate'),
    (r'AXLE_CAP_SCREW_M3X16_.*', 'scr_cap'),
    (r'AXLE_MOTOR_SCREW_M3X6_.*', 'scr_face'),
    (r'AXLE_BEARING_HOUSING_[LR]', 'housing'),
    (r'AXLE_BEARING_CAP_[LR]', 'cap'),
    (r'MOTOR_[LR]_MOT3001_6V230_GEARBOX', 'motor'),
    (r'MOTOR_[LR]_ENCODER_CAP', 'motorenc'),
    (r'MOTOR_[LR]_ENCODER_6PIN_CONNECTOR', 'motorconn'),
    (r'MOTOR_[LR]_OUTPUT_SHAFT', 'shaft'),
    (r'BEARING_688ZZ_.*', 'bearing'),
    (r'WHEEL_[LR]_STUB_SHAFT_8MM', 'stub'),
    (r'WHEEL_[LR]_SET_SCREW_M3X2_5', 'scr_set'),
    (r'WHEEL_[LR]_RIM_PETG', 'rim'),
    (r'WHEEL_[LR]_TYRE_TPU95A_[LR]', 'tyre'),
    (r'WHEEL_[LR]_CLAMP_RING_PETG', 'ring'),
    (r'WHEEL_[LR]_RING_INSERT_M3_\d', 'ins_rim'),
    (r'WHEEL_[LR]_RING_SCREW_M3X8_\d', 'scr_ring'),
    (r'WHEEL_[LR]_SCREW_M3X6_\d', 'scr_wheel'),
    (r'WHEEL_[LR]_HUB_CAP_PETG', 'hubcap'),
    (r'WHEEL_[LR]_CAP_SCREW_M3X10', 'scr_hubcap'),
    (r'BALL_POD_PRINTED_SEAT', 'podseat'),
    (r'BALL_SEAT_HEATSET_INSERT_\d', 'ins_seat'),
    (r'BALL_POD_HEATSET_INSERT_\d', 'ins_pod'),
    (r'BALL_M3_(HEAD|SHANK)_\d', 'scr_caster'),
    (r'BALL_POD_M3_(HEAD|SHANK)_\d', 'scr_pod'),
    (r'BALL_TRANSFER_PURCHASED_3HOLE_FLANGE', 'casterbase'),
    (r'BALL_TRANSFER_PURCHASED_HOUSING|BALL_TRANSFER_ROLLER_\d', 'casterhousing'),
    (r'BALL_TRANSFER_POM_BALL', 'casterball'),
    (r'BALL_POD_SENSOR_LID', 'lid'),
    (r'BALL_POD_LID_M2X8_CSK_SCREW', 'scr_lid'),
    (r'GP2Y0A21YK0F_STEP', 'gp2y'),
    (r'BALL_NOSE_TOUCH_CAP', 'nosecap'),
    (r'BALL_NOSE_RETURN_SPRING_[LR]', 'spring'),
    (r'BALL_NOSE_MAGNET_D3X1P5_N35', 'magnet'),
    (r'BALL_NOSE_HALL_CARRIER_PCB|BALL_NOSE_HALL_DRV5055A3_SOT23', 'hall'),
    (r'REAR_KEEL_HEATSET_INSERT_\d', 'ins_keel'),
    (r'REAR_KEEL_FACETED_BODY', 'keel'),
    (r'REAR_KEEL_REPLACEABLE_WEAR_SHOE', 'shoe'),
    (r'REAR_KEEL_M3X30_SCREW_\d', 'scr_keel'),
    (r'REAR_KEEL_SHOE_M2X6_SCREW', 'scr_shoe'),
    (r'REAR_TCRT_BEZEL_WITH_GUARDS', 'bezel'),
    (r'REAR_TCRT_HEIGHT_SHIM_\d', 'shim'),
    (r'REAR_TCRT_BEZEL_M2X10_SCREW', 'scr_bezel'),
    (r'TCRT5000_REAR_STEP', 'tcrt'),
    (r'DRV8833_(LEFT|RIGHT)_.*', 'driver'),
]
RULES = [(re.compile(p), k) for p, k in RULES]

parts = []
seen = set()
for lf in leaves:
    lbl = lf.label or ''
    if lbl in seen:
        continue
    for rx, key in RULES:
        if rx.fullmatch(lbl):
            parts.append((key, lbl, lf.solid))
            seen.add(lbl)
            break
log(f'selected {len(parts)} leaves')

for side, tag in ((1, 'L'), (-1, 'R')):
    plug = entry.axle_alignment_plug(side)
    parts.append(('plug', f'AXLE_ALIGNMENT_PLUG_{tag}', plug))
log('plugs added')

# D-156: on the chassis alone the battery is the bought holder on the regulator plate, not the tub tray
# that the droid tree carries for the finished robot.
import d156_battery_tray as D156
HOLDER_KEYS = {'HOLDER_CELL': 'cell', 'HOLDER_BOARD': 'bms', 'HOLDER_STRAP': 'strap', 'HOLDER_CONTACT': 'hcontact', 'HOLDER_CH117': 'holder'}
for name, v in D156.holder_block().items():
    key = next((k for p, k in HOLDER_KEYS.items() if name.startswith(p)), None)
    if key:
        parts.append((key, name, v[0]))
log('battery holder added')

# The bearing cap goes in as two halves (27 Dec): its Ø12.4 hole can't pass the Ø21 flange or
# the Ø16 bearings, and the bearings are already pressed on. Page only: the droid CAD still has a
# whole cap. The saw cut is vertical through the centre (X 0, 1 mm kerf), so each half keeps one
# small key hole and two screw holes.
from build123d import Box, Pos
split = []
for key, lbl, sh in parts:
    if key == 'cap':
        for half, x0, x1 in (('FRONT', 0.5, 20.0), ('REAR', -20.0, -0.5)):
            piece = sh & (Pos((x0 + x1) / 2, 0, 42) * Box(x1 - x0, 400, 40))
            split.append((key, f'{lbl}_{half}_HALF', piece))
    else:
        split.append((key, lbl, sh))
cap_whole = {lbl: sh for key, lbl, sh in parts if key == 'cap'}
parts = split
log('caps split')

# Facts the page states, measured here rather than typed in.
facts = {}
def find(lbl):
    return next(s for k, l, s in parts if l == lbl)
try:
    cap = cap_whole['AXLE_BEARING_CAP_L']; stub = find('WHEEL_L_STUB_SHAFT_8MM')
    facts['cap_to_stub_gap_mm'] = round(cap.distance_to(stub), 3)
except Exception as e:
    log(f'gap check failed: {e}')
counts = {}
for k, l, s in parts:
    counts[k] = counts.get(k, 0) + 1
facts['counts'] = counts
log(f'facts {facts}')

out = []
for key, name, sh in parts:
    big = key in ('front', 'rear', 'tyre', 'rim', 'keel', 'podseat', 'carrier', 'housing', 'gp2y', 'tubplate')
    try:
        v, t = sh.tessellate(0.05 if big else 0.03, 0.3 if big else 0.4)
    except Exception as e:
        log(f'tess fail {name}: {e}')
        continue
    if not t:
        continue
    V = np.array([[p.X, p.Y, p.Z] for p in v], dtype=np.float64)
    Q = np.round(V * 100).astype(np.int16)
    I = np.array(t, dtype=np.uint32).ravel()
    i32 = len(v) > 65535
    out.append({'k': key, 'n': name,
                'p': base64.b64encode(Q.tobytes()).decode(),
                'i': base64.b64encode((I if i32 else I.astype(np.uint16)).tobytes()).decode(),
                'i32': i32})
log(f'tessellated {len(out)} parts, {sum(len(o["p"]) + len(o["i"]) for o in out) / 1e6:.2f} MB base64')
sys.path.insert(0, str(HERE))
from grub_sections import sections   # the grub-screw section's two CAD cuts, from the same meshes
(HERE / 'chassis.json').write_text(json.dumps({'facts': facts, 'parts': out, 'grub': sections(out)}))
log('written chassis.json')

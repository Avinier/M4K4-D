"""Rebuild makad-yaw-stage.html from the droid CAD (about 2 min).

Run with the repo venv from anywhere:
    .venv/bin/python project/03-build/visuals/yaw-stage/extract.py
It reads final/v1 CAD, tessellates the yaw-stage parts and W47 wires, and
writes the data into template.html to make makad-yaw-stage.html.
"""
import os, sys, re, json, base64, time
from pathlib import Path
HERE=Path(__file__).resolve().parent
import numpy as np
os.environ.setdefault("MAKAD_RELIEF_SERIAL", "1")
R=str(HERE.parents[1])
for p in [f'{R}/01-chassis/v1/cad', f'{R}/02-body/v1/cad', f'{R}/final/v1/cad', f'{R}/03-head/v1/cad']:
    sys.path.insert(0, p)
os.chdir(f'{R}/final/v1/cad')
from build123d import Compound, Location, Box, Cylinder, Pos
import module_checks as C
import d107_umbilical as U
T0=time.time()
def log(m): print(f'[{time.time()-T0:.0f}s] {m}', flush=True)

entry, tree, leaves = C.droid_tree(with_modules=False)
log('tree')
AX=(16.0,0.0,135.0)
removes=[re.compile(p) for p in entry.DROID_REMOVES]
def removed(lbl): return any(r.fullmatch(lbl or '') for r in removes)

parts=[]  # (group, name, shape)
def add(group, name, shape): parts.append((group, name, shape))

frame_cands=[]
for lf in leaves:
    path='/'.join(lf.path); lbl=lf.label or ''
    if 'CONSERVATIVE_ENVELOPE' in lbl or 'KEEP_OUT' in lbl or 'RESERVE' in lbl: continue
    if 'BODY_YAW_STAGE' in path:
        if 'YAW_SERVO_ST3215' in path or lbl.startswith(('YAW_SERVO_','YAW_DRIVE_HUB')):
            add('servo', lbl, lf.solid)
        elif lbl.startswith(('YAW_DRIVE_SCISSOR','YAW_PINION_SHAFT','D127_')):
            add('pinion', lbl, lf.solid)
        elif lbl.startswith('YAW_BEARING_61810'):
            add('bearing', lbl, lf.solid)
        elif lbl.startswith(('YAW_BEARING_CLAMP','YAW_CLAMP_RING')):
            add('clamp', lbl, lf.solid)
        elif lbl.startswith(('YAW_CARTRIDGE','YAW_FLANGE')):
            add('housing', lbl, lf.solid)
        else:
            add('other', lbl, lf.solid)
    elif 'PCB-08 yaw junction rev B' in path or lbl.startswith('D107_PCB08'):
        add('pcb08', lbl, lf.solid)
    elif 'BODY_PRIMARY_FRAME' in path:
        b=lf.box
        if b[0]<AX[0]<b[3] and b[1]<AX[1]<b[4] and b[2]<136<b[5]:
            frame_cands.append((lbl, b, lf.solid))
log(f'selected {len(parts)}; frame candidates {[ (f[0],[round(v) for v in f[1]]) for f in frame_cands]}')
crop = Pos(AX[0], AX[1], 133.0) * Cylinder(62, 14)   # Z 126..140
for lbl,b,sh in frame_cands:
    try:
        cut = sh & crop
        add('frame', lbl, cut)
    except Exception as e:
        log(f'crop fail {lbl}: {e}')
log('frame cropped')

mov = entry._apply_droid_cuts(Compound(children=entry._body.yaw_drive_moving_parts()), strict=False)
for sh in mov.children:
    lbl=sh.label or ''
    if removed(lbl) or lbl.startswith('PCB14'): continue
    g='rotor' if lbl.startswith('YAW_ROTOR') else 'hub'
    add(g, lbl, sh)
log('moving parts')

origin=entry.HEAD_ORIGIN_IN_CHASSIS; loc=Location(origin)
add('liner', 'D107_ROTOR_SMOOTH_LINER', U.rotor_liner(origin).moved(loc))
add('liner', 'D107_DISC_BORE_BUSHING', U.bushing(origin).moved(loc))
try:
    from cad_cache import load_parts
    hp=load_parts(catalog=False)
    log('head parts loaded')
    disc=hp['yaw_turntable_disc_flush']['shape']
    try:
        dc=entry._apply_droid_cuts(Compound(children=[disc.moved(Location())]), strict=False)
    except Exception as e:
        log(f'disc cuts skipped: {e}'); dc=None
    d = disc.moved(loc)
    add('disc', 'yaw_turntable_disc_flush', d)
    for n,dd in hp.items():
        if n.startswith('yaw_disc_to_body_hub_M3x6_'):
            add('disc', n, dd['shape'].moved(loc))
except Exception as e:
    log(f'head disc failed: {e}')

import head_harness as H
wires=[]
for name, pts, radius, colour in H.body_wire_paths(include_neck=True):
    wires.append({'name':name,'pts':[[round(float(c),2) for c in p] for p in pts],'r':float(radius),'color':colour})
log(f'wires {len(wires)}')

out=[]
for g,name,sh in parts:
    try:
        v,t=sh.tessellate(0.04, 0.25)
    except Exception as e:
        log(f'tess fail {name}: {e}'); continue
    if not t: continue
    V=np.array([[p.X-AX[0],p.Y-AX[1],p.Z-AX[2]] for p in v],dtype=np.float64)
    Q=np.round(V*100).astype(np.int16)
    I=np.array(t,dtype=np.uint32).ravel()
    big=len(v)>65535
    out.append({'g':g,'n':name,'p':base64.b64encode(Q.tobytes()).decode(),
                'i':base64.b64encode((I if big else I.astype(np.uint16)).tobytes()).decode(),'i32':big})
log(f'tessellated {len(out)} parts')
data=json.dumps({'axis':AX,'parts':out,'wires':wires})
html=(HERE/'template.html').read_text().replace('__DATA__',data,1)
(HERE/'makad-yaw-stage.html').write_text(html)
log('written makad-yaw-stage.html')

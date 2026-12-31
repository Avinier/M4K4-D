"""Step 1 of 2 for pcb12-c2-head-carrier.html: tessellate PCB-12 rev A in the
head (head-local frame, neutral pose), its plugs, the W47 leads, the servo bus
hub and the nearby head parts into pcb12.json (gitignored).

    PYTHONPATH=project/03-head/... (set below) .venv/bin/python project/03-build/visuals/pcb12-c2-head-carrier/extract.py

Then run build.py.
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
T0=time.time()
def log(m): print(f'[{time.time()-T0:.0f}s] {m}', flush=True)
import module_checks as C
from cadgen.step_scene import import_step
import check_pcb12_fit as F
import d107_umbilical as U
import head_harness as H
import d131_servo_bus_hub as D131
entry=C.load_entry()
import layout_model as m
parts=m.build_parts(catalog=False)
log(f'head parts {len(parts)}')
out_parts=[]
def add(g,n,sh,tol=(0.03,0.3)): out_parts.append((g,n,sh,tol))

scene=import_step(str(F.STEP))
kids={c.label:c for c in scene.children if c.solids()}
REFS={"U1","U2","U3","U4","U5","J1","J2","J3","C1","C3","C4","C5","R1","R2","R3","R4","R5","R6","R7","R9","R10"}
core=[c for n,c in kids.items() if n not in REFS][0]
cb=C._box(core); loc=F.board_location(cb[5]-cb[2])
REFG={'U1':'zero','U2':'link','U3':'bus','U4':'bus','U5':'display','R4':'bus','R5':'bus','R6':'bus',
      'R1':'grounds','R7':'grounds','R10':'grounds','R2':'link','R3':'link','R9':'display',
      'J1':'c_j1','J2':'c_j2','J3':'c_j3'}
boxes={}
for n,c in kids.items():
    sh=c.moved(loc); g='board' if n not in REFS else REFG.get(n,'passives')
    boxes[n if n in REFS else 'core']=[round(v,2) for v in C._box(sh)]
    add(g,n if n in REFS else 'PCB12_CORE',sh,(0.05,0.4) if n=='U1' else (0.03,0.3))
log('board '+json.dumps(boxes))
for k,sh in U.pcb12_plugs().items(): add({'J1':'c_j1','J2':'c_j2','J3':'c_j3'}[k],f'{k}_PLUG',sh)
for i,sh in enumerate(entry.pcb12_local('screws'),1): add('mount',f'PCB12_M2X4_{i}',sh)
for i,sh in enumerate(entry.pcb12_local('boss'),1): add('mount',f'PCB12_BOSS_{i}',sh)
ctx={}
for n,d in parts.items():
    if d['kind']!='physical' or n in F.REMOVED+F.OWN: continue
    b=C._box(d['shape'])
    ctx[n]=[round(v,1) for v in b]+[d['color']]
    if n.startswith('roll_coupler_'): continue   # D-120 replaced the goBILDA coupler in the droid; not drawn here
    if b[0]<15 and b[3]>-80 and b[1]<25 and b[4]>-75 and b[2]<90 and b[5]>-15:
        add('head',n,d['shape'],(0.08,0.5))
log('ctx '+json.dumps(ctx))
add('hub','D131_SCS_Y4_HUB_BOARD',D131.board())
_pl=D131.plugs()
for k,sh in (_pl.items() if isinstance(_pl,dict) else enumerate(_pl)): add('hub',f'D131_HUB_PLUG_{k}',sh)
try:
    for i,sh in enumerate(D131.harness(entry)):
        add('servo',getattr(sh,'label',None) or f'D131_{i}',sh,(0.12,0.9))
except Exception as e: log(f'hub fail {e}')
wires=[]
lp=H.lead_paths()
log('lead paths '+', '.join(lp))
for name,pts in lp.items():
    g={'PCB12_J1':'c_j1','PCB12_J2_BRANCH':'c_j2'}.get(name,'leads')
    if 'DISPLAY' in name and 'J3' in name: g='c_j3'
    wires.append({'g':g,'name':name,'pts':[[float(v) for v in p] for p in pts],'r':0.8 if 'J2' in name else 1.5})
axis=(0.,m.ROLL_AXIS.position.Y,m.ROLL_AXIS.position.Z)
wires.append({'g':'servo','name':'SERVO_ROLL_LOOP','pts':[[float(v) for v in p] for p in H.servo_loop(0.,axis)],'r':1.5})
wires.append({'g':'servo','name':'SERVO_PITCH_TO_HUB','pts':[[float(v) for v in p] for p in H.SERVO_P_PATH],'r':1.5})
ORG=(-24.6,-29.0,30.0)
out=[]
for g,name,sh,tol in out_parts:
    try: v,t=sh.tessellate(*tol)
    except Exception as e: log(f'tess fail {name}: {e}'); continue
    if not t: continue
    V=np.array([[p.X-ORG[0],p.Y-ORG[1],p.Z-ORG[2]] for p in v],dtype=np.float64)
    if np.abs(V).max()>320: log(f'skip far {name}'); continue
    Q=np.round(V*100).astype(np.int16); I=np.array(t,dtype=np.uint32).ravel(); big=len(v)>65535
    out.append({'g':g,'n':name,'p':base64.b64encode(Q.tobytes()).decode(),'i':base64.b64encode((I if big else I.astype(np.uint16)).tobytes()).decode(),'i32':big})
    if len(v)>15000: log(f'big {name} {len(v)} verts')
for w in wires: w['pts']=[[p[0]-ORG[0],p[1]-ORG[1],p[2]-ORG[2]] for p in w['pts']]
json.dump({'org':ORG,'parts':out,'wires':wires,'boxes':boxes,'ctx':ctx,'clamp':list(U.CLAMP)},open(HERE/'pcb12.json','w'))
log(f'written {len(out)} parts')

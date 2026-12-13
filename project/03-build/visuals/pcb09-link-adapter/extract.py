"""Step 1 of 2 for pcb09-link-adapter.html: tessellate PCB-09 rev B and its
neighbours from the droid CAD into pcb09.json (gitignored).

    .venv/bin/python project/03-build/visuals/pcb09-link-adapter/extract.py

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
from build123d import Compound, Location
import module_checks as C
import pcb_integration as P
import body_harness as BH
import body_v1_model as B
T0=time.time()
def log(m): print(f'[{time.time()-T0:.0f}s] {m}', flush=True)

entry, tree, leaves = C.droid_tree(with_modules=False)
log('tree')
parts=[]
def add(g,n,sh,tol=(0.03,0.3)): parts.append((g,n,sh,tol))

# PCB-09 rev B from its KiCad STEP, placed as in the final robot
inst,loc=list(P.placements(9,B,entry.HEAD_ORIGIN_IN_CHASSIS))[0]
board=P.installed_board(9,inst,loc)
REFG={'J1':'socket','U1':'chips','U2':'chips','Q1':'fanswitch','D1':'fanswitch',
      'J2':'c_head','J3':'c_base','J4':'c_audio','J5':'c_fan','J6':'c_service'}
side={}
for part in board.children:
    ref=part.label.split('__')[-1]
    g='board' if ref.endswith('_PCB') else REFG.get(ref, 'passives' if re.match(r'^[RC]\d+$',ref) else 'other')
    bb=part.bounding_box(); side[ref]=('bottom' if bb.max.Z<106.6 else 'top', [round(v,2) for v in (bb.min.X,bb.min.Y,bb.min.Z,bb.max.X,bb.max.Y,bb.max.Z)])
    add(g,ref,part)
log('board '+json.dumps(side))
PLUGG={'J9_4':'c_fan','J9_2':'c_base','J9_3':'c_audio','J9_1':'c_head','J6':'c_service'}
for plug in P.pcb09_mated_plugs(board,B):
    cid=plug.label[3:].rsplit('_GHR',1)[0]
    add(PLUGG[cid],plug.label,plug)
ctx={}
for lf in leaves:
    lbl=lf.label or ''
    if lbl.startswith(('PCB09_M25X11_ROUND_STANDOFF_','PCB09_M25X5_SOCKET_SCREW_')): add('standoffs',lbl,lf.solid)
    elif lbl=='C0_RASPBERRY_PI5_EXACT_STEP': add('pi',lbl,lf.solid,(0.08,0.5))
    elif lbl=='PI5_ACTIVE_COOLER_STEP': add('cooler',lbl,lf.solid,(0.08,0.5))
    elif lbl.startswith('ENCLOSURE_FAN_3010'): add('dest',lbl,lf.solid,(0.08,0.5)); ctx[lbl]=lf.box
    elif lbl=='COMPUTE_TRAY': ctx[lbl]=lf.box
    elif 'AUDIO' in lbl and 'HUB' in lbl: ctx[lbl]=lf.box
    elif 'PCB-08' in '/'.join(lf.path) and lbl.endswith('_PCB'): add('dest',lbl,lf.solid); ctx[lbl]=lf.box
    elif ('PCB-10' in '/'.join(lf.path) or 'C3_CARRIER' in lbl) and lbl.endswith(('_PCB','BOARD')): ctx[lbl]=lf.box
log('ctx '+json.dumps({k:[round(v) for v in b] for k,b in ctx.items()}))

ends=BH.cached_ends(); paths=BH.paths(entry,ends)
WG={'W24':'c_head','W25':'c_base','W26':'c_audio','W41':'c_fan','J6 lead':'c_service'}
wires=[]
for ch,g in WG.items():
    label,r,colour,_,_,_=BH.WIRES[ch]
    wires.append({'g':g,'name':label,'pts':[[round(float(c),2) for c in p] for p in paths[ch]],'r':r})
    log(f'{ch}: {len(paths[ch])} pts {paths[ch][0]} -> {paths[ch][-1]}')
ORG=(33.5,27.6,107.2)
out=[]
for g,name,sh,tol in parts:
    try: v,t=sh.tessellate(*tol)
    except Exception as e: log(f'tess fail {name}: {e}'); continue
    if not t: continue
    V=np.array([[p.X-ORG[0],p.Y-ORG[1],p.Z-ORG[2]] for p in v],dtype=np.float64)
    Q=np.round(V*100).astype(np.int16); I=np.array(t,dtype=np.uint32).ravel(); big=len(v)>65535
    out.append({'g':g,'n':name,'p':base64.b64encode(Q.tobytes()).decode(),'i':base64.b64encode((I if big else I.astype(np.uint16)).tobytes()).decode(),'i32':big})
    if len(v)>20000: log(f'big {name} {len(v)} verts')
for w in wires: w['pts']=[[p[0]-ORG[0],p[1]-ORG[1],p[2]-ORG[2]] for p in w['pts']]
json.dump({'org':ORG,'parts':out,'wires':wires,'side':side}, open(sys.argv[1] if len(sys.argv)>1 else HERE/'pcb09.json','w'))
log(f'written {len(out)} parts')

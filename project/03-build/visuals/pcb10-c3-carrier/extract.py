"""Step 1 of 2 for pcb10-c3-carrier.html: tessellate PCB-10 (rev B since D-142), its plugs,
cables and neighbours from the droid CAD into pcb10.json (gitignored).

    .venv/bin/python project/03-build/visuals/pcb10-c3-carrier/extract.py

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
import module_checks as C
import pcb_integration as P
import body_harness as BH
import chassis_harness as CH
import body_v1_model as B
T0=time.time()
def log(m): print(f'[{time.time()-T0:.0f}s] {m}', flush=True)

entry, tree, leaves = C.droid_tree(with_modules=True, revb_pcb09=True)
log('tree')
parts=[]
def add(g,n,sh,tol=(0.03,0.3)): parts.append((g,n,sh,tol))

# PCB-10 (rev B, via pcb_integration) from its KiCad STEP (DNP parts left out), placed as in the final robot
inst,loc=list(P.placements(10,B,entry.HEAD_ORIGIN_IN_CHASSIS))[0]
board=P.installed_board(10,inst,loc)
REFG={'U1':'devkit','U2':'link','U3':'watchdog','JP1':'watchdog','U4':'gates','U5':'gates','Q1':'rear','D1':'power',
      'J1':'c_power','J2':'c_link','J3':'c_enc','J4':'c_enc','J5':'c_motor','J6':'c_motor','J7':'c_imu','J8':'c_nose','J10':'c_rear'}
boxes={}
for part in board.children:
    ref=part.label.split('__')[-1]
    g='board' if ref.endswith('_PCB') else REFG.get(ref, 'passives' if re.match(r'^[RC]\d+$',ref) else 'other')
    bb=part.bounding_box(); boxes[ref]=[round(v,2) for v in (bb.min.X,bb.min.Y,bb.min.Z,bb.max.X,bb.max.Y,bb.max.Z)]
    if ref!='U1': add(g,ref,part)   # U1: the droid's own DevKitC leaves below (same model, kept in parts)
log('board '+json.dumps(boxes))
PLUGG={'J10_1':'c_power','J10_2':'c_link','J10_3':'c_enc','J10_4':'c_enc','J10_5':'c_motor','J10_6':'c_motor',
       'J10_7':'c_imu','J10_8':'c_nose','J10_10':'c_rear'}
ctx={}
for lf in leaves:
    lbl=lf.label or ''; path='/'.join(lf.path)
    m=re.fullmatch(r'C3_(J10_\d+)_(GHR\d\d|MICROFIT3_2P)_MATED_PLUG',lbl)
    if 'C3_ESP32_S3_DEVKITC_1_V11_ESPRESSIF' in path:
        add('devkit',lbl if lbl.startswith('C3_') else 'C3_DEVKITC_V11_PIN',lf.solid)
    elif m:
        if m.group(1) in PLUGG: add(PLUGG[m.group(1)],lbl,lf.solid)
        else: ctx[lbl]=lf.box          # J10-12: plug drawn on an unfitted header
    elif re.fullmatch(r'BODY_FRAME_C3_CARRIER_UPRIGHT_\d|C3_CARRIER_M25_SCREW_(HEAD|SHANK)_\d',lbl): add('mount',lbl,lf.solid)
    elif lbl.startswith('DRV8833_RIGHT_'): add('driver',lbl,lf.solid)
    elif lbl=='C0_RASPBERRY_PI5_EXACT_STEP': add('dest',lbl,lf.solid,(0.1,0.6)); ctx[lbl]=lf.box
    elif lbl=='M5_POLOLU_4082_S13V30F5_SHARED_5V_STEP': add('dest',lbl,lf.solid,(0.08,0.5)); ctx[lbl]=lf.box
    elif lbl=='D109_W11_SS34_POTTED_JOINT_ENVELOPE': add('c_power',lbl,lf.solid); ctx[lbl]=lf.box
    elif lbl.endswith('_PCB') and ('PCB-08' in path or 'PCB-09' in path): add('dest',lbl,lf.solid); ctx[lbl]=lf.box
    elif lbl in ('COMPUTE_TRAY','C3_DEVKITC_USB_SERVICE_CORRIDOR_KEEP_OUT') or lbl.startswith('DRV8833_LEFT_PCB'): ctx[lbl]=lf.box
log('ctx '+json.dumps({k:[round(v,1) for v in b] for k,b in ctx.items()}))

CH.build_chassis_harness(entry)
CW={'W29_IMU_TO_J10_7_GH8_CABLE':'c_imu','W30_ENCODER_L_TO_J10_3_GH4_CABLE':'c_enc','W31_ENCODER_R_TO_J10_4_GH4_CABLE':'c_enc',
    'W32_DRIVER_L_TO_J10_5_GH6_CABLE':'c_motor','W33_DRIVER_R_TO_J10_6_GH6_CABLE':'c_motor',
    'W34_NOSE_HALL_TOUCH_TO_J10_8_GH5_CABLE':'c_nose','W36_REAR_TCRT_TO_J10_10_GH4_CABLE':'c_rear'}
wires=[]
for label,g in CW.items():
    pts=CH.LAST_PATHS[label]
    wires.append({'g':g,'name':label,'pts':[[round(float(c),2) for c in p] for p in pts],'r':1.1})
    log(f'{label}: {pts[0]} -> {pts[-1]}')
ends=BH.cached_ends(); paths=BH.paths(entry,ends)
for ch,g in (('W25','c_link'),('W11','c_power'),('W11 J10-1','c_power')):
    label,r,*_=BH.WIRES[ch]
    wires.append({'g':g,'name':label,'pts':[[round(float(c),2) for c in p] for p in paths[ch]],'r':r})
    log(f'{ch}: {paths[ch][0]} -> {paths[ch][-1]}')
ORG=(21.0,-57.6,100.75)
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
json.dump({'org':ORG,'parts':out,'wires':wires,'boxes':boxes,'ctx':ctx}, open(sys.argv[1] if len(sys.argv)>1 else HERE/'pcb10.json','w'))
log(f'written {len(out)} parts')

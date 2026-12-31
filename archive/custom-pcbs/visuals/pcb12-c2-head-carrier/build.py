"""Step 2 of 2: write pcb12-c2-head-carrier.html from pcb12.json and template.html.

    python3 project/03-build/visuals/pcb12-c2-head-carrier/build.py
"""
import json, base64, re
from pathlib import Path
import numpy as np
HERE=Path(__file__).resolve().parent
d=json.load(open(HERE/'pcb12.json')); O=d['org']
SHELL=re.compile(r'^(front_bezel|main_octagonal_skin|window_|ear_|front_M2)')
SOLID=re.compile(r'(STS3045M|display_module|active_display|display_rear_frame|yaw_yoke_leg)')
box={}
for p in d['parts']:
    q=np.frombuffer(base64.b64decode(p['p']),dtype=np.int16).reshape(-1,3)/100.0+np.array(O)
    box[p['n']]=np.concatenate([q.min(0),q.max(0)])
    if p['g']=='head':
        c=d['ctx'].get(p['n'])
        if c: p['c']=c[6]
        if SHELL.match(p['n']): p['g']='shell'
        elif SOLID.search(p['n']): p['o']=0.3
for w in d['wires']:
    if w['name']=='SERVO_ROLL': w['g']='servo'
def top(n,dz=3.0,dx=0.0):
    b=box[n]; return [round((b[0]+b[3])/2+dx,2),round((b[1]+b[4])/2,2),round(b[5]+dz,2)]
def mid(n):
    b=box[n]; return [round((b[i]+b[i+3])/2,2) for i in range(3)]
roll=next(w for w in d['wires'] if w['name']=='SERVO_ROLL_LOOP')['pts']; rm=roll[len(roll)//2]
cl=d['clamp']
d['tags']=[
 {'g':'c_j1','text':'J1 · Pi link + Zero power','at':[-33.5,-29.4,8.0]},
 {'g':'c_j1','text':'W47 enters the head here','at':[cl[0],cl[1],cl[2]+5]},
 {'g':'c_j2','text':'J2 · servo bus','at':[-33.5,-38.8,23.4]},
 {'g':'c_j2','text':'J2 branch joins the servo wire','at':[-44.5,-6.5,13.0]},
 {'g':'c_j3','text':'J3 · display','at':[-33.5,-18.6,8.0]},
 {'g':'zero','text':'ESP32-S3-Zero (head controller)','at':[-28.5,-29.0,44.0]},
 {'g':'zero','text':'USB-C','at':[-27.5,-29.0,54.0]},
 {'g':'link','text':'U2 link chip','at':[-28.5,-30.0,20.3]},
 {'g':'bus','text':'U3 / U4 bus gates','at':[-28.5,-38.5,28.6]},
 {'g':'display','text':'U5 display chip','at':[-28.5,-19.0,26.0]},
 {'g':'grounds','text':'R7 (you fit it)','at':[-27.0,-46.0,16.0]},
 {'g':'board','text':'PCB-12 rev A','at':[-26.0,-15.5,47.5]},
 {'g':'hub','text':'Servo hub (SCS-Y4)','at':top('D131_SCS_Y4_HUB_BOARD',9)},
 {'g':'servo','text':'3 servo wires cross the roll joint','at':[rm[0]+O[0],rm[1]+O[1],rm[2]+O[2]+4]},
 {'g':'head','text':'Roll servo','at':top('roll_STS3045M_reference',2)},
 {'g':'head','text':'Pitch servo','at':top('pitch_STS3045M_reference',2)},
 {'g':'head','text':'Display (D1) side','at':mid('display_module_1to1_envelope')},
 {'g':'head','text':'−Y yoke leg (why J2 sits higher)','at':top('yaw_yoke_leg_-55',-20)},
]
for k in ('ctx','boxes','clamp'): d.pop(k,None)
html=open(HERE/'template.html').read().replace('__DATA__',json.dumps(d,separators=(',',':')))
open(HERE/'pcb12-c2-head-carrier.html','w').write(html); print(len(html))

"""Step 2 of 2: write pcb10-c3-carrier.html from pcb10.json and template.html.

    python3 project/03-build/visuals/pcb10-c3-carrier/build.py
"""
import json
from pathlib import Path
HERE=Path(__file__).resolve().parent
d=json.load(open(HERE/'pcb10.json'))
REGROUP={'Q1':'c_rear','D1':'c_power','other':None}
parts=[]
for p in d['parts']:
    if p['n'] in REGROUP: p['g']=REGROUP[p['n']]
    if p['g']: parts.append(p)
d['parts']=parts
d['ctxboxes']=[{'n':'left motor driver','box':[d['ctx']['DRV8833_LEFT_PCB'][i] for i in (0,1,2,3,4,5)]}]
d['tags']=[
 {'g':'c_power','text':'J10-1 · 5 V in','at':[62,-49,91]},
 {'g':'c_power','text':'W11 + SS34 diode ← 5 V converter','at':[12,-38.5,74]},
 {'g':'c_link','text':'J10-2 · base link','at':[1,-49,90.6]},
 {'g':'c_link','text':'W25 → PCB-09 on the Pi','at':[59.8,35.7,119]},
 {'g':'c_motor','text':'J10-5 · left driver','at':[13.1,-49,82.6]},
 {'g':'c_motor','text':'J10-6 · right driver','at':[33,-49,82.6]},
 {'g':'c_motor','text':'W32 → left DRV8833','at':[39,45.5,73]},
 {'g':'c_motor','text':'W33 → right DRV8833','at':[40,-34,74]},
 {'g':'c_enc','text':'J10-3 · left encoder','at':[25.2,-49,100.4]},
 {'g':'c_enc','text':'J10-4 · right encoder','at':[37,-49,97.2]},
 {'g':'c_enc','text':'W30, W31 → encoders on the wheel motors','at':[-13,0,38]},
 {'g':'c_imu','text':'J10-7 · motion sensor','at':[11,-49,97.2]},
 {'g':'c_imu','text':'W29 → MPU-6050','at':[25,-13,60]},
 {'g':'c_nose','text':'J10-8 · nose','at':[37,-49,75.6]},
 {'g':'c_nose','text':'W34 → nose: distance + magnet','at':[90.75,0,30]},
 {'g':'c_rear','text':'J10-10 · rear floor','at':[49,-49,100.4]},
 {'g':'c_rear','text':'W36 → rear floor sensor','at':[-53.3,-30,35.5]},
 {'g':'c_rear','text':'Q1 LED switch','at':[38.1,-55,107.4]},
 {'g':'devkit','text':'ESP32-S3 DevKitC (yours)','at':[18,-49,125]},
 {'g':'devkit','text':'Module: N8R8 · rev B keeps off pins 35–37','at':[44,-49,116]},
 {'g':'devkit','text':'USB ports','at':[-12.8,-49,117]},
 {'g':'link','text':'U2 link chip','at':[-4,-55,83.2]},
 {'g':'passives','text':'R17 120 Ω','at':[2.3,-55,77.4]},
 {'g':'watchdog','text':'U3 watchdog','at':[8,-55,115.6]},
 {'g':'watchdog','text':'JP1 service jumper','at':[-7.2,-50,97]},
 {'g':'gates','text':'U5 READY gate','at':[2,-55,108.4]},
 {'g':'gates','text':'U4 sleep gate','at':[-4.6,-55,115.6]},
 {'g':'board','text':'PCB-10 rev B','at':[52,-56,124]},
 {'g':'mount','text':'Upright + hook','at':[-8,-62,129.5]},
 {'g':'mount','text':'Upright + hook','at':[24,-62,129.5]},
 {'g':'driver','text':'Right motor driver · board notched over it','at':[47,-53,71.5]},
 {'g':'dest','text':'PCB-08 above','at':[-20,-28,119]},
 {'g':'dest','text':'5 V converter (M5)','at':[-8,-22,66]},
]
for k in ('boxes','ctx'): del d[k]
html=open(HERE/'template.html').read().replace('__DATA__',json.dumps(d,separators=(',',':')))
open(HERE/'pcb10-c3-carrier.html','w').write(html); print(len(html))

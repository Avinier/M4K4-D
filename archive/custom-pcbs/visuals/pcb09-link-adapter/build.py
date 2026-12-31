"""Step 2 of 2: write pcb09-link-adapter.html from pcb09.json and template.html.

    python3 project/03-build/visuals/pcb09-link-adapter/build.py

The cable ends in W below were placed by hand on the rev B plugs before D-139
moved the CAD routes there; the rest of each cable is the D-109 route.
"""
import json, math
from pathlib import Path
HERE=Path(__file__).resolve().parent
d=json.load(open(HERE/'pcb09.json')); O=d['org']
W={  # cables re-attached to the rev B plugs (world mm); the rest of each route is the D-109 CAD route
 'c_head':[(38.3,42.2,110.2),(38.3,43.6,112.6),(34.2,39.4,115.0),(31.5,-8.8,114.2),(-4.4,-8.8,115.0),(-4.3,-22.7,122.6),(-4.3,-24.8,124.8)],
 'c_base':[(1.0,-51.0,88.5),(1.0,-51.0,96.9),(55.0,-51.1,96.9),(55.0,-51.1,119.8),(63.2,-49.7,119.8),(63.2,35.7,119.8),(59.8,35.7,119.6),(59.8,35.7,115.5)],
 'c_audio':[(56.8,27.7,115.5),(56.8,27.7,121.0),(58.0,32.0,124.0),(64.0,49.2,122.5)],
 'c_fan':[(32.5,63.9,110.0),(32.5,63.9,118.0),(36.0,58.9,121.0),(40.0,40.0,121.0),(49.0,35.0,119.6),(49.0,35.0,115.5)],
}
for w in d['wires']:
    if w['g'] in W: w['pts']=[list(p) for p in W[w['g']]]
    else: w['pts']=[[72.0,31.0,115.5]]+[[p[0]+O[0],p[1]+O[1],p[2]+O[2]] for p in w['pts']]
old=[('J9-1',(41.6,42.2,110.2),(38.3,42.2,110.2)),('J9-2',(52.4,26.5,115.5),(59.8,35.7,115.5)),
     ('J9-3',(54.9,33.0,115.5),(56.8,27.7,115.5)),('J9-4',(41.0,27.0,121.0),(49.0,35.0,115.5))]
d['old']=[{'plug':p,'old':a,'now':b,'d':f"{math.dist(a[:2],b[:2]):.1f}"} for p,a,b in old]
d['boxes']=[{'n':'PCB-10','box':[-14,-58,76,56,-57,126]},{'n':'audio hub','box':[63.2,40,99.5,64.8,58.5,122.5]}]
d['tags']=[
 {'g':'c_head','text':'J9-1 head link','at':[38.3,46,112]},
 {'g':'c_base','text':'J9-2 base link','at':[60.5,37,118]},
 {'g':'c_audio','text':'J9-3 sound','at':[50,26,118]},
 {'g':'c_fan','text':'J9-4 fan','at':[47,38,118]},
 {'g':'c_service','text':'J6 rear service','at':[74,31,118]},
 {'g':'chips','text':'U1 head link chip','at':[38.3,27,111]},
 {'g':'chips','text':'U2 base link chip · underside','at':[59.8,28,103.5]},
 {'g':'fanswitch','text':'Q1 + D1 fan switch · underside','at':[51,30.5,103.2]},
 {'g':'socket','text':'J1 Pi socket · underside','at':[20,19.3,100]},
 {'g':'standoffs','text':'Standoff','at':[50.2,19.3,99]},
 {'g':'board','text':'PCB-09 rev B','at':[-6,30,108.5]},
 {'g':'pi','text':'Raspberry Pi 5','at':[10,-25,94]},
 {'g':'c_head','text':'W24 → PCB-08 → up to the head','at':[-4.3,-24.8,128]},
 {'g':'c_base','text':'W25 → PCB-10 base controller','at':[1.0,-51,85]},
 {'g':'c_audio','text':'W26 → audio hub','at':[64,49.2,126]},
 {'g':'c_fan','text':'W41 → enclosure fan','at':[17,64,128]},
 {'g':'c_service','text':'→ rear: button, OFF, battery monitor','at':[-40.5,14,94]},
]
del d['side']
html=open(HERE/'template.html').read().replace('__DATA__',json.dumps(d,separators=(',',':')))
open(HERE/'pcb09-link-adapter.html','w').write(html); print(len(html))

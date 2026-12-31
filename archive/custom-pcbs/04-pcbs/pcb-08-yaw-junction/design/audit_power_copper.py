"""Audit saved PCB08 power fills and estimate their sheet resistance.

Finite-difference resistor sheet, not a thermal solution. Branch estimates include a stated via-barrel scenario, but exclude
solder and contact resistance. Order preference is nominal 1 oz inner foil.
24.9 um is a conservative calculation scenario, not a fab guarantee.
"""
import json
import math
import hashlib
import numpy as np
from scipy import ndimage,sparse
from scipy.sparse.linalg import spsolve
from shapely import contains_xy
from shapely.geometry import Polygon,Point
from shapely.ops import unary_union
from layout_pcb08 import K,BOARD,HERE


def sheet_squares(geometry,source,target,step=.1):
    # Solid-connect PTH electrodes; the pad interiors are equipotential.
    g=unary_union([geometry,Point(source).buffer(.75),Point(target).buffer(.75)]).buffer(0)
    x0,y0,x1,y1=g.bounds
    xx,yy=np.meshgrid(np.arange(x0+step/2,x1,step),np.arange(y0+step/2,y1,step))
    mask=contains_xy(g,xx,yy);labels,_=ndimage.label(mask)
    s=((xx-source[0])**2+(yy-source[1])**2<.65**2)&mask
    t=((xx-target[0])**2+(yy-target[1])**2<.65**2)&mask
    component=int(np.bincount(labels[s]).argmax());assert component and np.any(t&(labels==component))
    mask&=labels==component;s&=mask;t&=mask
    fixed=s|t;unknown=mask&~fixed;index=np.full(mask.shape,-1,int);index[unknown]=np.arange(unknown.sum())
    degree=np.zeros(mask.shape);rhs=np.zeros(mask.shape);rr=[];cc=[]
    for dy,dx in ((1,0),(-1,0),(0,1),(0,-1)):
        neighbour=np.roll(mask,(dy,dx),(0,1));ns=np.roll(s,(dy,dx),(0,1));ni=np.roll(index,(dy,dx),(0,1))
        if dy==1:neighbour[0]=False
        if dy==-1:neighbour[-1]=False
        if dx==1:neighbour[:,0]=False
        if dx==-1:neighbour[:,-1]=False
        degree+=neighbour;rhs+=ns
        a=unknown&neighbour&(ni>=0);rr.extend(index[a]);cc.extend(ni[a])
    matrix=sparse.diags(degree[unknown])-sparse.coo_matrix((np.ones(len(rr)),(rr,cc)),shape=(unknown.sum(),unknown.sum())).tocsr()
    v=np.zeros(mask.shape);v[s]=1;v[unknown]=spsolve(matrix,rhs[unknown])
    amps=0.
    for dy,dx in ((1,0),(-1,0),(0,1),(0,-1)):
        nm=np.roll(mask,(dy,dx),(0,1));nv=np.roll(v,(dy,dx),(0,1));ns=np.roll(s,(dy,dx),(0,1))
        edge=s&nm&~ns;amps+=float((1-nv[edge]).sum())
    return 1/amps


def main():
    b=K.Board(BOARD);rows=[]
    all_segments=[K.parse(raw) for raw in b.blocks('segment')]
    assert all(K.find(n,'layer')[1] in ('F.Cu','B.Cu') for n in all_segments), 'Inner planes must have no routed traces'
    vias=[K.parse(raw) for raw in b.blocks('via')]
    # These four pin-gap necks are the only permitted exceptions to 1.5 mm.
    necks={
        '/+5V_C2': {((86.5,134.),(90.,134.)),((100.7,134.5),(103.5,134.5))},
        '/GND_C2': set(),
        '/+5V_DISPLAY': {((103.5,131.),(103.5,137.5))},
        '/GND_DISPLAY': {((86.5,134.),(86.5,140.))},
    }
    def point(n,key): return tuple(map(float,K.find(n,key)[1:]))
    def path_check(net,segments,source,target):
        graph={}
        def edge(a,c):
            graph.setdefault(a,set()).add(c);graph.setdefault(c,set()).add(a)
        for n in segments:
            layer=K.find(n,'layer')[1]
            edge((layer,point(n,'start')),(layer,point(n,'end')))
        used=[]
        for v in vias:
            if K.find(v,'net')!=['net',net]: continue
            xy=point(v,'at')
            if ('F.Cu',xy) in graph and ('B.Cu',xy) in graph:
                assert float(K.find(v,'size')[1])>=1 and float(K.find(v,'drill')[1])>=.5
                edge(('F.Cu',xy),('B.Cu',xy));used.append(v)
        pending=[(layer,source) for layer in ('F.Cu','B.Cu')];seen=set()
        while pending:
            q=pending.pop()
            if q in seen:continue
            seen.add(q);pending.extend(graph.get(q,set())-seen)
        assert any((layer,target) in seen for layer in ('F.Cu','B.Cu')), (net,'wide path disconnected')
        return used

    for name,layer,net,pin in [('HEAD_POSITIVE_FILL','In1.Cu','/+6V3_HEAD_PR','1'),('HEAD_RETURN_FILL','In2.Cu','/GND_HEAD','4')]:
        zone=next(K.parse(raw) for raw in b.blocks('zone') if K.find(K.parse(raw),'name')==['name',name])
        assert K.find(zone,'net')==['net',net] and K.find(zone,'layer')==['layer',layer]
        assert K.find(zone,'connect_pads')[1]=='yes','power thermals are not allowed'
        fill=unary_union([Polygon([(float(p[1]),float(p[2])) for p in K.find(fp,'pts')[1:]]).buffer(0)
                          for fp in K.find_all(zone,'filled_polygon')])
        source=b.pad('J1',pin)['at'];target=b.pad('J3',pin)['at']
        assert fill.area>=400,(name,fill.area)
        squares=sheet_squares(fill,source,target)
        scenarios=[]
        for um in (35.,24.9,17.5,11.4):
            resistance=squares*1.724e-8/(um*1e-6)*(1+.00393*40)
            scenarios.append(dict(copper_um=um,resistance_at60C_ohm=resistance,drop_at2_4A_V=resistance*2.4,joule_heat_at2_4A_W=resistance*2.4**2,nominal_1oz_scenario=um in (35.,24.9)))
        rows.append(dict(name=name,net=net,layer=layer,filled_area_mm2=fill.area,solid_pad_connection=True,sheet_squares=squares,grid_mm=.1,scenarios=scenarios))
    width={net:min(float(K.find(K.parse(s),'width')[1]) for s in b.blocks('segment') if K.find(K.parse(s),'net')==['net',net] and K.find(K.parse(s),'layer')==['layer',layer])
           for net,layer in [('/+11V1_YAW','B.Cu'),('/GND_SIG','F.Cu')]}
    # GND_SIG includes low-current0.3/0.2mm spurs. Check the high-current J5-J6
    # chain by endpoint reachability, not an arbitrary segment count.
    yaw_return=[K.parse(s) for s in b.blocks('segment') if K.find(K.parse(s),'net')==['net','/GND_SIG'] and float(K.find(K.parse(s),'width')[1])>=1.5]
    assert width['/+11V1_YAW']>=1.5
    yaw_vias=path_check('/GND_SIG',yaw_return,b.pad('J5','1')['at'],b.pad('J6','2')['at'])
    stack=K.find(K.parse(b.blocks('setup')[0]),'stackup')
    for layer in ('In1.Cu','In2.Cu'):
        record=next(x for x in K.find_all(stack,'layer') if x[1]==layer)
        assert float(K.find(record,'thickness')[1])>=.035
    branches=[]
    rho60=1.724e-8*(1+.00393*40)
    # Screening assumption: 1.6 mm barrel, 20 um copper plating. Not a fab guarantee.
    barrel_length_m=.0016;barrel_plating_m=20e-6
    for pin,net in [(2,'/+5V_C2'),(5,'/GND_C2'),(3,'/+5V_DISPLAY'),(6,'/GND_DISPLAY')]:
        segments=[n for n in all_segments if K.find(n,'net')==['net',net]]
        narrow={tuple(sorted((point(n,'start'),point(n,'end')))) for n in segments if float(K.find(n,'width')[1])<1.5}
        assert narrow=={tuple(sorted(pair)) for pair in necks[net]},(net,narrow)
        assert all(float(K.find(n,'width')[1])>=1 for n in segments)
        used=path_check(net,segments,b.pad('J1',pin)['at'],b.pad('J3',pin)['at'])
        squares=sum(math.dist(point(n,'start'),point(n,'end'))/float(K.find(n,'width')[1]) for n in segments)
        via_r=sum(rho60*barrel_length_m/(math.pi*float(K.find(v,'drill')[1])*1e-3*barrel_plating_m) for v in used)
        branches.append(dict(net=net,minimum_width_mm=min(float(K.find(n,'width')[1]) for n in segments),
                             trunk_width_mm=1.5,outer_layers_only=True,
                             narrow_sections=[dict(start=a,end=c,length_mm=math.dist(a,c)) for a,c in sorted(narrow)],
                             trace_squares=squares,resistance_at60C_24_9um_ohm=squares*rho60/24.9e-6,
                             power_vias=len(used),via_barrel_resistance_at60C_ohm=via_r,
                             trace_plus_via_resistance_at60C_24_9um_ohm=squares*rho60/24.9e-6+via_r,
                             trace_plus_via_resistance_at60C_35um_ohm=squares*rho60/35e-6+via_r,
                             qualification='Display current K3 and loaded voltage checks remain open; excludes contacts and solder.'))
    loops={name:sum(branches[i]['trace_plus_via_resistance_at60C_24_9um_ohm'] for i in indices)
           for name,indices in [('C2',(0,1)),('display',(2,3))]}
    yaw_squares=sum(math.dist(point(n,'start'),point(n,'end'))/float(K.find(n,'width')[1])
                    for n in all_segments if K.find(n,'net')==['net','/+11V1_YAW'])
    yaw_squares+=sum(math.dist(point(n,'start'),point(n,'end'))/float(K.find(n,'width')[1]) for n in yaw_return)
    yaw_via_r=sum(rho60*barrel_length_m/(math.pi*float(K.find(v,'drill')[1])*1e-3*barrel_plating_m) for v in yaw_vias)
    out=dict(inner_routed_segment_count=0,branch_tracks=branches,loop_resistance_at60C_24_9um_ohm=loops,
             via_model=dict(length_mm=1.6,plating_um=20,qualification='calculation scenario, not certified plating'),
             yaw_loop_resistance_at60C_24_9um_ohm=yaw_squares*rho60/24.9e-6+yaw_via_r,result='PASS',board_sha256=hashlib.sha256(BOARD.read_bytes()).hexdigest(),head_power=rows,
             yaw_supply_min_width_mm=width['/+11V1_YAW'],yaw_return_wide_segments=len(yaw_return),yaw_return_width_mm=1.5,
             preferred_nominal_inner_copper_um=35,finished_thickness_scenarios_um=[35,24.9,17.5,11.4],
             limitations='Resistor sheet estimate only; no temperature prediction. Prototype terminal-voltage test remains required. Calculation thicknesses do not certify the fab stack-up.')
    (HERE/'power-copper-audit.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))


if __name__=='__main__':main()

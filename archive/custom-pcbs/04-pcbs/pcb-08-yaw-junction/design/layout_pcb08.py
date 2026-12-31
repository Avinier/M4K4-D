"""D-107 PCB-08 rev B: headless, explicitly hand-routed W47 junction.

KiCad 10.99 / kfile workflow. Coordinates are KiCad mm, world=(x-100,100-y).
J1 input and J3 output use identical numbered Micro-Fit land patterns; their
opposed mouths account for the reversed physical row order. No autorouter.
"""
import json
import re
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import kfile as K
BOARD = HERE / "pcb-08-yaw-junction.kicad_pcb"
LIB = Path("/Applications/KiCad-nightly/KiCad.app/Contents/SharedSupport/footprints")
MF = "Molex_Micro-Fit_3.0_43045-0621_2x03-1MP_P3.00mm_Horizontal"
GH = "JST_GH_BM06B-GHS-TBT_1x06-1MP_P1.25mm_Vertical"
PLACE = {"J1": (85,138.5,90), "J2": (95.7,124.8,180),
         "J3": (105,133,270), "J4": (94,135,90),
         "J5": (81.5,124,0), "J6": (91.5,144,0),
         "R1": (104,124,0), "TP1": (110,124,0), "TP2": (110,144.8,0)}

def setup(b):
    b.drop(lambda kind, raw: kind in ("segment", "via", "zone", "gr_text") or
           kind in ("gr_line", "gr_rect", "gr_circle", "gr_arc") and ('(layer "Edge.Cuts")' in raw or '(layer "Dwgs.User")' in raw))
    # Swap before moving: replace_footprint keeps the old rotation; reset it
    # before the swap so library pad angles start at zero.
    for ref, folder, name in (("J1", HERE.parents[1]/"lib/pcb08.pretty", MF),
                              ("J3", HERE.parents[1]/"lib/pcb08.pretty", MF),
                              ("J4", LIB/"Connector_JST.pretty", GH),
                              ("TP1", LIB/"TestPoint.pretty", "TestPoint_Pad_D1.5mm"),
                              ("TP2", LIB/"TestPoint.pretty", "TestPoint_Pad_D1.5mm")):
        b.move(ref, 100,130,0)
        K.replace_footprint(b,ref,folder,name)
    if '(4 "In1.Cu"' not in b.text:
        b.text=b.text.replace('(0 "F.Cu" signal)','(0 "F.Cu" signal)\n\t\t(4 "In1.Cu" signal)\n\t\t(6 "In2.Cu" signal)')
        b._index()
    manifest=json.loads((HERE/"circuit-manifest.json").read_text())
    for ref in ("J3", "J4", "R1", "TP1", "TP2"):
        b.set_pad_nets(ref,{p:"/"+n for p,n in manifest[ref]["pins"].items() if n})
        raw=next(s for s in b.blocks("footprint") if f'(property "Reference" "{ref}"' in s)
        new=re.sub(r'\(property "Value" "[^"]*"',f'(property "Value" "{manifest[ref]["value"]}"',raw,count=1)
        b.text=b.text.replace(raw,new); b._index()
    for ref,(x,y,rot) in PLACE.items(): b.move(ref,x,y,rot)
    for a,c in zip([(78,121),(112,121),(112,146),(78,146)],[(112,121),(112,146),(78,146),(78,121)]):
        b.add(K.edge_line(str(a),a,c,.05))
    # 3.5 x 1.5 mm rounded slot for a 2.5 mm tie around the rear edge.
    # Kept behind J3's body rather than putting a tie hole beneath it.
    b.add(K.edge_line("tie_top",(99.05,143),(101.05,143),.05),
          K.edge_line("tie_bottom",(99.05,144.5),(101.05,144.5),.05))
    for name,start,mid,end in [
        ("tie_left",(99.05,143),(98.3,143.75),(99.05,144.5)),
        ("tie_right",(101.05,143),(101.8,143.75),(101.05,144.5))]:
        b.add(f'(gr_arc (start {start[0]} {start[1]}) (mid {mid[0]} {mid[1]}) '
              f'(end {end[0]} {end[1]}) (stroke (width 0.05) (type default)) '
              f'(layer "Edge.Cuts") (uuid "{K.gen_uuid(name)}"))')
    b.text=b.text.replace('(rev "A")','(rev "B")').replace('(date "2026-11-09")','(date "2026-11-13")')
    # Assembly labels are on Fab, leaving no overlapping tiny silk.
    b.text=b.text.replace('(layer "F.SilkS")','(layer "F.Fab")')
    b._index()
    # Functional markings survive regeneration; 1 mm / 0.16 mm fab-neutral silk.
    for name,x,y,angle in [("J8-1",79.4,135.5,90),("J8-9",110,136,90),
                           ("J8-4",95.7,126.2,0),("J8-10",93.8,135,90),
                           ("J8-8",84,122,0),("+11V1",86,144.5,0),
                           ("GND",96.1,141,0),("TP1",110,122,0),
                           ("TP2",108,144,0),("PCB-08 B",106.5,126.8,0),
                           ("1",85,140.2,0),("1",105,131.3,0),
                           ("1",100.1,122.3,0),("1",98,138.3,0),("1",79.8,123.5,0)]:
        b.add(f'(gr_text "{name}" (at {x} {y} {angle}) (layer "F.SilkS") '
              f'(uuid "{K.gen_uuid(f"label/{name}/{x}/{y}")}") '
              '(effects (font (size 1 1) (thickness 0.16))))')

def route(b):
    # Review 4.4: both inner layers are reserved for uninterrupted power fills.
    # Outer trunks are 1.5 mm. Four explicitly audited 1.0 mm pin-gap sections
    # pass between 1.5 mm pads on 3 mm pitch; a 1.5 mm track would have no gap.
    # Power layer changes use 1.0/0.5 mm vias; signal vias stay 0.67/0.35 mm.
    def t(n,l,net,w,*pts): b.add(*K.track(n,pts,w,l,"/"+net))
    def v(n,p,net):b.add(K.via(n,p,'/'+net,size=1.0,drill=.5))
    t('c2_escape','F.Cu','+5V_C2',1.5,(85,135.5),(86.5,134))
    t('c2_pin_gap','F.Cu','+5V_C2',1,(86.5,134),(90,134))
    t('c2_trunk','F.Cu','+5V_C2',1.5,(90,134),(91.8,134))
    v('c2_bridge_a',(91.8,134),'+5V_C2')
    t('c2_bridge','B.Cu','+5V_C2',1.5,(91.8,134),(92.3,134.5),(100.7,134.5))
    v('c2_bridge_b',(100.7,134.5),'+5V_C2')
    t('c2_end','F.Cu','+5V_C2',1,(100.7,134.5),(103.5,134.5))
    t('c2_pin_end','F.Cu','+5V_C2',1.5,(103.5,134.5),(105,136))
    t('display','F.Cu','+5V_DISPLAY',1.5,(85,132.5),(86.5,131),(86.5,130.06),(88,128.56),(103.5,128.56))
    v('display_bridge',(103.5,128.56),'+5V_DISPLAY')
    t('display_top','B.Cu','+5V_DISPLAY',1.5,(103.5,128.56),(103.5,131))
    t('display_pin_gap','B.Cu','+5V_DISPLAY',1,(103.5,131),(103.5,137.5))
    t('display_end','B.Cu','+5V_DISPLAY',1.5,(103.5,137.5),(105,139))
    t('c2_return','F.Cu','GND_C2',1.5,(88,135.5),(90,137.5),(91.8,137.5))
    v('c2_return_bridge_a',(91.8,137.5),'GND_C2')
    t('c2_return_bridge','B.Cu','GND_C2',1.5,(91.8,137.5),(92.3,138),(98,138))
    v('c2_return_bridge_b',(98,138),'GND_C2')
    t('c2_return_end','F.Cu','GND_C2',1.5,(98,138),(100,138),(102,136))
    t('display_return_escape','B.Cu','GND_DISPLAY',1.5,(88,132.5),(86.5,134))
    t('display_return_pin_gap','B.Cu','GND_DISPLAY',1,(86.5,134),(86.5,140))
    t('display_return_exit','B.Cu','GND_DISPLAY',1.5,(86.5,140),(88,141.5))
    v('display_return_via',(88,141.5),'GND_DISPLAY')
    t('display_return','F.Cu','GND_DISPLAY',1.5,(88,141.5),(94,141.5),(96,141.5),(99.5,141.5),(102,139))
    t('yaw_ground','B.Cu','GND_SIG',1.5,(81.5,124),(81.5,122.1),(91.8,122.1),(91.8,130.3),(94,132.5))
    v('ground_bridge_a',(94,132.5),'GND_SIG')
    t('ground_bridge','F.Cu','GND_SIG',1.5,(94,132.5),(94,138.125),(95.95,138.125),(96.1,138.275),(96.1,139.75))
    v('ground_bridge_b',(96.1,139.75),'GND_SIG')
    t('yaw_ground_end','B.Cu','GND_SIG',1.5,(96.1,139.75),(96.1,144))
    t('gnd_test_join','B.Cu','GND_SIG',.3,(96.1,144),(97.1,145),(109.8,145),(110,144.8))
    v('gnd_test',(110,144.8),'GND_SIG')
    t('r1_stub','F.Cu','GND_SIG',.3,(104.9125,124),(106.4,124))
    v('r1_ground',(106.4,124),'GND_SIG')
    t('r1_ground','B.Cu','GND_SIG',.3,(106.4,124),(106.4,122.1),(91.8,122.1))
    for i,(net,j2,j4) in enumerate((('C0TX_P',2,2),('C0TX_N',3,3),('C2TX_N',4,4),('C2TX_P',5,5))):
        src=b.pad('J2',j2)['at'];dst=b.pad('J4',j4)['at']
        a=(src[0]+(.175 if i==3 else 0),124.5+i*.8);outer=99.65-i*.75;c=(outer,130.1+i*.8)
        if i==3: t(net+'_a','F.Cu',net,.2,src,(src[0],123.8),(94,123.975),a)
        else: t(net+'_a','F.Cu',net,.2,src,a)
        b.add(K.via(net+'_via_a',a,'/'+net))
        t(net+'_lane','B.Cu',net,.2,a,(outer,a[1]+outer-a[0]),c)
        b.add(K.via(net+'_via_b',c,'/'+net));t(net+'_b','F.Cu',net,.2,c,(outer,dst[1]),dst)
    t('servo_in','F.Cu','SERVO_DATA',.2,(86.5,124),(88.9,124),(89.3,124.4),(93.2,124.4))
    b.add(K.via('servo_in',(93.2,124.4),'/SERVO_DATA'))
    t('servo_back','B.Cu','SERVO_DATA',.2,(93.2,124.4),(93.2,128),(95.3,130.1),(95.3,131.875))
    b.add(K.via('servo_out',(95.3,131.875),'/SERVO_DATA'))
    t('servo_out','F.Cu','SERVO_DATA',.2,(95.3,131.875),(95.95,131.875))
    t('servo_test','B.Cu','SERVO_DATA',.2,(95.3,131.875),(95.3,133.3),(100.2,133.3),(100.4,133.1))
    b.add(K.via('servo_test_bridge_a',(100.4,133.1),'/SERVO_DATA'))
    t('servo_test_bridge','F.Cu','SERVO_DATA',.2,(100.4,133.1),(100.4,131.6),(102,130))
    b.add(K.via('servo_test_bridge_b',(102,130),'/SERVO_DATA'))
    t('servo_test_end','B.Cu','SERVO_DATA',.2,(102,130),(102,125.5),(104.5,125.5),(106,127),(107,127),(110,124))
    b.add(K.via('servo_tp',(110,124),'/SERVO_DATA'))
    t("yaw_supply","B.Cu","+11V1_YAW",1.5,(84,124),(84,126),(86,128),(88,128),(90,130),(90,142.5),(91.5,144))
    t("link_ground","F.Cu","LINK_GND",.2,(98.825,122.85),(101.9375,122.85),(103.0875,124))
    # Dedicated fills, each carrying exactly one named power net. Solid
    # pad connections avoid thermal spokes bottlenecking the head rail.
    for name,layer,net in [('HEAD_POSITIVE_FILL','In1.Cu','+6V3_HEAD_PR'),
                           ('HEAD_RETURN_FILL','In2.Cu','GND_HEAD')]:
        b.add(K.pour(name,layer,'/'+net,[(78.3,121.3),(111.7,121.3),(111.7,145.7),(78.3,145.7)],
                     clearance=.2,min_width=.25,solid=True))

def main():
    b=K.Board(BOARD); setup(b); route(b); b.save()
    d=K.drc(BOARD,HERE/"placement-drc.json")
    print({k:v for k,v in d.items() if k!="report"})
    print(K.summary(d["report"]))
    for ref in PLACE:
        print(ref,[(p["num"],p["at"],p["net"]) for p in b.fp(ref)["pads"] if p["num"]!="MP"])
if __name__=="__main__": main()

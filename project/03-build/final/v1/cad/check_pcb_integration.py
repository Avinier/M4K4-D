"""Verify the final assembly's KiCad replacements and cross-board collisions.

Run in the legacy environment from final/v1/README.md. Writes JSON evidence;
static interferences are errors, small positive clearances are reported. Existing
per-board checks own datasheet heights and assembly sweeps; no new sweep pass is
claimed by this checker.
"""
import sys
import importlib.util
import json
import hashlib
import argparse
import re
from pathlib import Path
from build123d import Location, Compound
from OCP.BRepAlgoAPI import BRepAlgoAPI_Common
from OCP.BRepGProp import BRepGProp
from OCP.GProp import GProp_GProps
import pcb_integration as P
import module_checks as C

HERE=Path(__file__).resolve().parent


def bbox(s):
    b=s.bounding_box()
    return (*tuple(b.min),*tuple(b.max))


def gap(a,b):
    return max(b[0]-a[3],a[0]-b[3],b[1]-a[4],a[1]-b[4],b[2]-a[5],a[2]-b[5],0)


def intersection_volume(a,b):
    # Work on the physical world-frame OCC shapes; nested Compound's Python
    # boolean operator can discard a parent transform (JP1 planted case).
    common=BRepAlgoAPI_Common(a.wrapped,b.wrapped)
    assert common.IsDone()
    props=GProp_GProps();BRepGProp.VolumeProperties_s(common.Shape(),props)
    return props.Mass()


def walk(node,parent=Location(),path=()):
    path=(*path,node.label or "?")
    here=parent*node.location
    if node.children:
        for c in node.children:yield from walk(c,here,path)
    else:yield path,P.placed_copy(node,parent)


def check(robot,body,head_origin):
    leaves=list(walk(robot));labels=[path[-1] for path,s in leaves]
    obsolete=[n for n in labels if n.startswith(('D104_','D105_','PCB14_JOINER_',
              'PCB16_','YAW_FFC_CASSETTE_STATOR','YAW_FFC_ROLLING_LOOP_RESERVE','YAW_CASSETTE_M2X6_POST_SCREW_'))]
    assert not obsolete,obsolete
    # STEP names each cylinder segment with a numbered suffix; count the
    # twelve conductor branches, not those exported segment leaves.
    wire_names={n for path,sh in leaves for n in path if re.fullmatch(r'W47_.+_AWG(?:22|26|28)',n)}
    assert len(wire_names)==12,sorted(wire_names)
    ties=[sh for path,sh in leaves if path[-1]=='D107_B0091_HEAD_RETAINING_TIE_E']
    assert len(ties)==1
    tb=bbox(ties[0]);assert abs(tb[3]-tb[0]-33.2)<1e-5,('stale retaining tie export',tb)
    groups=next(c for c in robot.children if c.label=="Custom PCBs")
    boards=[];records=[]
    for n,name in P.GROUPS.items():
        print(f'Checking PCB-{n:02d} replacement and datums...',flush=True)
        group=next(c for c in groups.children if c.label==name)
        revision="REVB" if n in (8,9,10) else "REVA"
        real=[c for c in group.children if c.label.startswith(f"PCB{n:02d}_KICAD_{revision}_")]
        expected=P.placements(n,body,head_origin)
        assert len(real)==len(expected),(n,len(real))
        assert not any(any(t in '/'.join(path) for t in ('C3_DEVKITC_V11_','status_LED_PCB08','BALL_NOSE_HALL_CARRIER_PCB',
                                                         'YAW_JUNCTION_PCB08_BOARD','YAW_JUNCTION_J8_6_J8_7','PCB14_JOINER_',
                                                         'C2_ESP32_S3_Zero'))
                       for path,s in walk(group) if not any('_KICAD_REV' in label for label in path))
        for board,(instance,loc) in zip(real,expected):
            assert len(board.children)==(2 if n==17 and instance=="BM" else 3 if n==17 else len(P.raw_parts(n))-len(P.dnp_refs(n)))
            cores=[s for s in board.children if s.label.endswith('_PCB')]
            assert len(cores)==1
            source_core=P.placed_copy(next(s for l,s in P.raw_parts(n) if l.endswith('_PCB') and
                    (n != 17 or (s.bounding_box().min.X < 108) == (instance == "BM"))),loc)
            err=max(abs(a-b) for a,b in zip(bbox(source_core),bbox(cores[0])))
            assert err<1e-6,(n,instance,err)
            # Independent installed datum checks against the frozen envelopes,
            # rather than checking only that the placement helper agrees with itself.
            bb=bbox(cores[0]);centre=tuple((bb[k]+bb[k+3])/2 for k in range(3))
            if n==9:
                # D-092 mount with the rev B service extension to X 78.
                assert max(abs(a-b) for a,b in zip((bb[0],bb[1],bb[3],bb[4]),(-11,16.3,78,39)))<0.01
                assert abs(centre[2]-107.25)<0.01
            elif n==10:
                assert max(abs(a-b) for a,b in zip((bb[0],bb[3],bb[2],bb[5]),(-14,56,76,125.5)))<0.01
                assert abs(centre[1]+57.6)<0.01
            elif n==11:
                assert abs(centre[1]-15.2)<0.01 and abs(centre[2]-(91.8+head_origin[2]))<0.01
                assert abs(bb[3]+0.035-(-7.2+head_origin[0]))<0.01
            elif n==15:
                assert abs(centre[0]-126.6)<0.01 and abs(centre[1]-10)<0.01 and abs(centre[2]-32.7)<0.01
            elif n==8:      # D107 rev B core X -22..12, Y -46..-21
                assert max(abs(a-b) for a,b in zip((bb[0],bb[1],bb[3],bb[4]),(-22,-46,12,-21)))<0.01
            elif n==12:     # head-local X -25.0 component face, Y -44..-14, Z 8..51.5
                assert abs(bb[0]-(-25.0+head_origin[0]))<0.01 and abs(bb[1]-(-44+head_origin[1]))<0.01
                assert abs(bb[2]-(8+head_origin[2]))<0.01 and abs(bb[5]-(51.5+head_origin[2]))<0.01
            if n==17:
                target=(41,15,47,24) if instance=="BM" else (39.3,-24,48.8,-14)
                assert max(abs(a-b) for a,b in zip((bb[0],bb[1],bb[3],bb[4]),target))<0.01
                assert abs(bb[2]-54.2)<0.01
            boards.append((n,instance,board))
            records.append(dict(board=n,instance=instance,components=len(board.children)-1,dnp_omitted=sorted(P.dnp_refs(n)),core_bbox=bbox(cores[0]),transform_bbox_error_mm=err))
    assert len(boards)==8  # seven designs; PCB-17 has two cards
    # All completed boards against each other, not against their old envelopes.
    pairs=[];collisions=[]
    for i,(n,inst,a) in enumerate(boards):
        for m,jst,b in boards[i+1:]:
            if gap(bbox(a),bbox(b))>3:continue
            best=(float('inf'),None,None)
            for ca in a.children:
                for cb in b.children:
                    if gap(bbox(ca),bbox(cb))>min(best[0],3):continue
                    d=ca.distance(cb)
                    if d<best[0]:best=(d,ca.label,cb.label)
                    if d<1e-6:
                        v=intersection_volume(ca,cb)
                        if v>1e-5:collisions.append(dict(a=ca.label,b=cb.label,volume_mm3=v))
            if best[0]<3:pairs.append(dict(a=f"PCB{n:02d}/{inst}",b=f"PCB{m:02d}/{jst}",gap_mm=best[0],parts=best[1:]))
    # Compare the installed component geometry with the surrounding robot.
    # Own retained fixing/plug hardware is checked by the existing per-board
    # fit scripts; reservations are envelopes, not physical interference.
    obstacles=[]
    for path,shape in walk(robot):
        if any('_KICAD_REV' in label for label in path):continue
        if any(token in '/'.join(path).upper() for token in ('RESERVE','KEEP_OUT','KEEPOUT','OVERLAY','PHYSICS','HARNESS','ENVELOPE')):continue
        if path[-1].startswith('M12_CH103_') and 'LITTELFUSE' in path[-1]:continue  # visual placeholders replaced by PCB-17
        obstacles.append((path,shape,bbox(shape)))
    static=[];contacts=[];vendor_faces={}
    for n,inst,board in boards:
        print(f'Checking PCB-{n:02d}/{inst} static interferences...',flush=True)
        board_box=bbox(board)
        nearby=[(path,o,bb) for path,o,bb in obstacles if P.GROUPS[n] not in path and gap(board_box,bb)<0.3]
        for part in board.children:
            pb=bbox(part)
            for path,o,ob in nearby:
                if gap(pb,ob)>=0.3:continue
                # D-092: PCB-09's socket mates the Pi header by design; check_pcb09_fit.py measures the stack.
                if n==9 and part.label.endswith('__J1') and 'C0_RASPBERRY_PI5_EXACT_STEP' in path:continue
                # A component outside every vendor face bound cannot touch
                # that vendor. This conservative broad phase avoids running
                # whole-Pi distance/Boolean work for THT tails in empty space.
                if any(v in path for v in ('C0_RASPBERRY_PI5_EXACT_STEP','PI5_ACTIVE_COOLER_STEP')):
                    key='/'.join(path)
                    if key not in vendor_faces:vendor_faces[key]=C.face_boxes(o)
                    if not any(gap(pb,fb)<.3 for fb in vendor_faces[key]):continue
                # Static acceptance is intersection volume. A full distance
                # search against the entire frame/Pi is unnecessary and very
                # expensive; separated bounds already prove no intersection.
                bg=gap(pb,ob)
                contacts.append(dict(part=part.label,obstacle='/'.join(path),bbox_gap_lower_bound_mm=bg))
                if bg<=0:
                    v=intersection_volume(part,o)
                    if v>1e-5:static.append(dict(part=part.label,obstacle='/'.join(path),volume_mm3=v))
    return dict(d107_export=dict(obsolete_labels=obsolete,individual_W47_wires=12,head_retaining_tie_bbox=tb),
                installed_boards=records,board_count=len(boards),cross_board_neighbours=pairs,cross_board_collisions=collisions,static_interferences=static,static_bbox_neighbours=contacts,
                sources={str(n):dict(path=str(P.source_path(n)),sha256=hashlib.sha256(P.source_path(n).read_bytes()).hexdigest()) for n in P.BOARDS},
                scope="replacement count, core transforms, duplicate placeholder removal and exact static cross-board/robot intersection volume; static bbox neighbours are conservative candidates, not measured clearances; own fixing/plug contacts and the PCB09 socket on the Pi header excluded; bought modules are obstacles; per-board installation sweeps are separate")


def main():
    spec=importlib.util.spec_from_file_location('makad_pcb_integration',HERE/'makad-v1.step.py')
    m=importlib.util.module_from_spec(spec);sys.modules[spec.name]=m;spec.loader.exec_module(m)
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--from-step',type=Path,help='Check the actual rebuilt inspection STEP')
    args=parser.parse_args()
    if args.from_step:
        input_hash=hashlib.sha256(args.from_step.read_bytes()).hexdigest()
        print('Reading rebuilt final STEP...',flush=True)
        robot=P.import_step(str(args.from_step.resolve()))
    else:
        print('Building current final assembly...',flush=True)
        robot=m.build_robot()
    print('Checking eight installed card/board instances...',flush=True)
    result=check(robot,m._body,m.HEAD_ORIGIN_IN_CHASSIS)
    if args.from_step:
        assert hashlib.sha256(args.from_step.read_bytes()).hexdigest()==input_hash,'STEP changed while checking; rerun after export completes'
        result['checked_step']=dict(path=str(args.from_step),sha256=input_hash)
    result['result']='PASS' if not result['cross_board_collisions'] and not result['static_interferences'] else 'FAIL'
    (HERE/'pcb-integration-report.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2),flush=True)
    return 0 if result['result']=='PASS' else 1


if __name__=='__main__':raise SystemExit(main())

"""D-107/D-157: neck shelf, neck plugs, camera receiver, clamps and bore passage.

Actual edited body/chassis solids; vendor Pi is surveyed face by face rather
than replaced by a single obstructing bounding envelope.
"""
from pathlib import Path
from build123d import Axis, Compound, Location, Wire
import module_checks as C
import d107_umbilical as U
import d157_no_custom_boards as D157
from module_checks import face_boxes


def main():
    entry,tree,leaves=C.droid_tree()   # this check installs rev B itself
    report=C.Report('check_d107_body')
    import head_harness as H
    moving=entry._apply_droid_cuts(Compound(children=entry._body.yaw_drive_moving_parts()),strict=False)
    moving_leaves=[C.Leaf(p,C.place(n,l),False) for p,n,l in C._leaves(moving)]
    leaves+=moving_leaves
    pi=C.find(leaves,'C0_RASPBERRY_PI5_EXACT_STEP')
    faces=face_boxes(pi.shape)
    own_all=('D157_NECK_','D157_YAW_','C0_RASPBERRY_PI5_EXACT_STEP','D107_PCB08_')
    neck=[lf for lf in leaves if lf.label.startswith(('D157_NECK_','D157_YAW_'))]
    own=('D157_NECK_','D157_YAW_','C0_RASPBERRY_PI5_EXACT_STEP')
    for lf in neck:
        collisions=C.clashes(lf.shape,leaves,skip=own);face_hits=[b for b in faces if C._hit(lf.box,b)]
        report.check(lf.label+'_clear',not collisions and not face_hits,clashes=collisions,pi_face_bbox_hits=len(face_hits),bounds=lf.box)
    card=C.find(leaves,'D157_NECK_SHELF_PLASTIC_CARD')
    parked=max(C.common(card.shape,lf.shape) for lf in neck if lf is not card)
    report.check('neck_plugs_rest_on_the_card',parked<1e-3 and all(lf.box[2]-card.box[5]<=(1.5 if 'YAW' in lf.label else .4) for lf in neck if lf is not card),
                 overlap_mm3=parked,note='tied down through the cradle, E')
    # Body and receiver mounts must join the existing single frame.
    frame=C.find(leaves,'BODY_FRAME_MAIN_PRINT').shape
    report.check('frame_with_mounts_is_one_valid_solid',frame.is_valid and len(frame.solids())==1,
                 solids=len(frame.solids()),valid=bool(frame.is_valid),pieces=[(C.volume(s),C._box(s)) for s in frame.solids()])
    for label,shape in [('BODY_CAMERA_MOUNT',U.body_camera_mount()),('BODY_CLAMP',U.body_clamp()),('NECK_SHELF',U.neck_shelf())]:
        collisions=C.clashes(shape,leaves,skip=('BODY_FRAME_MAIN_PRINT','D107_PCB08_KEEPER_M2X4','C0_RASPBERRY_PI5_EXACT_STEP'))
        pi_hits=[i for i,b in enumerate(faces) if C._hit(C._box(shape),b) and C.common(shape,C.bbox_shape(b))>1e-4]
        report.check(label+'_external_clearance',not collisions and not pi_hits,clashes=collisions,pi_face_hits=pi_hits)
    for label,shape in {**U.camera_parts(U.BODY_BOARD),'RETAINING_TIE':U.camera_tie(U.BODY_BOARD)}.items():
        collisions=C.clashes(shape,leaves,skip=('D107_B0091_BODY_','C0_RASPBERRY_PI5_EXACT_STEP'))
        ph=[b for b in faces if C._hit(C._box(shape),b)]
        report.check('B0091_BODY_'+label+'_clear',not collisions and not ph,clashes=collisions,pi_face_hits=len(ph))
    # The main axial passage remains clear after removing the stator. The
    # bushing and liner are intentional passage walls, not obstacles.
    bore=U.zc(9.,120.,156.,16.)
    collisions=C.clashes(bore,leaves,skip=('D107_ROTOR_SMOOTH_LINER','D107_DISC_BORE_BUSHING'))
    report.check('diameter18_axial_passage',not collisions,clashes=collisions)
    centre=Wire.make_polygon(U.body_path(),close=False)
    tube=U.tube(U.body_path(),U.RADIUS)
    collisions=C.clashes(tube,leaves,skip=('D107_ROTOR_SMOOTH_LINER','D107_DISC_BORE_BUSHING','D107_B0091_BODY_',
                                         'BODY_FRAME_MAIN_PRINT','C0_RASPBERRY_PI5_EXACT_STEP'))
    # Face boxes are conservative local Pi bounds, including pins and ports.
    pi_hits=[b for b in faces if C._hit(C._box(tube),b) and C.common(tube,C.bbox_shape(b))>1e-4]
    report.check('body_run_clear',not collisions and not pi_hits,clashes=collisions,pi_face_hits=len(pi_hits))
    gap=C.distance(centre,frame)-U.RADIUS
    report.check('body_bundle_clear_of_own_mounts',gap>=.2,minimum_mm=gap)
    # Use centreline distance, not an overlapping Compound cable Boolean.
    # The latter can omit parts of a nested or self-overlapping cable shell.
    wire_min=[]
    for name,pts,radius,colour in H.body_wire_paths():
        path=Wire.make_polygon(pts,close=False);near=(999.,None)
        own='D157_NECK_DISPLAY' if 'DISPLAY' in name else 'D157_NECK_SERVO'
        for lf in leaves:
            if not C.is_part(lf.path) or lf.vendor:continue
            if own in lf.label:continue
            if not C._hit(C._box(path),lf.box,radius+2):continue
            d=C.distance(path,lf.solid)-radius
            if d<near[0]:near=(d,lf.label)
        wire_min.append((name,near))
    report.check('individual_body_wires_clear',all(v[0]>=.1 for n,v in wire_min),minima=wire_min)
    # D-158: the flat camera link between the two adapter boards: body run, folded surplus, up the bore.
    origin=entry.HEAD_ORIGIN_IN_CHASSIS
    near={}
    for name,sh in U.ribbon_solids(origin)[:2]:
        skip=('D107_B0091_BODY_HDMI_RIBBON_PLUG','D107_ROTOR_SMOOTH_LINER','D107_DISC_BORE_BUSHING')
        gap,lab=C.min_gap(sh,[lf for lf in leaves if not lf.vendor and C.is_part(lf.path)],skip=skip)
        ph=[b for b in faces if C._hit(C._box(sh),b)]
        near[name]=(gap,lab,len(ph))
    side=(9.**2-(U.RIBBON['width']/2)**2)**.5
    report.check('camera_ribbon_body_run_clear',all(v[0]>=.8 and not v[2] for v in near.values()),nearest=near)
    report.check('camera_ribbon_passes_the_18mm_bore',side>=3.5,half_width_mm=U.RIBBON['width']/2,room_beside_centre_mm=side,
                 note='only the ribbon and seven wires pass; both small HDMI plugs go on afterwards')
    ribbons=H.body_ffc()
    report.check('body_camera_ribbon_continuous_valid',len(ribbons)==1 and ribbons[0].is_valid and len(ribbons[0].solids())==1,
                 pieces=len(ribbons),solids=len(ribbons[0].solids()),valid=bool(ribbons[0].is_valid),
                 note='mitered thin envelope and tapered15-to22 end; received fold and contact orientation remain U')
    ribbon_hits=[]
    for i,sh in enumerate(ribbons):
        hit=C.clashes(sh,leaves,skip=('C0_RASPBERRY_PI5_EXACT_STEP','PI5_ACTIVE_COOLER_STEP','D107_B0091_BODY_CSI15_SOCKET_E'))
        # Pi surfaces lie below the ribbon including its actual CSI mouth;
        # the cooler's bounding box crosses the CSI corridor, so test real BREP.
        # One continuous ribbon spans the receiver and Pi, so its overall
        # bounding box contains unrelated Pi faces. Test the actual Pi BRep.
        pf=[b for b in faces if C._hit(C._box(sh),b)]
        pi_overlap=C.common(sh,pi.shape) if pf else 0.
        cooler=C.find(leaves,'PI5_ACTIVE_COOLER_STEP')
        cv=C.common(sh,cooler.shape) if C._hit(C._box(sh),cooler.box) else 0
        if hit or pi_overlap>1e-4 or cv>1e-4:ribbon_hits.append((i,hit,len(pf),cv,pi_overlap))
    report.check('body_static_camera_ribbon_clear',not ribbon_hits,clashes=ribbon_hits,
                 pi_csi_mouth_mm=[37.4,-24.72,99.55],note='mouth from imported Pi STEP; received FFC latch/contact dress remains U')
    pull={}
    for lf in neck:
        if 'HALF' not in lf.label:continue
        sign=1 if 'HEAD_HALF' in lf.label else -1
        hits=[(d,h) for d in range(1,13) if (h:=C.clashes(lf.shape.moved(Location((sign*d,0,0))),leaves,skip=own_all))]
        pull.setdefault('SERVO' if 'SERVO' in lf.label else 'DISPLAY',[]).append((lf.label,hits[:2]))
    report.check('neck_plugs_pull_apart_12mm',all(any(not h for _,h in v) for v in pull.values()),halves=pull,
                 note='one half of each slides 12 mm clear; shell removed, ties cut')
    report.check('assumed_plug_sections_only',max((9.8**2+6**2)**.5,(12.2**2+6.5**2)**.5)<18,
                 servo_plug_diagonal_mm=(9.8**2+6**2)**.5,display_plug_diagonal_mm=(12.2**2+6.5**2)**.5,
                 clear_bore_mm=18,physical_passage_qualified=False,note='envelope arithmetic; measure the received neck plugs')
    labels=[lf.label for lf in leaves]
    old=[n for n in labels if n.startswith(('YAW_FFC_CASSETTE_STATOR','PCB14_JOINER_','YAW_CASSETTE_M2X6_POST_SCREW_'))]
    report.check('cassette_and_joiners_absent',not old,obsolete=old)
    report.finish()


if __name__=='__main__':main()

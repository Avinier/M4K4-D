"""D-107 geometry gates against actual final-owned edits, not study summaries.

Legacy runtime; run from the repository root with MAKAD_RELIEF_SERIAL=1.
This is geometric evidence only. Camera function, conductor fatigue, received
plug dimensions and unmodelled connector dress stay physical release holds.
"""
import json
import math
from pathlib import Path
import numpy as np
from build123d import Location, Wire
import module_checks as C
import d107_umbilical as U
from study_umbilical_span import Head, bend_radius

HERE=Path(__file__).resolve().parent


def line(points):
    return Wire.make_polygon([tuple(p) for p in points],close=False)


def trim_end(points,length):
    p=np.asarray(points,float).tolist()
    while length>0 and len(p)>1:
        a,b=np.asarray(p[-2]),np.asarray(p[-1]);d=np.linalg.norm(b-a)
        if d<=length:p.pop();length-=d
        else:p[-1]=(b-length*(b-a)/d).tolist();length=0
    return p


def nearby_distance(points,parts,radius):
    path=line(points);b=C._box(path);best=(999.,None)
    for name,shape in parts.items():
        if not C._hit(b,C._box(shape),radius+4.): continue
        gap=C.distance(path,shape)-radius
        if gap<best[0]: best=(gap,name)
    return best


def main():
    entry=C.load_entry()
    import layout_model as m
    parts=m.build_parts(catalog=False)
    C.log('head parts built')
    report=C.Report('check_d107_neck')
    import re
    physical={n:d['shape'] for n,d in parts.items() if d['kind']=='physical' and not any(re.fullmatch(p,n) for p in entry.DROID_REMOVES)}
    frames={n:d['frame'] for n,d in parts.items()}
    skin='main_octagonal_skin_lower'
    cut=U.opening()
    cut_hits=[(n,round(C.common(cut,s),4)) for n,s in physical.items()
              if C._hit(C._box(cut),C._box(s)) and C.common(cut,s)>1e-4]
    report.check('opening_cuts_lower_skin_only',len(cut_hits)==1 and cut_hits[0][0]==skin,hits=cut_hits)
    opened=physical[skin]-cut
    edited=opened+U.collar()
    upper=physical['main_octagonal_skin']+U.head_camera_mount()
    report.check('lower_skin_and_collar_fused',edited.is_valid and len(edited.solids())==1,
                 solids=len(edited.solids()),valid=bool(edited.is_valid),volume_delta_mm3=C.volume(edited)-C.volume(physical[skin]))
    report.check('head_camera_mount_fused_to_roof',upper.is_valid and len(upper.solids())==1,
                 solids=len(upper.solids()),valid=bool(upper.is_valid))
    # The collar is an intentional cable contact. The opening edge itself is
    # checked with the cut skin, including the whole cable and both endpoints.
    physical[skin]=opened
    physical['main_octagonal_skin']=upper
    for n in ('C2_removable_open_rear_tray','C2_tray_M2_-39','C2_tray_M2_-19'):
        physical.pop(n,None)
    data=U.route_data()
    head=Head(dict(origin=np.asarray(entry.HEAD_ORIGIN_IN_CHASSIS),
                   pitch_axis=np.array([m.PITCH_AXIS.position.X,0,m.PITCH_AXIS.position.Z]),
                   roll_axis=np.array([0,m.ROLL_AXIS.position.Y,m.ROLL_AXIS.position.Z]),
                   yaw_axis_x=np.array([m.YAW_AXIS.position.X])))
    pools={f:{n:s for n,s in physical.items() if frames[n]==f} for f in ('Y','P','R')}
    minima={f:(999.,None,None) for f in pools}
    opening_min=(999.,None)
    for row in data['routes']:
        q,r=row['pitch'],row['roll'];points=np.asarray(row['points'])
        for f,pool in pools.items():
            local=head.to_frame(points,f,0,q,r)
            gap,name=nearby_distance(local,pool,U.RADIUS)
            if gap<minima[f][0]: minima[f]=(round(gap,4),name,(q,r))
        local=head.to_frame(points,'R',0,q,r)
        gap=C.distance(line(local),opened)-U.RADIUS
        if gap<opening_min[0]: opening_min=(round(gap,4),(q,r))
    # D-158: the camera ribbon's own span, as a rod of half its width; it may lie on the relief wall it is tied to.
    ribbon={f:(999.,None,None) for f in pools}
    for row in U.route_data(True)['routes']:
        q,r=row['pitch'],row['roll']
        for f,pool in pools.items():
            gap,name=nearby_distance(head.to_frame(np.asarray(row['points']),f,0,q,r),pool,U.RIBBON_RADIUS)
            if gap<ribbon[f][0]: ribbon[f]=(round(gap,4),name,(q,r))
    report.check('camera_ribbon_clear_over_45_poses',all(v[0]>=.8 for v in ribbon.values()),minima=ribbon,radius_mm=U.RIBBON_RADIUS,
                 note='half-width rod, worst way round at every point; the ribbon edge and its twist need the desk test')
    report.check('neck_clear_of_head_over_45_poses',all(v[0]>=3 for v in minima.values()),
                 minima=minima,poses=len(data['routes']),radius_mm=U.RADIUS,
                 note='exact OCC distance from every piecewise-linear centreline segment minus bundle radius; yaw symmetry about the bore')
    report.check('opening_edge_margin',opening_min[0]>=2.,minimum_mm=opening_min,opening=U.OPENING)
    chord=max(row['chord'] for row in data['rows'])
    report.check('free_length_slack',U.FREE_LENGTH>=1.1*chord,free_mm=U.FREE_LENGTH,
                 longest_span_mm=chord,margin_pct=100*(U.FREE_LENGTH/chord-1),
                 bend_radius_min_mm=min(bend_radius(np.asarray(r['points'])) for r in data['routes']),
                 twist_deg_per_mm=61/U.FREE_LENGTH,
                 solver_residual=data['summary']['resid_max'],note='solver force/torque are estimates, not an equilibrium certificate')
    restored=('pitch_trunnion_D6x12_pin','pitch_trunnion_bearing_MR106ZZ','pitch_trunnion_retainer')
    # D-121 (2026-11-20) replaced the retainer's two M2 x 4 button heads with inserted M2 x 3 pan heads;
    # either the source screws or their D-121 replacements must be in the droid.
    screws={deg:(f'pitch_trunnion_retainer_M2x4_{deg}' in physical
                 or any(getattr(sh,'label','')==f'D121_TRUNNION_RETAINER_M2X3_PAN_{deg}' for _,sh in entry.DROID_INSERTS))
            for deg in ('240','300')}
    report.check('d051_pivot_restored',all(n in physical for n in restored) and all(screws.values()),
                 labels=list(restored),retainer_screws=screws,
                 leg_channel_edits=any(p=='yaw_yoke_leg_-55' for p,_ in entry.DROID_CUTS+entry.DROID_ADDS))
    # Camera and collar motion against the other frames (own seating is excluded).
    additions={**{f'B0091_{n}':s for n,s in U.camera_parts(U.HEAD_BOARD).items()},
               'B0091_RETAINING_TIE':U.camera_tie(U.HEAD_BOARD,True),
               'COLLAR':U.collar(),'NECK_TIE':U.neck_tie(),'NECK_FOAM':U.neck_foam()}
    closest=(999.,None,None);hits=[]
    for row in data['routes']:
        q,r=row['pitch'],row['roll']
        for name,shape in additions.items():
            posed=shape.rotate(m.ROLL_AXIS,r).rotate(m.PITCH_AXIS,q)
            for f in ('P','Y'):
                for other,obstacle in pools[f].items():
                    target=obstacle.rotate(m.PITCH_AXIS,q) if f=='P' else obstacle
                    if not C._hit(C._box(posed),C._box(target),4.): continue
                    gap=C.distance(posed,target)
                    if gap<closest[0]: closest=(round(gap,4),f'{name}/{other}',(q,r))
                    if gap<.2: hits.append((name,other,q,r,round(C.common(posed,target),4)))
    report.check('camera_and_clamp_clear_of_pitch_and_yaw',not hits,minimum_mm=closest,clashes=hits[:30])
    # The tie goes on by hand from below: ribbon and wires side by side inside it, both slots open through the wall.
    x0,x1=U.TIE_SLOTS[0][1],U.TIE_SLOTS[1][0];w=U.RIBBON['width']
    lie=dict(ribbon=(U.RIBBON_CLAMP[0]-w/2,U.RIBBON_CLAMP[0]+w/2),wires=(U.CLAMP[0]-3.7,U.CLAMP[0]+3.7))   # 2 x 1.5 + 2 x 1.0 + 3 x 0.8
    fits=lie['ribbon'][0]>=x0+.3 and lie['ribbon'][1]<=lie['wires'][0]-.3 and lie['wires'][1]<=x1-.3
    blocked=C.common(U.neck_tie(),U.collar())
    tie_hits=[n for n,s in pools['R'].items() if C._hit(C._box(U.neck_tie()),C._box(s)) and C.common(U.neck_tie(),s)>1e-4]
    report.check('neck_tie_holds_ribbon_and_wires',fits and blocked<1e-4 and not tie_hits,between_slots=(x0,x1),lie=lie,
                 tie_in_wall_mm3=blocked,clashes=tie_hits,note='snug, not tight: the foam gives, the ribbon must not crease')
    # D-157: no head controller (its placeholder is in DROID_REMOVES).
    # Internal fan-outs: static in R, the servo lead in P, and a fixed
    # 30 mm loose loop between the two frames. Mating contact at the servo
    # port is excluded only over the last 3 mm of that lead.
    import head_harness as H
    for n,sh in U.camera_parts(U.HEAD_BOARD).items(): pools['R']['B0091_'+n]=sh
    pools['R']['B0091_RETAINING_TIE']=U.camera_tie(U.HEAD_BOARD,True)
    pools['R']['CLAMP_COLLAR']=U.collar()
    paths=H.lead_paths()
    static=[]
    for name,points in paths.items():
        radius=H.LEAD_RADIUS.get(name,1.5)
        near=(999.,None,None)
        for row in data['routes']:
            q,roll=row['pitch'],row['roll']
            world=head.to_world(points,'R',0,q,roll)
            for f,pool in pools.items():
                local=head.to_frame(world,f,0,q,roll)
                own={'DISPLAY_DATA':'display_module_1to1_envelope'}.get(name)
                gap,other=nearby_distance(local,{n:s for n,s in pool.items() if n!=own},radius)
                if f=='R' and own:
                    # Exclude only the final 2.5 mm seated in its own connector.
                    trimmed=trim_end(local,2.5)
                    own_gap=C.distance(line(trimmed),pool[own])-radius
                    if own_gap<gap:gap,other=own_gap,own
                if gap<near[0]:near=(round(gap,4),other,(q,roll))
        static.append((name,near))
    # D-158: the head's ribbon run, fixed in the roll frame, against all three frames over the grid.
    run=U.strip(U.RIBBON_HEAD[1:],[(1,0,0)]*(len(U.RIBBON_HEAD)-2));near={f:(9.,None,None) for f in pools}
    for row in data['routes']:
        q,roll=row['pitch'],row['roll']
        for f,pool in pools.items():
            if f=='R' and (q or roll):continue
            posed=run if f=='R' else run.rotate(m.ROLL_AXIS,roll) if f=='P' else run.rotate(m.ROLL_AXIS,roll).rotate(m.PITCH_AXIS,q)
            for n,s in pool.items():
                if n in ('B0091_HDMI_RIBBON_PLUG_E','CLAMP_COLLAR') or not C._hit(C._box(posed),C._box(s),3.):continue
                gap=0. if C.piece_common(posed,s)>1e-4 else C.distance(posed,s)
                if gap<near[f][0]:near[f]=(round(gap,3),n,(q,roll))
    end=C.distance(run,U.camera_parts(U.HEAD_BOARD)['HDMI_RIBBON_PLUG_E'])
    report.check('head_ribbon_run_clear_and_reaches_its_plug',all(v[0]>=.8 for v in near.values()) and end<.2,nearest=near,gap_to_plug_mm=end)
    report.check('internal_roll_frame_leads_clear',all(x[1][0]>=.2 for x in static),minima=static)
    ffc_hits=[]
    for i,sh in enumerate(H.head_ffc()):
        for row in data['routes']:
            q,roll=row['pitch'],row['roll']
            posed=sh.rotate(m.ROLL_AXIS,roll).rotate(m.PITCH_AXIS,q)
            for f,pool in pools.items():
                if f=='R' and (q!=0 or roll!=0):continue
                for n,s in pool.items():
                    if i==0 and n=='B0091_CSI15_SOCKET_E':continue
                    target=s.rotate(m.ROLL_AXIS,roll).rotate(m.PITCH_AXIS,q) if f=='R' else (s.rotate(m.PITCH_AXIS,q) if f=='P' else s)
                    if C._hit(C._box(posed),C._box(target)) and C.common(posed,target)>1e-4:ffc_hits.append((i,n,q,roll))
    report.check('head_static_camera_ribbon_clear',not ffc_hits,clashes=ffc_hits[:30],poses=len(data['routes']))
    servo_min=(999.,None,None);loop_min=(999.,None,None);loop_radius=999.
    for row in data['routes']:
        q,roll=row['pitch'],row['roll']
        loop=H.servo_loop(roll,(0,m.ROLL_AXIS.position.Y,m.ROLL_AXIS.position.Z))
        loop_radius=min(loop_radius,bend_radius(loop))
        for f,pool in pools.items():
            world=head.to_world(loop,'P',0,q,roll)
            local=head.to_frame(world,f,0,q,roll)
            gap,other=nearby_distance(local,pool,1.5)
            if gap<loop_min[0]:loop_min=(round(gap,4),other,(q,roll))
            p=np.asarray(H.SERVO_P_PATH,float).copy()
            end=p[-1];direction=(end-p[-2])/np.linalg.norm(end-p[-2]);p[-1]=end-3*direction
            world=head.to_world(p,'P',0,q,roll);local=head.to_frame(world,f,0,q,roll)
            gap,other=nearby_distance(local,pool,1.5)
            if gap<servo_min[0]:servo_min=(round(gap,4),other,(q,roll))
    report.check('servo_roll_crossing_and_pitch_lead_clear',servo_min[0]>=.2 and loop_min[0]>=.2,
                 pitch_lead=servo_min,roll_loop=loop_min,loop_length_mm=H.SERVO_LOOP_LENGTH,loop_min_bend_radius_mm=loop_radius)
    report.finish()


if __name__=='__main__': main()

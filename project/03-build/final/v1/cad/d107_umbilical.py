"""D-107 centre umbilical: final-assembly-owned geometry, mm. D-158: the camera link is a flat ribbon.

Waveshare DIY HDMI parts: a small HDMI plug at each adapter board and a loose 500 x 10.7 x 0.5 mm shielded
ribbon between them. Only the ribbon and seven wires pass the 18 mm neck; nothing is stripped or crimped.
UNPROVEN until the desk test (04-hand-wired sec 5): no neck part prints before it passes.

Camera and mating-plug bodies are documented envelopes, not vendor solids.
The replaceable wire route is a checked-in solver candidate; the geometry
check independently measures it against the edited head and body.
"""
import json
from pathlib import Path
from build123d import Box, Compound, Cone, Cylinder, Location, Plane, Solid, Sphere, Vector

HERE = Path(__file__).resolve().parent
WALL_Y,WALL_TOP,FOAM = (0.,2.4),7.4,1.                     # strain-relief wall across the head opening
TIE_SLOTS,TIE_SLOT_Z = ((-65.2,-63.6),(-42.0,-40.4)),(3.4,6.2)
CLAMP = (-46.5,-1.75,6.)                                    # the seven wires, flat, on the wall's foam
RIBBON_CLAMP = (-57.5,-1.25,6.)                             # the ribbon beside them
RIBBON = dict(width=10.7,t=.5,length=500.,plug=(18.,17.6,4.5))   # Waveshare; plug 29.5 long, about 11.9 of it inside the socket
RIBBON_RADIUS = 5.4                                         # half its width: the ribbon turns with the head
OPENING = (-65.3, -31.3, -15.8, 14.4)  # initial oblique-passage allowance
RADIUS, FREE_LENGTH = 3.5, 95.
YAW_X = -42.41874076877715
HEAD_BOARD = (-65., 4., 70.8)                               # D-158: HDMI end toward -Y, above the ribbon; both servo leads pass 0.8-1.0 clear of it
BODY_BOARD = (53., -30., 113.)
BOARD_SIZE = (25.2, 27.83, 1.6)
HEAD_TIE_Y = HEAD_BOARD[1]+BOARD_SIZE[1]/2-6.915


def block(x0,x1,y0,y1,z0,z1):
    return Box(x1-x0,y1-y0,z1-z0).moved(Location(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2)))


def zc(r,z0,z1,x=0.,y=0.):
    return Cylinder(r,z1-z0).moved(Location((x,y,(z0+z1)/2)))


def tube(points,radius):
    """Connected, closed cable-envelope solids with rounded sample joints."""
    pieces=[]
    for a,b in zip(points,points[1:]):
        a,b=Vector(*a),Vector(*b);v=b-a
        if v.length>1e-7:
            pieces.append(Solid.make_cylinder(radius,v.length,Plane(origin=a,z_dir=v)))
    pieces.extend(Sphere(radius).moved(Location(tuple(p))) for p in points[1:-1])
    return Compound(children=pieces)


def route_data(ribbon=False):
    return json.loads((HERE/('d158-ribbon-routes.json' if ribbon else 'd107-routes.json')).read_text())


def strip(points,axes,width=None,t=None):
    """Flat ribbon along a polyline: one thin box per leg, its width along the given axis (made square to the leg)."""
    width,t=width or RIBBON['width'],t or RIBBON['t'];out=[]
    for a,b,ax in zip(points,points[1:],axes):
        a,b=Vector(*a),Vector(*b);v=b-a
        if v.length<1e-6:continue
        along=v.normalized();w=Vector(*ax);w=(w-along*w.dot(along)).normalized()
        out.append(Box(v.length,width,t).moved(Plane(origin=(a+b)*.5,x_dir=along,z_dir=along.cross(w)).location))
    return Compound(children=out)


# Ribbon runs, width along X unless a leg says otherwise. World mm in the body, head-local in the head.
RIBBON_BODY=[((53.,1.6,119.5),(53.,17.3,119.),'x'),((58.3,12.,117.6),(10.7,12.,117.6),'y'),((16.,17.3,118.1),(16.,6.,118.1),'x'),
             ((16.,6.,118.1),(16.,3.,120.6),'x'),((16.,3.,120.6),(16.,2.,126.),'x'),((16.,2.,126.),(16.,1.,152.),'x')]
RIBBON_SURPLUS=(47.,73.,6.65,17.35,119.4,123.9)             # the spare length, fan-folded, foam-taped up under the frame's front rail (Z 126)
RIBBON_HEAD=[(-57.5,-1.25,1.),(-57.5,-1.25,8.),(-57.5,-4.,10.5),(-57.5,-22.,10.5),(-57.5,-26.5,15.),(-57.8,-27.,20.),
             (-65.,-31.,74.3),(-65.,-27.6,77.3)]


def ribbon_solids(origin):
    """[(name, world shape)]: body run, folded surplus, neutral neck span, head run."""
    ax=dict(x=(1,0,0),y=(0,1,0))
    body=Compound(children=[s for a,b,w in RIBBON_BODY for s in strip([a,b],[ax[w]]).children])
    row=next(r for r in route_data(True)['routes'] if r['pitch']==0 and r['roll']==0)['points']
    pts=[row[k] for k in range(0,len(row),4)]
    if pts[-1]!=row[-1]:pts.append(row[-1])
    head=strip(RIBBON_HEAD,[ax['x']]*(len(RIBBON_HEAD)-1)).moved(Location(tuple(origin)))
    return [('BODY_RUN',body),('SURPLUS_FAN_FOLDED_E',block(*RIBBON_SURPLUS)),('NECK_NEUTRAL',strip(pts,[ax['x']]*(len(pts)-1))),('HEAD_RUN',head)]


def ribbon_length():
    import math
    legs=[math.dist(a,b) for a,b,_ in RIBBON_BODY]
    # legs 1 to 3 are drawn past their folds by half a width at each fold
    body=sum(legs)-4*(RIBBON['width']/2-.05)
    head=sum(math.dist(a,b) for a,b in zip(RIBBON_HEAD[1:],RIBBON_HEAD[2:]))+abs(RIBBON_HEAD[1][2]-RIBBON_CLAMP[2])
    return dict(body=body,neck=FREE_LENGTH,head=head,total=body+FREE_LENGTH+head)


def neutral_points(origin):
    row=next(r for r in route_data()['routes'] if r['pitch']==0 and r['roll']==0)
    return [tuple(p[k]-origin[k] for k in range(3)) for p in row['points']]


def opening():
    return block(*OPENING,-1.,4.)


def xc(r,x0,x1,y,z):
    return Solid.make_cylinder(r,x1-x0,Plane(origin=(x0,y,z),z_dir=(1,0,0)))


def collar():
    """Ring round the opening and one wall across it. The ribbon and the seven wires lie side by side on the wall's
    -Y face on 1 mm foam; one 2.5 mm cable tie through the two slots holds both (D-158: no jaw, screws or inserts)."""
    x0,x1,y0,y1=OPENING
    ring=block(x0-2,x1+2,y0-2,y1+2,.6,3.)-block(x0,x1,y0,y1,-1,4)
    wall=block(x0-2,x1+2,*WALL_Y,.6,WALL_TOP)
    for a,b in TIE_SLOTS:wall-=block(a,b,WALL_Y[0]-1,WALL_Y[1]+1,*TIE_SLOT_Z)
    return ring+wall


def neck_tie():
    """The cable tie round the wall, foam, ribbon and wires. Head and nylon compliance are E."""
    a,b=TIE_SLOTS[0][0]+.2,TIE_SLOTS[1][1]-.2;z0,z1=TIE_SLOT_Z[0]+.2,TIE_SLOT_Z[0]+2.7
    y0,y1=WALL_Y[0]-FOAM-1.6,WALL_Y[1]
    return block(a,b,y0-1.,y1+1.,z0,z1)-block(a+1.,b-1.,y0,y1,z0-1,z1+1)


def neck_foam():
    return block(TIE_SLOTS[0][1]+.4,TIE_SLOTS[1][0]-.4,WALL_Y[0]-FOAM,WALL_Y[0],1.,WALL_TOP-.4)


def bushing(origin):
    x=YAW_X;oz=origin[2]
    part=zc(10.4,144.6-oz,155.-oz,x)+zc(12.,155.-oz,156.-oz,x)
    bore=zc(9.,143.-oz,157.-oz,x)
    # Flared entrance and exit, a 1.4 mm throat wall. Final edge finishing
    # and material compliance remain physical assembly checks.
    bore+=Cone(9.,10.3,3.).moved(Location((x,0,154.5-oz)))
    bore+=Cone(10.1,9.,2.).moved(Location((x,0,145.6-oz)))
    return part-bore


def rotor_liner(origin):
    oz=origin[2]
    # The flange seats on the rotor's Z137 upper face. The hub bore above
    # it has R13.15 clearance, so R12.4 gives a positive bearing land while
    # preserving0.75mm radial clearance to the hub. Remove the disc bushing
    # first and lift the liner upward; it cannot fall through the R11 rotor.
    outer=zc(10.8,120.-oz,144.6-oz,YAW_X)+zc(12.4,137.-oz,138.-oz,YAW_X)
    return outer-zc(9.,119.-oz,146.-oz,YAW_X)


def camera_parts(centre):
    """B0091 core/jack and the Waveshare straight ribbon plug. The jack faces +Y in the body, -Y in the head."""
    x,y,z=centre;w,l,t=BOARD_SIZE;s=-1 if tuple(centre)==HEAD_BOARD else 1
    pw,pl,pt=RIBBON['plug']
    span=lambda a,b:sorted((y+s*a,y+s*b))
    return {
        'BOARD':block(x-w/2,x+w/2,y-l/2,y+l/2,z,z+t),
        'HDMI_SOCKET':block(x-7.5,x+7.5,*span(l/2-15.,l/2),z+t,z+12.62),
        'HDMI_RIBBON_PLUG_E':block(x-pw/2,x+pw/2,*span(l/2,l/2+pl),z+6.5-pt/2,z+6.5+pt/2),
        'CSI15_SOCKET_E':block(x-9.,x+9.,*span(-l/2,-l/2+4.),z+t,z+t+2.),
    }


def head_camera_mount():
    x,y,z=HEAD_BOARD;w,l,t=BOARD_SIZE
    # Slide-in edge cradle hangs from the inner roof (84.7 mm). The rear
    # cover provides access to the latch; no unknown board-hole pattern.
    part=None
    for side in (-1,1):
        xx=x+side*(w/2+1.)
        wall=block(xx-1,xx+1,y-l/2-1,y+l/2+1,z-1,85.1)
        lip=block(xx-2,xx+2,y-l/2-1,y+l/2+1,z-1,z)
        part=wall+lip if part is None else part+wall+lip
    # Stop at the camera-socket end (+Y) links both rails; the board slides in from -Y.
    part+=block(x-w/2-2,x+w/2+2,y+l/2+1,y+l/2+2,z-1,z+2)
    return part-block(x-w/2-3,x+w/2+3,HEAD_TIE_Y-1.5,HEAD_TIE_Y+1.5,z+1.5,z+2.3)


def body_camera_mount():
    x,y,z=BODY_BOARD;w,l,t=BOARD_SIZE
    part=block(x-w/2-2,x+w/2+2,y-l/2-2,y+l/2+2,z-1,z)-block(x-w/2+1,x+w/2-1,y-l/2+1,y+l/2-1,z-2,z+1)
    for side in (-1,1):
        xx=x+side*(w/2+1.)
        part+=block(xx-1,xx+1,-26,-18,z-1,134.2)
    return part


def camera_tie(centre,head=False):
    """2.5 mm retaining tie through head rail slots / around body ledge.

    The edge lips support the PCB; this tie prevents forward withdrawal.
    The small ratchet head and actual nylon compliance remain E.
    """
    x,y,z=centre;w=BOARD_SIZE[0];yy=HEAD_TIE_Y if head else -36.
    extra=4. if head else 3.  # head lips project1mm farther than body ledge
    outer=block(x-w/2-extra,x+w/2+extra,yy-1.25,yy+1.25,z-1.5,z+2.1)
    inner=block(x-w/2-extra+.5,x+w/2+extra-.5,yy-1.4,yy+1.4,z-1.,z+1.6)
    return outer-inner


def body_clamp():
    # Open saddle for a wrap-around tie; mounted below the yaw plate.
    base=block(22,34,-22,-12,113.,116.)-block(24,32,-23,-11,114.,119.)
    # The support reaches the stationary plate outside its R28 bore and
    # outside the rotating R27 clamp ring. Posts inside the bore would float.
    base+=block(26,37,-32,-29,111.5,113.5)
    base+=block(26,30,-32,-14,111.5,113.5)
    base+=block(26,30,-18,-14,111.5,116.)
    # Broad side gusset into the PCB08 web; its top is cut back around
    # the complete rotating stop-dog envelope, rather than a thin post.
    brace=block(32.,38.4,-32,-14,111.5,135.2)
    brace-=zc(31.,120.9,146.,16.)
    base+=brace
    return base-block(24,32,-23,-11,114.,121.)


def neck_shelf():
    """The neck shelf, printed 2026-12-14 as PCB-08's edge cradle. D-157: a plastic card sits in the board slot.

    The rear channel captures X and Z; a removable front keeper closes Y.
    A rib hangs from the stationary plate outside both the bore and rotor.
    """
    rail=block(5.6,7.4,-48,-18,110.5,112.)
    # Main hanger9.6×17.5, rather than the former2×2 post. Two deep beams
    # close the cradle load path; the upper tie also reaches the original
    # rear crossrail (X−36..−28,Z126..134). No new PCB holes are assumed.
    rail+=block(28.8,38.4,-46.5,-29.,110.5,135.2)
    # D-119: widen the rear beam to 3.2 x 10 mm around the FFC slot; move it
    # 2.5 mm inward so the populated PCB-10 can approach its uprights.
    rail+=block(-26.,38.4,-46.,-42.8,102.,112.)
    rail+=block(5.6,38.4,-20.8,-18.,109.,117.)
    rail-=block(24,32,-23,-11,114.,121.)
    tie=block(-32.,38.4,-33.,-30.,126.,134.2)-zc(31.,120.9,146.,16.)
    rail+=tie
    rail+=block(-26.,16.,-48,-44.8,110.5,112.)
    rail+=block(-26.,16.,-47.2,-46.3,111.,114.5)
    for x0,x1 in ((-26.,-22.15),(12.15,16.)):
        rail+=block(x0,x1,-47.2,-43.,110.5,114.5)
    for x0,x1 in ((-20.,-16.),(4.,7.4)):
        rail+=block(x0,x1,-47.2,-45.4,113.8,114.5)
    rail+=block(4.5,9.,-20.85,-18,111.,113.8)
    rail-=zc(.8,110.5,114.,6.5,-19.)
    rail-=block(4.4,9.1,-22.,-17.9,113.8,118.)  # keeper remains removable
    rail-=block(37.2,38.5,-37.4,-34.6,111.3,115.3)  # body-camera tie passage
    rail-=block(36.9,37.9,-31.,-18.,108.7,110.)  # Pi CSI tail below front beam
    # PCB-08 review §4.5: underside W17 fillets need clearance at Z112.
    # Preserve the rear beam below Z109.5; open the support ledge locally.
    rail-=block(-10.5,-1.9,-46.2,-42.5,109.5,112.1)
    # USB housing at the PCB-10 insertion pose (2 mm down, 2.5 mm out):
    # X -16.487..-9.137; Y reaches -46.8969. Keep 0.3 mm clearance.
    # Only the overhanging seat/lip is relieved; the shifted beam stays full depth.
    rail-=block(-16.8,-8.8,-48.6,-46.5,101.7,114.8)
    # Camera FFC under the shifted rear beam: 2 mm roof and 6.6 mm
    # lower web remain around this local 1.4 mm high passage.
    rail-=block(31.,38.5,-46.1,-42.65,108.6,110.)
    return rail


def neck_keeper():
    # D-129: +Y face -18 -> -16.6, so the Ø2.2 hole keeps 1.3 mm of wall and the M2 head sits wholly on it.
    return block(4.5,9.,-21.9,-16.6,113.8,115.4)-zc(1.1,113.,116.,6.5,-19.)


def neck_keeper_screw():
    return zc(1.,111.4,115.4,6.5,-19.)+zc(1.9,115.4,116.7,6.5,-19.)


def body_path():
    return [(16.,0.,152.),(16.,0.,116.),(28.,0.,118.),(28.,-16.,118.),(28.,-24.,118.)]


def inserts(entry):
    """(owner-group, world shape) droid entries."""
    paint=entry._tag;origin=entry.HEAD_ORIGIN_IN_CHASSIS;loc=Location(origin)
    out=[('Yaw mount',paint(bushing(origin).moved(loc),'D107_DISC_BORE_BUSHING','\x23536b78')),
         ('Yaw mount',paint(rotor_liner(origin).moved(loc),'D107_ROTOR_SMOOTH_LINER','\x23536b78')),
         ('Shell and covers',paint(neck_foam().moved(loc),'D158_NECK_RELIEF_FOAM','\x23777a79')),
         ('Fasteners',paint(neck_tie().moved(loc),'D158_NECK_RELIEF_CABLE_TIE_E','#383b3e'))]
    out.extend([('BODY_PRIMARY_FRAME',paint(neck_keeper(),'D107_PCB08_REMOVABLE_KEEPER','#536b78')),
                ('BODY_PRIMARY_FRAME',paint(neck_keeper_screw(),'D107_PCB08_KEEPER_M2X4','#777777'))])
    for where,centre,at in (('Camera',HEAD_BOARD,loc),('BODY_PRIMARY_FRAME',BODY_BOARD,Location())):
        for name,shape in camera_parts(centre).items():
            out.append((where,paint(shape.moved(at),f'D107_B0091_{"HEAD" if where=="Camera" else "BODY"}_{name}',
                                    '\x23085536' if name=='BOARD' else '\x236d7378')))
        out.append((where,paint(camera_tie(centre,where=='Camera').moved(at),
                               f'D107_B0091_{"HEAD" if where=="Camera" else "BODY"}_RETAINING_TIE_E','#383b3e')))
    # Swept reserve is populated from all 45 solver candidates, with endpoint
    # mounts intentionally included. It is hidden in the presentation export.
    points=[p for k in (False,True) for r in route_data(k)['routes'] for p in r['points']]
    lo=[min(p[k] for p in points)-RIBBON_RADIUS for k in range(3)]
    hi=[max(p[k] for p in points)+RIBBON_RADIUS for k in range(3)]
    out.append(('Yaw mount',paint(block(lo[0],hi[0],lo[1],hi[1],lo[2],hi[2]),
                                  'HARNESS_D107_NECK_SWEPT_ENVELOPE_RESERVE','\x23d3a860',.2)))
    return out

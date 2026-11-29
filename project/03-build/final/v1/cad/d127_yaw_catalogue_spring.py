"""D-127: the yaw scissor-pinion preload spring becomes a catalogue MISUMI torsion spring.

No maker could be found for the D-044 custom spring (music wire Ø1.2, OD 8, axial legs,
0.22 N.m; builder 2026-11-29). It is replaced by MISUMI economy C-UA90R6-4-1: SUS304-WPB,
ID 6, wire 1.0, 4 coils, 90 deg arms, right-hand wound, 60 mm sideways (tangential) arms
trimmed to fit. The left-hand version is made to order (MOQ 100), so the right-hand one
is used and the layout is mirrored.

Preload drops from 0.22 to about 0.053 N.m (`E`: 32 deg installed wind at 1.67 N.mm/deg
with short arms; MISUMI quotes 1.4045 N.mm/deg with 30 mm arms, which calibrates E to
186 GPa). That is 608 MPa against MISUMI's 672 MPa rating (1.4045 x 42 deg). It keeps the
mesh lash-free at rest and for tracking moves with the yaw acceleration capped near
1,000 deg/s2; faster glances open the scissor briefly.

Layout (world = body frame; the pinion turns -yaw about its own axis):
- Spring seat (new print): keyed on BO-047's D-flat (bore flat at 2.05, like BO-046),
  from the shortened hub collar (Z 138.2) to Z 141.7, with a lug and a post that catch
  the lower arm on its outer side. The lower arm and the post face the outward side
  (+Y), the only free side below the clamp ring.
- BO-056 hub: its collar is cut down from Z 140.2 to 138.2 so the seat has 3.5 mm of key.
- Spring: coil on the seat (Z 141.7 to ~147.04), lower arm on the seat, upper arm at
  Z 146.04-147.04, 0.44 mm over the clamp ring.
- BO-046 sprung half: rests on the coil top in a 0.69 mm counterbore; the upper arm lies
  in a groove whose outer wall is the catch, with a 0.3 mm lip below the face.
- BO-057 housing: a half-round notch on the outward side of the pinion, down to Z 139.7
  (the flange keeps 1.7 mm), for the lug and post to swing +-62.5 deg.
- D-125's sprung-half slot is mirrored (d125_pinion_dbore.SPRING_SENSE = -1).

Assembly: on a D-shaft offcut, seat -> spring (lower arm on the post) -> sprung half
(groove over the upper arm) -> wind the sprung half and drop the fixed half with its peg
in the slot; slide the pre-wound unit onto BO-047 (Loctite 641 on the fixed half's fit),
lug outward, into mesh.

Built as the left-hand layout in a pinion-centred frame (angles from +X, CCW seen from
+Z) and mirrored about the pinion's YZ plane for the right-hand spring. Received-spring
values (free arm angle, coil height) replace the catalogue ones in SPRING before the
sprung half is printed.
"""
import math

from build123d import Axis, Box, Cylinder, Location, Plane
import body_v1_model as B
import d125_pinion_dbore as D125

PX = B.BODY_AXIS_X + B.YAW_PINION_CENTER[0]
PY = B.YAW_PINION_CENTER[1]

# --- the catalogue spring (MISUMI economy C-UA90R6-4-1) ---------------------------------
SPRING = dict(part="MISUMI C-UA90R6-4-1", hand="right", id=6.0, wire=1.0, coils=4,
              free_arm_angle=90.0,      # catalogue; replace with the received spring's value
              coil_height=None,         # None: close-wound estimate below; replace when measured
              arm_as_bought=60.0, E=186000.0, density=7.93e-3,
              misumi_rate=1.4045, misumi_max_deg=42.0)
WIND = 32.0                  # installed wind, deg
SEAT_TOP = 141.7             # lower arm and coil sit here
LUG_T = 1.6                  # lug and post base thickness under SEAT_TOP
COLLAR_TOP = 138.2           # BO-056 collar cut down to here; the seat stands on it
SEAT_R = 4.1
S_POST, S_TAB = 3.2, 3.2     # catch contact centres along the lower and upper arms
POST = (2.0, 2.0)            # along the arm, along its normal
TAB = (2.0, 1.2)
TAB_BOTTOM = 146.1           # lip under the sprung half's face (146.4)
GAP = 0.05                   # modelled contact gap at the catches
CLEAR = 0.4                  # running clearance the cuts give
NOTCH_PLANE = 0.6            # notch spans y >= PY - this
SPRUNG_UNDER = B.YAW_PINION_Z[0]

D_W = SPRING["wire"]
RM_FREE = (SPRING["id"] + D_W) / 2
W_FREE = 360.0 * SPRING["coils"] + (180.0 - SPRING["free_arm_angle"])   # free wrap, deg
W_INST = W_FREE + WIND                                                  # closing adds turns
RM = RM_FREE * W_FREE / W_INST
COIL_H = SPRING["coil_height"] or D_W * (W_INST / 360.0 + 1.0)
COIL_TOP = SEAT_TOP + COIL_H
RECESS_TOP = COIL_TOP + GAP
S_LOWER = S_POST + POST[0] / 2 + 0.6       # arm trim, from the coil axis along the arm
S_UPPER = S_TAB + TAB[0] / 2 + 0.6


def _unit(deg):
    return math.cos(math.radians(deg)), math.sin(math.radians(deg))


def _oblock(cx, cy, z0, z1, u_deg, lu, ln):
    return Box(lu, ln, z1 - z0).rotate(Axis.Z, u_deg).moved(Location((cx, cy, (z0 + z1) / 2)))


def _rod(x0, y0, z, u_deg, length, r=D_W / 2):
    ux, uy = _unit(u_deg)
    c = Cylinder(r, length).rotate(Axis.Y, 90).rotate(Axis.Z, u_deg)
    return c.moved(Location((x0 + ux * length / 2, y0 + uy * length / 2, z)))


def _cyl(r, z0, z1, x=0.0, y=0.0):
    return Cylinder(r, z1 - z0).moved(Location((x, y, (z0 + z1) / 2)))


def _along(root, u_deg, s, n_deg, k):
    (ux, uy), (nx, ny) = _unit(u_deg), _unit(n_deg)
    return root[0] + ux * s + nx * k, root[1] + uy * s + ny * k


# --- left-hand layout, pinion-centred ------------------------------------------------------
_OFF = math.degrees(math.atan2(S_POST, RM + D_W / 2 + POST[1] / 2))
ALPHA_B = 90.0 - (_OFF + 8.0)              # lower-arm root: catch features centred on +Y
ALPHA_T = ALPHA_B - W_INST                 # left-hand: the angle falls going up
U_B, U_T = ALPHA_B + 90.0, ALPHA_T - 90.0  # arm directions, away from the coil
ROOT_B = (RM * _unit(ALPHA_B)[0], RM * _unit(ALPHA_B)[1])
ROOT_T = (RM * _unit(ALPHA_T)[0], RM * _unit(ALPHA_T)[1])
Z_LOWER, Z_UPPER = SEAT_TOP + D_W / 2, COIL_TOP - D_W / 2
POST_XY = _along(ROOT_B, U_B, S_POST, ALPHA_B, D_W / 2 + GAP + POST[1] / 2)
TAB_XY = _along(ROOT_T, U_T, S_TAB, ALPHA_T, D_W / 2 + GAP + TAB[1] / 2)


def _lh_spring():
    coil = _cyl(RM + D_W / 2, SEAT_TOP, COIL_TOP) - _cyl(RM - D_W / 2, SEAT_TOP - 1, COIL_TOP + 1)
    return coil + _rod(*ROOT_B, Z_LOWER, U_B, S_LOWER) + _rod(*ROOT_T, Z_UPPER, U_T, S_UPPER)


def _lh_seat():
    seat = _cyl(SEAT_R, COLLAR_TOP, SEAT_TOP)
    lr = math.hypot(*POST_XY)
    seat += _oblock(POST_XY[0] / 2, POST_XY[1] / 2, SEAT_TOP - LUG_T, SEAT_TOP,
                    math.degrees(math.atan2(POST_XY[1], POST_XY[0])), lr, 2.4)
    seat += _oblock(*POST_XY, SEAT_TOP - LUG_T, Z_LOWER + D_W / 2 + 0.4, U_B, *POST)
    # D-bore on BO-047: Ø5 + 0.1, flat 2.05 from the axis. The flat is on world -Y at
    # neutral (D-125); the bore is cut after mirroring, so it is built in world terms.
    return seat


def _lh_sprung_cuts():
    counterbore = _cyl(4.55, SPRUNG_UNDER - 0.01, RECESS_TOP)
    s0, s1 = -0.6, S_UPPER + 0.4
    # Groove: outer wall GAP off the arm (the catch), 0.3 clear on the inner side.
    w = D_W + GAP + 0.3
    off = (D_W / 2 + GAP) - w / 2
    c = _along(ROOT_T, U_T, (s0 + s1) / 2, ALPHA_T, off)
    groove = _oblock(*c, SPRUNG_UNDER - 0.01, RECESS_TOP, U_T, s1 - s0, w)
    return counterbore + groove


def _lh_tab():
    return _oblock(*TAB_XY, TAB_BOTTOM, SPRUNG_UNDER + 0.01, U_T, *TAB)


def _world(lh):
    """Mirror the left-hand layout for the right-hand spring and place it on the pinion."""
    shape = lh.mirror(Plane.YZ) if SPRING["hand"] == "right" else lh
    return shape.moved(Location((PX, PY, 0)))


def _d_bore(z0, z1):
    hole = _cyl(B.YAW_SHAFT[0] + 0.05, z0, z1, PX, PY)
    return hole - D125._minus_y_slab(D125.BORE_FLAT, z0 - 0.1, z1 + 0.1, B.YAW_SHAFT[0] + 1.0)


def spring():
    return _world(_lh_spring())


def seat():
    return _world(_lh_seat()) - _d_bore(COLLAR_TOP - 1, SEAT_TOP + 1)


def sprung_cut_tool():
    return _world(_lh_sprung_cuts())


def tab():
    return _world(_lh_tab())


def collar_cut_tool():
    """BO-056: the collar above COLLAR_TOP comes off (it was R3 to Z 140.2)."""
    return _cyl(B.YAW_DRIVE_COLLAR[0] + 0.05, COLLAR_TOP, B.YAW_DRIVE_COLLAR[2] + 0.1, PX, PY)


def notch_radius():
    """Farthest catch-feature point from the pinion axis, plus CLEAR."""
    (cx, cy), (lu, ln) = POST_XY, POST
    (ux, uy), (nx, ny) = _unit(U_B), _unit(U_B + 90)
    post = max(math.hypot(cx + a * ux * lu / 2 + b * nx * ln / 2, cy + a * uy * lu / 2 + b * ny * ln / 2)
               for a in (-1, 1) for b in (-1, 1))
    arm = math.hypot(*_along(ROOT_B, U_B, S_LOWER, 0.0, 0.0)) + D_W / 2
    return max(post, arm) + CLEAR + 0.05


NOTCH_R = notch_radius()
NOTCH_Z = (SEAT_TOP - LUG_T - CLEAR, B.YAW_HOUSING_FLANGE[3] + 0.5)


def housing_notch_tool():
    """BO-057: half-round notch on the outward side of the pinion, flange top down to NOTCH_Z[0]."""
    z0, z1 = NOTCH_Z
    disc = _cyl(NOTCH_R, z0, z1, PX, PY)
    depth = NOTCH_R + NOTCH_PLANE
    half = Box(2 * NOTCH_R + 2, depth, z1 - z0 + 2).moved(Location((PX, PY - NOTCH_PLANE + depth / 2, (z0 + z1) / 2)))
    return disc & half


def coil():
    return _world(_cyl(RM + D_W / 2, SEAT_TOP, COIL_TOP) - _cyl(RM - D_W / 2, SEAT_TOP - 1, COIL_TOP + 1))


def lower_arm():
    return _world(_rod(*ROOT_B, Z_LOWER, U_B, S_LOWER))


def upper_arm():
    return _world(_rod(*ROOT_T, Z_UPPER, U_T, S_UPPER))


def coil_push_dir():
    """World unit vector (yaw 0) the catches push the coil along, onto the shaft: the post
    and the groove wall act on the arms' outer sides, so the net force is -(n_b + n_t)."""
    (bx, by), (tx, ty) = _unit(ALPHA_B), _unit(ALPHA_T)
    x, y = -(bx + tx), -(by + ty)
    if SPRING["hand"] == "right":
        x = -x
    n = math.hypot(x, y)
    return x / n, y / n


def turned(shape, yaw):
    """A pinion-borne part at head yaw `yaw` (the pinion turns -yaw about its axis)."""
    return shape.moved(Location((-PX, -PY, 0))).rotate(Axis.Z, -yaw).moved(Location((PX, PY, 0)))


# --- load facts (E) ---------------------------------------------------------------------------
def load_facts():
    d, dm = D_W, 2 * RM_FREE
    na = W_FREE / 360 + (S_POST + S_TAB) / (3 * math.pi * dm)
    k = SPRING["E"] * d ** 4 / (64 * dm * na) * math.pi / 180       # N.mm/deg
    c = dm / d
    kb = (4 * c * c - c - 1) / (4 * c * (c - 1))
    sig = lambda t: kb * 32 * t / (math.pi * d ** 3)
    t = k * WIND
    slot_travel = 12.9 - 1.2                                         # D-125 extra wind to drop the fixed half
    return dict(rate_Nmm_per_deg=k, torque_Nmm=t, torque_window_pm10deg=(k * (WIND - 10), k * (WIND + 10)),
                stress_MPa=sig(t), misumi_rated_stress_MPa=sig(SPRING["misumi_rate"] * SPRING["misumi_max_deg"]),
                stress_at_assembly_wind_MPa=sig(k * (WIND + slot_travel)), stress_at_window_top_MPa=sig(k * (WIND + 10)),
                post_force_N=t / S_POST, tab_force_N=t / S_TAB,
                installed_id=2 * RM - d, coil_height=COIL_H, arm_trim_lower=S_LOWER, arm_trim_upper=S_UPPER)


def spring_wire_volume():
    """The real spring as cut: coil wire plus both trimmed arms."""
    length = math.pi * 2 * RM * W_INST / 360 + S_LOWER + S_UPPER
    return math.pi * D_W ** 2 / 4 * length


REMOVES = [r"YAW_SCISSOR_PRELOAD_TORSION_SPRING"]
CUTS = [(r"YAW_DRIVE_HUB_ON_ST3215_HS_HORN", collar_cut_tool()),
        (r"YAW_DRIVE_SCISSOR_PINION_SPRUNG_HALF", sprung_cut_tool()),
        (r"YAW_CARTRIDGE_HOUSING", housing_notch_tool())]
ADDS = [(r"YAW_DRIVE_SCISSOR_PINION_SPRUNG_HALF", tab())]


def inserts(entry):
    paint = entry._tag
    return [("BODY_YAW_STAGE", paint(spring(), "D127_YAW_PRELOAD_SPRING_MISUMI_C_UA90R6_4_1", "#B7BFC0")),
            ("BODY_YAW_STAGE", paint(seat(), "D127_YAW_SPRING_SEAT", "#707D82"))]

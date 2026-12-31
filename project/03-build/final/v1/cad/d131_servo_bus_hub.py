"""D-131: Feetech SCS-Y4 servo-bus hub on the pitch-frame saddle floor.

The received STS3045M (2026-12-06) has one fixed 150 mm lead ending in a
5264-3P plug and no second port, so the D-107 chain "daisy-chained through
their two ports" cannot be built. Each servo ships with an SCS-Y4-2012 board:
three 5264 sockets wired pin-for-pin in parallel, plus an empty C+/C-
capacitor footprint. One board lies flat in a printed pocket on the saddle
floor (pitch frame P). Socket A takes the three W47 servo wires (spliced to a
short tail of the supplied Feetech cable), B the roll servo, C the pitch
servo. The sockets are identical; the letters are only this layout. Only the
same three W47 wires still cross the roll joint.

Head frame P at the neutral pose, mm; shapes are head-local and the droid
entry moves them by HEAD_ORIGIN_IN_CHASSIS.

Board size: builder's callipers 2026-12-06, 20.5 x 16.5 overall including the
sockets, 8.3-8.5 tall laid flat (8.5 used); plugs push in perpendicular to the
board. Socket positions inside the outline, plug height above the sockets, the
foam-tape thickness and the folded-lead envelopes are `E` (photo, Molex 5264
class). The lead length is the STS3045M datasheet's 15 cm connector wire.
"""
import math
import numpy as np
from build123d import Box, Compound, Location
import feetech as fe

# --- Board and pocket -------------------------------------------------------
FLOOR_Z = fe.ROLL_Z - 12.5     # 35.657: the saddle's torsion-box top (03-head details.BOX_DZ); the check measures the contact
TAPE_T = 1.0                   # E: double-sided foam tape under the solder side
BOARD = dict(x=16.5, y=20.5, h=8.5, cx=-73.25, cy=24.25)   # outline incl. sockets, long side along Y
BOARD_Z0 = FLOOR_Z + TAPE_T
SOCKET_TOP = BOARD_Z0 + BOARD['h']
PLUG_H = 7.0                   # E: mated 5264 housing above the socket mouth
PLUG_TOP = SOCKET_TOP + PLUG_H
LEAD_RISE = {'A': 4.5, 'B': 5.5, 'C': 3.5}   # E: straight lead out of each plug before its bend; C sits under the camera-cable fan
# Socket (plug) footprints, centre (x, y) and size (x, y); E from the photo:
# one socket with its three pins along the short edge, two side by side.
SOCKETS = {'A': dict(c=(-73.25, 16.75), size=(10.0, 5.0)),
           'B': dict(c=(-76.25, 27.0), size=(4.6, 10.0)),
           'C': dict(c=(-70.25, 27.0), size=(4.6, 10.0))}
POCKET = dict(wall=1.6, clear=.3, top=4.0, base=2.0)   # walls rise 4.0 above the floor; 2.0 fill below it
TIE_SLOT = dict(w=3.0, h=1.6)  # 2.5 mm nylon tie through the +Y wall
DENSITY = dict(pla=1.24e-3)

# --- Leads ------------------------------------------------------------------
LEAD_LENGTH = 150.             # D: STS3045M connector wire, case to plug
LEAD_R = 1.5                   # E: same envelope as the other servo-wire tubes
BEND_R = 4.0                   # corner rounding of the routed centrelines
NOZZLE_Z = sum(fe.NOZZLE_Z) / 2


def _tip_and_dir(local_to_head):
    tip = np.array(local_to_head(fe.NOZZLE_TIP_X, 0., NOZZLE_Z))
    out = np.array(local_to_head(fe.NOZZLE_TIP_X - 10., 0., NOZZLE_Z)) - tip
    return tip, out / np.linalg.norm(out)


PITCH_TIP, PITCH_OUT = _tip_and_dir(fe.pitch_local_to_head)
ROLL_TIP, ROLL_OUT = _tip_and_dir(fe.roll_local_to_head)
NOZZLE_PROUD = fe.CASE_X[0] - fe.NOZZLE_TIP_X       # 3.5: tip ahead of the case face


def plug_top(k):
    x, y = SOCKETS[k]['c']
    return np.array([x, y, PLUG_TOP])


def _down_into(k):
    p = plug_top(k)
    return [p + (0, 0, LEAD_RISE[k]), p]


# Each servo lead is drawn in two runs with its folded excess between them:
# nozzle -> SLACK coil, coil -> plug. The coils stack on the saddle floor's +Y
# end (roll below, pitch above) and one 2.5 mm tie through the pocket's +Y wall
# slots holds both. The pitch lead turns back over the pitch servo's top; the
# roll lead rises off the roll servo, passes the +Y edge of its mount plate and
# drops behind the pocket. The rolling camera cable sweeps a thin fan at X -68
# above Z ~56, so every run crosses it at or below the plug-rise height.
SLACK = {'ROLL': (-80.0, -68.0, 37.6, 47.0, FLOOR_Z + .3, FLOOR_Z + 9.8),
         'PITCH': (-81.0, -67.0, 39.1, 47.0, FLOOR_Z + 10.1, FLOOR_Z + 20.1)}   # 1.5 further out: the roll lead climbs between it and the board
PITCH_IN = [PITCH_TIP, PITCH_TIP + 4. * PITCH_OUT, (-37.5, 22.5, 66.0), (-46.0, 27.0, 65.5),
            (-55.0, 34.0, 62.0), (-63.5, 40.5, 55.0), (-68.5, 42.0, 52.0)]
PITCH_OUT_RUN = [(-70.25, 39.8, 49.5), (-70.25, 34.5, 54.5), (-70.25, 31.0, 55.7), *_down_into('C')]
ROLL_IN = [ROLL_TIP, ROLL_TIP + 4. * ROLL_OUT, (-104.0, 8.0, 66.5), (-97.0, 21.5, 62.0),
           (-89.0, 30.5, 56.0), (-84.5, 38.5, 48.0), (-83.8, 41.0, 43.0), (-79.0, 41.5, 41.0)]   # drops behind the pitch coil
ROLL_OUT_RUN = [(-77.0, 38.5, 41.0), (-76.9, 36.8, 44.0), (-76.8, 36.6, 48.0), (-76.4, 32.0, 56.5), *_down_into('B')]
# W47's three servo wires on P: from the D-107 roll-crossing anchor, over the
# bearing cartridge, to socket A. The splice to the Feetech tail is SPLICE_FROM_PLUG
# back from the plug, on this static run (never in the roll loop).
SERVO_P_ANCHOR = (-33., -18., 64.)
W47_CORNERS = [SERVO_P_ANCHOR, (-45.8, -8.2, 67.8), (-50.0, 4.0, 66.0), (-56.0, 14.5, 63.5),
               (-61.0, 16.5, 56.5), (-68.5, 16.6, 56.6), *_down_into('A')]
SPLICE_FROM_PLUG = 14.         # E: tail kept on the plug, splice centre (was 21; D-158 moved the camera board over that spot); 26 AWG loop drop ~20 mV at 2.8 A
SPLICE_SLEEVE = dict(r=2.2, length=14.)   # E: three staggered soldered joints, each under 2:1 heat-shrink (D-124 amended 2026-12-08)
SLACK_PACKING = .6             # E: folded Ø3 lead fills 60 % of its envelope


def round_corners(points, r=BEND_R, n=6):
    """Polyline with each interior corner replaced by a circular arc of radius <= r."""
    p = [np.asarray(q, float) for q in points]
    out = [p[0]]
    for a, b, c in zip(p, p[1:], p[2:]):
        u, v = a - b, c - b
        lu, lv = np.linalg.norm(u), np.linalg.norm(v)
        u, v = u / lu, v / lv
        cosang = float(np.clip(np.dot(u, v), -1, 1))
        ang = math.acos(cosang)                       # interior angle
        if abs(math.pi - ang) < 1e-3:
            out.append(b); continue
        t = min(r / math.tan(ang / 2), .5 * lu, .5 * lv)
        rr = t * math.tan(ang / 2)
        p0, p1 = b + u * t, b + v * t
        bis = (u + v) / np.linalg.norm(u + v)
        centre = b + bis * (rr / math.sin(ang / 2))
        e0, e1 = p0 - centre, p1 - centre
        sweep = math.acos(float(np.clip(np.dot(e0, e1) / (np.linalg.norm(e0) * np.linalg.norm(e1)), -1, 1)))
        for k in range(n + 1):
            s = k / n
            q = (math.sin((1 - s) * sweep) * e0 + math.sin(s * sweep) * e1) / math.sin(sweep)
            out.append(centre + q)
    out.append(p[-1])
    clean = [out[0]]
    for q in out[1:]:
        if np.linalg.norm(q - clean[-1]) > 1e-6:
            clean.append(q)
    return [tuple(map(float, q)) for q in clean]


def path_length(points):
    p = np.asarray(points, float)
    return float(np.linalg.norm(np.diff(p, axis=0), axis=1).sum())


def point_back_from_end(points, d):
    p = np.asarray(points, float)
    for a, b in zip(p[::-1], p[-2::-1]):
        L = np.linalg.norm(b - a)
        if d <= L:
            return a + (b - a) * (d / L), (a - b) / L
        d -= L
    return p[0], (p[1] - p[0]) / np.linalg.norm(p[1] - p[0])


def pitch_lead():
    """(nozzle -> coil, coil -> plug) centrelines."""
    return round_corners(PITCH_IN), round_corners(PITCH_OUT_RUN)


def roll_lead():
    return round_corners(ROLL_IN), round_corners(ROLL_OUT_RUN)


def slack_needed(runs):
    """Lead length left for the coil after both routed runs (case to plug)."""
    return LEAD_LENGTH - NOZZLE_PROUD - sum(path_length(r) for r in runs)


def w47_servo_run():
    return round_corners(W47_CORNERS)


# --- Solids -----------------------------------------------------------------
def _blk(x0, x1, y0, y1, z0, z1):
    return Box(x1 - x0, y1 - y0, z1 - z0).moved(Location(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)))


def board_box():
    b = BOARD
    return (b['cx'] - b['x'] / 2, b['cx'] + b['x'] / 2, b['cy'] - b['y'] / 2, b['cy'] + b['y'] / 2)


def board():
    """SCS-Y4 board with its three sockets as one 20.5 x 16.5 x 8.5 envelope (measured outline)."""
    x0, x1, y0, y1 = board_box()
    return _blk(x0, x1, y0, y1, BOARD_Z0, SOCKET_TOP)


def tape():
    x0, x1, y0, y1 = board_box()
    return _blk(x0 + 1.5, x1 - 1.5, y0 + 1.5, y1 - 1.5, FLOOR_Z, BOARD_Z0)


def plugs():
    out = {}
    for k, s in SOCKETS.items():
        (x, y), (sx, sy) = s['c'], s['size']
        out[k] = _blk(x - sx / 2, x + sx / 2, y - sy / 2, y + sy / 2, SOCKET_TOP, PLUG_TOP)
    return out


def pocket():
    """Printed locating pocket fused to the saddle floor (DROID_ADDS on the saddle)."""
    x0, x1, y0, y1 = board_box()
    c, w = POCKET['clear'], POCKET['wall']
    outer = _blk(x0 - c - w, x1 + c + w, y0 - c - w, y1 + c + w, FLOOR_Z - POCKET['base'], FLOOR_Z + POCKET['top'])
    inner = _blk(x0 - c, x1 + c, y0 - c, y1 + c, FLOOR_Z, FLOOR_Z + POCKET['top'] + 1.)
    s = outer - inner
    # Tie slot through the +Y wall, at floor level, for the slack bundles.
    yw = y1 + c
    for x in (-77.0, -71.0):
        s = s - _blk(x - TIE_SLOT['w'] / 2, x + TIE_SLOT['w'] / 2, yw - .5, yw + w + .5, FLOOR_Z + .6, FLOOR_Z + .6 + TIE_SLOT['h'])
    return s


def slack(k):
    return _blk(*SLACK[k])


def splice_sleeve():
    from build123d import Plane, Solid
    p, d = point_back_from_end(w47_servo_run(), SPLICE_FROM_PLUG)
    from build123d import Vector
    L = SPLICE_SLEEVE['length']
    a = Vector(*(p - d * L / 2))
    return Solid.make_cylinder(SPLICE_SLEEVE['r'], L, Plane(origin=a, z_dir=Vector(*d)))


def tube(points, r=LEAD_R):
    import d107_umbilical as U
    return U.tube(points, r)


# --- Droid entry hooks --------------------------------------------------------
SADDLE = r"connected_pitch_frame_roll_servo_saddle"
PITCH_GROUP = r"Pitch assembly"


def adds(entry):
    loc = Location(entry.HEAD_ORIGIN_IN_CHASSIS)
    return [(SADDLE, pocket().moved(loc))]


def inserts(entry, group=PITCH_GROUP):
    paint, loc = entry._tag, Location(entry.HEAD_ORIGIN_IN_CHASSIS)
    out = [(group, paint(board().moved(loc), 'D131_SCS_Y4_SERVO_BUS_HUB_WITH_SOCKETS', '#2f6b3a')),
           (group, paint(tape().moved(loc), 'D131_HUB_FOAM_TAPE_E', '#e8e2c8'))]
    out += [(group, paint(s.moved(loc), f'D131_HUB_MATED_5264_PLUG_{k}_E', '#f4f1e6')) for k, s in plugs().items()]
    return out


def harness(entry):
    """Visible leads for the Harness group (head-local; the caller moves them)."""
    paint = entry._tag
    (p_in, p_out), (r_in, r_out) = pitch_lead(), roll_lead()
    out = [paint(tube(p_in), 'D131_PITCH_SERVO_LEAD_TO_COIL', '#2a2a2e'),
           paint(tube(p_out), 'D131_PITCH_SERVO_LEAD_COIL_TO_PLUG_C', '#2a2a2e'),
           paint(tube(r_in), 'D131_ROLL_SERVO_LEAD_TO_COIL', '#2a2a2e'),
           paint(tube(r_out), 'D131_ROLL_SERVO_LEAD_COIL_TO_PLUG_B', '#2a2a2e'),
           paint(slack('PITCH'), 'D131_PITCH_LEAD_SLACK_FOLDED_E', '#3a3a40', .55),
           paint(slack('ROLL'), 'D131_ROLL_LEAD_SLACK_FOLDED_E', '#3a3a40', .55),
           paint(splice_sleeve(), 'D131_W47_TO_FEETECH_TAIL_SPLICE_E', '#1f1f1f')]
    return out

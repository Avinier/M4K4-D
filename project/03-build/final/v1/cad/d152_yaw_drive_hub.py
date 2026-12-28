"""D-152: the printed hub between the yaw servo's horn and the pinion shaft (BO-056), redrawn.

The D-048/D-127 hub had four faults (assembly audit 2026-12-27, print review D-129):
- its horn screws were drawn as M2 on a 7.11 mm radius; the ST3215-HS horn has four M3 holes on a
  14 mm circle (STEP: Ø2.5 tap size at R7.0; Waveshare supplies M3 x 6 for them);
- the Ø3.6 screw pockets fitted no head and broke through the hub's wall;
- the Ø5 pinion shaft sat 3 mm deep in solid plastic plus 2 mm in a 0.5 mm-wall collar;
- the bore was round, so only glue stopped the shaft turning.

New hub: a 3.8 mm base on the horn, four open channels so each M3 x 6 and its 2 mm key go straight
down, and a D-shaped socket 14.1 mm deep in a core with four ribs. BO-047 grows from 17.4 to 26.5 mm
(26.0-26.5 accepted), its top unchanged at Z 150.6. The spring seat (BO-073) stands on the same
Z 138.2 land, now 4.1 mm in radius. Fit: shaft in with two-part epoxy, both surfaces scuffed; never
Loctite 641 on PETG (Henkel TDS: stress cracking).

Droid edit: the old hub is cut back to the new outline and the new solid is added, so the part keeps
its label; the horn screws are replaced. World frame, pinion axis at (PX, PY).
"""
import math

from build123d import Box, Cylinder, Location
import body_v1_model as B
import d125_pinion_dbore as D125

PX, PY = D125.PX, D125.PY
HORN_Z = B.YAW_SERVO_HORN_Z                  # 121.85, the horn face
HORN = dict(pcd_r=7.0, disc_r=9.6, disc_t=2.2, deg0=0.0)      # STEP of the bought servo
BASE = dict(r=9.5, t=3.8)                    # base on the horn; M3 x 6 then reaches 2.2 into it
COLUMN_R, COLUMN_TOP = B.YAW_DRIVE_HUB[0], B.YAW_DRIVE_HUB[2]  # 8.8 to Z 136.2, as before (pad hole R9.4)
COLLAR_R, COLLAR_TOP = 4.1, 138.2            # the spring seat's radius (0.4 to the bearing) and land
BOSS = (6.2, 1.0)                            # pocket over the horn's centre screw, as before
SCREW = dict(d=3.0, clear_r=1.7, length=6.0, head_r=2.85, head_h=1.65, channel_r=3.2)   # ISO 7380 M3 x 6
SOCKET = dict(z0=D125.Z0, r=2.6, flat=2.1)   # Ø5.2, flat 0.1 clear: the coupon picks the final size
SEAT_Z = HORN_Z + BASE["t"]


def _cyl(r, z0, z1, x=PX, y=PY):
    return Cylinder(r, z1 - z0).moved(Location((x, y, (z0 + z1) / 2)))


def screw_xy(k):
    a = math.radians(HORN["deg0"] + 90.0 * k)
    return PX + HORN["pcd_r"] * math.cos(a), PY + HORN["pcd_r"] * math.sin(a)


def socket(z0=SOCKET["z0"], z1=COLLAR_TOP + 0.5, r=SOCKET["r"], flat=SOCKET["flat"]):
    return _cyl(r, z0, z1) - D125._minus_y_slab(flat, z0 - 0.1, z1 + 0.1, r + 1.0)


def hub(z0=SOCKET["z0"], r=SOCKET["r"], flat=SOCKET["flat"]):
    s = _cyl(BASE["r"], HORN_Z, SEAT_Z) + _cyl(COLUMN_R, SEAT_Z - 0.01, COLUMN_TOP) + _cyl(COLLAR_R, COLUMN_TOP - 0.01, COLLAR_TOP)
    s -= _cyl(BOSS[0], HORN_Z - 0.1, HORN_Z + BOSS[1])
    for k in range(4):
        x, y = screw_xy(k)
        s -= _cyl(SCREW["clear_r"], HORN_Z - 0.1, SEAT_Z + 0.1, x, y)
        s -= _cyl(SCREW["channel_r"], SEAT_Z, COLLAR_TOP + 0.5, x, y)
    return s - socket(z0, r=r, flat=flat)


def screw(k):
    x, y = screw_xy(k)
    return _cyl(SCREW["head_r"], SEAT_Z, SEAT_Z + SCREW["head_h"], x, y) + _cyl(1.49, SEAT_Z - SCREW["length"], SEAT_Z + 0.01, x, y)


def shaft_extension():
    """BO-047 below its old bottom end (Z 133.2), with the stock's flat."""
    z1 = B.YAW_SHAFT[1] + 0.01
    return _cyl(D125.R, D125.Z0, z1) - D125._minus_y_slab(D125.SHAFT_FLAT, D125.Z0 - 0.1, z1 + 0.1, D125.R + 1.0)


def old_hub_trim():
    """Everything of the old hub that is not in the new one."""
    env = _cyl(COLUMN_R + 1.5, HORN_Z - 0.5, B.YAW_DRIVE_COLLAR[2] + 0.5)
    return env - hub()


REMOVES = [r"YAW_DRIVE_HUB_HORN_SCREW_[1-4]"]
CUTS = [(r"YAW_DRIVE_HUB_ON_ST3215_HS_HORN", old_hub_trim())]
ADDS = [(r"YAW_DRIVE_HUB_ON_ST3215_HS_HORN", hub()),
        (r"YAW_PINION_SHAFT_D5_STEEL", shaft_extension())]


def inserts(entry):
    return [("BODY_YAW_STAGE", entry._tag(screw(k), f"D152_YAW_DRIVE_HUB_HORN_SCREW_M3X6_{k + 1}", "#555b5a")) for k in range(4)]

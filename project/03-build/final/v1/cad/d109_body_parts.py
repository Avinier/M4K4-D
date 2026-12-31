"""D-109 Level 2: placement envelopes for body-harness parts that had no CAD.

World mm. All are `E` allowances for unbought or unselected parts; labels carry
ENVELOPE. They are placement proofs, not part selections. Checked by
check_d109_placements.py.
"""

from build123d import Box, Cylinder, Location

from d158_home_build import mic_pin_boxes

# D-158: B-07 (charge splice) and B-02 (shared 5 V splices) are gone: the wires solder to the power switch and to M5.
SS34_POTTED = dict(centre=(12.0, -38.5, 75.5), r=3.0, length=18.0)

# B-01: audio hub v2 replaces the M13 perfboard. Below it the fuse-holder envelope
# tops out at Z 99; beyond Y 58.5 is the frame's front +Y post. So the board grows
# only down to Z 99.5 (18.5 x 23). Parts side (-X): four 2 x 3 pin blocks (D-158; were
# latching headers), each taking a taped block of five jumper sockets toward -X, plugged
# through the front aperture in the D-037 order. Resistors are 0805 SMD on the
# bracket side in the 1.5 mm boss gap. The two M2 screws are dropped (they sit in
# the header area); the board is held in a printed cradle on the bracket bosses
# with VHB, like the bought-module cradles. W26 lands on solder pads on the top edge.
# A mic-end break was screened on 2026-11-16 and rejected: anything riding with the
# shell inboard of |Y| 70.3 hits the frame's upper side rail as the shell lowers.
# B-08: no W28 inline break since D-157: the speaker lead comes off at the amplifier's screw terminal.
HUB_V2_BOARD = (63.2, 64.8, 40.0, 58.5, 99.5, 122.5)


def _box(b):
    x0, x1, y0, y1, z0, z1 = b
    return Box(x1 - x0, y1 - y0, z1 - z0).moved(Location(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)))


def parts(tag):
    """[(label, shape)] tagged with the entry's _tag(shape, label, colour)."""
    out = []
    s = SS34_POTTED
    out.append(tag(Cylinder(s["r"], s["length"], rotation=(0, 90, 0)).moved(Location(s["centre"])),
                   "D109_W11_SS34_POTTED_JOINT_ENVELOPE", "#555555"))
    out.append(tag(_box(HUB_V2_BOARD), "D109_AUDIO_HUB_V2_PERFBOARD", "#C8A060"))
    for k, b in enumerate(mic_pin_boxes(), start=1):
        out.append(tag(_box(b), f"D158_MIC_JUMPER_SOCKETS_{k}_E", "#2E3336"))
    return out

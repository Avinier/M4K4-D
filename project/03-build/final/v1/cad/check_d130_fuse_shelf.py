"""D-130: the main-fuse shelf (D-032) as its own flat print, measured on the droid tree.

Run from this folder with the legacy runtime and the PYTHONPATH in ../README.md; about 1 min.
The shelf was a 2 mm plate cantilevered 23 mm off the bracket column of the front module, 15 mm
above the deck, so it printed on support; on the 2026-12-01 print the bracket tore off with it.
The body's front-left foot cassette sits 1 mm under it, so nothing can brace it from below.
Checks:

1. The shelf is off the front module, which keeps a 4 x 6 mm key on the column top; still one solid.
2. Nothing is left overhanging in the shelf's old footprint: the module's material there ends at
   the deck top, so the front module needs no support above the deck there.
3. The new part (CH-114) is a flat 2 mm plate with a through socket: it prints flat, no supports.
4. It drops onto the key with the socket 0.2 mm clear each side and sits on the column top.
5. It overlaps nothing in the droid tree (parts, envelopes, harness reserves), stays at least 0.9 mm
   above the body's foot cassette, and the fuse holder envelope sits on its top as before.
6. The D-106 tie tunnel through the column (one tie round column, shelf and holder) is still open.
7. Planted: the source front module still carries the shelf, so check 1 can tell.
"""

import numpy as np

import module_checks as C

LABEL = "CHASSIS_FRAME_FRONT_MODULE"
SHELF = "MAIN_FUSE_SHELF"


def main():
    entry, tree, leaves = C.droid_tree()
    r = C.Report("check_d130_fuse_shelf")
    m = entry.D130
    front = C.find(leaves, LABEL).shape
    shelf = C.find(leaves, SHELF).shape
    key = C.blk(m["key"])
    cut = entry.d130_shelf_cut()
    x0, x1, y0, y1, z0, z1 = m["shelf"]
    g = m["socket_gap"]

    # 1. Off the module; the key stays.
    left = C.common(front, cut)
    key_in = C.frac_inside(key, front)
    r.check("shelf_off_module_key_on_column", left < 1e-3 and key_in > 0.999 and len(front.solids()) == 1,
            shelf_material_left_mm3=round(left, 4), key_inside_module=round(key_in, 4), solids=len(front.solids()),
            key_mm3=round(C.volume(key), 2))

    # 2. No overhang left in the old footprint (the column and key, X >= 75, excepted).
    tops = []
    for x in np.arange(x0 + 0.5, 74.6, 1.0):
        for y in np.arange(y0 + 0.5, y1, 1.0):
            segs = C.ray(front, (float(x), float(y), 0.0), (0, 0, 1))
            tops.append(max((b for a, b in segs if b > 0), default=0.0))
    r.check("no_material_above_deck_in_old_footprint", max(tops) <= 56.0 + 1e-3,
            highest_material_z=round(max(tops), 3), deck_top_z=56.0, points=len(tops))

    # 3. The part is a flat plate with a through socket.
    bb = C._box(shelf)
    want = ((x1 - x0) * (y1 - y0) - (m["key"][1] - m["key"][0] + 2 * g) * (m["key"][3] - m["key"][2] + 2 * g)) * (z1 - z0)
    vol = C.volume(shelf)
    r.check("shelf_flat_plate_prints_without_support",
            len(shelf.solids()) == 1 and abs(vol - want) < 0.01 and abs(bb[5] - bb[2] - (z1 - z0)) < 1e-6,
            volume_mm3=round(vol, 3), prism_volume_mm3=round(want, 3), thickness=round(bb[5] - bb[2], 3),
            size=[round(bb[3] - bb[0], 2), round(bb[4] - bb[1], 2)])

    # 4. Socket round the key, seated on the column top.
    gap_key = C.distance(shelf, key)
    seat = C.distance(shelf, front)
    over = C.common(shelf, front)
    r.check("socket_clear_of_key_and_seated_on_column", abs(gap_key - g) < 1e-3 and seat < 1e-6 and over < 1e-4,
            socket_gap_mm=round(gap_key, 4), shelf_to_module_mm=round(seat, 5), overlap_mm3=round(over, 5),
            shelf_bottom_z=round(bb[2], 3), key_top_z=m["key"][5])

    # 5. Clear of everything else; cassette below, holder on top.
    hits = C.clashes(shelf, leaves, skip=(SHELF,), parts_only=False, min_vol=1e-3)
    hits = [h for h in hits if h[0] != LABEL]
    r.check("shelf_overlaps_nothing_else", not hits, overlaps=hits)
    cassette = C.find(leaves, "BODY_FRAME_FRONT_LEFT_FOOT_CASSETTE").shape
    dc = C.distance(shelf, cassette)
    r.check("shelf_clear_of_body_foot_cassette", dc >= 0.9, gap_mm=round(dc, 3))
    holder = C.find(leaves, "PACK_ATOF_FUSE_HOLDER_ENVELOPE")
    dh, oh = C.distance(shelf, holder.solid), C.common(shelf, holder.solid)
    r.check("fuse_holder_sits_on_shelf", dh < 1e-6 and oh < 1e-4 and abs(holder.box[2] - z1) < 1e-6,
            gap_mm=round(dh, 5), overlap_mm3=round(oh, 5), holder_bottom_z=round(holder.box[2], 3))

    # 6. The D-106 column tie tunnel.
    tx0, tx1, ty0, ty1, tz0, tz1 = entry.D106["column_tunnel"]
    segs = C.ray(front, ((tx0 + tx1) / 2, 0.0, (tz0 + tz1) / 2), (0, 1, 0))
    blocked = [s for s in segs if s[1] > ty0 + 0.05 and s[0] < ty1 - 0.05]
    below = C.ray(front, ((tx0 + tx1) / 2, 0.0, tz0 - 1.0), (0, 1, 0))     # the column itself, under the tunnel
    column = any(a <= 40.0 + 1e-3 and b >= 48.0 - 1e-3 for a, b in below)
    r.check("column_tie_tunnel_open_through_column", not blocked and column,
            material_on_axis=[tuple(round(v, 2) for v in s) for s in segs],
            column_under_tunnel=[tuple(round(v, 2) for v in s) for s in below])

    # 7. Planted: the source module (no droid edits) still has the shelf.
    import body_v1_model as B
    src = [C.Leaf(p, C.place(n, loc), False) for p, n, loc in C._leaves(B.chassis_v1_reference())]
    src_front = C.find(src, LABEL).shape
    had = C.common(src_front, cut)
    r.check("planted_source_module_has_shelf", had > 500.0, shelf_material_mm3=round(had, 2))

    r.finish()


if __name__ == "__main__":
    main()

"""Check PCB-17's exported Nightly netlist and placed board against the D-116 contract."""

import json
import csv
import hashlib
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import kfile as K  # noqa: E402

TAPS = (("BM", "F1", "J1", "J2", "A"), ("BMINUS", "F2", "J3", "J4", "B"), ("BPLUS", "F3", "J5", "J6", "B"))


def main():
    # Always derive connectivity from the current schematic, not a stale export.
    name = "pcb-17-balance-fuse-cards"
    subprocess.run([K.CLI, "sch", "export", "netlist", "-o", str(HERE / f"{name}.net"),
                    str(HERE / f"{name}.kicad_sch")], check=True, capture_output=True)
    board_path = HERE / f"{name}.kicad_pcb"
    board = K.Board(board_path)
    footprints = {f["ref"]: f for f in board.footprints()}
    exported = K.parse((HERE / "pcb-17-balance-fuse-cards.net").read_text())
    actual = {(K.find(node, "ref")[1], K.find(node, "pin")[1]): K.find(net, "name")[1].lstrip("/")
              for net in K.find(exported, "nets")[1:] for node in K.find_all(net, "node")}
    pads = {ref: {p["num"]: p["at"] for p in f["pads"]} for ref, f in footprints.items()}
    refs_of = lambda net: {r for (r, _), v in actual.items() if v == net}
    checks = {}
    for tap, f, jc, jo, card in TAPS:
        checks[f"{tap}_cell_pad_to_fuse_pin1"] = actual.get((jc, "1")) == actual.get((f, "1")) == f"{tap}_CELL"
        checks[f"{tap}_fuse_pin2_to_fused_pad"] = actual.get((jo, "1")) == actual.get((f, "2")) == f"{tap}_FUSED"
        checks[f"{tap}_nets_touch_only_their_card"] = refs_of(f"{tap}_CELL") == {jc, f} and refs_of(f"{tap}_FUSED") == {f, jo}
        # Pin 1 (cell side) must face the card's BMS pad end: card A y 100, card B y 110.
        y1, y2 = pads[f]["1"][1], pads[f]["2"][1]
        checks[f"{tap}_pin1_toward_bms_pad_end"] = (y1 < y2) if card == "A" else (y1 > y2)
    checks["no_cell_net_shares_a_fused_net"] = len({v for v in actual.values()}) == 6
    board_nets = {(ref, p["num"]): (p["net"] or "").lstrip("/")
                  for ref, f in footprints.items() for p in f["pads"]}
    expected = {(ref, pin): f"{tap}_{side}"
                for tap, fuse, cell, fused, _ in TAPS
                for ref, pin, side in ((cell, "1", "CELL"), (fuse, "1", "CELL"),
                                       (fuse, "2", "FUSED"), (fused, "1", "FUSED"))}
    checks["exact_schematic_pin_contract"] = actual == expected
    checks["actual_board_pin_contract"] = board_nets == expected
    checks["six_bare_wire_pads_no_paste"] = all(
        footprints[ref]["pads"][0]["size"] == (2.5, 1.5)
        and set(footprints[ref]["pads"][0]["layers"]) == {"F.Cu", "F.Mask"}
        and {"exclude_from_bom", "exclude_from_pos_files"} <= set(footprints[ref]["attr"])
        for ref in ("J1", "J2", "J3", "J4", "J5", "J6"))
    tracks = [K.parse(raw) for raw in board.blocks("segment")]
    checks["six_0p8mm_front_tracks"] = len(tracks) == 6 and all(
        float(K.find(t, "width")[1]) == .8 and K.find(t, "layer")[1] == "F.Cu" for t in tracks)
    fab = HERE.parent / "fab" / "revA"
    with (fab / f"{name}-revA-bom.csv").open() as f:
        bom = list(csv.DictReader(f))
    checks["fab_bom_three_selected_fuses_only"] = len(bom) == 1 and (
        bom[0]["MPN"] == "0466001.NRHF" and bom[0]["Quantity"] == "3"
        and set(bom[0]["Designator"].split(",")) == {"F1", "F2", "F3"})
    with (fab / f"{name}-revA-pos.csv").open() as f:
        pos = list(csv.DictReader(f))
    checks["fab_positions_match_actual_board"] = len(pos) == 3 and {r["Ref"] for r in pos} == {"F1", "F2", "F3"} and all(
        r["Val"] == "0466001.NRHF 1A" and r["Side"] == "top"
        and abs(float(r["PosX"]) - (footprints[r["Ref"]]["at"][0] - 100)) < 1e-6
        and abs(float(r["PosY"]) - (110 - footprints[r["Ref"]]["at"][1])) < 1e-6
        and (float(r["Rot"]) - footprints[r["Ref"]]["rot"]) % 360 == 0 for r in pos)
    report = dict(board_sha256=hashlib.sha256(board_path.read_bytes()).hexdigest(), result="PASS" if all(checks.values()) else "FAIL", checks=checks)
    (HERE / "netlist-audit.json").write_text(json.dumps(report, indent=2) + "\n")
    print(f"{report['result']}: {sum(checks.values())}/{len(checks)}")
    for k, v in checks.items():
        print(("PASS " if v else "FAIL ") + k)
    raise SystemExit(0 if report["result"] == "PASS" else 1)


if __name__ == "__main__":
    main()

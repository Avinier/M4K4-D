"""Verify D-122 population and exports; optional baseline proves a value-only change."""
import argparse
import csv
import hashlib
import importlib
import json
import sys
from pathlib import Path

import kfile as K

ROOT = Path(__file__).resolve().parents[1]
PART = "SN65HVD31DR"
BOARDS = [
    ("pcb-09-c0-link-adapter", "B", ("U1", "U2"), "+3V3_PI", "layout_pcb09"),
    ("pcb-10-c3-carrier", "A", ("U2",), "+3V3", "export_revA"),
    ("pcb-12-c2-head-carrier", "A", ("U2",), "+3V3", "layout_pcb12"),
]


def pin_nets(path):
    netlist = K.parse(path.read_text())
    return {(K.find(node, "ref")[1], K.find(node, "pin")[1]):
            K.find(net, "name")[1].lstrip("/")
            for net in K.find(netlist, "nets")[1:]
            for node in K.find_all(net, "node")}


def csv_rows(path):
    with path.open() as f:
        return list(csv.DictReader(f))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--baseline", type=Path)
    args = ap.parse_args()
    reports = []
    for name, rev, refs, rail, module in BOARDS:
        design = ROOT / name / "design"
        board_path = design / (name + ".kicad_pcb")
        board = K.Board(board_path)
        sch = K.parse((design / (name + ".kicad_sch")).read_text())
        symbols = {next(p[2] for p in K.find_all(s, "property") if p[1] == "Reference"): s
                   for s in K.find_all(sch, "symbol")}
        footprints = {next(p[2] for p in K.find_all(n, "property") if p[1] == "Reference"): n
                      for n in map(K.parse, board.blocks("footprint"))}
        nets = pin_nets(design / (name + ".net"))
        fab = ROOT / name / "fab" / ("rev" + rev)
        bom = csv_rows(fab / f"{name}-rev{rev}-bom.csv")
        pos = csv_rows(fab / f"{name}-rev{rev}-pos.csv")
        sys.path.insert(0, str(design))
        mpn = importlib.import_module(module).MPN
        sys.path.pop(0)
        checks = {}
        for ref in refs:
            props = lambda n: {p[1]: p[2] for p in K.find_all(n, "property")}
            checks[ref + "_value_and_MPN"] = (
                props(symbols[ref])["Value"] == props(footprints[ref])["Value"] == mpn[ref][0] == PART)
            checks[ref + "_symbol_retained"] = K.find(symbols[ref], "lib_id")[1] == "Interface_UART:THVD1451D"
            checks[ref + "_VCC_3V3"] = nets[(ref, "1")] == board.pad(ref, "1")["net"].lstrip("/") == rail
            checks[ref + "_GND"] = nets[(ref, "4")] == "GND"
            checks[ref + "_all_eight_pins_match"] = all(
                board.pad(ref, pin)["net"].lstrip("/") == nets[(ref, str(pin))] for pin in range(1, 9))
            br = [r for r in bom if ref in r["Designator"].split(",")]
            pr = [r for r in pos if r["Ref"] == ref]
            checks[ref + "_exported_part"] = (len(br) == len(pr) == 1 and
                br[0]["MPN"] == br[0]["Comment"] == pr[0]["Val"] == PART)
        if name.startswith("pcb-10"):
            assembled = {r for row in bom for r in row["Designator"].split(",")} | {r["Ref"] for r in pos}
            for ref in ("R18", "R19"):
                checks[ref + "_DNP"] = ("dnp" in K.find(footprints[ref], "attr") and
                    K.find(symbols[ref], "dnp") == ["dnp", "yes"] and ref not in assembled)
        checks["revision_unchanged"] = K.find(K.find(sch, "title_block"), "rev")[1] == rev
        checks["ERC_clean"] = "ERC messages: 0  Errors 0  Warnings 0" in (design / "schematic-erc.rpt").read_text()
        drc_file = "layout-drc.json" if name.startswith("pcb-09") else "review-drc.json"
        drc = json.loads((design / drc_file).read_text())
        checks["DRC_electrically_clean"] = not (drc.get("unconnected_items") or drc.get("schematic_parity") or
            [v for v in drc["violations"] if v["severity"] == "error"])
        checks["only_existing_library_warnings"] = all(v["type"] == "lib_footprint_mismatch" for v in drc["violations"])
        if args.baseline:
            baseline = args.baseline / name
            checks["board_bytes_unchanged_except_value"] = board_path.read_bytes() == (
                baseline / board_path.name).read_bytes().replace(b"THVD1451DR", PART.encode())
            checks["all_netlist_connections_unchanged"] = nets == pin_nets(baseline / (name + ".net"))
            old_drc = json.loads((baseline / drc_file).read_text())
            signature = lambda d: sorted((v["severity"], v["type"]) for v in d["violations"])
            checks["DRC_findings_unchanged"] = signature(drc) == signature(old_drc)
        reports.append(dict(board=name, checks=checks, pin_maps={ref: {str(p): nets[(ref, str(p))] for p in range(1, 9)} for ref in refs},
                            board_sha256=hashlib.sha256(board_path.read_bytes()).hexdigest(),
                            result="PASS" if all(checks.values()) else "FAIL"))
    report = dict(decision="D-122", result="PASS" if all(r["result"] == "PASS" for r in reports) else "FAIL", boards=reports)
    (ROOT / "d122-regeneration-audit.json").write_text(json.dumps(report, indent=2) + "\n")
    for r in reports:
        print(r["board"], r["result"], [k for k, v in r["checks"].items() if not v])
    assert report["result"] == "PASS", "D-122 checks failed"


if __name__ == "__main__":
    main()

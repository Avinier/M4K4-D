"""Refresh assembly selections and build the first-batch lab handoff.

Does not regenerate copper, place an order, or create production panel tooling.
Run with Python 3 from any directory. The per-board assembly-parts.json files
are the durable component selections; board files remain the value authority.
"""
import csv
import hashlib
import json
import shutil
import zipfile
from pathlib import Path

import kfile as K

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "fab-handoff"
NUMBERS = ("08", "09", "10", "11", "12", "15", "17")
HOLDS = {
    "10": "Rev B only (D-142, 2026-12-14): rev A is superseded, do not quote it. No pre-order hold since D-143 (the builder's DevKitC has Espressif's v1.1 layout). Quote and supplier CAM/DFM review only; separate production release required. MPU-6050 N10 is acceptance after arrival.",
    "12": "No pre-order hold since D-147 (2026-12-20): the yaw servo (ST3215-HS) on the 3.3 V bus and the builder's ESP32-S3-Zero both passed on the bench. The lab BOM/CPL omit U1 and R7: the builder fits U1, and fits R7 (0 ohm or 10 ohm) by hand at bring-up. Quote and supplier CAM/DFM review only; separate production release required.",
}


def rows(path):
    with path.open(newline="") as f:
        reader = csv.DictReader(f)
        return reader.fieldnames, list(reader)


def write_csv(path, fields, data):
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(data)


def prepare():
    OUT.mkdir(exist_ok=True)
    package = OUT / "boards"
    # This directory contains only generated handoff copies.
    if package.exists():
        shutil.rmtree(package)
    package.mkdir()
    drawings = OUT / "wire-pad-drawings"
    drawings.mkdir(exist_ok=True)
    for number in ("11", "15"):
        source, = ROOT.glob(f"pcb-{number}-*")
        for suffix in ("png", "svg"):
            drawing = source / f"wire-pad-assembly.{suffix}"
            if drawing.exists():
                shutil.copy2(drawing, drawings / f"PCB-{number}-wire-pad-assembly.{suffix}")
    inventory, population = [], []
    for number in NUMBERS:
        board_dir, = ROOT.glob(f"pcb-{number}-*")
        stem = board_dir.name
        rev = "revB" if number in ("08", "09", "10") else "revA"
        fab = board_dir / "fab" / rev
        board = K.Board(board_dir / "design" / f"{stem}.kicad_pcb")
        footprints = {}
        for raw in board.blocks("footprint"):
            node = K.parse(raw)
            props = {p[1]: p[2] for p in K.find_all(node, "property")}
            footprints[props["Reference"]] = (props, K.find(node, "attr") or [])
        selection_path = board_dir / "design" / "assembly-parts.json"
        selections = json.loads(selection_path.read_text()) if selection_path.exists() else {}
        bom_path = fab / f"{stem}-{rev}-bom.csv"
        fields, bom = rows(bom_path)
        if "LCSC Part #" not in fields:
            fields.append("LCSC Part #")
        for row in bom:
            refs = [r.strip() for r in row["Designator"].split(",")]
            assert len(refs) == int(row["Quantity"]), (stem, row)
            values = {footprints[r][0]["Value"] for r in refs}
            assert len(values) == 1, (stem, refs, values)
            for r in refs:
                assert "dnp" not in footprints[r][1], (stem, r)
            if selections:
                parts = {tuple(selections[r]) for r in refs}
                assert len(parts) == 1, (stem, refs, parts)
                row["MPN"], row["Manufacturer"], row["LCSC Part #"] = parts.pop()
            # Keep the PCB-09 power-rating requirement in its BOM comment.
            if number == "15":
                row["Comment"] = values.pop()
            assert row["MPN"] or row.get("LCSC Part #"), (stem, refs, "unselected part")
        if selections:
            write_csv(bom_path, fields, bom)
        pos_path = fab / f"{stem}-{rev}-pos.csv"
        pos_fields, pos = rows(pos_path)
        for row in pos:
            assert row["Ref"] in footprints
            row["Val"] = footprints[row["Ref"]][0]["Value"]
        if number == "15":
            write_csv(pos_path, pos_fields, pos)
        bom_refs = {r.strip() for row in bom for r in row["Designator"].split(",")}
        assert bom_refs == {row["Ref"] for row in pos}, stem
        cpl_fields, cpl = rows(fab / f"{stem}-{rev}-cpl-jlcpcb.csv")
        assert bom_refs == {row["Designator"] for row in cpl}, stem

        # U1 module is installed by the builder; R7 is selected during bring-up.
        later = {"U1", "R7"} if number == "12" else set()
        lab_bom = []
        for row in bom:
            selected = [r.strip() for r in row["Designator"].split(",") if r.strip() not in later]
            if selected:
                lab_bom.append(dict(row, Designator=",".join(selected), Quantity=str(len(selected))))
        dest = package / f"PCB-{number}-{rev}"
        dest.mkdir()
        notice = "QUOTE / CAM REVIEW ONLY — NOT AUTHORIZED FOR PRODUCTION\n\n"
        notice += HOLDS.get(number, "This handoff requests a quote; it is not a fabrication or assembly order.")
        notice += "\nQuoted quantity: 3. Production authorization: NONE. Do not build from this package without a separate release.\n"
        (dest / "QUOTE-ONLY.txt").write_text(notice)
        gerbers = fab / f"{stem}-{rev}-gerbers.zip"
        shutil.copy2(gerbers, dest / gerbers.name)
        write_csv(dest / "lab-bom.csv", fields, lab_bom)
        write_csv(dest / "lab-pos.csv", pos_fields, [r for r in pos if r["Ref"] not in later])
        write_csv(dest / "lab-cpl-jlcpcb.csv", cpl_fields, [r for r in cpl if r["Designator"] not in later])
        lab_refs = {r.strip() for row in lab_bom for r in row["Designator"].split(",")}
        assert lab_refs == {r["Ref"] for r in pos if r["Ref"] not in later}
        for ref in sorted(bom_refs | ({"U1"} if number == "10" else set())):
            action = "LAB FIT"
            supply = "Lab procure exact BOM part; quote availability"
            if ref in later or (number == "10" and ref == "U1"):
                action, supply = "BUILDER FIT", "Builder module" if ref == "U1" else "Select R7 after return-current measurements; leave lab position empty"
            elif (number == "09" and ref in ("J1", "U1", "U2")) or (number in ("10", "12") and ref == "U2") or (number == "15" and ref == "U1") or (number == "17" and ref.startswith("F")):
                supply = "Builder consignment intended; reconcile received quantity with 3-set quote; quote shortfall separately"
            elif number == "10" and ref == "U3":
                supply = "Special procurement or consignment; quote TPS3436CCCBGDDFRQ1 explicitly"
            if number == "09" and ref == "J1":
                supply = "Builder consignment: 3 SSW-120-01-T-D ordered, in transit (2026-12-13); exactly 3 for 3 sets, no attrition spare. Confirm any attrition allowance in the quote."
            if (number == "09" and ref in ("U1", "U2")) or (number in ("10", "12") and ref == "U2"):
                supply = "Builder consignment: 12 SN65HVD31DR ordered for PCB-09 U1/U2, PCB-10 U2 and PCB-12 U2, in transit (2026-12-13); exactly one per position for 3 sets, no attrition spare. Confirm any attrition allowance in the quote."
            if number == "15" and ref == "U1":
                supply = "Builder consignment: 3 DRV5055Z3QDBZR ordered (2026-11-24), receipt unconfirmed; exactly 3 for 3 sets, no attrition spare. Confirm any attrition allowance in the quote."
            population.append({"Board": f"PCB-{number}", "Reference": ref, "Value": footprints[ref][0]["Value"], "Action": action, "Supply": supply})
        for file in sorted(dest.iterdir()):
            inventory.append({"path": str(file.relative_to(OUT)), "sha256": hashlib.sha256(file.read_bytes()).hexdigest()})
    write_csv(OUT / "assembly-responsibility.csv", ["Board", "Reference", "Value", "Action", "Supply"], population)
    write_csv(OUT / "release-status.csv", ["Board", "Quoted sets", "Production authorization", "Hold / restriction"], [
        {"Board": f"PCB-{n}", "Quoted sets": 3, "Production authorization": "NONE — QUOTE ONLY",
         "Hold / restriction": HOLDS.get(n, "Quote and supplier CAM/DFM review only; separate production release required.")}
        for n in NUMBERS
    ])
    (OUT / "file-manifest.json").write_text(json.dumps(inventory, indent=2) + "\n")
    archive = OUT / "makad-first-batch-lab-handoff.zip"
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as z:
        for file in sorted(OUT.rglob("*")):
            if file.is_file() and file != archive:
                z.write(file, file.relative_to(OUT))
    print(f"Prepared {len(NUMBERS)} designs; BOM/position/CPL reference sets match. {archive}")


if __name__ == "__main__":
    prepare()

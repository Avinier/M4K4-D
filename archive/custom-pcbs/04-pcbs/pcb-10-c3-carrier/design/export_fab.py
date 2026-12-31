"""Reproducible fabrication outputs for the current revision (REV); refuses electrical errors.

Rev A outputs (fab/revA, cad/...-revA.step) came from export_revA.py at the rev A commit; rev B (D-142) from this file.

Library-copy warnings from Fab label/model edits remain explicitly reported.
"""
import json
import re
from pathlib import Path
from review_corrections import K, HERE, BOARD
REV="revB"
FAB=HERE.parent/"fab"/REV
STEP=HERE.parent/f"cad/pcb-10-c3-carrier-{REV}.step"
LAYERS="F.Cu,In1.Cu,In2.Cu,B.Cu,F.Mask,B.Mask,F.Paste,B.Paste,F.Silkscreen,B.Silkscreen,Edge.Cuts"
MPN=json.loads((HERE/"assembly-parts.json").read_text())
def export(include_step=True):
    """Fab outputs and the board STEP, with the established board-local fabrication origin."""
    import csv
    import shutil
    import subprocess
    import zipfile
    run = lambda *a: subprocess.run([K.CLI, *a, str(BOARD)], check=True, capture_output=True, text=True)
    gerb = FAB / "gerbers"
    shutil.rmtree(gerb, ignore_errors=True)
    gerb.mkdir(parents=True)
    run("pcb", "export", "gerbers", "--layers", LAYERS, "--use-drill-file-origin", "-o", str(gerb) + "/")
    run("pcb", "export", "drill", "--format", "excellon", "--excellon-units", "mm", "--drill-origin", "plot",
        "--excellon-separate-th", "--generate-map", "--map-format", "pdf", "-o", str(gerb) + "/")
    pos = FAB / f"pcb-10-c3-carrier-{REV}-pos.csv"
    run("pcb", "export", "pos", "--side", "both", "--format", "csv", "--units", "mm", "--use-drill-file-origin",
        "--exclude-dnp", "-o", str(pos))
    with open(pos) as f:
        rows=list(csv.DictReader(f))
    rows=[r for r in rows if r["Ref"] in MPN]
    with open(pos,"w",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        writer.writeheader();writer.writerows(rows)
    with open(pos) as f, open(FAB / f"pcb-10-c3-carrier-{REV}-cpl-jlcpcb.csv", "w", newline="") as g:
        w = csv.writer(g)
        w.writerow(["Designator", "Mid X", "Mid Y", "Layer", "Rotation"])
        for row in csv.DictReader(f):
            w.writerow([row["Ref"], f"{float(row['PosX']):.4f}mm", f"{float(row['PosY']):.4f}mm",
                        "Top" if row["Side"] == "top" else "Bottom", f"{float(row['Rot']):g}"])
    b = K.Board(BOARD)
    groups = {}
    for raw in b.blocks("footprint"):
        n = K.parse(raw)
        attr = K.find(n, "attr") or []
        if "exclude_from_bom" in attr or "board_only" in attr or "dnp" in attr:
            continue
        props = {p[1]: p[2] for p in K.find_all(n, "property")}
        ref = props["Reference"]
        if ref not in MPN:
            continue
        groups.setdefault((props["Value"], n[1], *MPN[ref]), []).append(ref)
    natural = lambda r: (re.match(r"\D+", r).group(0), int(re.search(r"\d+", r).group(0)))
    with open(FAB / f"pcb-10-c3-carrier-{REV}-bom.csv", "w", newline="") as g:
        w = csv.writer(g, quoting=csv.QUOTE_ALL)
        w.writerow(["Comment", "Designator", "Footprint", "Quantity", "MPN", "Manufacturer", "LCSC Part #"])
        for (val, fp, mpn, mfr, lcsc), refs in sorted(groups.items(), key=lambda kv: natural(sorted(kv[1], key=natural)[0])):
            refs = sorted(refs, key=natural)
            w.writerow([val, ",".join(refs), fp, len(refs), mpn, mfr, lcsc])
    with zipfile.ZipFile(FAB / f"pcb-10-c3-carrier-{REV}-gerbers.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(gerb.iterdir()):
            if f.suffix != ".pdf":
                z.write(f, f.name)
    # --user-origin 0x0mm: STEP (X, Y) = (KiCad x, -y); check_pcb08_step_fit.py maps it to world.
    if include_step:
        run("pcb", "export", "step", "--subst-models", "--force", "--user-origin", "0x0mm", "-o", str(STEP))
    print("exported", FAB, STEP if include_step else "(STEP unchanged; value-only export)")


if __name__=="__main__":
    result=K.drc(BOARD,HERE/"review-drc.json")
    errors=[r for key in ("violations","unconnected_items","schematic_parity") for r in result["report"].get(key,[]) if r.get("severity")=="error"]
    assert not errors,errors
    assert not [r for r in result["report"].get("violations",[]) if r["type"] != "lib_footprint_mismatch"], "Resolve non-library warnings before export"
    export()
    import subprocess
    for kind,args in (("netlist",[]),("pdf",[])):
        subprocess.run([K.CLI,"sch","export",kind,"-o",str(HERE/("pcb-10-c3-carrier.net" if kind=="netlist" else "pcb-10-c3-carrier-schematic.pdf")),str(HERE/"pcb-10-c3-carrier.kicad_sch")],check=True,capture_output=True)

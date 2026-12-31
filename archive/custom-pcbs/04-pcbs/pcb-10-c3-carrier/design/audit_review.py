"""Check review population, diode polarity and matching PCB-10 assembly outputs."""
import csv
import json
from review_corrections import K, HERE, BOARD
from export_fab import REV

b = K.Board(BOARD)
n = K.parse((HERE / "pcb-10-c3-carrier.net").read_text())
nets = {K.find(a, "name")[1]: {(K.find(x, "ref")[1], K.find(x, "pin")[1])
        for x in K.find_all(a, "node")} for a in K.find(n, "nets")[1:]}
footprints = {next(p[2] for p in K.find_all(K.parse(raw), "property")
                  if p[1] == "Reference"): K.parse(raw) for raw in b.blocks("footprint")}
fab = HERE.parent / "fab" / REV
with (fab / f"pcb-10-c3-carrier-{REV}-bom.csv").open() as f:
    bom = list(csv.DictReader(f))
with (fab / f"pcb-10-c3-carrier-{REV}-cpl-jlcpcb.csv").open() as f:
    cpl = list(csv.DictReader(f))
br = {ref for row in bom for ref in row["Designator"].split(",")}
cr = {row["Designator"] for row in cpl}
checks = {
    "D1_anode_input": {("D1", "2"), ("J1", "1")} <= nets["/+5V_IN"],
    "D1_cathode_devkit": ("D1", "1") in nets["/+5V_DK"],
    "J12_DNP": "dnp" in (K.find(footprints["J12"], "attr") or []),
    "ready_R42_retained": "R42" in br,
    "ready_R43_retained": "R43" in br,
    "J12_absent_assembly": "J12" not in br | cr,
    "assembly_sets_match": br == cr,
    "assembly_count": len(br) == 65,
}
result = dict(checks=checks, result="PASS" if all(checks.values()) else "FAIL",
              bom_rows=len(bom), assembled_parts=len(br))
(HERE / "review-audit.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
assert all(checks.values()), result

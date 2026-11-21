"""Repeatable PCB-10 review changes; retain the existing hand-routed copper."""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import kfile as K

BOARD = HERE / "pcb-10-c3-carrier.kicad_pcb"


def main():
    sch = K.Board(HERE / "pcb-10-c3-carrier.kicad_sch")
    for raw in sch.blocks("symbol"):
        n = K.parse(raw)
        if any(p[1:3] == ["Reference", "J12"] for p in K.find_all(n, "property")):
            sch.text = sch.text.replace(raw, raw.replace("(dnp no)", "(dnp yes)"))
    sch.save()
    b = K.Board(BOARD)
    for raw in b.blocks("footprint"):
        n = K.parse(raw)
        ref = next(p[2] for p in K.find_all(n, "property") if p[1] == "Reference")
        if ref == "J12":
            attr = re.search(r"\(attr [^)]*\)", raw).group()
            if "dnp" not in attr:
                b.text = b.text.replace(raw, raw.replace(attr, attr[:-1] + " dnp)"))
        elif ref == "J1":
            b.text = b.text.replace(raw, raw.replace('(layer "F.SilkS")', '(layer "F.Fab")'))
    b._index()
    b.drop(lambda kind, raw: kind == "gr_text" and K.GEN in raw)
    labels = [("J10-1",105.5,137.5,0),
              ("+5V",112,142.2,0),("J10-8",119,145.9,0),
              ("J10-12",130,145.8,0),("DNP",130,142,0)]
    for ref in ("J2","J3","J4","J5","J6","J7","J10"):
        fp = b.fp(ref)
        labels.append(("J10-"+ref[1:],fp["at"][0],fp["at"][1] if ref == "J6" else fp["at"][1]+4.1 if ref == "J5" else fp["at"][1]-3.6,0))
    for ref,x,y,angle in [("TP2",104.2,131,90),
                          ("TP3",105.1,127.6,0),("TP4",105.1,124.2,0),
                          ("TP9",149.6,101.2,0),("TP10",104.7,115,0),
                          ("TP11",155.6,130.4,0),("TP12",160.7,128.4,0)]:
        net=b.pad(ref,"1")["net"].lstrip("/")
        labels.append((net,x,y,angle))
    for name,x,y,angle in labels:
        b.add(f'(gr_text "{name}" (at {x} {y} {angle}) (layer "F.SilkS") '
              f'(uuid "{K.gen_uuid(f"review/{name}/{x}/{y}")}") '
              '(effects (font (size 1 1) (thickness 0.16))))')
    b.add(f'(gr_text "J10-1: 1 +5V / 2 GND" (at 115 137 0) (layer "B.SilkS") '
          f'(uuid "{K.gen_uuid("review/power_back")}") '
          '(effects (font (size 1 1) (thickness 0.16)) (justify mirror)))')
    for name,x,y in [("PCB-10 A",150,120),("J10-6",123,139),("J10-8",119,145.9),("J10-12 DNP",130,145.9)]:
        b.add(f'(gr_text "{name}" (at {x} {y} 0) (layer "B.SilkS") '
              f'(uuid "{K.gen_uuid(f"review/back/{name}")}") '
              '(effects (font (size 1 1) (thickness 0.16)) (justify mirror)))')
    b.save()
    result=K.drc(BOARD,HERE/"review-drc.json")
    print({k:v for k,v in result.items() if k!="report"})
    print(K.summary(result["report"],100))
    errors=[r for key in ("violations","unconnected_items","schematic_parity")
            for r in result["report"].get(key,[]) if r.get("severity")=="error"]
    if errors:
        raise SystemExit("Review board has electrical errors")


if __name__ == "__main__":
    main()

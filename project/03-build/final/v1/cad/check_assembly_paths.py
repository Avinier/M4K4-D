"""Can each part physically get to its place, in the order it is fitted? (D-151 follow-up, 2026-12-27)

The other checks test the finished robot. This one takes a part (or a bench-built unit), leaves on the
robot only what is already fitted at that step, and searches every straight-line and dog-leg route out:
the parts are voxelised and their overlap is computed for every translation at once (FFT), then the
collision-free region connected to the installed pose is followed to the edge of the search box.

Each row states what should be true: `free` rows are the order to build in, `trapped` rows are known
traps (fit that part earlier). A row fails when the CAD no longer agrees.

Limits: translation only (no tilting), rigid parts, nominal sizes, no hands or loose wires. A voxel is
0.2-1.0 mm, so rows closer than that were also checked with exact Booleans (see ../assembly-path-audit.md).

Run from this folder with the legacy runtime (see ../README.md). The first run, or any run after a CAD
source changed, builds the solids (about 3 min, cached in __cadgen__/assembly-paths); then about 1 min.
"""
import json
import multiprocessing
import os
import re
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CADS = [ROOT / "03-head/v1/cad", ROOT / "02-body/v1/cad", ROOT / "01-chassis/v1/cad", HERE]
CACHE = HERE / "__cadgen__" / "assembly-paths"
for p in CADS:
    sys.path.insert(0, str(p))

import numpy as np
import scipy.fft as sf
from scipy.ndimage import label as components
import vtk
from vtk.util.numpy_support import vtk_to_numpy
from OCP.BinTools import BinTools
from OCP.Bnd import Bnd_Box
from OCP.BRep import BRep_Tool
from OCP.BRepAlgoAPI import BRepAlgoAPI_Common
from OCP.BRepBndLib import BRepBndLib
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox
from OCP.gp import gp_Pnt
from OCP.TopAbs import TopAbs_FACE, TopAbs_REVERSED, TopAbs_SOLID
from OCP.TopExp import TopExp_Explorer
from OCP.TopLoc import TopLoc_Location
from OCP.TopoDS import TopoDS, TopoDS_Shape


# --- Cached world-frame solids ------------------------------------------------------------------
def build(which):
    import module_checks as C
    from build123d import Compound, Location
    out = CACHE / which
    out.mkdir(parents=True, exist_ok=True)
    if which == "body":
        _, _, leaves = C.droid_tree(revb_pcb09=True)
    else:
        entry = C.load_entry()
        if which == "yaw":
            parts = entry._body.yaw_drive_moving_parts()
            tree = Compound(children=parts)
        else:
            import layout_model as m
            from inspection_scene import parts_scene
            head = Compound(label="Head v1", children=[*parts_scene(m.build_parts(catalog=False)).children])
            tree = Compound(label="t", children=[head.moved(Location(entry.HEAD_ORIGIN_IN_CHASSIS))])
        tree = entry._apply_droid_cuts(tree, strict=False)
        leaves = [C.Leaf(p, C.place(n, loc), False) for p, n, loc in C._leaves(tree)]
    index = []
    for i, lf in enumerate(leaves):
        if lf.shape.wrapped is None or lf.shape.wrapped.IsNull():
            continue
        BinTools.Write_s(lf.shape.wrapped, str(out / f"{i:05d}.bin"))
        index.append(dict(f=f"{which}/{i:05d}.bin", full="/".join(lf.path), name=lf.label, box=list(lf.box), vendor=lf.vendor))
    (out / "index.json").write_text(json.dumps(index))


def refresh():
    newest = max(f.stat().st_mtime for d in CADS for f in d.glob("*.py") if not f.name.startswith("check_"))
    stale = [w for w in ("body", "head", "yaw")
             if not (CACHE / w / "index.json").exists() or (CACHE / w / "index.json").stat().st_mtime < newest]
    env = dict(os.environ, MAKAD_RELIEF_SERIAL="1")
    jobs = [(w, subprocess.Popen([sys.executable, __file__, "--build", w], env=env)) for w in stale]
    for w, j in jobs:
        assert j.wait() == 0, f"building {w} failed"


def load(which):
    return json.loads((CACHE / which / "index.json").read_text())


_shapes = {}


def shape(r):
    if "shape" in r:
        return r["shape"]
    if r["f"] not in _shapes:
        if r["vendor"]:                       # vendor boards as boxes (pi-step-stalls-clash-checks)
            s = BRepPrimAPI_MakeBox(gp_Pnt(*r["box"][:3]), gp_Pnt(*r["box"][3:])).Shape()
        else:
            s = TopoDS_Shape()
            BinTools.Read_s(s, str(CACHE / r["f"]))
        _shapes[r["f"]] = s
    return _shapes[r["f"]]


# --- Escape search --------------------------------------------------------------------------------
def explore(s, kind):
    e = TopExp_Explorer(s, kind)
    while e.More():
        yield e.Current()
        e.Next()


def polydata(s):
    BRepMesh_IncrementalMesh(s, .05, False, .3, True)
    pts, cells, n = vtk.vtkPoints(), vtk.vtkCellArray(), 0
    for face in explore(s, TopAbs_FACE):
        face, loc = TopoDS.Face_s(face), TopLoc_Location()
        t = BRep_Tool.Triangulation_s(face, loc)
        if t is None:
            continue
        for i in range(1, t.NbNodes() + 1):
            p = t.Node(i).Transformed(loc.Transformation())
            pts.InsertNextPoint(p.X(), p.Y(), p.Z())
        for i in range(1, t.NbTriangles() + 1):
            a, b, c = t.Triangle(i).Get()
            if face.Orientation() == TopAbs_REVERSED:
                a, b = b, a
            cells.InsertNextCell(3)
            for k in (a, b, c):
                cells.InsertCellPoint(n + k - 1)
        n += t.NbNodes()
    pd = vtk.vtkPolyData()
    pd.SetPoints(pts)
    pd.SetPolys(cells)
    clean = vtk.vtkCleanPolyData()
    clean.SetInputData(pd)
    clean.SetTolerance(1e-6)
    clean.Update()
    return clean.GetOutput()


def voxels(parts, org, dim, h):
    g = np.zeros(dim, bool)
    for r in parts:
        b = r["box"]
        lo = np.maximum(0, np.floor((np.array(b[:3]) - org) / h).astype(int) - 1)
        hi = np.minimum(dim, np.ceil((np.array(b[3:]) - org) / h).astype(int) + 1)
        if (hi <= lo).any():
            continue
        d = hi - lo
        for s in list(explore(shape(r), TopAbs_SOLID)) or [shape(r)]:
            st = vtk.vtkPolyDataToImageStencil()
            st.SetInputData(polydata(s))
            st.SetOutputSpacing(h, h, h)
            st.SetOutputOrigin(*(org + (lo + .5) * h))
            st.SetOutputWholeExtent(0, int(d[0]) - 1, 0, int(d[1]) - 1, 0, int(d[2]) - 1)
            im = vtk.vtkImageStencilToImage()
            im.SetInputConnection(st.GetOutputPort())
            im.SetInsideValue(1)
            im.SetOutsideValue(0)
            im.SetOutputScalarTypeToUnsignedChar()
            im.Update()
            a = vtk_to_numpy(im.GetOutput().GetPointData().GetScalars()).reshape(d[2], d[1], d[0]).transpose(2, 1, 0)
            g[lo[0]:hi[0], lo[1]:hi[1], lo[2]:hi[2]] |= a.astype(bool)
    return g


def escape(movers, fixed, h, reach, tol):
    """(can it leave, straight free travel per direction in mm). `tol` mm3 of overlap is allowed on top
    of what the installed pose already has (threads in inserts, line contacts)."""
    boxes = np.array([m["box"] for m in movers])
    lo, hi = boxes[:, :3].min(0), boxes[:, 3:].max(0)
    n = int(round(reach / h))
    mo = np.floor(lo / h) * h - h
    md = np.ceil((hi - mo) / h).astype(int) + 1
    fo, fd = mo - n * h, md + 2 * n
    near = [f for f in fixed if all(f["box"][i] < hi[i] + reach and f["box"][i + 3] > lo[i] - reach for i in range(3))]
    size = [sf.next_fast_len(int(x), real=True) for x in fd]
    fm = sf.rfftn(voxels(movers, mo, md, h).astype(np.float32), size, workers=2)
    ff = sf.rfftn(voxels(near, fo, fd, h).astype(np.float32), size, workers=2)
    over = sf.irfftn(ff * np.conj(fm), size, workers=2)[:2 * n + 1, :2 * n + 1, :2 * n + 1] * h ** 3
    free = over <= over[n, n, n] + tol
    lab, _ = components(free)
    comp = lab == lab[n, n, n]
    out = any(comp.take(k, ax).any() for ax in range(3) for k in (0, -1))
    travel = {}
    for ax in range(3):
        for sign in (-1, 1):
            i, c = np.array([n, n, n]), 0
            while c < n:
                i[ax] += sign
                if not free[tuple(i)]:
                    break
                c += 1
            travel["-+"[sign > 0] + "XYZ"[ax]] = "out" if c == n else round(c * h, 1)
    return out, travel


# --- What is on the robot -------------------------------------------------------------------------
def steps():
    B, H, Y = load("body"), load("head"), load("yaw")
    sel = lambda parts, *pats: [r for p in pats for r in parts if re.search(p, r["full"])]
    without = lambda parts, *drop: [r for r in parts if not any(r is d for grp in drop for d in grp)]
    skip = re.compile("RESERVE|KEEP_?OUT|CORRIDOR|HARNESS|OVERLAY|PHYSICS|SWEEP|ENVELOPE_CHECK|MATED_PLUG|TIE_E|CSI_ROUTE")
    P = [r for r in B if not skip.search(r["full"].upper())]
    b, hd, yw = (lambda *p: sel(P, *p)), (lambda *p: sel(H, *p)), (lambda *p: sel(Y, *p))
    rows = []

    def row(phase, part, state, movers, fixed, want, h=.4, reach=25., tol=2.):
        rows.append(dict(phase=phase, part=part, state=state, movers=movers, fixed=without(fixed, movers), want=want, h=h, reach=reach, tol=tol))

    chassis = without(b("CHASSIS_V1_REFERENCE", "J_(BAT|CHASSIS|S18_[HY])_.*CHASSIS_HALF", "M7_MPU6050_(BREAKOUT|QFN)"), [])

    # Axle: split cap (D-151)
    cap = b("AXLE_BEARING_CAP_L$")[0]

    def half(x0, x1, name):
        s = BRepAlgoAPI_Common(shape(cap), BRepPrimAPI_MakeBox(gp_Pnt(x0, 80, 20), gp_Pnt(x1, 95, 65)).Shape()).Shape()
        bb = Bnd_Box()
        BRepBndLib.Add_s(s, bb, False)
        return dict(name=name, full=name, shape=s, box=list(bb.Get()), vendor=False)
    front, rear = half(.5, 30, "cap half front"), half(-30, -.5, "cap half rear")
    stub, housing, capscr = b("WHEEL_L_STUB", "BEARING_PAIR_L"), b("AXLE_BEARING_HOUSING_L"), b("AXLE_CAP_SCREW_M3X16_L")
    scr = lambda *n: [r for r in capscr if r["name"][-1] in n]
    wheel = b("/WHEEL_L/WHEEL_L_(RIM|TYRE|CLAMP|RING)")
    carrier = without(chassis, [cap], capscr, b("/WHEEL_L/"), stub, housing)
    row("axle", "whole cap", "stub + bearings in", [cap], carrier + stub + housing, "trapped", .25, 18, .3)
    row("axle", "one M3x16 cap screw", "stub already in the housing", scr("1"), carrier + stub + housing + [front, rear], "trapped", .2, 20, .6)
    row("axle", "front cap half with its 2 screws", "sideways onto stub + bearings, housing off", [front] + scr("1", "4"), stub, "free", .2, 20, .6)
    row("axle", "rear cap half with its 2 screws", "same, front half on", [rear] + scr("2", "3"), stub + [front] + scr("1", "4"), "free", .2, 20, .6)
    row("axle", "stub + bearings + halves + 4 screws", "together into the housing on the plate", stub + [front, rear] + capscr, carrier + housing, "free", .25, 22, 3)
    row("axle", "wheel", "cap and housing on", wheel, carrier + stub + housing + [front, rear] + capscr, "free", .6, 30, 4)

    # Body frame on the chassis
    frame, foot, pins = b("BODY_FRAME_MAIN_PRINT$"), b("FOOT_CASSETTE$", "BODY_CASSETTE_INSERT", "M4_NUT_4$"), b("LOCATING_PIN_1$")
    row("body", "front-left foot", "body frame already on", foot, chassis + frame, "trapped", .4, 25)
    row("body", "front-left foot", "before the body frame, from the left", foot, chassis, "free", .4, 25)
    row("body", "body frame", "over the foot already in place", frame, chassis + foot + pins, "free", .6, 30, 4)
    for i in (1, 2, 3):
        row("body", f"M4 bolt {i}", "frame on, from above", b(f"BODY_CHASSIS_M4_(SHANK|HEAD)_{i}$"), chassis + frame + foot, "free", .4, 40, 3)
    row("body", "M4 bolt 4", "from below", b("BODY_CHASSIS_M4_(SHANK|HEAD)_4$"), chassis + frame + foot[:1], "free", .3, 25)

    # Yaw stage
    unit = b("YAW_SERVO_ST3215_HS_STEP", "YAW_DRIVE_HUB", "YAW_PINION_SHAFT")
    bearing, yhouse = b("YAW_BEARING_61810"), b("YAW_CARTRIDGE_HOUSING")
    clamp = b("YAW_BEARING_CLAMP", "YAW_CLAMP_RING_M2")
    cart, flange, pinion = bearing + yhouse + clamp, b("YAW_FLANGE_ISO"), b("YAW_DRIVE_SCISSOR", "D127_")
    hub, rotor = yw("YAW_HUB"), yw("YAW_ROTOR")
    disc, liner = hd("yaw_turntable_disc|yaw_yoke_leg|D107_DISC_BORE"), hd("ROTOR_SMOOTH_LINER")
    tray = b("COMPUTE_TRAY_AND_PI", "C0_RASPBERRY", "PI5_ACTIVE_COOLER", "Bought modules/M[45] ")
    row("yaw", "servo + drive hub + shaft", "bench, tray and Pi in", unit, frame + tray, "free", 1., 60, 10)
    row("yaw", "servo + drive hub + shaft", "body on the chassis", unit, chassis + frame + foot + tray, "trapped", 1., 60, 10)
    row("yaw", "big bearing", "into its housing", bearing, yhouse, "free", .5)
    row("yaw", "neck gear", "clamp ring on", hub, cart, "free", .5)
    row("yaw", "rotor", "from below", rotor, cart + hub, "free", .5)
    row("yaw", "whole bearing cartridge", "servo and shaft in, no pinion", cart + hub + rotor, frame + unit, "free", .7, 42)
    row("yaw", "whole bearing cartridge", "pinion already on", cart + hub + rotor, frame + unit + pinion, "trapped", .7, 42)
    row("yaw", "pinion unit", "cartridge in, disc off", pinion, frame + unit + cart + hub + rotor + flange, "free")
    row("yaw", "pinion unit", "head disc on", pinion, frame + unit + cart + hub + rotor + flange + disc, "trapped")
    row("yaw", "neck liner", "head disc off", liner, cart + hub + rotor, "free", .4, 35)
    row("yaw", "neck liner", "head disc on", liner, cart + hub + rotor + disc, "trapped", .4, 35)
    row("yaw", "head disc + legs", "pinion on", disc, frame + unit + cart + hub + rotor + flange + pinion, "free", .7, 30)
    shell = b("/BODY_SHELL$", "WHEEL_ARCH_(POD|UPPER_TRIM)", "WHEEL_ARCH_HARDWARE")
    under = chassis + frame + foot + tray + unit + cart + flange
    row("yaw", "body shell + arches", "pinion on", shell, under + pinion, "trapped", 1., 50, 20)
    row("yaw", "body shell + arches", "pinion off", shell, under, "free", 1., 50, 20)

    # Head, on the bench
    pf, block = hd("connected_pitch_frame"), hd("bearing_cartridge_trial$", "roll_bearing_[12]_", "roll_bearing_retainer", "bearing_retainer_M2x4", "cartridge_M2x25")
    rs, rss = hd("roll_STS3045M"), hd("roll_servo_ear")
    hc = hd("D120_ROLL_HORN_25T", "D120_ROLL_HUB_COLLAR", "D120_ROLL_HORN_TO_HUB")
    spindle, cradle, centre = hd("rolling_spindle"), hd("connected_rolling_cradle", "roll_hard_stop"), hd("roll_coupler_centre")
    ps = hd("pitch_STS3045M", "pitch_horn_25T")
    pframe = pf + block + rs + rss + hc + centre + spindle + ps + hd("pitch_servo_ear", "pitch_hard_stop")
    row("head", "roll horn + collar", "bearing block on, servo out", hc, pf + block, "free")
    row("head", "roll horn + collar", "bearing block on, servo bolted in", hc, pf + block + rs + rss, "trapped", .25, 9, 1)
    row("head", "roll servo", "from behind, collar waiting in the gap", rs, pf + block + hc, "free", .4, 40)
    row("head", "roll spindle", "from the front, cradle off", spindle, pf + block + rs + hc + centre, "free", .3, 45, 1)
    row("head", "roll spindle", "cradle on", spindle, pf + block + rs + hc + centre + cradle, "trapped", .3, 45, 1)
    row("head", "pitch servo + horn", "cradle off", ps, pf + block + rs + hc, "free", .25, 20, 1)
    row("head", "pitch servo + horn", "cradle on", ps, pf + block + rs + hc + cradle + spindle, "trapped", .4, 45)
    row("head", "cradle", "onto the spindle", cradle, pframe, "free", .4, 30)
    skl, sku = hd("main_octagonal_skin_lower"), hd("main_octagonal_skin$")
    dframe, ears = hd("display_rear_frame"), hd("/Ears/")
    row("head", "display frame", "lower skin on, upper off", dframe, pframe + cradle + skl, "free", .5, 30)
    row("head", "display frame", "both skins on", dframe, pframe + cradle + skl + sku, "trapped", .5, 30)
    row("head", "upper skin", "last", sku, pframe + cradle + skl + dframe, "free", .6, 50)
    legs, legn = hd("yaw_yoke_leg"), hd("yaw_yoke_leg_-55")
    mr, pin = hd("MR106"), hd("pitch_trunnion_D6")
    inside = pframe + cradle + skl + sku + dframe + hd("removable_octagonal_rear", "front_bezel", "display_module", "camera_module", "camera_edge")
    row("head", "head, skins on, ears off", "into the yoke", inside, legs + mr + hd("yaw_turntable_disc", "D107_DISC_BORE"), "free", .6, 50, 3)
    row("head", "pivot pin", "ears off", pin, pf + legn + mr + skl + sku, "free", .25, 16, .5)
    row("head", "pivot pin", "ears on", pin, pf + legn + mr + skl + sku + ears, "trapped", .25, 16, .5)

    # Battery and nose
    pack = b("BATTERY_2S1P")
    row("chassis", "battery pack", "hatch and straps off, from below", pack, [r for r in without(chassis, pack) if not re.search("PACK_STRAP|HATCH", r["full"])], "free", .6, 40, 10)
    bar = b("BALLAST_STEEL_BAR")
    row("chassis", "balance bar", "hatch off, from below", bar, [r for r in chassis if not re.search("HATCH|BALLAST|BATTERY_2S1P|PACK_STRAP", r["full"])], "free", .4, 30, 5)
    row("chassis", "balance-bar screw", "regulator plate on", b("BALLAST_M3_CSK_HEAD_L$", "BALLAST_M3_SHANK_L$"), without(chassis, bar), "trapped", .4, 25, 2)
    return rows


def main():
    refresh()
    t0, rows = time.time(), steps()
    ctx = multiprocessing.get_context("fork")
    global _job

    def _job(i):
        r = rows[i]
        out, travel = escape(r["movers"], r["fixed"], r["h"], r["reach"], r["tol"])
        return i, out, travel
    results = []
    with ctx.Pool(4) as pool:
        for i, out, travel in pool.imap(_call, range(len(rows))):
            r, got = rows[i], "free" if out else "trapped"
            ok = bool(r["movers"]) and got == r["want"]
            results.append(dict(phase=r["phase"], part=r["part"], state=r["state"], want=r["want"], got=got, ok=ok, straight_mm=travel))
            print(f"{'PASS' if ok else 'FAIL'}  {r['phase']:8s}{got:8s} {r['part']} ({r['state']})", flush=True)
    passed = sum(r["ok"] for r in results)
    (HERE / "check_assembly_paths-report.json").write_text(json.dumps(dict(script="check_assembly_paths", passed=passed, total=len(results), rows=results), indent=1) + "\n")
    print(f"\ncheck_assembly_paths: {passed}/{len(results)} pass in {time.time() - t0:.0f} s -> check_assembly_paths-report.json")
    sys.exit(0 if passed == len(results) else 1)


def _call(i):
    return _job(i)


if __name__ == "__main__":
    build(sys.argv[2]) if sys.argv[1:2] == ["--build"] else main()

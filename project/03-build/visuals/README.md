# Visuals

Interactive pages published as claude.ai artifacts. The sources live here so each page can be rebuilt and republished to the same link. They are explainers, not design records: where a page and the CAD or a board README disagree, the CAD and README govern.

| Page | Link | Source | Rebuild |
|---|---|---|---|
| PCB-08 yaw junction | [artifact](https://claude.ai/artifact/BGyA5wLiPYEEe888WUDGEc) | `pcb08-yaw-junction.html` | Hand-written; edit the file |
| PCB-09 C0 link adapter | [artifact](https://claude.ai/artifact/E9pJj5cwyfdtmMZPCigvNi) | `pcb09-link-adapter/` | `.venv/bin/python project/03-build/visuals/pcb09-link-adapter/extract.py`, then `python3 project/03-build/visuals/pcb09-link-adapter/build.py`. The first step writes `pcb09.json` (gitignored) from the droid CAD |
| PCB-10 C3 carrier | [artifact](https://claude.ai/artifact/VnHBoivuYZGUiPobqBcZg7) | `pcb10-c3-carrier/` | `.venv/bin/python project/03-build/visuals/pcb10-c3-carrier/extract.py` (about 1.5 min), then `python3 project/03-build/visuals/pcb10-c3-carrier/build.py`. The first step writes `pcb10.json` (gitignored) from the droid CAD, the PCB-10 KiCad STEP and the chassis and body harness routes |
| Bench Lesson 3: soldering and the 5 V regulators | [artifact](https://claude.ai/artifact/NESpnM9fsZsGSdowAeT2xV) | `lesson3-soldering.html` | Hand-written Three.js page; edit the file. Wire sizes and lengths follow [D-133](../decisions.md#d-133) |
| Bench Lesson 4: one drive motor and its encoder | [artifact](https://claude.ai/artifact/SXfAbCRaZLrMv8puTFhoEp) | `lesson4-drive-motor.html` | Hand-written Three.js page, same frame as Lesson 3; edit the file. Pins follow PCB-10 rev B (encoder L on GPIO15/16 at 3.3 V); wire colours follow motor L (red at OUT2). Steps C2/C3 still show hand-turning the shaft; the bench spun the magnet disc instead and moved the ten-turn count to bring-up (bench README, Lesson 4) |
| Bench Lesson 5: battery protection boards | [artifact](https://claude.ai/artifact/43LQoGgso6Sn8YEkLNWXjA) | `lesson5-battery-protection.html` | Hand-written Three.js page, same frame as Lessons 3 and 4; edit the file. Rows and parts follow the lesson text; the board is drawn from the builder's A1 photos and calliper readings (2026-12-20, Version 3): pads to about 0.3 mm, small parts by eye |
| Chassis build phases | [artifact](https://claude.ai/artifact/ACB8WQ5LGTYzqgCPDshD99) | `chassis-assembly/` | `.venv/bin/python project/03-build/visuals/chassis-assembly/extract.py` (about 1 min), then `python3 project/03-build/visuals/chassis-assembly/build.py`. The first step writes `chassis.json` (gitignored) from the droid CAD, plus the D-071 alignment plug. The phase text and torques are hand-written in `template.html` from the 04-print chassis pages, D-135 (aluminium stub: set screw snug, Loctite 243) and the BOM state of 16 Dec 2026. Each 3D label has a `FOCUS` entry naming the parts it lights up when clicked; after a rebuild, open the page with `?debug` and run `window.__chassis.debugLabels()`, which lists each label's lit parts and how far its dot sits from them (all within 2.2 mm on 17 Dec) |
| Lesson 6 yaw servo and Zero | [artifact](https://claude.ai/artifact/RqkM8nBHVjzTFuXQMat7gy) | `lesson6-yaw-servo-zero.html` | Hand-written; edit the file |
| Yaw stage | [artifact](https://claude.ai/artifact/AGYnhRQhUCYna3kAFyPRan) | `yaw-stage/` | `.venv/bin/python project/03-build/visuals/yaw-stage/extract.py` (about 2 min) |

After a rebuild, republish the HTML to the same link (Artifact publish with `url`), then update the row here if anything changed.

The PCB-09 page was built from the CAD before [D-139](../decisions.md#d-139). Its cable ends are hand-placed on the rev B plugs in `build.py`, so they match where D-139 now ends the cables.

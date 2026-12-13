# Visuals

Interactive pages published as claude.ai artifacts. The sources live here so each page can be rebuilt and republished to the same link. They are explainers, not design records: where a page and the CAD or a board README disagree, the CAD and README govern.

| Page | Link | Source | Rebuild |
|---|---|---|---|
| PCB-08 yaw junction | [artifact](https://claude.ai/artifact/BGyA5wLiPYEEe888WUDGEc) | `pcb08-yaw-junction.html` | Hand-written; edit the file |
| PCB-09 C0 link adapter | [artifact](https://claude.ai/artifact/E9pJj5cwyfdtmMZPCigvNi) | `pcb09-link-adapter/` | `.venv/bin/python project/03-build/visuals/pcb09-link-adapter/extract.py`, then `python3 project/03-build/visuals/pcb09-link-adapter/build.py`. The first step writes `pcb09.json` (gitignored) from the droid CAD |
| Yaw stage | [artifact](https://claude.ai/artifact/AGYnhRQhUCYna3kAFyPRan) | `yaw-stage/` | `.venv/bin/python project/03-build/visuals/yaw-stage/extract.py` (about 2 min) |

After a rebuild, republish the HTML to the same link (Artifact publish with `url`), then update the row here if anything changed.

The PCB-09 page was built from the CAD before [D-139](../decisions.md#d-139). Its cable ends are hand-placed on the rev B plugs in `build.py`, so they match where D-139 now ends the cables.

# Working with KiCad on this Mac, and what the boards taught us

Only needed if a circuit board is ever designed again ([D-157](../../project/03-build/decisions.md#d-157) cancelled them; [PCB-12](04-pcbs/pcb-12-c2-head-carrier/README.md) is the one that might come back). Collected from Claude's notes on 2026-12-31. How a board was designed step by step: [design playbook](04-pcbs/design-playbook.md).

**House rules, set by the builder**
- Layout by hand, never with an autorouter. Freerouting was removed from the machine at the builder's request: don't install it again.
- KiCad 10.99 nightly, driven through KiPy or by editing the file with `04-pcbs/tools/kfile.py`. Parts placed one at a time or in small groups, straight parallel tracks, wide tracks where current flows ([layout rules](04-pcbs/README.md#layout-rules)).
- In a review, don't run the electrical and layout checks again if the board's record shows them passing. Spend the time on what they can't see.
- Total for all boards: ₹10,000 at most, parts included. Indian maker only (Lion Circuits).

## Tools and their quirks

KiCad 10.0.6 was installed by the builder with `brew install --cask kicad`. The cask needs sudo, so it fails from Claude's shell.

- CLI: `/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli`. Board Python: `.../Contents/Frameworks/Python.framework/Versions/3.9/bin/python3.9` (`import pcbnew`). Stock libraries: `.../Contents/SharedSupport/{symbols,footprints,3dmodels}`.
- The global sym/fp-lib-tables were copied from SharedSupport/template into `~/Library/Preferences/kicad/10.0/`. Without them, ERC warns on every library.
- `Conn_01x02` is in `Connector_Generic`, not `Connector`. Fields: `fp.GetField(pcbnew.FIELD_T_DATASHEET)`; there is no `GetFieldByName`. The "create wxApp" assert in headless pcbnew is harmless.
- Flow that works: hand-written `.kicad_sch` (lib symbols embedded, local labels on pin ends) → `sch erc` → `sch export netlist` → pcbnew builds the board from the netlist, with `SetPath("/<symbol uuid>")` → `pcb drc --schematic-parity` → gerbers/drill/pos/bom → `pcb export step --subst-models`.
- STEP: Y is flipped (board Y down → STEP −Y). The PCB solid runs Z 0…1.51; copper isn't modelled. It loads in the 0.4.28 build123d with one child per footprint.
- **Do not autoroute** (D-060, 2026-10-14): layout is by hand per 04-pcbs/README.md *Layout rules*, on KiCad 10.99 nightly via KiPy + computer use. Freerouting was deleted from the machine on 2026-10-25 at the builder's request (jar, settings, logs); never reinstall or suggest it. Homebrew OpenJDK 26 stays installed. The text-to-cad KiCad support (PR #518, cadgen.pcb) was unmerged as of 2026-10-14.

**Nightly (installed 2026-10-25, build 20261024 de08734017):** `/Applications/KiCad-nightly/` (side by side with 10.0.6, copied from the DMG with ditto, no sudo needed). CLI `/Applications/KiCad-nightly/KiCad.app/Contents/MacOS/kicad-cli` reports 10.99.0. It bundles **no Python framework** (no SWIG `pcbnew`): scripting is KiPy only, against the running GUI. Prefs in `~/Library/Preferences/kicad/10.99/` (lib tables copied from its template; `api.enable_server` true, interpreter = KiPy venv). KiPy: kicad-python 0.8.0 in `~/.local/share/kipy/venv` (Python 3.13); socket `/tmp/kicad/api.sock`. Download list: downloads.kicad.org/kicad/macos/explore/nightlies. Fontconfig warnings from kicad-cli are harmless Homebrew noise. Claude's shell has no screen-capture or accessibility permission, so it can't see GUI dialogs. Run ERC/DRC on a scratch copy when testing: nightly saves may not open in 10.0.6.

**KiPy layout flow (proven on PCB-15, 2026-10-25):** KiPy only answers once the board is open in the nightly's PCB editor (otherwise "no handler available"), and it can't open files or press F8, so the builder opens the project, presses F8 (Update PCB from Schematic) and saves. Then `b = KiCad().get_board()`; move with `fp.position = Vector2.from_xy_mm()`, `fp.orientation = Angle.from_degrees()`, `b.update_items`; `b.flip_items` to the back (KiPy keeps pad 1 on the left at 0° on B.Cu); `Track`/`Via` via `b.create_items`; `b.save()`; then nightly `kicad-cli pcb drc --schematic-parity` on the saved file. Pad positions come back absolute in nm. The nightly writes footprints as `(transform …)` blocks. **KiPy `flip_items` strips footprint 3D models** (STEP then has no parts; `lib_footprint_mismatch` is the symptom): restore with `kipy.board_types.Footprint3DModel` + `fp.definition.add_item` + `update_items` (plain updates keep them). **F8 drops `exclude_from_pos_files`** (symbol only carries in_bom) — re-set `fp.attributes.exclude_from_position_files` after every F8. KiCad local history in `design/.history` (git) shows when things changed. Residual mismatch after that = ~1 nm rotation round-off + moved ref labels (cosmetic). `.history/` and `~*.lck` appear in design/. Board-file skeleton with rule-area keep-outs for the mechanical envelope worked well.

**F8 traps (PCB-02, 2026-11-03):** after editing the `.kicad_sch` on disk, F8 in the project's PCB editor uses KiCad's hidden in-memory copy of the schematic, so changes don't arrive: the builder must quit KiCad completely (Don't Save the schematic), reopen, then F8. Closing only the schematic window isn't enough. F8 also leaves deleted symbols' footprints on the board (`extra_footprint`): remove them with KiPy `b.remove_items`. Standalone pcbnew/eeschema windows (opened by double-clicking files) aren't linked: F8 imports nothing and KiPy gets 'no handler available'. **Read-only exception (2026-11-17, PCB-08 review):** `open -a /Applications/KiCad-nightly/KiCad.app/Contents/Applications/pcbnew.app <scratch copy>.kicad_pcb` did answer KiPy after ~10 s ("KiCad is not ready to reply" until then) — `get_board`, tracks, vias, zones' `filled_polygons`, `get_pad_shapes_as_polygons` all worked, so reviews need no builder clicks. `get_pad_shapes_as_polygons` returns SMD pad shapes for layers the pad isn't on; filter by pad type. Close with `pkill -f pcbnew.app`.

**Headless layout without the GUI (PCB-09, 2026-11-06):** `04-pcbs/tools/kfile.py` edits the .kicad_pcb text directly (footprints, `move()` that also turns absolute pad angles, `replace_footprint(side='F')` for B→F, octolinear `track()`, `via()`, `pour()`, `keepout()`, generated-UUID namespace for reruns) and `drc()` runs Nightly kicad-cli `--refill-zones --save-board --schematic-parity`. Use it when another session holds the GUI (KiPy only talks to the open board). Pattern: a per-board `layout_<board>.py` with `--export` (gerbers/drill/pos/CPL/BOM/STEP `--user-origin 0x0mm`).

## Parts whose library drawings are wrong or tricky

Found on PCB-05 lesson 3 (2026-10-27), worth checking on every board:
- KiCad's `Mounting_Wuerth_WA-SMSI-*` footprints: copper solder ring R 1.50–2.65 round a Ø3 NPTH (0 mm to the hole) plus anchor pads 0.254 mm off it. DRC fails the fab-neutral 0.31 hole-to-copper rule. Options weighed: plate the hole (PCB-05 decision I).
- Molex Micro-Fit 3.0 43650-0200 RA THT: 3.18 mm tails, about 1.6 mm below a 1.57 board; snap-in Ø3 peg also protrudes. The SMT 43650-0212 is 15.2 mm wide with its solder tabs. Molex PDFs time out with curl; Exa reads the drawing text.
- Molex Micro-Fit 43045-xx21 RA dual-row (metal clip): KiCad's footprint draws Molex's two 2.45 × 1.60 mm "CU KEEPOUT" boxes (SD-43045-008 note 8, component side, between each clip hole and pin row 1) on `Dwgs.User` only, so DRC ignores them. PCB-08 rev B ran tracks through them (review 2026-11-17, `04-pcbs/fable5p2-review.md`). Add them as rule areas; the clip-to-pin channel is only 1.87 mm wide.
- A WLCSP footprint with one shared mask opening needs `(attr smd allow_soldermask_bridges)` or DRC flags solder-mask bridges.
- Prove rule areas on a scratch board: paste library .kicad_mod text into the board with an `(at x y rot)` inserted, plus test tracks by net name.

## Lion Circuits' cheap tier

lioncircuits.com/quote (prices live without a Gerber; agent-browser works, click radios after `scrollintoview` + Escape). **Make in India** tier:
- 5 boards fixed, about ₹590 + ₹0.13/mm², minimum ₹800 per design. 100×100 mm costs ₹1,877.
- Each extra "discrete design" adds ₹350.
- Four layers are allowed but cost ₹2,840 minimum.

Any of these drops the order to the "Custom" tier (~₹5,000+): lead-free HASL, ENIG, black mask, 0.8 mm, qty ≠ 5, "Panel by customer" (that option also multiplies the board by X/Y repeats). Staying on Make in India needs 2 layers, 1.6 mm, leaded HASL, green, 1 oz, 6 mil, 0.30 mm drill.

GST (18%) and shipping are not in the subtotal. The calculator's parts-shop search URL doesn't work.

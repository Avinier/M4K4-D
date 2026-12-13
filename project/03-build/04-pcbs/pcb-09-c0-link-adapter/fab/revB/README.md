# PCB-09 rev B: draft fabrication outputs

**Ready to quote with the D-064 batch; no pre-order gate ([D-140](../../../../decisions.md#d-140), 2026-12-13).** The review-corrected routed board passes KiCad Nightly DRC with 0 violations, 0 unconnected items and 0 schematic parity issues. The exported STEP passes final-v1 fit 8/8, mount 7/7 and static integration with no collisions. The #2813 measurements, actual Pi image checks and populated continuity, power and pull tests are acceptance after arrival.

`layout_pcb09.py --export` generated these Gerber, drill, position, CPL and BOM files after the CAD fit. All use the same bottom-left board origin. The outline is 89 × 22.7 mm overall with a stepped +X extension; the 3.3 V-side service interface uses J6 GH6, pins 1–6: 3V3, SDA, SCL, GND, BTN_SENSE, PWR_OFF. R7 and C5 are DNP and are absent from the assembly BOM and CPL.

J6 must be mated before the tray goes in. The checked 3 mm lead corridor shifts to world Y 20, runs rearward at Z 118, and reaches the buffer reserve beside M1. The rear service break is the D-109 Micro-Fit 3.0 1×6 pair (HN-003, received), opened before the slide. Add physical strain relief and pull-test the populated lead. The cable check is a static CAD reserve, not a wire bend or motion test.

Review correction (2026-11-19): fit R13 100 Ω and R14/R15 220 Ω. J6 pin order is unchanged, but supply/SDA/SCL now pass through these resistors. Pull-ups remain on the Pi side. Do not populate R7 until the rear button buffer is confirmed open-collector. Socket copper pads are 1.5 mm around unchanged 1.0 mm drills. The PCB now carries service/connector legends. Regenerated-STEP fit and mount evidence is recorded in the execution log; the regenerated board passes fit 8/8 and mount 7/7.

**R13 procurement rating:** choose a 100 Ω 0603 rated at least 0.25 W, with ≥0.14 W allowed after temperature derating at the measured enclosure temperature. A sustained ground short dissipates 3.3²/100 = 0.109 W (up to 0.137 W at 3.6 V and −5% resistance); an ordinary 0.1 W 0603 is insufficient for that fault. The grouped R5/R13 BOM line may use this higher-rated part for both. Selected 2026-11-23: Vishay CRCW0603100RFKEAHP for both R5/R13; see the [component selection evidence](../../../fab-handoff/component-selection.md). Retain the assembled thermal check.

## First-batch handoff — 2026-11-23

Use the [prepared lab handoff](../../../fab-handoff/README.md) for the three-set quote, selected component MPNs, assembly responsibility and shared small-board panel brief. Supplier CAM/DFM and quotation remain outstanding; functional tests remain first-batch acceptance work. The handoff does not waive the functional or battery-protection checks listed above.

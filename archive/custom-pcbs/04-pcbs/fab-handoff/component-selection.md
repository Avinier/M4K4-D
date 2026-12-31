# Component selections — 2026-11-23

Exact MPNs replace the previously unspecified fitted passives in PCB-09/10/11/15. Electrical values and footprints are unchanged. The manifests and BOMs are authoritative; LCSC numbers remain blank when no distributor mapping was verified. These are engineering selections, not stock reservations.

| Use | Selected family / part | Rating and source |
|---|---|---|
| PCB-09 R5/R13 | Vishay CRCW0603100RFKEAHP | 100 Ω ±1%, 0603 HP; manufacturer's current sheet lists P70 = 0.33 W, subject to permissible film temperature and assembled thermal resistance. Retain ≥0.14 W after derating. [Vishay 20043](https://www.vishay.com/docs/20043/crcwhpe3.pdf) |
| Other 0402 resistors | Yageo RC0402FR-07…L | ±1%, 0.063 W at 70°C. Values and individual MPNs in BOM. [10 kΩ example specification](https://yageogroup.com/component-documentation/download/specsheet/RC0402FR-0710KL) |
| Other 0603 resistors | Yageo RC0603FR-07…L | ±1%, 0.1 W at 70°C. [10 kΩ example specification](https://yageogroup.com/component-documentation/download/specsheet/RC0603FR-0710KL) |
| 100 nF 0402 | Yageo CC0402KRX7R7BB104 | ±10%, X7R, 16 V; exceeds PCB-11/15's 10 V minimum. [Manufacturer specification](https://yageogroup.com/download/specsheet/CC0402KRX7R7BB104) |
| 1 nF 0402 | Yageo CC0402KRX7R9BB102 | ±10%, X7R, 50 V. [Manufacturer specification](https://yageogroup.com/download/specsheet/CC0402KRX7R9BB102) |
| 100 nF 0603 | Yageo CC0603KRX7R9BB104 | ±10%, X7R, 50 V; also used by PCB-12. [Manufacturer specification](https://yageogroup.com/download/specsheet/CC0603KRX7R9BB104) |
| 10 µF 0805 | Samsung CL21A106KPFNNNE | ±10%, X5R, 10 V; also used by PCB-12. [Manufacturer specification](https://product.samsungsem.com/mlcc/CL21A106KPFNNN.do) |
| PCB-10 JP1 | Samtec TMM-102-01-G-S | 2 mm pitch, 2 pins, single row, straight THT, 0.50 mm square posts. [Manufacturer product](https://www.samtec.com/products/tmm-102-01-g-s) |
| PCB-15 U1 | TI DRV5055Z3QDBZR | Same DBZ footprint and pin mapping as A3, without magnet temperature compensation. Calibrate the actual assembly during bring-up. [TI datasheet](https://www.ti.com/lit/ds/symlink/drv5055.pdf) |

PCB-09's 3.3 V service short dissipates about 0.109 W nominal, or 0.131 W at 3.6 V with a −1% 100 Ω resistor. The high-power part addresses the earlier under-specified BOM; it does not replace checking thermal performance in the assembled enclosure. The Vishay sheet explicitly makes the rating dependent on film temperature and assembly thermal resistance.

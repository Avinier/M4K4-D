# PCB-10 / W29 — MPU-6050 interface decision

Recorded as [D-126](../../decisions.md#d-126).

**2026-12-14, [D-141](../../decisions.md#d-141):** the checks below are PCB-10 acceptance after arrival, no longer an order gate. None of their outcomes changes PCB-10 copper: missing pull-ups go at the module or harness end, and an incompatible breakout is replaced by a documented 3.3 V module on the same J10-7 wires. PCB-10 was then held on its DevKitC module; [D-142](../../decisions.md#d-142) (same day) resolved that with rev B, which moves only the left motor lines (GPIO40/39) and leaves this GPIO8/9 copper unchanged.

2026-11-23. **Retain PCB-10 rev A copper and use I2C on GPIO8/9. PCB-10 is quote-only until the actual breakout passes the checks below; do not commit the three-board batch yet.** The unidentified breakout replaces the old LSM6DSOX. This decision selects the interface but does not claim tested compatibility or completed firmware/CAD migration.

Readback of the actual KiCad board confirms:

| J10-7 (PCB reference J7) | Existing net / path | MPU-6050 use |
|---|---|---|
| 1 | +3V3 | Approved breakout supply input, only after identifying its regulator/VDD/VLOGIC wiring |
| 2 | GND | GND |
| 3 | IMU_SCLK → R28 33 Ω → IMU_SCLK_MCU → U1 pad 12 / GPIO8 | SCL |
| 4 | IMU_MOSI → R29 33 Ω → IMU_MOSI_MCU → U1 pad 15 / GPIO9 | SDA |
| 5 | IMU_MISO → R30 | Unconnected at IMU end; insulate individually |
| 6 | IMU_CS → R31; existing CS pull-up | Unconnected at IMU end; insulate individually; do not connect to AD0 |
| 7 | IMU_INT1 → R32 1 kΩ → U1 pad 18 / GPIO12 | INT, if used |
| 8 | Unconnected on PCB-10 | Leave unconnected and insulated |

Each SCL/SDA path contains only its connector, series resistor and MCU pad. PCB-10 has no external pull-up on either path. Retain R28/R29 at 33 Ω. Firmware must select SDA GPIO9 and SCL GPIO8 as I2C open-drain signals, initially **100 kHz**, not enable SPI on these pins. Leave unused GPIO10/11 benign inputs. AD0 is tied low locally at the module for address 0x68. Firmware updates and an actual N10 result are outstanding.

## Breakout-dependent conditions

1. Identify the exact module, its schematic or measured power routing, and the pull-up destinations. Do not assume a GY-521, SparkFun or clone board is electrically interchangeable. Record VDD and VLOGIC at the chip: MPU-6050 VDD must be 2.375–3.46 V, VLOGIC must not exceed VDD. A breakout regulator fed from 3.3 V can drop its chip rail; that must be checked before adding 3.3 V pull-ups.
2. Require valid 3.3 V logic on the C3-facing bus and no pull-ups to 5 V. If the module supports direct 3.3 V VDD/VLOGIC and lacks pull-ups, fit one 4.7 kΩ pull-up from SDA to that verified 3.3 V rail and one from SCL to it at the module/harness. Do not add resistors blindly in parallel with unknown onboard pull-ups. If its power/logic arrangement is incompatible, select a documented 3.3 V-compatible module or engineer the adapter before release.
3. With the intended MCU and the actual W29 lead (or a bench lead with the same length and 33 Ω series resistors), verify idle levels, low levels and rise time at both ends. For 100 kHz operation, require rise time ≤1 µs and logic levels meeting both devices' limits. Verify communication repeatedly after cold boot, wake the device, read WHO_AM_I (expected 0x68) and obtain changing accelerometer/gyro samples. Confirm interrupt operation if used.
4. Record the module variant, measured rails, effective pull-ups, wiring, firmware configuration and N10 outcome. Only then reconsider PCB-10's three-board production hold. The retained artwork alone does not prove the unidentified breakout works.

## Sources

- [Espressif ESP32-S3 I2C guide](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/peripherals/i2c.html): configurable SDA/SCL GPIOs, open-drain operation and external pull-ups.
- [TDK MPU-6000/6050 specification](https://product.tdk.com/system/files/dam/doc/product/sensor/mortion-inertial/imu/data_sheet/mpu-6000-datasheet1.pdf): MPU-6050 is I2C-only; supplies, logic levels and AD0 address selection.

The old SPI net names remain as physical routing identifiers in the schematic/PCB. This mapping supersedes their SPI function for W29. The existing IMU mounting CAD is for the old module and remains on hold until the new breakout is identified and measured.

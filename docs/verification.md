# Verification record

Prepared on 2026-11-30. Evidence types are kept separate.

## Historical build/upload reported by the builder

| Item | Recorded result |
|---|---|
| Program memory | 6106 / 8192 bytes |
| Static RAM | 387 / 1024 bytes |
| Device signature | 1E 93 07 |
| Flash verification | “6106 bytes of flash verified” |
| Read fuses | Low E1, high D9 |
| Core / clock | MiniCore 3.1.3 / internal 1 MHz |
| Target bootloader | None |

No new compilation or upload was performed while preparing this repository. The original setup guide additionally reports earlier AVR GCC 7.3.0 compilation and software checks. Those are historical source claims; the raw build logs and test programs were not supplied.

## Physical evidence

The builder reports that the finished hardware works. Six real photographs show the constructed board, fixed-color LEDs, hand-soldered wiring, controls and enclosure. The supplied video shows operating LEDs and user control interaction.

The interior photograph supports the presence and readable rating of the 47 µF / 16 V input capacitor. The builder clarified one added 5.1 kΩ resistor at the USB board R1 footprint and brown PLA Stone filament. These do not establish CC1/CC2 topology, numerical print settings or unknown fastener sizes.

## Checks performed during repository preparation

- Compared the unchanged sketch SHA-256 against the extracted source.
- Reviewed all 28 physical pins against the final connection list and Microchip PDIP pinout.
- Reviewed actual firmware register masks for S1–S5, K1–K6, controls and ADC0.
- Checked all 30 LED/resistor reference pairs, electrical row/column allocation and 680 Ω / 1 kΩ totals.
- Decoded all three glyph masks and confirmed Z excludes L16/L22.
- Checked the packed keyframe array length and documented the source's Timer1/PWM, ADC, button filter and EEPROM approach.
- Checked local Markdown links/images and absence of temporary firmware builds/personal user paths in readable publication text.
- Converted all six still images into publication copies. Decoded video across its duration; created full/short silent H.264 copies and a poster.
- Checked publication media for location tags and audio removal.
- Opened the two STEP models with Open CASCADE, checked each as one valid solid and generated STL meshes/previews.
- Removed ten numerical degenerate triangles from the derived body STL only; did not fill holes or modify CAD. Reloaded both exported meshes and checked them watertight.
- Visually reviewed the technical reference sheets and CAD previews.

The repeatable source/repository checks are in [tools/check-repository.py](../tools/check-repository.py), with the latest [machine-readable result](repository-checks.json). They inspect source and documentation; they do not execute AVR code or certify the physical wiring. STEP and STL details are in [mechanical/inspection.json](../mechanical/inspection.json).

## Not performed

No new firmware compile/upload, circuit simulation, supply/LED/GPIO current measurement, oscilloscope scan-timing measurement, thermal test, controlled brownout/EEPROM interruption test, USB-C source compatibility matrix or long-term reliability test was performed.

A separately generated circuit drawing is not a simulation result. The observed real video is not a quantitative electrical test.

## Suggested future checks

| Check | Purpose | Current status |
|---|---|---|
| Unpowered continuity against final netlist | Confirm hidden routing and no unwanted bridges | Not performed here |
| Measure supply and per-row/column pulse currents | Check actual direct-GPIO loading | Not performed |
| Oscilloscope scan rate / blanking | Check nominal 83 Hz refresh and inactive rows | Not performed |
| Controlled EEPROM power interruption | Evaluate incomplete-save recovery on real hardware | Not performed |
| Inspect/measure USB CC1 and CC2 networks | Establish connector/source compatibility | Unverified |
| Extended operating/temperature test | Assess practical stability | Not performed |

These checks are recommendations, not completed results.

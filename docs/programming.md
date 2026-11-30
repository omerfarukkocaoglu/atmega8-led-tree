# Programming with ESP32-S3 ISP

## Recorded tools and configuration

| Item | Recorded setting |
|---|---|
| IDE | Arduino IDE; exact IDE version not supplied |
| AVR board package | MiniCore 3.1.3 |
| Target | ATmega8A-PU, selected as ATmega8 |
| Clock | Internal 1 MHz |
| Bootloader | No bootloader |
| Programmer | Previously working ESP32-S3 ISP bridge |
| Arduino programmer menu | Arduino as ISP, recorded 19200 baud selection |
| Bridge firmware / ESP32 core | Not supplied / version not recorded |
| Historical target fuses | Low E1, high D9 |
| Historical signature | 1E 93 07 |

Install the recorded MiniCore release using the [official MiniCore project](https://github.com/MCUdude/MiniCore) and its Boards Manager URL: https://mcudude.github.io/MiniCore/package_MCUdude_MiniCore_index.json . Do not silently substitute a newer core when attempting to reproduce the historical build.

## Wiring — physical target pins

| ESP32-S3 signal | ATmega8A-PU physical pin |
|---|---|
| GPIO10 | 1 / RESET |
| GPIO11 | 17 / PB3 / MOSI |
| GPIO13 | 18 / PB4 / MISO |
| GPIO12 | 19 / PB5 / SCK |
| 3V3 | 7 / VCC and 20 / AVCC |
| GND | 8 and 22 |

These GPIO assignments come from the supplied setup guide and must match the actual working bridge. They are not an arbitrary pinout for every ESP32 ISP sketch.

## Procedure

1. Disconnect the lamp's Type-C 5 V supply. Use **3.3 V** target power while directly connected to the ESP32-S3; keep grounds common.
2. Retain the previously successful ESP32 ISP bridge firmware. The lamp sketch must be compiled for ATmega8, not uploaded to the ESP32.
3. Open the sketch in firmware/ATmega8A_CamAgaci_Final/. Its folder and .ino base name already match Arduino conventions.
4. Select MiniCore → ATmega8, Internal 1 MHz, No bootloader. Preserve the already-working fuse/BOD configuration.
5. Select Arduino as ISP using the recorded 19200 baud option. Select the actual ESP32 port; no personal COM port is hardcoded here. Close Serial Monitor/Plotter.
6. Verify/compile. Then use **Sketch → Upload Using Programmer** (Ctrl+Shift+U). Do not use the ordinary serial-upload arrow.
7. Do not run **Burn Bootloader** as an upload step and do not rewrite E1/D9 merely to prepare this repository.
8. Inspect device signature, written byte count and flash verification. A compiler success is not proof of target programming.
9. Remove programmer USB power, then disconnect **all** ESP32-to-target connections, including RESET, MOSI, MISO, SCK, 3V3 and GND.
10. With the target no longer connected to the ESP32, apply the lamp's own Type-C 5 V input.

The ISP bridge source is missing, so this repository cannot independently recreate that programmer. It records the demonstrated workflow without inventing bridge code. No target UART output is expected because PD1/TXD is matrix K4.

The historical flash/RAM figures are in [verification.md](verification.md). No fresh build is bundled.

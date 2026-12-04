# ATmega8 LED Tree Lamp

![Completed hand-built LED tree lamp](media/photos/tree-lamp-hero.jpg)

A USB Type-C powered 5 V lamp built by **Ömer Faruk Kocaoğlu** using an ATmega8A-PU, a hand-wired 30-LED matrix and a SolidWorks-designed, 3D printed enclosure.

[Watch the 24-second demo](media/video/demo-short.mp4) · [Full demonstration](media/video/demo-full.mp4) · [Türkçe](README.tr.md)

## Features

- 30 fixed-color, 3 mm LEDs: 8 red, 8 green, 7 blue and 7 yellow.
- Electrical 5 × 6 matrix, with a separate resistor for every LED.
- Seven animation modes; potentiometer brightness and slow/off/fast toggle.
- EEPROM stores the selected mode after a short delay.
- Internal 1 MHz clock, no bootloader, no external LED driver.
- Hand-cut perfboard with enamelled wire connections; brown PLA Stone enclosure.

This repository documents the completed **battery-free version**. The ESP32-S3 was an ISP programmer and is not part of the finished lamp.

## Hardware and software architecture

The ATmega8A directly sources one row and sinks the selected columns. Timer1 interrupts scan five rows over four weighted PWM bit planes. Inactive rows are released before columns change. Frame buffers switch at a complete scan boundary.

Animations are rendered separately from scanning. ADC0 reads the potentiometer, polled digital inputs use software filtering and internal pullups, and a 16-slot EEPROM record stores only the selected mode. See the [firmware analysis](docs/firmware.md).

The six visible LED tiers are a physical arrangement. They are **not** the five electrical matrix rows.

## Controls and modes

| Control | Behavior |
|---|---|
| 10 kΩ potentiometer | Global brightness; minimum position blanks the LEDs |
| Momentary button | Advances one mode on a debounced release |
| ON-OFF-ON toggle | Slow 0.65× / LEDs off / fast 1.8× |
| Toggle center | Pauses the effect; the MCU remains powered |
| Power cycle | Restarts the last saved mode from its beginning |

1. Z → Heart → Ö
2. Steady light
3. Soft breathing
4. Starry night
5. Snowfall
6. Comet
7. Infinite double helix

Z excludes L16 and L22. The other glyphs have their own masks. Speed changes preserve the effect phase; changing mode resets it. [Detailed operation](docs/operation.md)

## Circuit and pinout

![Electrical matrix reference](hardware/schematics/matrix-reference.png)

All pin numbers are **physical DIP-28 pins**, not Arduino D numbers.

| Nets | Physical pins | AVR ports |
|---|---|---|
| S1–S5, anodes via resistors | 11, 12, 13, 14, 15 | PD5, PD6, PD7, PB0, PB1 |
| K1–K6, cathodes | 24, 25, 26, 3, 27, 28 | PC1, PC2, PC3, PD1, PC4, PC5 |

Each branch is row → individual resistor → LED anode; LED cathode → column. R4, R8, R16, R20 and R28 are 680 Ω; the other 25 LED resistors are 1 kΩ. L12 and L24 use 1 kΩ.

[Full physical pin table](hardware/pinout.md) · [BOM](hardware/bom.md) · [Complete circuit PDF](hardware/schematics/complete-circuit-reference.pdf) · [LED placement](hardware/led-placement.png) · [All 30 branches](hardware/led-matrix.csv) · [Power and controls](hardware/schematics/power-controls-reference.png)

**Cirkit Designer status:** an [editable-format draft](hardware/cirkit-designer/atmega8-led-tree-draft.ckt) was authored offline from a real sample export. Its 26 structural/source checks pass; application import/save/export remain unverified. All supplied previews and reference sheets are independent renders, not Cirkit Designer exports. No saved cloud project URL exists. [Status and import instructions](hardware/cirkit-designer/STATUS.md)

The Type-C daughterboard has one added 5.1 kΩ resistor at its R1 position, as reported by the builder. Its CC1/CC2 topology is unverified; USB-C-to-C source compatibility has not been established. A photographed 47 µF / 16 V polarized capacitor is connected at the input. [Hardware notes](hardware/README.md)

## Programming

Open [ATmega8A_CamAgaci_Final.ino](firmware/ATmega8A_CamAgaci_Final/ATmega8A_CamAgaci_Final.ino) inside its same-named folder.

- Arduino IDE with **MiniCore 3.1.3**, ATmega8, Internal 1 MHz, No bootloader.
- Program through the already-working ESP32-S3 ISP bridge.
- Use **Upload Using Programmer**, not the ordinary serial Upload.
- Previously read fuses: low **E1**, high **D9**. Preserve the working settings; do not run Burn Bootloader as an upload step.

**Direct ESP32 ISP connection uses 3.3 V target power. Disconnect the lamp's 5 V input first. After programming, disconnect every ESP32-to-target wire before applying the lamp's 5 V Type-C supply.**

The exact ESP32 bridge source was not supplied. This repository preserves its documented wiring and baud selection but does not claim to include a reproducible programmer implementation. [Programming instructions](docs/programming.md)

## Mechanical design and assembly

![STEP-derived enclosure preview, not a photograph](mechanical/previews/enclosure-body-outside.png)

The hand-cut tree board fits through the upper enclosure slot. Front openings hold the potentiometer, momentary button and toggle; the USB-C input is at the rear. The bottom cover closes the enclosure.

[SolidWorks source, STEP, STL and previews](mechanical/README.md) · [Assembly notes](docs/assembly.md)

The supplied STEP geometry was inspected and used to derive STL meshes and previews without design changes. Native SolidWorks files are preserved but were not opened in SolidWorks. Filament: **brown PLA Stone**. Exact layer height, infill, nozzle settings and fastener dimensions were not recorded.

## Photographs and demo

| View | Evidence |
|---|---|
| [Front, LEDs off](media/photos/tree-front-unlit.jpg) | Fixed-color LEDs and individual resistors |
| [Front, alternative lit view](media/photos/tree-front-lit-alt.jpg) | Completed lamp |
| [Rear wiring](media/photos/tree-rear-wiring.jpg) | Hand-soldered enamelled wire matrix |
| [Base interior](media/photos/base-interior.jpg) | Controls, supply wiring, Type-C board and capacitor |
| [Front controls](media/photos/front-controls.jpg) | Brightness knob, button and toggle |
| [Demo poster](media/video/demo-poster.jpg) | Frame from the real recording |

Publication copies are resized and stripped of location metadata. Demo copies are silent. No components were added, removed or concealed. [Media notes and source inventory](docs/media.md)

## Verification and limitations

The builder reported a successful historical Arduino IDE upload:

| Result | Historical value |
|---|---|
| Program | 6106 / 8192 bytes |
| Static RAM | 387 / 1024 bytes |
| Device signature | 1E 93 07 |
| Verification message | `6106 bytes of flash verified` |

These are **past results**, not a new build performed while preparing this repository. Working hardware was observed by the builder; real photographs and video are included.

Repository preparation checked source integrity, register-to-pin mappings, all 30 branch assignments, resistor counts, glyph masks, relative links, media and CAD conversions. No new firmware compilation, electrical measurements, simulation, power-interruption test or long-term reliability test is claimed. [Verification record](docs/verification.md)

Open items: verification of Cirkit Designer import/save/export, Type-C CC topology, socket presence, exact fasteners and exact print settings. [Release checklist](docs/release-checklist.md)

## Project files and attribution

- `firmware/`: unchanged working sketch.
- `hardware/`: BOM, pin table, netlist and reference sheets.
- `mechanical/`: supplied CAD and derived meshes/previews.
- `docs/`: operation, programming, evidence, assembly and CV text.
- `media/`: publication photographs and real demo clips.

[CV bullets and GitHub metadata](docs/portfolio.md) · [Licensing options and third-party attribution](docs/licensing.md)

No repository-wide license has been imposed. Choose licenses for your original work before enabling unrestricted reuse; third-party tools and documentation retain their own terms.

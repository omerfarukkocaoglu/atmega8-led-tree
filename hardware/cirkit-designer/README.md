# ATmega8 LED Tree Lamp — Cirkit import candidate

The editable-format draft is `atmega8-led-tree-draft.ckt`.

It was authored offline using the exact ZIP/JSON structure of the builder's real
`led-resistor.ckt` export: raven core version 15, local custom component definitions,
images, native pin graph and cached editable wire routes. This file has **not yet
been opened or re-exported by Cirkit Designer**. No saved cloud project URL is
available. A successful local structural check is not application import verification.

## Open in Cirkit Designer

1. Open a blank project in https://app.cirkitdesigner.com/.
2. Use **File → Import → Import Local Cirkit File** and select
   `atmega8-led-tree-draft.ckt`. Keep the `.ckt` extension; do not extract it first.
3. Fit the circuit to the view, then zoom into U1, the matrix and the lower controls.
4. Verify that all custom images and wire routes appear. The project contains
   **71 parts**, including the module's individually represented USB1.R1 resistor.
5. If import succeeds, use **File → Save Local Copy** to obtain an application
   roundtrip, and save the project to the account. The actual project URL and its
   access setting still need to be recorded. Do not claim it is publicly accessible
   until that is checked.

If the import dialog reports an error, retain its exact message. No payment,
firmware upload or simulation is needed to check the drawing.

## Included circuit

- U1: ATmega8A-PU, all 28 physical DIP pins, top-view placement and manufacturer
  pin functions. No Uno/ATmega328P substitute. Internal 1 MHz clock, no crystal.
- L1–L30: 8 red, 8 green, 7 yellow, 7 blue LEDs, with separate R1–R30 resistors.
  R4/R8/R16/R20/R28 are 680 Ω; the other 25 are 1 kΩ, including R12/R24.
- S1–S5: physical pins 11/12/13/14/15. K1–K6: 24/25/26/3/27/28.
  Every branch is row → resistor → LED anode; cathode → column.
- R_RESET 10 kΩ; C1/C2/C3 100 nF; C4 47 µF / 16 V, with polarity marked.
  AREF connects to C3 to GND and has no direct +5 V connection.
- RV1 10 kΩ to +5 V/GND with wiper to pin 23/ADC0; SW1 between pin 4 and GND;
  SW2 ON-OFF-ON, common GND, slow pin 5, fast pin 6. Control pull-ups are internal.
- USB1 is a VBUS/GND boundary. USB1.R1 is the reported 5.1 kΩ resistor at the
  daughterboard footprint. It is drawn within that boundary with its two pins
  **intentionally unconnected**, because the internal CC topology is unknown.
  This is not a claim that the physical resistor is disconnected or that CC1/CC2
  have been identified. No second CC resistor is invented.
- Pins 2/9/10/16 are unused. Pins 17/18/19 are reserved for ISP, without an invented
  fitted connector. The ESP32-S3 programmer is not a lamp component.

All symbols have individual editable pin anchors and wires. Ref/value text is
included in each custom symbol image. Changing a property alone will not redraw
that image; update the custom symbol or regenerate it if a value is changed.
These schematic symbols have **no executable AVR, LED or switch simulation model**.
No simulation, new firmware compilation, electrical measurement or reliability
test was performed. The original working firmware is unchanged.

Direct ESP32 ISP uses 3.3 V. Disconnect ALL programmer wiring before applying
the lamp's 5 V Type-C supply.

## Local checks and provenance

`validation.json` records 26 passed structural/source checks: 30 branch paths,
resistor values, all 28 MCU pins, controls, supplies, AREF isolation, graph symmetry
and connectivity, image/pin geometry, native archive integrity and firmware SHA-256.
There are 49 distinct electrical nets and 112 wires. The 9 intentionally open pin
anchors are seven unused/reserved MCU pins plus the two unknown USB1.R1 pins.
No check is reported as application execution or simulation.

The MCU pin table was compared with Microchip DS40001974B, Figure 1-1, page 9:
https://www.microchip.com/content/dam/mchp/documents/MCU08/ProductDocuments/DataSheets/ATmega8A-Data-Sheet-DS40001974B.pdf#page=9

All four PNG previews and the overview SVG are **independent offline renders**
of this candidate, not screenshots or exports from Cirkit Designer.
`symbol-sources/` contains original technical SVG artwork used to render the
custom PNG symbols. No supplied third-party component artwork was reused.
No new blanket license is applied to third-party material or the Cirkit format.

`source/build_cirkit.py` is the generator. Rebuilding needs Python 3, Pillow,
the builder's original sample `.ckt` and the existing repository:

```sh
python source/build_cirkit.py --template led-resistor.ckt --repository /path/to/atmega8-led-tree --output ./rebuilt
```

Do not publish this candidate as an application-verified Cirkit project until
the import, visible drawing, save and roundtrip have been checked.

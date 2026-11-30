# Cirkit Designer project status

**Native project: not created. Saved project URL: unavailable. Access status: not established.**

Requested application: https://app.cirkitdesigner.com/

No matching dedicated Cirkit Designer connector was found in the available plugin search. An existing Cirkit Designer browser window was detected. The computer-use environment stopped the access attempt because it could not verify the current Windows browser URL with sufficient confidence. No circuit was created, saved, simulated or exported in that application.

The files in ../schematics/ are independently generated references; they must not be presented as native Cirkit Designer sources or exports. netlist.json is a documentation netlist, not a claimed import format.

## What is needed to finish this section

Provide an accessible, authenticated Cirkit Designer browser session with supported browser control. This is the blocked section; the rest of the repository can be reviewed independently.

## Concrete implementation handoff

1. Create an ATmega8A-PU **DIP-28** project; never substitute ATmega328P or Arduino Uno.
2. If the part is missing, create a custom component from the physical pin table in ../pinout.md and check against the Microchip PDIP pinout.
3. Place U1, all 30 Rn/Ln pairs, C1–C4, R_RESET, RV1, SW1, SW2 and USB1.
4. USB1.R1 is one 5.1 kΩ resistor reported at the daughterboard footprint. Its internal CC net is unknown. Keep it inside a clearly annotated USB module boundary; do not invent two CC connections.
5. Use ../netlist.json and ../led-matrix.csv. Label S1–S5, K1–K6, +5V, GND.
6. Use a source/anode section, cathode/column section and a separate power/control area. Preserve every Rn/Ln reference.
7. Compare each wire with the final pin table and firmware register masks.
8. Save the project; record the actual URL and whether the reviewer can access it.
9. Export the application's editable native format and full/close-up images. Export SVG/PDF only if supported. Record any later conversion separately.
10. Do not claim simulation unless it is actually executed with an appropriate model.

No fabricated project file or placeholder URL has been supplied.

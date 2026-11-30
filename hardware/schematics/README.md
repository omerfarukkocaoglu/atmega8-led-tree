# Technical reference sheets

| File stem | Content |
|---|---|
| matrix-reference | All 30 LED/resistor paths and physical S/K pins |
| power-controls-reference | DIP-28 mapping, USB module, capacitors, reset, potentiometer, button and toggle |
| circuit-overview | Architecture and connection groups |
| complete-circuit-reference.pdf | Three reference sheets in one vector PDF |

Each sheet has SVG, PNG and PDF versions, except the combined PDF. [Source renderer](../render-reference-sheets.py) uses [netlist.json](../netlist.json). The renderer and netlist are editable documentation sources; neither is claimed to be a Cirkit Designer import format.

Identical net labels are electrically common. The matrix sheet shows each K net at the cathode end of every branch, without a visually congested set of crossing column rails.

USB1 is represented as the actual input module. One added 5.1 kΩ resistor is annotated at USB1.R1, but its internal CC connection is unknown. No fictitious second resistor or internal CC wire is drawn.

C1–C3 and R_RESET follow the builder-supplied final list; the photographs do not independently establish all their markings/hidden connections. C4's 47 µF / 16 V rating is readable in the interior photograph.

These are independent reference drawings. No application screenshot, Cirkit Designer project or simulation result is implied.

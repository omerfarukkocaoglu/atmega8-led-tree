# Cirkit Designer project status

**Editable-format candidate created offline. Application import/save/export not yet verified. Saved cloud project URL: unavailable.**

The builder supplied a real `led-resistor.ckt` export. Its archive contains
`cirkitFile.json` (raven core 15), `project.json`, local custom part definitions,
PNG images, a pin graph and editable cached wire paths. That observed format
was used to author [atmega8-led-tree-draft.ckt](atmega8-led-tree-draft.ckt).

The draft contains the correct custom ATmega8A-PU DIP-28 symbol, all 30 LEDs,
30 separate series resistors, RESET pull-up, four capacitors, controls, USB
module and its one reported 5.1 kΩ resistor. The latter's internal CC nets
remain intentionally unassigned. No Uno or ATmega328P substitute was used.

[26 local structural/source checks](validation.json) passed: 71 parts, 49 nets,
112 wires, correct physical pins and branch values, controls and AREF isolation,
archive/image integrity and unchanged firmware. These are not application
execution, firmware compilation, hardware measurement or simulation results.

Supported live browser control is currently unavailable, so the generated file
has not been opened, saved or exported in Cirkit Designer. The builder's successful
import and an application-saved roundtrip are still required before marking it
verified. See [import instructions](README.md) and [Turkish instructions](README.tr.md).

[Full preview](previews/circuit-draft-overview.png), [matrix close-up](previews/matrix-draft-closeup.png),
[MCU close-up](previews/mcu-draft-closeup.png) and [power/controls](previews/power-controls-draft-closeup.png)
are independent offline renders of the candidate, not Cirkit Designer exports.
The existing files in `../schematics/` remain separately generated references.

No cloud project link, simulation result or successful application import has
been fabricated. Application import verification and a saved Cirkit project link are still pending.

# Hardware record

This is a hand-built perfboard circuit, not a manufactured PCB. There is no ULN2803, external LED driver transistor, external crystal, battery, charger or UPS.

Source priority: the builder's final connection list and unchanged firmware take precedence over earlier layout drawings. Photographs corroborate construction but do not establish hidden net continuity.

## Supply and controls

- Type-C VBUS → +5V → U1 physical 7/VCC and 20/AVCC.
- Common GND → U1 physical 8 and 22.
- C1: 100 nF between 7 and 8; C2: 100 nF between 20 and 22.
- C3: 100 nF from 21/AREF to GND. AREF is not tied directly to +5V.
- R_RESET: 10 kΩ from 1/RESET to +5V.
- C4: photographed 47 µF / 16 V input electrolytic, positive to +5V and negative to GND per visible input wiring; a continuity/polarity measurement was not performed.
- RV1: 10 kΩ pot outer terminals +5V/GND, wiper physical 23/PC0/ADC0.
- SW1: momentary button, physical 4/PD2 to GND.
- SW2: ON-OFF-ON, common to GND, slow physical 5/PD3, fast physical 6/PD4.
- Input pullups are internal, configured by firmware.

C1–C3 and R_RESET values/connections are supplied by the builder and setup guide. Photos show ceramic discs but do not independently prove every value or hidden connection. Reference identifiers C1–C4 and R_RESET are documentation identifiers; the perfboard does not carry these silkscreen labels.

## Type-C daughterboard

The builder installed one 5.1 kΩ resistor at the board's R1 footprint. It is named **USB1.R1** here to distinguish it from **R1**, the resistor for LED L1. Its actual CC connection is unknown. The board is treated as a module; no fabricated CC1/CC2 internal wiring is shown.

Existing hardware and a recommended revision must be kept separate. A possible future revision is to identify the connector's CC1/CC2 nets and use the appropriate independently connected sink resistors after checking the actual module. This is not a claim that the present board contains two resistors or supports every USB-C source.

## Matrix

See [led-matrix.csv](led-matrix.csv) for all 30 paths. S1–S5 source LED anodes through individual resistors. K1–K6 sink cathodes. Electrical row order is consecutive L1–L30; visual tiers are 1, 3, 5, 6, 7 and 8 LEDs.

Inactive rows are inputs without pullups. Selected columns are LOW; other columns are HIGH. Only one electrical row is actively sourced.

## Reference sheets

[Matrix](schematics/matrix-reference.svg), [power/controls](schematics/power-controls-reference.svg) and [overview](schematics/circuit-overview.svg) are separately generated electrical reference drawings. PNG and PDF versions are rendered from the same drawing source. They are not simulation results or Cirkit Designer exports.

The [machine-readable netlist](netlist.json) records verified/supplied wiring and isolates unverified module details. [Cirkit Designer status](cirkit-designer/STATUS.md)

## Electrical limits

No supply current, per-pin voltage, LED pulse current or temperature measurements were supplied or taken during repository preparation. Actual LED forward voltage and GPIO voltage drops are unknown. Do not interpret the 40 mA absolute-maximum I/O rating as a recommended design current.

For scale only, an ideal upper estimate of six simultaneous 5 V / 680 Ω branches is about 44.1 mA for a row before LED and GPIO voltage drops; this is a calculated bound, not measured current. A real assessment needs the populated LED colors, their forward voltages and source/sink characteristics. Device limits and grouped port currents must be checked against the [Microchip datasheet](https://ww1.microchip.com/downloads/aemDocuments/documents/MCU08/ProductDocuments/DataSheets/ATmega8A-Data-Sheet-DS40001974B.pdf).

Proposed measurements are listed separately in [verification.md](../docs/verification.md). The existing working circuit and firmware have not been modified.

## Editable-format Cirkit candidate

An [offline-authored .ckt draft](cirkit-designer/atmega8-led-tree-draft.ckt) contains 71 custom-symbol parts, 49 electrical nets and 112 editable wires. It is based on the builder's real exported archive format. Application import/save/export are pending. [Import instructions and limitations](cirkit-designer/README.md) distinguish the draft and independent previews from actual application results.

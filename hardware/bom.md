# Bill of materials

Unknown values are deliberately marked unverified. Quantities for wire, solder and fastening sets were not measured. Reference numbers are documentation identifiers where the physical build has no labels. USB1.R1 is a different part from LED resistor R1.

| Reference | Component | Value or model | Quantity | Role | Verification source |
|---|---|---|---|---|---|
| U1 | Microcontroller | ATmega8A-PU, DIP-28 | 1 | Controller | Builder; chip marking in front photo; firmware target guard |
| L1, L5, L9, L13, L17, L21, L25, L29 | LED | 3 mm fixed red; exact manufacturer unverified | 8 | Visible light | Unlit front photograph and matching older front layout; no continuity measurement |
| L2, L6, L10, L14, L18, L22, L26, L30 | LED | 3 mm fixed green; exact manufacturer unverified | 8 | Visible light | Unlit front photograph and matching older front layout; no continuity measurement |
| L4, L8, L12, L16, L20, L24, L28 | LED | 3 mm fixed blue; exact manufacturer unverified | 7 | Visible light | Unlit front photograph and matching older front layout; no continuity measurement |
| L3, L7, L11, L15, L19, L23, L27 | LED | 3 mm fixed yellow; exact manufacturer unverified | 7 | Visible light | Unlit front photograph and matching older front layout; no continuity measurement |
| R4, R8, R16, R20, R28 | LED series resistor | 680 ohm; tolerance/power rating unverified | 5 | Individual LED current limiting | Final builder list; firmware header; photos corroborate presence, not all values |
| R1, R2, R3, R5, R6, R7, R9, R10, R11, R12, R13, R14, R15, R17, R18, R19, R21, R22, R23, R24, R25, R26, R27, R29, R30 | LED series resistor | 1000 ohm; tolerance/power rating unverified | 25 | Individual LED current limiting | Final builder list; firmware header; photos corroborate presence, not all values |
| R_RESET | Resistor | 10 kohm; tolerance/power unverified | 1 | RESET pullup | Builder final connection list and supplied setup guide |
| USB1.R1 | Daughterboard resistor | 5.1 kohm; package/tolerance unverified | 1 | Type-C board R1 position; actual CC net unverified | Builder clarification; one resistor only |
| C1, C2, C3 | Nonpolar capacitor | 100 nF; voltage rating unverified | 3 | VCC/AVCC decoupling and AREF bypass | Final builder connection list and setup guide; disc capacitors visible |
| C4 | Polarized electrolytic capacitor | 47 uF / 16 V | 1 | Input supply bulk capacitor | Readable marking in base-interior photo; visible input wiring |
| RV1 | Potentiometer | 10 kohm; law/model unverified | 1 | ADC brightness input | Builder final specification and interior photo |
| KN1 | Potentiometer knob | Black body with green pointer | 1 | Brightness control grip | Front controls photo |
| SW1 | Momentary pushbutton | Normally open panel mount; model unverified | 1 | Mode selection | Builder and front/interior photos |
| SW2 | Toggle switch | ON-OFF-ON; three terminals; exact model unverified | 1 | Slow / LEDs off / fast | Builder; three-terminal interior view |
| USB1 | Type-C receptacle input board | 5 V VBUS/GND breakout; exact model unverified | 1 | External power input | Rear and interior photos |
| W_TREE | Insulated magnet wire | Enamelled wire; gauge/length unverified | As used; length unverified | Hand-wired matrix interconnect | Builder and rear photo |
| W_BASE | Flexible hookup wire | Insulated colored wire; gauge/length unverified | As used; length unverified | Power and controls wiring | Interior photo |
| PCB1 | Perfboard | Hand-cut tree shape; material/thickness unverified | 1 | Component support | Builder and front/rear photos; not a fabricated PCB |
| BODY | 3D printed enclosure body | Brown PLA Stone | 1 | Tree slot and panel control support | Supplied SLDPRT/STEP and builder filament clarification |
| COVER | 3D printed bottom cover | Brown PLA Stone | 1 | Bottom closure | Supplied SLDPRT/STEP; four body posts visible |
| F_USB | USB mounting screws | Size/thread/length unverified | 2 | Rear input board fixing | Rear/interior photographs |
| F_PANEL | Panel nuts and washers | Pot/button/toggle hardware; exact count/type unverified | Set; count unverified | Panel component fastening | Front/interior photographs |
| F_COVER | Cover fasteners | Size/type/count unverified | Unverified | Bottom cover fastening | Four mounting posts visible; installed screws not shown |
| SOCKET_U1 | Separate IC socket | DIP-28 if fitted; presence unverified | Unverified; not counted as confirmed | U1 mounting | Cannot confirm separate socket from supplied views |
| CAB_USB | External USB cable | USB cable; source-end connector/specification unverified | 1 | External 5 V connection | Cable visible in rear photograph; external accessory |
| PSU_EXT | External regulated source | 5 V USB; model/rating unverified | 1 | Power source; external accessory | Builder supply specification; source itself not photographed |
| SOLDER | Solder | Alloy/amount unverified | As used | Electrical joints | Visible hand-soldered joints |

Confirmed electrical totals: 30 LEDs, 30 LED resistors (5 × 680 ohm + 25 × 1 kohm), one 10 kohm RESET resistor, one reported 5.1 kohm daughterboard resistor, three supplied 100 nF capacitors and one photographed 47 uF electrolytic. Socket and cover fasteners remain unverified.

## Proposed improvements, not installed BOM

- Identify CC1/CC2 wiring and, if required by the actual board topology, add independently connected sink configuration resistors. No extra CC resistor is counted as installed.
- Optional strain relief or insulated joints may be assessed against the actual build. No unpictured connector, protection device or driver is drawn as fitted.

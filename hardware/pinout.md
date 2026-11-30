# Physical pin table

All numbers are ATmega8A-PU physical DIP-28 pins, top view, notch at the top. They are not Arduino D numbers.

| Pin | AVR function | Net | Connection |
|---:|---|---|---|
| 1 | PC6 / RESET | RESET | R_RESET to +5V; ISP RESET |
| 2 | PD0 / RXD | NC | Unused; target UART disabled |
| 3 | PD1 / TXD | K4 | LED cathode column 4 |
| 4 | PD2 / INT0 | BUTTON | SW1 to GND; internal pullup |
| 5 | PD3 / INT1 | SLOW | SW2 slow contact to GND; internal pullup |
| 6 | PD4 / XCK/T0 | FAST | SW2 fast contact to GND; internal pullup |
| 7 | VCC | +5V | C1 to pin 8; 3.3 V only during direct ESP32 ISP |
| 8 | GND | GND | Common ground |
| 9 | PB6 / XTAL1 | NC | Internal RC clock; no crystal |
| 10 | PB7 / XTAL2 | NC | Internal RC clock; no crystal |
| 11 | PD5 | S1 | Anode row 1 via individual resistors |
| 12 | PD6 | S2 | Anode row 2 via individual resistors |
| 13 | PD7 | S3 | Anode row 3 via individual resistors |
| 14 | PB0 | S4 | Anode row 4 via individual resistors |
| 15 | PB1 | S5 | Anode row 5 via individual resistors |
| 16 | PB2 / SS | NC | Unused |
| 17 | PB3 / MOSI | ISP_MOSI | Reserved for programming |
| 18 | PB4 / MISO | ISP_MISO | Reserved for programming |
| 19 | PB5 / SCK | ISP_SCK | Reserved for programming |
| 20 | AVCC | +5V | C2 to pin 22 |
| 21 | AREF | AREF | C3 to GND; not directly to +5V |
| 22 | GND | GND | Common ground |
| 23 | PC0 / ADC0 | POT_WIPER | RV1 wiper |
| 24 | PC1 | K1 | LED cathode column 1 |
| 25 | PC2 | K2 | LED cathode column 2 |
| 26 | PC3 | K3 | LED cathode column 3 |
| 27 | PC4 | K5 | LED cathode column 5 |
| 28 | PC5 | K6 | LED cathode column 6 |

Cross-checked with the Microchip DS40001974B PDIP pinout, the final builder connection list and firmware register masks. ISP GPIO assignments are in [programming.md](../docs/programming.md).

## Electrical matrix

| | K1 | K2 | K3 | K4 | K5 | K6 |
|---|---|---|---|---|---|---|
| S1 | L1 | L2 | L3 | L4 | L5 | L6 |
| S2 | L7 | L8 | L9 | L10 | L11 | L12 |
| S3 | L13 | L14 | L15 | L16 | L17 | L18 |
| S4 | L19 | L20 | L21 | L22 | L23 | L24 |
| S5 | L25 | L26 | L27 | L28 | L29 | L30 |

The older rear layout had K4→27, K5→28, K6→16. That mapping is superseded. The valid mapping is K4→3/PD1, K5→27/PC4, K6→28/PC5.

# Firmware implementation

Source: firmware/ATmega8A_CamAgaci_Final/ATmega8A_CamAgaci_Final.ino, copied byte for byte from the supplied firmware ZIP. No pin or algorithm changes were made.

## Timer1 and matrix PWM

The sketch defines its own main() and uses AVR registers directly. It disables the watchdog and UART, does not initialize Arduino Timer0 timekeeping, and does not use delay(), millis(), analogWrite() or Serial.

Timer1 runs in CTC mode with no prescaling. At F_CPU = 1 MHz, OCR1A values are 160 × weight − 1 for weights 1, 2, 4 and 8. There are 20 scan slots: four bit planes × five rows. The nominal ideal full scan is 5 × (1+2+4+8) × 160 µs = 12 ms, about 83.3 Hz. This is derived from register settings, not oscilloscope verification.

Each ISR releases row drivers before changing column levels. DDRD initially keeps only PD1 as an output; DDRB becomes zero. The selected row is then actively driven HIGH. PORTC bits 1–5 and PD1 carry columns; selected cathodes are LOW. The implementation special-cases col==3 for PD1 and maps remaining columns to PC1, PC2, PC3, PC4 and PC5.

Two banks of 20 ScanSlot records hold the scan data. The foreground fills the inactive bank, publishes pendingBank last, and the ISR switches at scan==0. clockTicks counts weighted 160 µs units; 16-bit subtraction handles natural wrap for the short control/render/save intervals.

## Animation

The foreground renders nominally every 250 ticks = 40 ms. It interpolates flash keyframes or wave tables, applies transition envelopes and multiplies LED intensity by the master brightness. Final intensity is rounded to 0–15 PWM levels.

The 3120-byte effectFrames array stores 208 keyframes, each 15 bytes for 30 four-bit LED levels. Table offsets are 0, 720, 1680 and 2400 bytes; counts are 48, 64, 48 and 48. This is flash storage, not 3120 bytes of SRAM.

## ADC

ADMUX selects ADC0 with AVCC reference (REFS0 set). AREF has a capacitor to ground. The ADC prescaler is 8, giving a nominal 125 kHz ADC clock at a 1 MHz CPU. The foreground polls conversion completion and starts the next sample.

A quarter-step low-pass update, (3 × previous + sample + 2) / 4, smooths 10-bit readings. The result is shifted to eight bits. Values below 3 clamp to zero and values above 251 clamp to 255.

## Input filtering

PD2, PD3 and PD4 use internal pullups. Every nominal 8 ms the combined input bits are compared with a candidate; four stable subsequent polls accept it. A LOW-to-HIGH transition on PD2 advances the mode once. The first accepted boot state is not counted as a button release.

## EEPROM

Sixteen slots use four bytes each: sequence, mode, inverse mode, commit marker. Load requires marker 0xA5, mode < 7 and a valid complement. Signed eight-bit sequence differences identify the newest valid record across sequence wrap within the 16-slot journal.

A save begins after 12500 ticks (nominal 2 seconds) without a new mode change. The state machine invalidates the destination marker, writes sequence/mode/complement, then commits the marker last. Byte writes are started asynchronously; the foreground returns while EEWE is busy. Interrupts are masked only for the short write-start sequence.

This design reduces repeated writes and keeps a previous committed slot during an interrupted save. It is an intended behavior from source inspection, not proof of brownout behavior or EEPROM lifetime in the physical lamp.

## Reproducibility limits

The original setup guide states earlier AVR GCC 7.3.0 / MiniCore 3.1.3 compilation and earlier logic checks. Those statements remain historical source claims; they were not rerun merely by copying that guide. The user separately reports successful Arduino IDE programming and working hardware. Arduino IDE and ESP32 core versions, the exact bridge source, programmer build and full upload log were not supplied.

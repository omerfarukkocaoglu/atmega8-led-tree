# Operation

Power the finished lamp from its 5 V Type-C input with the programmer fully disconnected.

## Input behavior verified from source

The momentary button advances the mode on release. A held button does not repeat; holding it at startup does not cause a mode jump. Inputs are polled nominally every 8 ms and accepted after the same candidate has been seen through four subsequent polls, so the filter delay is roughly 32–40 ms.

Toggle slow = PD3 grounded, fast = PD4 grounded. Both contacts open means LED off; both grounded also mean off. The center position leaves the MCU powered. The phase is frozen while off. On resuming, the current effect fades in. Speed changes do not reset phase. Steady light is the same in both speed positions.

The pot affects all modes. A low-pass filter smooths ADC samples. The 8-bit master brightness is multiplied by each LED's effect level, then quantized to four PWM bits, giving 16 PWM levels including off.

## Mode list

| User number / internal index | Mode | Nominal base period | Table frames |
|---|---|---:|---:|
| 1 / 0 | Z → Heart → Ö | 10050 ms | Three masks with independent envelopes |
| 2 / 1 | Steady light | 1000 ms phase parameter; image constant | All LEDs at full effect level |
| 3 / 2 | Soft breathing | 4800 ms | 64-sample wave, interpolated |
| 4 / 3 | Starry night | 16000 ms | 48 |
| 5 / 4 | Snowfall | 12800 ms | 64 |
| 6 / 5 | Comet | 6667 ms | 48 |
| 7 / 6 | Infinite double helix | 6981 ms | 48 |

Periods are source parameters before slow 0.65× and fast 1.8× phase increments, rounding and transitions. They are not measured timing results.

In mode 1, glyphs appear separately; the code does not crossfade different letters over one another. During a mode change, the previous image fades out before the new effect fades in. Changing mode resets phase. Effects 4–7 interpolate packed four-bit keyframes stored in flash.

| Glyph | LEDs from decoded source mask |
|---|---|
| Z | L2, L3, L4, L8, L12, L17, L18, L19, L20, L21 |
| Heart | L2, L4, L5, L6, L7, L8, L9, L11, L12, L13, L14, L19 |
| Ö | L2, L4, L6, L7, L8, L10, L15, L16, L22, L25, L26, L27, L28 |

L16 and L22 are off in Z. Fixed LED colors come from the physical components; the firmware does not create RGB colors.

## Saved state

The selected mode is saved approximately 2 seconds after a change, provided it differs from the saved mode. Allow about 3 seconds before power removal. Phase, brightness and speed are not stored. Startup reads the most recent valid record, otherwise selects internal mode 0.

On an ordinary power cycle, the stored mode starts from its beginning. A programming operation can erase EEPROM depending on programmer/fuse behavior. No controlled power-interruption test is claimed.

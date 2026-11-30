// ATmega8A-PU Christmas tree, seven modes. PHYSICAL DIP-28 pins below.
// MiniCore 3.1.3: ATmega8, Internal 1 MHz, No bootloader.
// Do NOT burn bootloader or change the already-working E1 / D9 fuses.
// ISP: 3.3 V only while directly connected to ESP32; remove ALL ISP wires
// and USB power before supplying this lamp with its own 5 V Type-C input.
// Rows S1..S5: 11/PD5,12/PD6,13/PD7,14/PB0,15/PB1 (ANODES).
// Columns K1..K6: 24/PC1,25/PC2,26/PC3,3/PD1,27/PC4,28/PC5 (CATHODES).
// One resistor per LED: R4,8,16,20,28=680 ohm; all others=1 kohm.
// Controls: pot wiper=23/ADC0; button=4/PD2 to GND;
// toggle common=GND, slow=5/PD3, fast=6/PD4, centre=both open.
// VCC7, AVCC20; GND8,22; 100 nF at each supply pair.
// AREF21: 100 nF to GND, not directly connected to VCC.
// Pins 2/PD0,16/PB2 and ISP pins 17..19 are not driven.

#include <Arduino.h>
#include <avr/io.h>
#include <avr/interrupt.h>
#include <avr/pgmspace.h>
#include <avr/wdt.h>
#include <util/atomic.h>

#if !defined(__AVR_ATmega8__) && !defined(__AVR_ATmega8A__)
#error Select MiniCore ATmega8, not ESP32, when compiling this file.
#endif
#if F_CPU != 1000000UL
#error Select Internal 1 MHz in the Clock menu.
#endif

// Set to 0 ONLY if the potentiometer is missing/broken; uses fixed brightness.
#define USE_POT 1
#define FIXED_BRIGHTNESS 200
// Swap these two pin labels if the physical toggle direction feels reversed.
#define SLOW_INPUT PD3
#define FAST_INPUT PD4

// Precomputed 4-bit keyframes; LED order L1..L30, two LEDs per byte.
const uint8_t effectFrames[3120] PROGMEM = {
  16,48,0,12,0,176,0,4,1,240,0,1,6,144,0,0,144,0,6,3,208,0,0,7,
  128,0,0,12,48,80,0,224,0,2,14,32,16,0,15,16,16,0,15,17,240,2,224,80,
  0,10,0,64,0,11,0,48,0,12,8,112,6,145,240,0,1,0,208,0,3,0,144,16,
  6,15,16,12,56,112,0,0,2,208,0,0,0,224,176,2,4,0,15,31,16,0,0,10,
  80,0,0,2,227,208,0,0,0,12,4,0,16,0,15,16,0,0,6,158,32,0,0,2,
  6,0,0,112,0,8,0,0,80,12,58,0,0,0,10,2,0,1,240,0,1,0,17,240,
  15,17,0,16,0,15,0,0,4,176,0,0,0,56,112,12,0,0,112,0,8,0,0,13,
  48,0,16,0,159,16,6,0,1,240,0,1,32,0,14,0,0,176,0,228,0,2,0,4,
  176,0,0,160,0,5,0,3,208,2,224,0,0,0,13,48,0,80,240,0,1,0,14,32,
  6,144,0,32,0,13,0,1,240,128,0,80,0,10,0,12,48,0,160,0,5,0,8,112,
  16,1,240,0,17,0,15,16,1,240,0,17,0,15,16,0,8,112,0,48,0,12,0,7,
  128,0,176,0,4,0,0,15,16,0,144,0,22,0,15,16,3,208,0,0,0,0,4,0,
  0,224,0,66,0,11,0,14,32,0,16,0,0,0,0,2,224,0,208,0,83,0,10,0,
  0,48,0,0,0,0,6,144,2,208,1,240,0,1,0,0,144,0,0,0,0,12,48,10,
  80,8,112,0,0,0,0,224,0,0,16,0,31,16,31,16,15,16,0,0,0,2,224,2,
  0,48,0,124,0,184,0,4,0,0,0,0,6,144,10,0,144,1,246,3,209,0,0,0,
  0,0,0,28,48,95,0,224,4,178,14,32,0,0,0,0,16,0,127,17,248,2,224,93,
  48,10,0,0,0,0,0,48,1,252,8,113,38,145,254,0,1,0,0,0,0,0,144,20,
  182,15,16,172,56,117,0,0,0,0,0,0,0,224,189,50,4,0,255,31,17,0,0,0,
  0,0,0,34,227,221,0,0,0,140,4,0,0,0,0,0,0,0,166,158,37,0,0,0,
  22,0,0,0,0,0,0,0,81,252,58,1,0,0,0,2,0,0,0,0,0,0,17,247,
  143,17,0,0,0,0,0,0,0,0,0,0,16,56,127,28,0,0,0,0,0,0,0,0,
  0,0,16,64,159,27,6,0,0,0,0,0,0,0,0,0,0,176,208,228,3,2,0,0,
  0,0,0,0,0,0,0,3,210,210,224,0,0,0,0,0,0,80,0,0,0,0,14,42,
  86,144,0,0,0,0,0,1,240,0,0,80,16,10,15,28,48,0,0,0,0,0,8,114,
  0,1,240,112,17,8,15,16,0,0,0,16,0,15,26,0,8,113,240,48,1,12,0,0,
  0,0,176,16,4,15,0,15,20,176,144,0,6,0,0,0,3,208,112,0,8,0,4,13,
  48,224,0,2,0,0,0,14,33,240,16,1,32,0,14,2,224,0,0,0,80,0,10,4,
  176,48,0,160,0,5,6,144,0,0,1,240,0,1,13,48,144,0,240,0,1,12,48,0,
  0,8,112,32,0,13,0,224,0,128,16,0,15,16,16,0,15,16,160,0,5,2,224,0,
  15,2,0,4,0,176,0,0,0,0,2,0,0,176,0,45,0,0,0,0,240,0,0,0,
  0,2,0,0,96,0,136,0,0,1,0,224,0,0,0,1,1,0,0,16,0,210,0,0,
  2,0,144,0,0,0,6,0,0,0,0,0,240,0,0,2,0,64,0,0,0,11,0,0,
  0,32,0,209,0,32,0,0,0,0,0,0,15,0,0,0,32,0,131,0,128,0,0,16,
  0,0,0,14,0,0,16,16,0,33,0,208,0,0,32,0,0,0,9,0,0,96,0,0,
  4,0,240,0,0,32,0,0,0,4,0,0,176,0,0,25,0,208,0,0,2,0,0,0,
  0,0,0,240,0,0,62,0,128,0,0,8,0,0,0,1,0,0,224,0,0,31,0,32,
  0,0,13,0,0,0,2,0,0,144,0,0,75,0,0,0,0,15,0,0,0,2,0,0,
  64,0,0,150,0,16,0,0,13,0,0,2,0,0,0,0,0,0,225,0,48,0,0,8,
  0,0,8,0,0,0,16,0,0,240,0,16,0,0,2,0,0,13,0,0,0,32,0,0,
  178,0,4,0,0,0,0,0,15,0,0,0,32,0,0,98,0,9,0,0,1,0,0,13,
  0,0,32,0,0,0,17,0,14,0,0,3,0,0,8,0,0,128,0,0,0,6,0,15,
  0,0,1,0,0,2,0,0,208,0,0,0,43,0,11,0,0,4,0,0,0,0,0,240,
  0,0,0,47,0,6,0,0,9,0,0,1,0,0,208,0,0,0,30,16,1,0,0,14,
  0,0,3,0,0,128,0,0,0,9,96,0,0,0,15,0,0,1,0,0,32,0,0,0,
  4,176,2,0,0,11,0,0,4,0,0,0,0,0,0,0,240,2,0,0,6,0,0,9,
  0,0,16,0,0,0,1,224,1,16,0,1,0,0,14,0,0,48,0,0,0,2,144,0,
  96,0,0,0,0,15,0,0,16,0,0,0,2,64,0,176,0,2,0,0,11,0,0,64,
  0,0,0,2,0,0,240,0,2,0,0,6,0,0,144,0,0,0,8,16,0,224,0,1,
  16,0,1,0,0,224,0,0,0,13,32,0,144,0,0,96,0,0,0,0,240,0,0,0,
  15,32,0,64,0,0,176,0,2,0,0,176,0,0,0,13,2,0,0,0,0,240,0,2,
  0,0,96,0,0,0,8,8,0,16,0,0,224,0,1,0,1,16,0,0,0,2,13,0,
  32,0,0,144,0,0,0,6,0,0,0,0,0,15,0,32,0,0,64,0,0,0,11,32,
  0,0,0,1,13,0,2,0,0,0,0,0,0,15,32,0,0,0,3,8,0,8,0,0,
  16,0,0,0,14,16,0,0,1,1,2,0,13,0,0,32,0,0,0,9,0,0,0,6,
  4,0,0,15,0,0,32,0,0,0,4,0,0,0,11,9,1,0,13,0,0,2,0,0,
  0,0,0,0,0,15,14,3,0,8,0,0,8,0,0,0,1,0,0,0,14,15,1,0,
  2,0,0,13,0,0,0,2,0,0,0,9,11,64,0,0,0,0,15,0,0,0,2,0,
  0,0,4,6,144,0,1,0,0,13,0,0,2,0,0,0,0,0,1,224,0,3,0,0,
  8,0,0,8,0,0,0,0,1,0,240,0,1,0,0,2,0,0,13,0,0,0,0,2,
  2,176,0,64,0,0,0,0,0,15,0,0,0,0,2,2,96,0,144,0,0,1,0,0,
  13,0,0,0,2,0,1,16,0,224,0,0,3,0,0,8,0,0,0,8,0,6,0,0,
  240,0,0,1,0,0,2,0,0,0,13,0,11,32,0,176,0,0,64,0,0,0,0,0,
  0,15,0,15,32,0,96,0,0,144,0,0,1,0,0,0,13,0,14,17,0,16,0,0,
  224,0,0,3,0,0,0,8,0,9,6,0,0,0,0,240,0,0,1,0,0,0,2,0,
  4,11,0,32,0,0,176,0,0,0,4,0,0,0,0,0,15,0,32,0,0,96,0,0,
  0,9,0,0,1,0,1,14,0,17,0,0,16,0,0,0,14,0,0,3,0,2,9,0,
  6,0,0,0,0,0,0,15,0,0,1,0,2,4,0,11,0,0,32,0,0,0,11,0,
  0,64,0,2,0,0,15,0,0,32,0,0,0,6,0,0,144,0,8,1,0,14,0,16,
  16,0,0,0,1,0,0,224,0,13,2,0,9,0,96,0,0,0,0,0,0,0,240,0,
  15,32,0,0,0,0,0,0,0,0,0,141,36,0,0,14,176,0,0,0,0,0,0,0,
  0,0,106,18,0,0,12,245,0,0,0,0,0,0,0,0,0,55,1,0,0,25,223,0,
  0,0,0,0,0,0,0,0,37,1,0,0,150,190,0,0,0,0,0,0,0,0,0,19,
  0,0,0,244,141,3,0,0,0,0,0,0,0,0,1,0,0,0,226,90,29,0,0,0,
  0,0,0,0,0,1,0,0,0,177,55,127,0,0,0,0,0,0,0,0,0,0,0,0,
  128,36,253,2,0,0,0,0,0,0,0,0,0,0,0,96,18,234,11,0,0,0,0,0,
  0,0,0,0,0,0,48,1,199,95,0,0,0,0,0,0,0,0,0,0,0,32,1,149,
  253,1,0,0,0,0,0,0,0,0,0,0,16,0,99,235,9,0,0,0,0,0,0,0,
  0,0,0,0,0,65,216,15,0,0,3,0,0,0,0,0,0,0,0,0,33,165,14,0,
  16,13,0,0,0,0,0,0,0,0,0,16,115,11,0,112,15,0,0,0,0,0,0,0,
  0,0,0,66,8,0,242,13,0,0,0,0,0,0,0,0,0,0,33,6,0,235,10,0,
  0,0,0,0,0,0,0,0,0,16,3,80,207,7,0,0,0,0,0,0,0,0,0,0,
  16,2,241,157,5,0,0,0,0,0,0,0,0,0,0,0,1,233,107,3,0,0,0,0,
  0,0,0,0,0,0,0,48,223,72,1,0,0,0,0,0,0,0,0,0,0,0,208,174,
  37,17,0,0,0,0,0,0,0,0,0,0,0,240,123,19,112,0,0,0,0,0,0,0,
  0,0,0,0,208,72,2,240,2,0,0,0,0,0,0,0,0,0,0,160,38,1,224,11,
  0,0,0,0,0,0,0,0,0,0,112,19,0,192,95,0,0,0,0,0,0,0,0,0,
  0,80,18,0,144,253,1,0,0,0,0,0,0,0,0,0,48,1,0,96,235,9,0,0,
  0,0,0,0,0,0,0,16,0,0,64,216,63,0,0,0,0,0,0,0,0,0,16,0,
  0,32,165,222,1,0,0,0,0,0,0,0,0,0,0,0,16,115,251,7,0,0,0,0,
  0,0,0,0,0,0,0,0,66,216,47,0,0,0,0,0,0,0,0,0,0,0,0,33,
  166,190,0,0,0,0,0,0,0,0,0,0,0,0,16,115,252,0,0,0,80,0,0,0,
  0,0,0,0,0,16,82,217,0,0,0,241,0,0,0,0,0,0,0,0,0,49,182,0,
  0,0,233,0,0,0,0,0,0,0,0,0,16,132,0,0,48,223,0,0,0,0,0,0,
  0,0,0,16,82,0,0,209,174,0,0,0,0,0,0,0,0,0,0,49,0,0,247,123,
  0,0,0,0,0,0,0,0,0,0,32,0,32,223,72,0,0,0,0,0,0,0,0,0,
  0,16,0,176,174,38,0,0,0,0,0,0,0,0,0,0,0,0,245,124,19,0,0,0,
  0,0,0,0,0,0,0,0,16,223,89,18,0,0,0,0,0,0,0,0,0,0,0,144,
  190,54,1,0,0,0,0,0,0,0,0,0,0,0,243,141,20,0,1,0,0,0,0,0,
  0,0,0,0,0,237,90,18,0,7,0,0,0,0,0,0,0,0,0,0,191,55,1,0,
  170,216,220,162,249,7,96,12,96,127,0,140,1,32,249,187,230,233,196,247,6,80,12,161,
  142,1,155,2,48,236,204,244,246,199,245,5,64,12,227,185,2,185,4,80,206,205,243,228,
  186,243,5,64,12,247,197,6,199,22,129,143,206,242,178,157,241,5,64,44,203,162,25,180,
  41,195,78,191,226,129,111,241,6,80,76,143,97,60,129,92,246,42,191,209,113,143,241,23,
  96,124,79,64,108,64,155,235,5,175,209,146,205,226,25,129,187,45,32,154,16,200,159,2,
  175,209,179,233,196,44,145,217,26,16,184,0,179,77,0,174,209,197,246,151,62,178,247,24,
  0,198,0,97,24,0,189,209,184,228,105,95,196,244,6,0,197,0,97,21,0,188,226,170,
  194,60,158,183,242,5,0,196,0,195,42,0,203,242,139,161,30,219,154,241,5,0,196,16,
  248,108,1,202,243,108,129,15,247,92,240,5,0,196,64,221,170,3,201,244,92,96,15,227,
  59,240,6,0,196,129,143,198,23,184,230,76,80,15,178,44,240,7,0,197,212,77,163,58,
  168,216,76,64,15,196,79,224,25,16,183,247,41,113,108,135,186,59,64,30,183,142,193,44,
  16,169,235,21,64,155,103,141,59,64,30,154,203,146,62,48,123,205,3,48,186,87,110,76,
  80,63,108,248,84,111,80,76,175,2,32,200,71,79,76,80,95,76,244,55,173,129,43,143,
  1,16,199,104,94,92,97,143,43,210,26,233,179,23,143,1,16,198,136,109,124,129,175,25,
  177,12,245,199,4,127,1,16,198,185,138,139,161,190,23,145,14,194,156,1,143,1,16,198,
  218,168,169,210,204,6,112,15,112,111,0,159,2,16,200,235,182,199,228,201,5,96,15,129,
  174,1,206,3,32,185,252,196,197,247,198,4,80,15,178,233,3,236,5,64,155,253,195,179,
  234,196,4,80,15,198,245,7,248,24,97,124,254,194,145,189,194,4,80,31,169,194,43,228,
  60,146,75,239,178,97,143,193,5,96,63,108,129,79,162,111,197,24,223,177,129,127,193,6,
  113,111,76,64,127,80,190,185,4,223,161,194,157,178,24,145,158,42,32,189,32,249,140,1,
  223,161,228,185,147,25,194,188,24,16,218,0,212,59,0,222,161,247,198,117,43,227,201,6,
  16,248,0,129,22,0,221,177,233,180,72,76,245,198,5,0,246,0,81,22,0,236,178,204,
  162,42,123,233,195,4,0,245,0,162,60,0,251,194,174,129,27,169,189,193,4,0,245,16,
  198,143,1,250,195,143,97,12,197,127,192,4,0,245,48,170,221,4,249,196,111,80,12,179,
  62,192,4,0,246,113,108,248,24,232,182,95,64,12,194,43,192,5,0,247,163,58,212,77,
  216,168,79,64,12,244,76,176,23,16,233,198,23,146,127,183,138,78,48,27,232,123,161,25,
  32,204,185,4,81,190,135,109,78,48,43,188,169,113,59,48,158,171,3,48,220,103,94,95,
  64,76,143,198,67,92,96,95,140,2,32,250,71,79,95,64,124,79,196,37,139,161,61,124,
  1,16,248,88,110,111,81,172,45,178,24,183,227,25,108,1,16,248,104,141,143,113,204,27,
  145,10,196,247,5,108,1,16,247,137,186,174,129,235,25,113,11,145,204,2,108,1,16,248,
};
const uint8_t breathWave[64] PROGMEM = {
  26,26,28,30,34,39,45,52,59,67,76,86,96,107,118,129,140,151,163,174,184,194,204,213,
  221,229,236,241,246,250,253,254,255,254,253,250,246,241,236,229,221,213,204,194,184,174,163,151,
  140,129,118,107,96,86,76,67,59,52,45,39,34,30,28,26,
};
const uint8_t smoothWave[33] PROGMEM = {
  0,1,3,6,11,17,24,31,40,49,59,70,81,92,104,116,128,139,151,163,174,185,196,206,
  215,224,231,238,244,249,252,254,255,
};
const uint16_t modePeriod[7] PROGMEM = {10050,1000,4800,16000,12800,6667,6981};
const uint16_t tableOffset[4] PROGMEM = {0,720,1680,2400};
const uint8_t tableCount[4] PROGMEM = {48,64,48,48};
const uint32_t loveMasks[3] PROGMEM = {0x1f088eUL,0x43dfaUL,0xf20c2eaUL};


// Timer1 owns matrix PWM. No Arduino delay(), millis(), analogWrite(), Serial.
// 4 bit PWM, 5 rows, 160 us base: full refresh about 83 Hz.
// All inactive rows are inputs WITHOUT pullups; rows are released before
// changing column voltages. At most one complete matrix row is driven.
struct ScanSlot {
  uint8_t pc, pd, pb, dd, weight;
  uint16_t top;
};
ScanSlot screens[2][20];
volatile uint8_t activeBank = 0;
volatile uint8_t pendingBank = 255;
volatile uint8_t displayOn = 0;
volatile uint8_t requestedOn = 0;
volatile uint16_t clockTicks = 0; // One tick = 160 us; wraps naturally.
const uint8_t controlPullups = _BV(PD2)|_BV(PD3)|_BV(PD4);
const uint8_t columnC = 0x3e;
const uint8_t rowD[5] = {32,64,128,0,0};
const uint8_t rowB[5] = {0,0,0,1,2};
uint8_t levels[30] = {};
uint8_t oldLevels[30] = {};
uint8_t mode = 0;
uint8_t speed = 0; // 0=off, 1=slow, 2=fast
uint8_t master = 0;
uint8_t fadeStep = 32;
uint16_t phase = 0;
uint16_t phaseStep[2] = {};
uint16_t lastControl = 0, lastRender = 0;
uint8_t stableControl = 0xff, controlCandidate = 0xff, stableCount = 0;
uint8_t savedMode = 0, savedSequence = 0, savedSlot = 15;
uint16_t modeChangedAt = 0;
uint8_t saveStage = 255, saveTarget = 0, saveMode = 0, saveSequence = 0;

ISR(TIMER1_COMPA_vect) {
  static uint8_t scan = 0, previousWeight = 1;
  // Blank first: this also prevents a latched HIGH from becoming a pullup.
  DDRD = _BV(PD1);
  DDRB = 0;
  PORTD = controlPullups | _BV(PD1);
  PORTB = 0;
  clockTicks += previousWeight;
  if (scan == 0 && pendingBank != 255) {
    activeBank = pendingBank;
    pendingBank = 255;
    displayOn = requestedOn;
  }
  const ScanSlot *s = &screens[activeBank][scan];
  OCR1A = s->top;
  previousWeight = s->weight;
  PORTC = s->pc;
  if (displayOn) {
    PORTD = s->pd;
    PORTB = s->pb;
    DDRB = s->pb;
    DDRD = s->dd;
  }
  if (++scan == 20) scan = 0;
}

uint16_t nowTicks() {
  uint16_t t;
  ATOMIC_BLOCK(ATOMIC_RESTORESTATE) { t = clockTicks; }
  return t;
}

uint8_t readEE(uint8_t address) {
  while (EECR & _BV(EEWE)) {}
  EEAR = address;
  EECR |= _BV(EERE);
  return EEDR;
}

void startEE(uint8_t address, uint8_t value) {
  // One byte only, asynchronous; the PWM interrupt remains available.
  EEAR = address;
  EEDR = value;
  ATOMIC_BLOCK(ATOMIC_RESTORESTATE) {
    EECR |= _BV(EEMWE);
    EECR |= _BV(EEWE);
  }
}

void loadMode() {
  bool found = false;
  for (uint8_t slot=0; slot<16; ++slot) {
    uint8_t a=slot*4, seq=readEE(a), m=readEE(a+1), inverse=readEE(a+2);
    if (readEE(a+3)!=0xa5 || m>=7 || uint8_t(m^inverse)!=255) continue;
    if (!found || int8_t(seq-savedSequence)>0) {
      found=true; savedSequence=seq; savedSlot=slot; savedMode=m;
    }
  }
  mode = savedMode;
}

void serviceSave(uint16_t now) {
  if (EECR & _BV(EEWE)) return;
  if (saveStage == 255) {
    if (savedMode==mode || uint16_t(now-modeChangedAt)<12500) return;
    saveTarget=(savedSlot+1)&15; saveSequence=savedSequence+1;
    saveMode=mode; saveStage=0;
  }
  uint8_t a=saveTarget*4;
  // Invalidate destination, then write payload, commit LAST. Sixteen slots
  // distribute wear. If power fails mid-save the older committed slot remains.
  switch (saveStage) {
    case 0: startEE(a+3,0); break;
    case 1: startEE(a,saveSequence); break;
    case 2: startEE(a+1,saveMode); break;
    case 3: startEE(a+2,uint8_t(~saveMode)); break;
    case 4: startEE(a+3,0xa5); break;
    default:
      savedMode=saveMode; savedSlot=saveTarget; savedSequence=saveSequence;
      saveStage=255; return;
  }
  ++saveStage;
}

void calculateStep() {
  uint16_t period=pgm_read_word(&modePeriod[mode]);
  // Each render is 40 ms. Global speed ratios: slow=0.65, fast=1.8.
  phaseStep[0]=(1703936UL+period/2)/period;
  phaseStep[1]=(4718592UL+period/2)/period;
}

void nextMode(uint16_t now) {
  for (uint8_t i=0;i<30;++i) oldLevels[i]=levels[i];
  mode=(mode+1)%7; phase=0;
  fadeStep = speed ? 0 : 32;
  modeChangedAt=now;
  calculateStep();
}

uint8_t smooth8(uint8_t value) {
  uint8_t n=value>>3, f=value&7;
  uint8_t a=pgm_read_byte(&smoothWave[n]);
  uint8_t b=pgm_read_byte(&smoothWave[n+1]);
  return (uint16_t(a)*(8-f)+uint16_t(b)*f)>>3;
}

void controls(uint16_t now) {
  uint8_t pins=PIND&0x1c;
  if (pins!=controlCandidate) { controlCandidate=pins; stableCount=0; }
  else if (stableCount<4) ++stableCount;
  if (stableCount==4 && stableControl!=pins) {
    uint8_t previous=stableControl;
    stableControl=pins;
    bool slow=!(pins&_BV(SLOW_INPUT)), fast=!(pins&_BV(FAST_INPUT));
    uint8_t newSpeed = slow==fast ? 0 : (slow ? 1 : 2);
    if (!newSpeed) { displayOn=0; requestedOn=0; } // Actual blanking by next scan interrupt.
    else if (!speed) {
      for (uint8_t i=0;i<30;++i) oldLevels[i]=0;
      fadeStep=16;
    }
    speed=newSpeed;
    // Act once on release, avoiding a mode jump if button was held at boot.
    if (previous!=0xff && !(previous&_BV(PD2)) && (pins&_BV(PD2))) nextMode(now);
  }
#if USE_POT
  if (!(ADCSRA&_BV(ADSC))) {
    static uint16_t filtered=0;
    static bool first=true;
    uint16_t sample=ADC;
    if(first) { filtered=sample; first=false; }
    else filtered=(filtered*3+sample+2)/4;
    uint8_t v=filtered>>2;
    master = v<3 ? 0 : (v>251 ? 255 : v);
    ADCSRA |= _BV(ADSC);
  }
#else
  master=FIXED_BRIGHTNESS;
#endif
}

void renderEffect() {
  if (mode==0) {
    // Three stages over one phase cycle, no crossfade between different glyphs.
    uint32_t p=uint32_t(phase)*3;
    uint8_t stage=p>>16;
    uint16_t local=uint16_t(p);
    uint8_t envelope;
    if (local<12716) envelope=smooth8(uint32_t(local)*255/12716);
    else if (local<40105) envelope=255;
    else if (local<59665) envelope=255-smooth8(uint32_t(local-40105)*255/19560);
    else envelope=0;
    uint32_t mask=pgm_read_dword(&loveMasks[stage]);
    for (uint8_t i=0;i<30;++i) { levels[i]=(mask&1) ? envelope : 0; mask>>=1; }
  } else if (mode==1) {
    for (uint8_t i=0;i<30;++i) levels[i]=255;
  } else if (mode==2) {
    uint8_t n=phase>>10, f=(phase>>2)&255;
    uint8_t a=pgm_read_byte(&breathWave[n]), b=pgm_read_byte(&breathWave[(n+1)&63]);
    uint8_t v=(uint16_t(a)*(256-f)+uint16_t(b)*f)>>8;
    for (uint8_t i=0;i<30;++i) levels[i]=v;
  } else {
    uint8_t table=mode-3, count=pgm_read_byte(&tableCount[table]);
    uint32_t pos=uint32_t(phase)*count;
    uint8_t key=pos>>16, fraction=(pos>>8)&255;
    uint8_t next=key+1;
    if (next==count) next=0;
    uint16_t base=pgm_read_word(&tableOffset[table]);
    const uint8_t *a=&effectFrames[base+uint16_t(key)*15];
    const uint8_t *b=&effectFrames[base+uint16_t(next)*15];
    for (uint8_t i=0;i<15;++i) {
      uint8_t x=pgm_read_byte(a++), y=pgm_read_byte(b++);
      uint16_t low=uint16_t(x&15)*(256-fraction)+uint16_t(y&15)*fraction;
      uint16_t high=uint16_t(x>>4)*(256-fraction)+uint16_t(y>>4)*fraction;
      levels[2*i]=(low*17)>>8;
      levels[2*i+1]=(high*17)>>8;
    }
  }
  if (fadeStep<32) {
    // The previous mode fades completely out before the new mode fades in.
    // Different glyphs are never superimposed on one another.
    uint8_t k;
    if (fadeStep<16) {
      k=255-pgm_read_byte(&smoothWave[fadeStep*2]);
      for(uint8_t i=0;i<30;++i) levels[i]=(uint16_t(oldLevels[i])*k+127)/255;
    } else {
      k=pgm_read_byte(&smoothWave[(fadeStep-16)*2]);
      for(uint8_t i=0;i<30;++i) levels[i]=(uint16_t(levels[i])*k+127)/255;
    }
    ++fadeStep;
  }
}

bool publishFrame() {
  if (pendingBank!=255) return false;
  uint8_t bank=activeBank^1;
  uint8_t pwm[30];
  for (uint8_t i=0;i<30;++i) {
    uint8_t v=(uint16_t(levels[i])*master+127)/255;
    pwm[i]=(uint16_t(v)*15+127)/255;
  }
  for (uint8_t plane=0;plane<4;++plane) {
    uint8_t bit=1<<plane;
    for(uint8_t row=0;row<5;++row) {
      ScanSlot &s=screens[bank][plane*5+row];
      uint8_t c=columnC, d=_BV(PD1);
      for(uint8_t col=0;col<6;++col) if(pwm[row*6+col]&bit) {
        if(col==3) d=0;
        else c &= ~uint8_t(1<<(col<3 ? col+1 : col));
      }
      s.pc=c; s.pd=controlPullups|d|rowD[row];
      s.pb=rowB[row]; s.dd=_BV(PD1)|rowD[row];
      s.weight=bit; s.top=uint16_t(160)*bit-1;
    }
  }
  asm volatile("" ::: "memory");
  requestedOn = speed != 0;
  pendingBank=bank; // Published last; ISR swaps only at a full-frame boundary.
  return true;
}

// Own main avoids linking Arduino Timer0/timekeeping at 1 MHz. The Arduino
// IDE compiles this as an ordinary sketch. No additional library is required.
int main(void) {
  cli();
  MCUCSR=0;
  wdt_disable();
  UCSRB=0; // PD1 belongs to matrix K4; never enable UART.
  TIMSK=0;
  DDRB=0; PORTB=0;
  DDRC=columnC; PORTC=columnC;
  DDRD=_BV(PD1); PORTD=controlPullups|_BV(PD1);
  ACSR=_BV(ACD);
  loadMode();
  calculateStep();
#if USE_POT
  ADMUX=_BV(REFS0); // AVCC reference, channel ADC0.
  ADCSRA=_BV(ADEN)|_BV(ADPS1)|_BV(ADPS0)|_BV(ADSC); // ADC clock=125 kHz.
#endif
  publishFrame();
  TCCR1A=0; TCCR1B=_BV(WGM12)|_BV(CS10);
  OCR1A=159; TCNT1=0;
  TIFR=_BV(OCF1A); TIMSK=_BV(OCIE1A);
  sei();
  for (;;) {
    uint16_t now=nowTicks();
    if(uint16_t(now-lastControl)>=50) { lastControl=now; controls(now); }
    serviceSave(now);
    if(uint16_t(now-lastRender)>=250 && pendingBank==255) {
      lastRender=now;
      if(speed) {
        renderEffect();
        publishFrame();
        // Phase is frozen while fading out the previous effect, and while off.
        if(fadeStep>=16) phase+=phaseStep[speed-1];
      }
    }
  }
}

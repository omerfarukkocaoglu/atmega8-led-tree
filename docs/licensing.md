# Licensing choices and third-party attribution

No project-wide LICENSE file has been applied automatically. The public availability of a file does not establish permission to relicense it. Confirm ownership of the firmware, CAD, photographs and any assisted/generated contributions before selecting terms.

| Material you own | Suggested option | Practical effect |
|---|---|---|
| Original firmware | MIT, or GPL-3.0 if reciprocal source sharing is desired | Permissive reuse, or copyleft respectively |
| Original hardware design | CERN-OHL-P-2.0 | Hardware-oriented permissive terms |
| Original CAD | CERN-OHL-P-2.0; alternatively a clearly scoped chosen license | State whether CAD follows hardware terms |
| Original documentation and photos | CC BY 4.0 | Reuse with attribution |

These are options, not licenses already granted. For a simple permissive release, scope MIT to firmware and name the chosen hardware/documentation licenses explicitly. Do not add a badge suggesting the whole repository is MIT before making that choice.

## Third-party references

- Microchip Technology: [ATmega8A datasheet DS40001974B](https://ww1.microchip.com/downloads/aemDocuments/documents/MCU08/ProductDocuments/DataSheets/ATmega8A-Data-Sheet-DS40001974B.pdf), especially PDIP pinout, electrical limits, Timer1, ADC and EEPROM. Linked, not redistributed under the project's license.
- MCUdude: [MiniCore](https://github.com/MCUdude/MiniCore), recorded version 3.1.3. This repository does not relicense or vendor the core.
- Arduino: [Arduino IDE](https://www.arduino.cc/en/software/) and AVR headers/toolchain used by the supplied sketch; their licenses remain applicable to those tools and any linked components.
- Espressif: ESP32-S3 used as the programmer platform. The actual ISP bridge source/author/license was not supplied; identify it before redistributing that source.
- Dassault Systèmes SolidWorks and Bambu Studio were used for design/slicing, as reported by the builder.
- Open CASCADE via cadquery-ocp, Matplotlib and FFmpeg were used during repository preparation for geometry conversion, technical reference rendering and web media. They are tools, not claims that those vendors made or certified the lamp.
- Cirkit Designer was requested but no native project or export was produced.

Older layout illustrations are retained only as superseded references. Their provenance/ownership should be confirmed before any permissive relicensing. The current release does not claim another party's content as the builder's original work.

Author attribution supplied by the builder: **Ömer Faruk Kocaoğlu**.

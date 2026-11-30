# Original and superseded references

[original-setup.tr.md](original-setup.tr.md) is copied unchanged from the supplied final firmware package. It contains earlier build and software-check claims. Those are retained as historical source statements, not new checks performed during repository preparation.

The two images under legacy/ are older layout illustrations:

- [front-layout.png](legacy/front-layout.png): visual LED placement, 8 red / 8 green / 7 blue / 7 yellow.
- [rear-layout-SUPERSEDED.png](legacy/rear-layout-SUPERSEDED.png): **do not wire from this image**. It shows obsolete K4/K5/K6 pin assignments.

The obsolete rear mapping was K4→27, K5→28, K6→16. The valid final mapping is K4→3/PD1, K5→27/PC4, K6→28/PC5. The final builder list and unchanged firmware agree.

These illustrations are not current circuit schematics and are not Cirkit Designer exports. Their original image bytes are preserved; the filename and this note distinguish superseded material. See [the source inventory](../source-inventory.csv).

# Reproducing derived documentation

The firmware is unchanged and requires no generated documentation to build.

The reference sheets can be regenerated with:

```text
python hardware/render-reference-sheets.py
```

The STEP-derived meshes and previews can be regenerated with:

```text
python mechanical/convert-step.py
```

Install the required tools in an isolated Python environment. The preparation environment used Python 3.13.15, cadquery-ocp 8.0.1.1.0, NumPy 2.5.5, Matplotlib 3.11.2 and trimesh 5.2.2. These are recorded preparation tool versions, not the original lamp's firmware toolchain.

Run basic repository checks with the Python standard library:

```text
python tools/check-repository.py
```

That check writes docs/repository-checks.json. It checks source/documentation consistency and does not compile the firmware or exercise the physical hardware.

Web media was produced with FFmpeg: stills resized without metadata, controls image cropped as recorded in media.md, H.264 videos at 720 × 1280 / 30 fps with audio and metadata removed. Raw source media is intentionally kept outside the publication tree.

SVG, PNG and PDF reference sheets were drawn directly from the documentation netlist using Matplotlib. The combined circuit PDF contains the overview, matrix and power/control reference sheets; it is not an application-native Cirkit Designer document.

STL meshes were exported from the supplied STEP, normalized only to remove numerical degenerate faces and checked for closed topology. CAD geometry, control cutouts, dimensions and original coordinate placement were preserved.

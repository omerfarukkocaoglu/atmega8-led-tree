# Mechanical files

The supplied design has one body and one bottom cover. No assembly (.SLDASM), original STL or slicer project was supplied. Original part geometry and placements were not changed.

| Original filename | Repository file | Status |
|---|---|---|
| Gövde.SLDPRT | [source/enclosure-body.SLDPRT](source/enclosure-body.SLDPRT) | Original bytes preserved; not opened in SolidWorks |
| Kapak.SLDPRT | [source/bottom-cover.SLDPRT](source/bottom-cover.SLDPRT) | Original bytes preserved; not opened in SolidWorks |
| Gövde.STEP | [step/enclosure-body.step](step/enclosure-body.step) | Opened with Open CASCADE |
| Kapak.STEP | [step/bottom-cover.step](step/bottom-cover.step) | Opened with Open CASCADE |
| Not supplied | [stl/enclosure-body.stl](stl/enclosure-body.stl) | Derived from the supplied body STEP |
| Not supplied | [stl/bottom-cover.stl](stl/bottom-cover.stl) | Derived from the supplied cover STEP |

## Geometry inspection

| Part | STEP axis-aligned extents, X × Y × Z | Solid count | B-rep validity |
|---|---|---:|---|
| Body | Approximately 110.00 × 110.00 × 33.00 mm | 1 | Passed Open CASCADE check |
| Bottom cover | Approximately 104.20 × 104.20 × 1.85 mm | 1 | Passed Open CASCADE check |

These are computed CAD extents, not physical caliper measurements. A precise geometric bounding method was used; they are not estimates from the photograph. Native SolidWorks-to-STEP correspondence was not independently checked in SolidWorks.

STL meshes use 0.08 mm linear and 0.25 rad angular deflection. Body: 33,706 exported triangles; cover: 11,546 triangles. Ten numerical degenerate faces were removed from the body export; no holes were filled and no CAD dimension was changed. Both resulting meshes were reloaded and checked watertight. Coordinates were kept as supplied, including the original Z offset. See [inspection.json](inspection.json).

A valid B-rep or watertight mesh does not demonstrate component fit, print tolerance, assembly strength or completed mechanical testing.

## Previews

![Body exterior](previews/enclosure-body-outside.png)
![Body interior](previews/enclosure-body-inside.png)
![Bottom cover](previews/bottom-cover-outside.png)

These are STEP-derived CAD renderings, not photographs. The existing printed build is shown in [the project media](../docs/media.md).

The body has the tree-board top slot, three front control openings, rear USB input opening and four internal cover posts. The cover has four fixing holes. No component opening or dimension was moved to generate these previews or meshes.

## Printing and assembly

Filament used: **brown PLA Stone**, as reported by the builder. Slicer: Bambu Studio. The profile was described as “medium settings”; layer height, infill, wall count, nozzle, temperatures and printer model were not provided and must not be inferred.

Load the derived STL in millimeters, verify orientation and inspect supports/first layer before slicing for a particular printer. Reorienting in the slicer does not require editing the source CAD. The exact fastener thread/length and separate IC socket remain unconfirmed.

See [assembly notes](../docs/assembly.md) for installation without geometry changes.

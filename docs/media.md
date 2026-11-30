# Media selection and preparation

All six supplied still photographs were inspected together with the real video and two older layout illustrations. Photographs were used as construction evidence, not only decoration.

| Original | Publication copy | Reason / technical caption |
|---|---|---|
| 20261130_154231.jpg | [tree-lamp-hero.jpg](../media/photos/tree-lamp-hero.jpg) | Cover: the full lit tree, colors and enclosure are visible against a relatively simple background |
| 20261130_154259.jpg | [tree-front-lit-alt.jpg](../media/photos/tree-front-lit-alt.jpg) | Alternate lit front; controller and controls visible |
| 20261130_154318.jpg | [tree-front-unlit.jpg](../media/photos/tree-front-unlit.jpg) | LED color count, individual resistors and readable ATmega8A-PU marking |
| 20261130_154349.jpg | [tree-rear-wiring.jpg](../media/photos/tree-rear-wiring.jpg) | Hand-soldered matrix routing, ceramic discs and rear power input |
| 20261130_154417.jpg | [base-interior.jpg](../media/photos/base-interior.jpg) | Pot, button, three-terminal toggle, wiring, four posts and 47 µF / 16 V capacitor |
| 20261130_154440.jpg | [front-controls.jpg](../media/photos/front-controls.jpg) | Close-up of brightness knob, mode button and toggle |

Web photographs were resized to 1200 px width. The controls copy was cropped to the upper 1536 × 1360 px of the original, then resized to 1100 px width to remove unused tabletop. No exposure adjustment, component removal, synthetic element or defect concealment was applied. Metadata was removed from publication copies.

Untouched original inputs are preserved separately from the publication repository; their SHA-256 values are recorded in [source-inventory.csv](source-inventory.csv). The large original video and metadata-bearing stills are not needed in a normal GitHub source commit.

## Video

Original: 20261130_154607.mp4, approximately 59.84 seconds, portrait 1080 × 1920 HEVC with audio.

- [demo-full.mp4](../media/video/demo-full.mp4): full recording, converted to H.264, 720 × 1280, 30 fps, silent.
- [demo-short.mp4](../media/video/demo-short.mp4): source interval 00:12–00:36, same web format; shows changing real LED patterns.
- [demo-poster.jpg](../media/video/demo-poster.jpg): source frame at 00:40.
- [Encoding record](../media/video/encoding.json)

The recording was decoded for contact-sheet inspection across its duration. The clip demonstrates operation, not every mode's complete sequence or a controlled electrical test. Individual sampled patterns are not asserted as specific named modes without a synchronized record.

Original audio is retained only with the original source. Web versions omit it; location metadata is removed. No generated render is mixed into the real demo.

## Evidence limits and optional additional views

The current views support overall construction and LED color counts, but cannot establish every wire's continuity, every ceramic capacitor value or a separate IC socket.

If completing those unknowns later, use:

- A sharp macro of both sides of the Type-C board, showing socket pins, R1 and CC tracks; with power removed, a continuity map is more decisive than a photograph.
- A side macro of the MCU and board interface to reveal whether a DIP socket is fitted.
- The removed bottom cover with its actual screws beside a ruler to document fastener size/count.
- A capacitor marking close-up only if the three supplied 100 nF values need photographic corroboration.

These are targeted evidence gaps, not a request to repeat the existing product photographs.

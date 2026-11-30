# Assembly and maintenance

These notes describe the existing construction. They do not alter the printed geometry.

1. Work with Type-C and programmer power disconnected.
2. Preserve the hand-cut perfboard tree outline. Mount 30 LEDs in the documented physical layout; match each L number to its own R number and the final electrical matrix table.
3. Use enamelled wire with insulation retained at crossings. Expose enamel only at intended joints. Rear photographs document the handmade routing; they are not a complete continuity test.
4. Keep the controller at the trunk and decoupling close to its supply pins. Connect VCC and AVCC; use a capacitor to GND at AREF, not a direct +5 V connection.
5. Seat the tree board in the existing top slot. Route the control and power wires without pulling the trunk or pinching insulation.
6. Fit the potentiometer/knob, momentary button and ON-OFF-ON toggle into the existing front openings. Retain their actual washers and nuts.
7. Fit the Type-C board in the rear opening with the two photographed screws. Preserve the input capacitor's polarity.
8. Close the bottom cover using the existing mounting posts and matching actual fasteners. Screw diameter, length and cover screw count have not been confirmed; select from the physical build, not an assumed M3 specification.
9. With power still removed, check for shorts between +5V and GND and between unrelated matrix nets. Confirm LED direction and every branch resistor.
10. Disconnect all ISP wiring before normal 5 V operation.

Photographs show four internal posts and two rear USB mounting screws. They do not establish the size of screws, whether all posts are populated, or a separate DIP-28 socket.

For a new print, start from the supplied geometry and check slicer units in millimeters. Brown PLA Stone and Bambu Studio were used; the exact numerical profile was not recorded. Inspect the real part fit before choosing settings for another printer.

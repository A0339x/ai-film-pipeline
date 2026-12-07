# Prop & Creature Bible

For every hero prop, creature, vehicle, weapon, or anchored object that recurs across shots. Each entry locks the look so every reappearance matches.

---

## Entry: [Working name]

- **Type:** hero prop / creature / vehicle / weapon / signage / wardrobe item
- **First appearance:** Shot ##
- **Total appearances:** [count]
- **Real size:** [centimetres or inches, as measured or as the real object is listed; the video skill states it against a body part]
- **Real object?** Yes / No. If yes, list the real photos you have (press or product shots, owner photos, listing photos). They lock badging, stitching and gauge numerals that generation tends to get wrong, and cost nothing to generate. Keep each one as its own full-size image, one angle or detail per file, not tiled into a grid, so a later prompt can attach only the one it needs.

### Locked visual description

A self-contained paragraph that can paste into a `shotcaller` or `magicut` ASSETS line, or into a `scenecraft` plate. Cover:

- **Form & scale:** dimensions, proportions, silhouette. State scale in words and against a body part ("a 20cm knife, noticeably shorter than the forearm"); a flat gray sheet gives no size cues.
- **Materials:** every surface — matte, glossy, brushed, weathered, oxidized, painted, decaled
- **Colors:** primary, secondary, accents (a HEX value only for a Seedream 5.0 Pro prompt, beside a plain description)
- **Mechanical detail:** seams, hinges, rivets, hydraulics, hardware
- **State:** pristine / lived-in / battle-worn / damaged — and how
- **Signature features:** glowing parts, moving parts, anything the camera lingers on. Printed text or a logo: the exact words in quotes, with shape, color, size and placement.
- **For creatures:** anatomy, posture, locomotion, sounds it makes

### Reference sheet

- **File:** `references/props/<prop-name>/sheet.png`
- **Element handle (Higgsfield, as saved; leave blank until it exists):** [`@handle`, copied exactly]
- **Layout:** 3-panel object sheet from the "OBJECT AND CREATURE SHEETS" section of `castkit` — LEFT dead-on front · CENTER true 90-degree side profile (or a dead-on rear when the back carries the identity) · RIGHT signature detail. Skip the sheet if real photos already cover the angles the shots need.
- **Prompt used:**
  ```
  [paste]
  ```

### Scale reference clip (optional — `voicesheet` stage 8)

Offer it when a character carries the item in later scenes (a weapon, an instrument, a bag, a phone, a tool). Without it, the video model guesses the item's size and it drifts from shot to shot.

- **File:** `references/props/<prop-name>/scale.mp4`
- **Needs:** an image of the item, its real size, and how the character carries it (one hand, two hands, slung, holstered)
- **Carried by:** [character working name]
- **Size as written in the prompt:** [centimetres and against a body part, e.g. "a 60cm item, reaching from her hand to her elbow"]

### Composite usage

When this prop appears in a scene with characters, the video prompt re-states its full description in the ASSETS line, including how it is held and its scale against a body part. Each prompt stands on its own — the video model carries nothing over from the last generation.

### Shots featuring this prop

- Shot ## — role in the shot
- Shot ## — role in the shot

---

## Entry: [next]

[copy block]

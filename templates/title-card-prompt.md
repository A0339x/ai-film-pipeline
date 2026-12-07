# Title Card — Creative Brief for scenecraft

A title card is a **photoreal still**: a Plate A (an environment plate) whose focal point is the title itself, built as a physical object — sculpted, cast or assembled letterforms in a void. This template doesn't write the prompt. It captures the creative choices, then you hand them to `scenecraft`, which has a "TITLE CARD STILL" section for exactly this.

## When you need this

- Hero title reveal (opening or closing card)
- Logo / wordmark for the project
- Transformer-esque mechanical letterform compositions
- Any text-as-hero-image piece (chapter cards, episode cards)

## What scenecraft needs from you

Fill this in, paste it into the conversation, and ask `scenecraft` to write the title card prompt. It reads the brief like a set of references and asks for any field you leave blank.

### The brief

- **String (exact):** [every letter, every space, spelled exactly, e.g. "CTRL"]
- **Language of the string:** [e.g. English. Say it when the title isn't English, or when you plan to run it on Seedream 5.0 Pro]
- **Aesthetic reference:** [Gundam mech / cyberpunk / Art Deco / brutalist / hyperpop / utility / what the letterforms should *feel* like]
- **Letterform construction:** [armored plating / glass / neon tubing / liquid mercury / woven metal / wet clay / etc. — what the letters are *made of*]
- **Silhouette character:** [sharp + angular / soft + organic / handwritten flowing / mechanical segmented]
- **Primary surface material + color:** [e.g. "high-gloss bubblegum pink lacquer with glass-smooth wet-look sheen" — add a HEX value for the color if you run it on Seedream 5.0 Pro]
- **Secondary hardware layer:** [chrome / brass / matte black / exposed circuitry / hidden / etc. — the *embedded detail*]
- **Rim or glow:** [the direction it comes from, its quality (soft, hard, broad, pointed), its temperature or color, and the source that makes it, e.g. a pink glow from a source low behind the letters; or "none". A color needs something in frame producing it. Describe the light, never a lamp or a fixture.]
- **Perspective:** [straight-on / subtle three-quarter / dramatic low-angle]
- **Background:** [deep near-black field / white field. The blacks stay lifted and grainy, not crushed. No other elements.]
- **Model:** [Nano Banana Pro (default) / Seedream 5.0 Pro (renders in-world text and exact colors well) / ChatGPT]
- **Aspect ratio (set in the tool, never written into the prompt):** [16:9 / 1:1 / 9:16 / etc. On ChatGPT, say it in your own line above the pasted prompt, e.g. "Make this a wide 16:9 image."]

### Handoff phrasing

Once filled, paste into the chat and say something like:

> *"Title card brief above. Have `scenecraft` write the title card still — photoreal, single image."*

`scenecraft` will run its pre-prompt check, then deliver the prompt in a fenced code block with the model named in the title line. Run it there. Save the locked result to `references/titles/title_card_v01.png`.

## Reference: what a finished brief looked like for CTRL: Hunters

For texture only — to show what locked creative choices look like when filled in. Not a template to copy literally.

- **String:** "CTRL"
- **Aesthetic reference:** Aespa + Gundam — futuristic K-pop, sharp, mechanical, candy-bright
- **Letterform construction:** Segmented armored plating locked together, engineered like high-fashion robotics
- **Silhouette character:** Sharp, angular, geometric — thin aggressive stems and cuts, no rounded curves
- **Primary surface:** High-gloss bubblegum pink lacquer with glass-smooth wet-look sheen
- **Secondary hardware:** Polished chrome — tiny hinges, rivets, segmented plate lines, exposed bolts, hydraulic joints, articulation seams
- **Rim or glow:** A soft pink glow tracing the edges and inner cuts, from a pink source low behind the letters
- **Perspective:** Slight three-quarter, balanced and symmetrical
- **Background:** Deep near-black field, no gradient, no texture, no other elements
- **Aspect ratio (tool):** 16:9

A brief like this one produced the finished CTRL title card. Yours follows the same pattern — different creative choices, same handoff shape.

## Animation handoff (optional)

To animate the locked title card, `shotcaller` writes the video prompt with the approved still attached as a reference. Add the shot to `shot-list.md` with `shotcaller` as its video skill. Tell it:

- The card is a title reveal, and the letterforms are a physical object in the scene. `shotcaller` describes the letters in its ASSETS section as a physical object, because its NO ON-SCREEN TEXT section rules out overlay titles.
- The camera: locked-off, or an extremely slow push. `shotcaller`'s locked-off register is "tripod weight or an extremely slow push; stillness is the subject."
- The motion: *"letter plates unfolding into final position"* (or whatever the motion is) as the action.
- The sound: diegetic only — mechanical clicks, plate locks, low hum.

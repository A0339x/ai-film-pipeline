# Character Bible — [Working Name]

> **Working name is for your notes only.** It never appears in a prompt. Prompts describe by visual marker.

## Locked identity (never changes)

- **Visual descriptor (use this verbatim in prompts — age-blind, no proper names):**
  - e.g. "a woman with a slim athletic build, flawless porcelain skin, soft symmetrical features, large expressive almond-shaped eyes, full lips"
  - **Do not use:** age words (young / teen / middle-aged / older) or proper names. Describe by build, role, and clothing instead.
- **Render:** photoreal / animated
- **Style lock (animated only):** [the approved style paragraph, pasted exactly as approved. `castkit` repeats it word for word in every prompt for this character, so never reword it here.]
- **Face lock version:** `lock-01` *(a permanent change such as a new hair color or a facial piercing is a re-lock: `lock-02-red-hair`. Note which lock each look below was built from.)*
- **Hair (canonical / default):** color (every nuance — platinum, jet black, rose-pink, etc.), length, texture, parting, signature styling
- **Eyes:** color, shape, brow shape and density
- **Skin:** finish (matte, dewy, glass-skin, bare), tone, any beauty marks visible in references
- **Build & proportions:**
- **Distinguishing markers:** piercings, tattoos, freckles — only if locked into the character, each placed against a fixed landmark
- **Default expression / energy:**

## Face lock

> **Why this can't be skipped:** every outfit image, sheet and shot anchors to it. Fixing a face after twelve outfits costs far more than fixing it in text.

- **File:** `references/characters/<working-name>/face.png` (chest-up, flat 18% neutral gray field, no lighting baked in)
- **Tool:** Nano Banana Pro / GPT-2 / ChatGPT. *(A Soul Cinema test pass is only for exploring a face that has never been generated.)*
- **Prompt used (`castkit` Station 0):**
  ```
  [paste the face lock prompt here once it's locked]
  ```

- **Element handle (Higgsfield, as saved; leave blank until it exists):** [`@handle`, copied exactly]

## Character sheets

> **Why this can't be skipped:** without a locked sheet, the character drifts by Shot 3. Every regeneration trying to recover the face costs credits the shot list can't afford.

- **Sheet of the first outfit:** `references/characters/<working-name>/sheet.png`
- **Sheet of a further outfit:** `references/characters/<working-name>/sheet_<short-name>.png`
- **Element handles for the sheets and outfit images (Higgsfield, as saved):** [file → `@handle`; copied exactly; leave blank until it exists]
- **Prompt used (`castkit` Station 4):**
  ```
  [paste the 3-panel prompt here once it's locked]
  ```

### 3-panel layout (default) — record what you locked

`castkit` Station 4 ships the default: **LEFT — full body front, headless** (ghost-mannequin hollow when the neckline has a real opening, clean neck cut when it doesn't); **CENTER — full body rear, head attached**; **RIGHT — tight chest-up face**. Every panel is dead-on: front, rear and face, never a three-quarter turn unless you ask for one by name. One face on the whole sheet, so the face gets the most pixels. Flat 18% neutral gray field, shadowless, stated as applying uniformly across all three panels.

- **Headless treatment used (LEFT panel):** [Variant A ghost mannequin / Variant B clean neck cut — note which, and the neckline that decided it]
- **Backdrop:** [flat 18% neutral gray field (default) / white (explicit request)]
- **Face lock attached as a second reference?** [no (default) / yes — why: identity drifted in the outfit image, the face was soft, or a sheet came back with the wrong face]
- **Three-quarter panel (only if asked for by name):** [none / which panel, degree of turn, which way the body points on screen]

**6-panel — explicit request only.** Default panels: full body front · left profile close headshot · full body back · right profile close headshot · front face close headshot · one detail close-up (nails, a key jewelry piece, a piercing, a tattoo, or a held prop). Front, back and face panels stay dead-on; the two profiles are true 90-degree profiles. Build this only if the project specifically needs it — six cells starve each face panel of resolution compared with the 3-panel default.

- **Panels locked for this character (if 6-panel was used):** [list the six panels actually generated]
- **Reason 6-panel was chosen over the 3-panel default:** [e.g. "hands detail was load-bearing for this film"]

---

## Look 1 — [Base identity / loungewear]

- **What it is:** her personal style off-duty.
- **Built with:** `castkit` Station 2 outfit build / Station 3 outfit replacement. The text outfit proposal was approved before the image prompt.
- **Wardrobe (head to toe):** every garment, fabric, fit, color, accessory, footwear.
- **Hair (if different from canonical):**
- **Jewelry & accessories:**
- **Reference image (first outfit):** `references/characters/<working-name>/base.png`
- **Sheet:** `references/characters/<working-name>/sheet.png`
- **Prompt used:**
  ```
  [paste the locked prompt]
  ```

## Look 2 — [Hero / battle / signature suit, fully closed]

- **Wardrobe / armor description:**
- **Helmet / face cover state:** on, sealed, no glass visor
- **Reference image:** `references/characters/<working-name>/look_suit_closed.png`
- **Sheet (if built):** `references/characters/<working-name>/sheet_suit_closed.png`
- **Prompt used:**
  ```
  [paste]
  ```

## Look 3 — [Same suit, helmet retracted / face revealed]

- **Wardrobe:** same as Look 2.
- **Helmet state:** retracted into suit collar
- **Hair revealed:** [should match canonical hair from identity block]
- **Reference image:** `references/characters/<working-name>/look_suit_open.png`
- **Sheet (if built):** `references/characters/<working-name>/sheet_suit_open.png`
- **Prompt used:**
  ```
  [paste]
  ```

## Look 4 — [Performance / stadium look]

- **Wardrobe:**
- **Hair (often distinct for performance — high pony, pigtails, etc.):**
- **Performance props:** microphone, in-ear monitor, wireless pack
- **Reference image:** `references/characters/<working-name>/look_perf.png`
- **Sheet (if built):** `references/characters/<working-name>/sheet_perf.png`
- **Prompt used:**
  ```
  [paste]
  ```

## Add more looks as needed

For each additional look (festival, press, casual, sleepwear, etc.), copy a block. Keep canonical identity locked; only the look changes.

---

## Voice (only if this character speaks on screen in more than one shot — `voicesheet`)

Skip this section for silent characters and one-off speakers. It needs a finished sheet from `castkit` before the last step, and a Seedance 2.5 project on Higgsfield.

- **Voice lock:** made / skipped (if skipped, say so here, so a later session does not offer it again)
- **Language:**
- **Personality (two or three adjectives):** [how they come across — e.g. cool, controlled, dry]
- **Tagged pangram and voice design description:** `references/characters/<working-name>/voice/pangram.md`
- **Voice clip:** `references/characters/<working-name>/voice/voice_v01.mp3`
- **Voice video (clip on a black frame, whole seconds):** `references/characters/<working-name>/voice/voice-video.mp4` · [N] s
- **Video character reference (the rendered two-panel clip):** `references/characters/<working-name>/voice/voicesheet.mp4`
- **Element handle of the video character reference (as saved in Higgsfield):** [`@handle`, copied exactly; leave blank until it exists]
- **Prop scale reference (optional):** `references/props/<prop-name>/scale.mp4` — see `prop-bible.md`

When a video character reference exists, it sets this character's look, voice and way of acting in every shot. The story bible's Speech line then does not set the voice.

## Cross-reference

- **Shots this character appears in:** see `shot-list.md` for filter by character.
- **Other characters seen with:** [list working names of groupmates / co-stars]
- **Speech / Movement / Stillness locks:** see `projects/<name>/story-bible.md` § [character] — paste the quoted lines here once locked
  - **Speech:** [quoted, prompt-ready line — register, cadence, signature phrasing]
  - **Movement:** [quoted, prompt-ready line — how they move, gestures, tics]
  - **Stillness:** [quoted, prompt-ready line — what they do when not moving]

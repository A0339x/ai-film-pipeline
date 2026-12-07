# Character Sheet Examples — What "Locked" Looks Like

> **The pictured examples are the older 6-panel layout.** `castkit` Station 4 now builds a **3-panel sheet** by default, and it does not ask which format you want: LEFT — full body front, headless (a ghost-mannequin hollow when the neckline has a real opening, a clean neck cut when it doesn't); CENTER — full body rear, head attached; RIGHT — tight chest-up face. **Every panel is dead-on** — front, rear and face — and a three-quarter panel appears only when you ask for one by name. A 6-panel sheet is built only on explicit request (front · left profile · back · right profile · front face · one detail close-up), with true 90-degree profiles. One face on the sheet instead of three or four gives it far more pixels per cell and far less panel-to-panel drift. Animated characters use the same stations and the same layouts, with a style lock repeated word for word.
>
> **What differs in the pictured sheets.** The BMW driver sheet below includes a **three-quarter turn** panel, a waist-up portrait and a hands close-up. The 3-panel default has none of these, and a three-quarter turn is now request-only. It was also built on a pure-white seamless backdrop with three-point lighting; the current default is a **flat 18% neutral gray field, shadowless, with no cast shadow** (`castkit`, "THE FLAT GRAY FIELD"). The images stay because they show the identity-lock *principle*: the same person, outfit and styling holding across every cell. Don't copy their layout, backdrop or lighting into a new sheet.

This is what you're aiming for in **Phase 2** of the pipeline (`castkit` Station 4) — a character sheet that shows the same character from multiple angles/framings, generated in a single pass so identity stays locked across the panels. A sheet is built from an approved outfit image, which is built on a locked face. Once you have the sheet, every video shot of that character in Phase 5 can lean on it as the identity anchor, and you'll get consistent face, build, wardrobe, and styling across the whole film. The panel count and layout pictured below (6-panel) are the older format; your own sheet should default to the 3-panel structure described above.

> **Why this matters so much:** without a multi-angle sheet, the video model is stuck rendering your character from whatever single angle your initial reference happened to show. The most common failure: a producer uploads a side-profile reference, then gets back twelve shots that are all side-profile no matter what the prompt asks for. The sheet is the fix — it gives the video model the visual data to render the character from any angle.

## Photoreal example — BMW M5 driver

This is the locked 6-panel character sheet for the driver character in the [BMW M5 black-tie commercial](../README.md) at the top of the README. Built in ChatGPT using the locked base reference as the seed. It shows the older layout; see the note at the top of this page for what the current default changes.

![Six-panel photoreal character sheet of a tuxedoed driver: full-body front · 3/4 turn · back · waist-up portrait · hands close-up · face close-up. Same person, same outfit, same lighting in every panel](images/example-bmw-driver-sheet.jpg)

**Panel layout (older 6-panel — not what `castkit` builds by default):**

1. **Top-left — Full body front** — straight-on neutral stance, full styling readable head-to-shoes
2. **Top-center — Full body 3/4 turn** — body angled 30° from camera, weight on back hip, full styling from a turned angle *(a three-quarter turn is request-only now; in a current sheet every panel is dead-on)*
3. **Top-right — Full body back** — straight back view, showing hair fall, jacket drape, accessory details from behind
4. **Bottom-left — Waist-up portrait** — head, shoulders, upper torso — face and upper styling lock-in
5. **Bottom-center — Hands detail close-up** — both hands forward, ring stack, nail finish, any held prop
6. **Bottom-right — Face detail close-up** — tight crop from collarbone up, ears, lips, skin texture, eyes

**Why it works:**
- Same person across all six cells. Face, build, hair, and outfit don't drift.
- Same backdrop in every panel — identity stays locked when the environment is locked. (Here it is white seamless; a current sheet uses the flat 18% neutral gray field in every panel.)
- Same lighting in every panel. (Here it is three-point; a current sheet is flat and shadowless, so no lighting bakes into later images.)
- Each panel is composed within its cell as if it were its own shot, not a crop of a wider frame.

**How it was made:** the locked base reference image plus a short identity-preserving request in ChatGPT. Three attempts in ChatGPT — locked on the second try.

**How you build one now:** you don't type a one-line request. `castkit` writes the full Station 4 prompt, with every panel's orientation clause and the headless cut chosen for the outfit's neckline, and you paste that prompt as it is. ChatGPT has no ratio control, so ask for the shape in your own line above the pasted prompt (for example "Make this a wide 16:9 image."); the prompt itself stays as `castkit` wrote it.

## Prop / vehicle example — BMW E39 M5 reference sheet

For hero props (vehicles, instruments, signature objects), the same multi-angle pattern locks identity across shots. This is the M5 reference sheet built from real-photo BMW press shots and detail captures. It is a tiled grid of six real photos, including a three-quarter front view and interior shots, which differs from the sheet `castkit` builds for an object (see the note under the panel list):

![Six-panel reference sheet of a black BMW E39 M5: three-quarter front · profile side · rear · cockpit interior · dashboard close-up · shift gate detail](images/example-bmw-m5-prop-sheet.jpg)

**Panel layout (prop convention):**

1. **Three-quarter front** — the establishing angle
2. **Profile side** — silhouette lock
3. **Rear** — taillight signature, badge, exhaust detail
4. **Cockpit interior** — POV from driver seat
5. **Dashboard close-up** — gauge cluster typography, switchgear
6. **Signature detail** — for the M5, the H-pattern shift gate with M-tri-color stitching

**How this differs from the current object sheet.** For a generated object or creature sheet, the "OBJECT AND CREATURE SHEETS" section of `castkit` builds three dead-on panels: front, true 90-degree side profile (or dead-on rear), and the signature detail, on the flat gray field. When real photos exist, `castkit` says to keep them as separate full-size images, one angle or detail each, rather than tiling them into one grid, so a later prompt can attach only the one it needs. The pictured grid is a good record of which angles matter for this car; keep your own real photos as separate files.

**Why this approach beats AI-generating a prop sheet from scratch:** because the M5 is a real-world object, real photos are ground-truth identity at zero generation credits. The pipeline's principle is *real photos > AI plates whenever the subject exists in reality* — see [CLAUDE.md "Real-world references" section](../CLAUDE.md) for the full reasoning. Greg assembled this sheet from real BMW press photos and Bring-a-Trailer detail shots; total cost was the five minutes of finding the photos.

## What multi-shot consistency looks like

Here's why the character sheet step matters in the finished product. These three stills are all from Joey's **CTRL** AI-generated K-Pop production — different shots, different scenes, different lighting, but the same locked character identity carries through because the character sheet was built before any video shot was generated:

| On-stage performance | Tight subject portrait | BTS arcade scene |
|---|---|---|
| ![CTRL on stage](images/ctrl-performance.jpg) | ![CTRL subject portrait](images/ctrl-portrait.jpg) | ![CTRL arcade scene](images/ctrl-arcade.jpg) |

That cross-shot consistency is downstream of the character sheet. No sheet, no consistency.

## Cartoon / illustration example

*(Slot reserved — example to be added once an animated project lands a locked sheet. If you produce one with this pipeline and want to contribute it as the canonical animated example, drop it in `docs/images/example-cartoon-character-sheet.jpg` and we'll wire it in.)*

An animated character goes through the same `castkit` stations as a photoreal one, with the same sheet layouts: 3-panel by default, every panel dead-on, 6-panel only on request. The difference is a **style lock**: a short style paragraph you approve once and `castkit` repeats word for word in every prompt for that character (graphic realism, stylized 3D feature, and 2D hand-drawn are its three starting points). An expression set is its own 3-panel image from Station 1.

## Anime / comic example

*(Slot reserved — same contribution path. Drop a sheet at `docs/images/example-anime-character-sheet.jpg`.)*

## How to read these examples during your own sheet step

When the orchestrator hands you the pause instruction for character sheet generation, you can ask to see these examples directly:

> *"Show me an example sheet."*

The orchestrator will open this file (`docs/character-sheet-examples.md`) in your viewer. Map the *identity-lock-across-cells discipline* shown here to your own 3-panel sheet — same face, build, and wardrobe holding across LEFT (headless front), CENTER (rear, head on), and RIGHT (chest-up face). Aim to land something at this level of consistency before moving to Phase 3.

If your first attempt drifts, `castkit`'s repair pass names the usual causes:

- **Face drifting from the face lock** → attach the face lock as a second reference and say what each reference governs.
- **Rear panel skin darker than the others** → the skin-tone consistency line is missing from the prompt.
- **A panel comes back in a three-quarter turn** → an orientation clause was trimmed or paraphrased. Paste it verbatim.
- **Garment rounded off to something generic** → rebuild that one piece as an invisible mannequin plate, then rebuild the look.
- **Sheet looks mushy or averaged** → too many references. Drop to the approved outfit image alone.

## See also

- [`ai-film-director/SKILL.md`](../ai-film-director/SKILL.md) **Phase 2** — the orchestrator phase that leads you through the face lock, outfits and sheet
- [`castkit/SKILL.md`](../castkit/SKILL.md) **Station 4 — Character sheets** — the specialist that composes the structured panel prompt
- [`CLAUDE.md`](../CLAUDE.md) — workspace overview, including the "real photos > AI plates" principle that's worth applying at this step when references exist

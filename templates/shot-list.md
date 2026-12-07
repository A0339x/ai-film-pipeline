# Shot List — [Project Title]

> The film, mapped beat by beat, before a single generation credit is spent. Every shot connects to the one before and the one after. If a shot doesn't follow, it's a poster, not a film.

## Concept

- **Logline (one sentence):**
- **Total target runtime:**
- **Emotional throughline (one sentence):**
- **Music role:** scored by Suno track / diegetic only / silent
- **Anchor moments / payoffs:** the 2–4 beats the whole film is built around — set time codes if known
- **Video platform:** ArtCraft / Higgsfield. Where you run video. Asked once, at the start of Phase 5.
- **Seedance version:** Seedance 2.0 / Seedance 2.5 / both. `shotcaller` asks once per session which one you run; write the answer here so every session starts from it. Per-generation caps: Seedance 2.0 is 15 s and 9 image references; Seedance 2.5 is 30 s and 50 image references; MAGI-2 (`magicut`) is 30 s, 1080p, up to 10 images, 5 videos and 5 audio clips.
- **Color grade palette (optional):** 4–6 swatch hex palette + plain-English captions if locked at Step 0.5, e.g. `["#1a2832", "#4a5b6c", "#d8c8a0", "#e89a5e"]` (deep teal shadow, cool steel midtone, warm dusty highlight, sunset accent). `scenecraft`, `shotcaller` and `magicut` all read this line and tie each swatch to a source in frame. Skip this line if no palette was locked — each skill then uses its own default look.

## Cast index

| Working name | Bible file | Looks needed | Voice reference (`voicesheet`) |
|---|---|---|---|
| [name] | `character-bible-[name].md` | Look 1, Look 2, Look 4 | none / Element `@handle` |

## Location index

| Location | Bible file | Register (`scenecraft`) |
|---|---|---|
| [name] | `environment-bible-[loc].md` | Narrative / Editorial / Action / Performance / Empty / Night exterior / Night lit interior or urban |

## Prop / creature index

| Asset | Bible file |
|---|---|
| [name] | `prop-bible.md#entry-[name]` |

---

## Shots

Format per shot. Copy the block for each.

Fields below are split into **core** (fill these for every shot — they're what makes the shot list useful) and **optional** (fill only when relevant; skip when not). The shot list is a working artifact, not a contract — don't drag your feet logging an optional field that doesn't apply.

### Shot 01 — [one-line beat description]

**Core (fill for every shot):**

- **Video skill:** `shotcaller` (the default: any Seedance shot, all dialogue, lipsync, extensions, and any character with a video character reference) / `magicut` (MAGI-2: B-roll, establishing shots, crowds, environments) / `motiondojo` (Genjutsu: movement or camera path copied from a reference video; the clip may come back with no sound)
- **Model and version:** Seedance 2.0 / Seedance 2.5 / MAGI-2 / Genjutsu
- **Runtime:** Xs, in whole seconds. Within the model's cap (see Concept). Runtime available is not runtime required. Two camera vantages on the same action are two generations. For `motiondojo`, the runtime is exactly the length of the motion video.
- **Shots inside this generation:** 1 continuous shot / N shots (the count of hard cuts the prompt writes)
- **In-frame characters & looks:** [working name → look key]; [working name → look key]
- **What every person in frame is doing:** [the speaker and every listener or bystander, in things you can see: fidgeting with a phone, wiping the counter, slowly pacing. A character with nothing to do tends to stand frozen.]
- **Location:** [from location index]
- **References and their tags:** [filename → tag] — the tag is an Element handle you gave Claude, or `@image1`, `@image2`… in attach order; `@video1` for a video such as a lipsync track. Never invent a handle. For `motiondojo`, list the motion video too (`references/motion/<label>.mp4`).
- **What the viewer sees:** [the action arc across the duration]
- **Connects from Shot ##:** [what the previous shot ended on that this opens against; if this clip extends an earlier clip, name it, e.g. `extends clips/shot_03_v01.mp4`]
- **Connects to Shot ##:** [what this shot ends on that the next opens against]
- **Status:** planned / prompted / drafted / generated / locked / cut

**Optional (fill when relevant, skip when not):**

- **Hero props:** [from prop index, if any]
- **Dialogue / script:** [exact lines, who says each, in order, with any note on delivery and any pronunciation you want (years, acronyms, invented words). Paste them as written; the video skill keeps them word for word.]
- **Lyrics for this section and track video (lipsync only):** [the lyrics for exactly the seconds this shot covers, in order, nothing before or after] · track video: `audio/track_v01_slice_<NN>.mp4`, [N] s (a whole number of seconds; the runtime above matches it)
- **What the viewer hears:** [diegetic sound — footsteps, fabric, room tone, weather; dialogue goes in the field above; the video skill writes its AUDIO section from this if you skip it]
- **What this shot delivers / why it's here:** [setup, payoff, transition, beat — useful for your own pacing scan]
- **Lens (degrees):** e.g. 47° or 18° — degrees, not mm. Leave blank and the skill picks from its own ladder. `shotcaller`: 107, 84, 63, 47, 34, 29, 18, 12, 8. `magicut`: 107, 84, 63, 47, 34, 29, 24, 18.
- **Aspect ratio (set in the tool, never written into the prompt):** 16:9 / 21:9 / 2.39:1 / 9:16 / 1:1 / 4:5
- **State transition (only if the shot has one):** e.g. *"helmet on (0–3s) → helmet retracts (3–5s) → helmet off (5–end)"*, *"hair-down → hair-up"*, *"clean → bloodied"*, *"day → dusk crossfade"*. Skip if the shot is state-stable.
- **Draft file (Seedance 2.5 on Higgsfield only):** `clips/drafts/shot_<##>_d01.mp4` *(480p pass to check framing, action and dialogue before the full-resolution generation; increment `_d02`, `_d03`)*. MAGI-2 has no 480p draft.
- **Result file:** `clips/shot_<##>_v01.mp4` *(increment `_v02`, `_v03` on iterations; never overwrite)*
- **Generation log entry:** `generation-log.md#shot-<##>`

### Shot 02 — [...]

[copy block]

---

## Cut sheet (rough order)

A compressed list once everything is mapped — title + runtime per shot in delivery order. Easy to scan for pacing.

| # | Title | Runtime | Video skill | Status |
|---|---|---|---|---|
| 01 | [shot title] | 10s | `shotcaller` | planned |
| 02 | [...] | 8s | `magicut` | planned |
| 03 | [...] | 6s | `shotcaller` | planned |

Status values: planned / prompted / drafted (a 480p draft exists and is being checked) / generated / locked / cut.

**Total mapped runtime:** Xs

# Generation Log

A running log of every generation — images, video, voice and music. Catches what worked, what didn't, and where the credits went. Cuts the wasted half of the budget.

## Running totals

- **Total generations attempted:**
- **Total kept:**
- **Total wasted:**
- **Approx credits burned:**

---

## Image generations (Nano Banana Pro / GPT-2 / Seedream 5.0 Pro / ChatGPT; Soul Cinema only for a first test of a brand-new face)

The log has two column sets — **core** (fill every row) and **optional** (fill when it matters or when you're debugging platform behavior). Don't drag your feet logging optional columns; the core is what actually catches wasted credits.

**Core columns (fill every row):**

| # | Date | Tool | Purpose (skill, station or plate) | Refs | Lock version | Credits | Result file | Kept? | Notes |
|---|---|---|---|---|---|---|---|---|---|
| 1 | YYYY-MM-DD | Nano Banana Pro | Char A face lock (`castkit` Station 0) | none | `lock-01` | | `references/characters/char_a/face.png` | yes | |
| 2 | YYYY-MM-DD | Nano Banana Pro | Char A first outfit (`castkit` Station 2) | `.../face.png` | `lock-01` | | `references/characters/char_a/base.png` | yes | outfit proposal approved first |
| 3 | YYYY-MM-DD | Nano Banana Pro | Char A 3-panel sheet (`castkit` Station 4) | `.../base.png` | `lock-01` | | `references/characters/char_a/sheet.png` | yes | canonical |
| 4 | YYYY-MM-DD | Seedream 5.0 Pro | Loft master plate (`scenecraft` Plate A) | none | n/a | | `references/environments/loft/wide.png` | yes | |
| 5 | YYYY-MM-DD | ChatGPT | Loft reverse angle (`scenecraft` Plate C) | `.../wide.png` | n/a | | `references/environments/loft/reverse.png` | no | light copied from the master, not rewritten for the new vantage |

**Optional columns to add when relevant** (extend the table with these as needed):

- **Model version** — when the host ships an update. Note which variant (Nano Banana Pro vs. GPT-2 vs. Seedream 5.0 Pro, with version if shown) so a future regeneration that looks different can be diagnosed.
- **Higgsfield asset IDs** — if you attached references via the Higgsfield asset library rather than fresh uploads each time.
- **Aspect ratio** — set in the tool (on ChatGPT, the line you typed above the pasted prompt). Useful when you're testing the same generation across multiple aspects.
- **UI settings** (style, strength, seed) — useful for reproducing a specific result.

For each kept image, store the prompt under the asset bible (`character-bible.md`, `environment-bible.md`, `prop-bible.md`). The log is the index.

### Face locks and character references

One row per character. A face lock gets a version name (`lock-01`; a re-lock after a permanent change such as a hair color or a facial piercing is `lock-02-red-hair`). Note which lock each outfit image and sheet was built from.

| Character | Lock version | Face file | Render (photoreal / animated) | Style lock approved? (animated only) | Outfit images and sheets built from this lock |
|---|---|---|---|---|---|
| char_a | `lock-01` | `references/characters/char_a/face.png` | photoreal | n/a | `base.png`, `sheet.png` |

---

## Voice generations (`voicesheet`) — only for characters who have a voice reference

| Character | Language | Voice tool and model | Voice clip | Voice video (whole seconds) | Rendered reference | Element handle |
|---|---|---|---|---|---|---|
| char_a | | | `references/characters/char_a/voice/voice_v01.mp3` | `.../voice/voice-video.mp4` · [N] s | `.../voice/voicesheet.mp4` | `@handle` |

The tagged pangram and the voice design description live in `references/characters/<working-name>/voice/pangram.md`. A prop scale clip, if made, is `references/props/<prop-name>/scale.mp4`.

---

## Video generations (Seedance 2.0 / 2.5, MAGI-2, Genjutsu)

### Shot 01 — [shot title]

- **Attempt 1**

  **Core (fill every attempt):**
  - Date:
  - Video skill: `shotcaller` / `magicut` / `motiondojo`
  - Model and version: Seedance 2.0 / Seedance 2.5 / MAGI-2 / Genjutsu
  - Prompt (from the video skill): code block or `prompts/shot_01_v01.txt`
  - References attached (in attach order, each with its tag, an Element handle or `@image1`, `@video1`…):
  - Resolution: 480p draft / 720p / 1080p
  - Face lock version of each character in frame (`lock-01`…):
  - Credit cost:
  - Draft file (Seedance 2.5 on Higgsfield; skip if no draft pass): `clips/drafts/shot_01_d01.mp4` — what the draft showed about framing, action and dialogue:
  - Result file: `clips/shot_01_v01.mp4`
  - Kept? yes / no
  - Why / why not:

  **Optional (fill when debugging or reproducing):**
  - Aspect ratio set in the tool:
  - Runtime requested vs. actual (whole seconds):
  - Shots inside this generation (hard cuts):
  - Voice reference used (Element handle):
  - Extension of (the earlier clip this one continues):
  - Seed / control values if set:
  - Higgsfield asset IDs (if refs came from the asset library):

- **Attempt 2** (if needed) — same shape, lighter:
  - What changed from attempt 1:
  - Credit cost:
  - Draft file (if any): `clips/drafts/shot_01_d02.mp4`
  - Result file: `clips/shot_01_v02.mp4`
  - Kept? yes / no
  - Why:

> Iteration discipline: if you can't articulate *what changed and why*, you're burning credits. Keep every version — never overwrite `_v01` or `_d01`. Future you and `video-qa` need the diff trail. A full-resolution generation after a draft is a new generation that keeps what the draft had, not an upscale, so log its cost as its own attempt.

### Shot 02 — [...]

[copy block]

---

## Music generations (Suno)

| # | Date | Style prompt file | Lyric file | Result | Kept? | Notes |
|---|---|---|---|---|---|---|
| 1 | | `prompts/track_v01_style.md` | `prompts/track_v01_lyrics.md` | `audio/track_v01.mp3` | yes/no | |

### Track videos for lipsync

One row per whole-second slice of the track, saved as a video. See `suno-music-prompt.md` for how to make them.

| Slice | Track range | Length (s) | File | Used in shot |
|---|---|---|---|---|
| 01 | 0:32–0:36 | 4 | `audio/track_v01_slice_01.mp4` | Shot 05 |

---

## Lessons file

Bullet points only. What you learn the hard way. Examples:

- A reverse angle built without the approved master attached drifted from the first location. Attach the master to every coverage plate and rewrite the light for the new vantage instead of copying it.
- Lipsync drifted out of time when the track went in as an audio file. Attach it as a whole-second video, tag it `@video1`, and make the shot's runtime match its length (`shotcaller` Lipsync Protocol).
- A 480p draft showed the framing was wrong. Fixing the prompt before the full-resolution generation cost one cheap draft instead of one full-price take.
- Seedance 2.5 sometimes puts background music under a clip whatever the prompt says. Split the clip into stems in post (Joey uses Moises), drop the music stem, and rebuild room tone and sound design.
- [your observations here]

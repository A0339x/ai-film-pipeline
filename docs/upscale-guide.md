# Upscale guide — Topaz Video (optional)

A concise recipe for an optional upscale pass, taken from the source creator's June 21 walkthrough. Read this when your generations are at a lower resolution than delivery needs and you want to upscale them rather than regenerate.

## (a) When you need it

**Joey's advice has changed over the year, in date order:**

- **August 2026.** Generate at 720p and upscale to 4K with Topaz, or generate natively at 4K on Seedance 2.0. (Topaz is the upscaler he named.)
- **October 2026.** No upscaling. Everything on his channel was rendered at native 1080p and "simply stretched to 200%" in the edit, with a grain overlay added. He calls 1080p already high-res enough for the screens it's viewed on. Shooting natively at 1080p cost him more credits than 720p plus an upscale would have, and he says so.
- **Late October 2026.** Check at 480p first, finish at 1080p. For a base, low-cost production: "stay at 720p and then upscale straight from 720p all the way to 4K."
- **November 2026.** Draft at 480p, then regenerate the same shot at a higher resolution. Higgsfield's **draft** option (Seedance 2.5) is a new generation that keeps everything from the draft, **not** an upscale feature. His description lists 720p, 1080p or 4K for the regeneration, but he also puts Seedance 2.5's top resolution at 1080p, so check what your screen offers.

He also keeps reference images high resolution, and renders a `voicesheet` reference at 1080p, because the better the reference, the better the output.

**So, in practice:**

- **Seedance 2.5 or MAGI-2 on Higgsfield:** 1080p is the top resolution (as of November 2026). Draft at 480p where it's offered (Seedance 2.5), finish at 1080p, and stretch to your timeline size in the edit, as Joey does. He doesn't upscale these.
- **Seedance 2.0 at 4K natively:** nothing to upscale — go straight to the assembly step in `WORKFLOW.md` Phase 7.
- **The budget route:** generate at 720p and upscale with the recipe below. This is the path this guide is for.

## (b) The recipe

### 16:9 (standard widescreen)

In Topaz Video's **Enhancement** tab:

- **Skip the default model (Starlight Precise).** It's slow and not the right pick for this pipeline's footage.
- **Model: Iris.** Best for faces — the right choice whenever a character is on screen. **Proteus** is an acceptable alternative if Iris isn't available or behaves oddly on a specific clip.
- **Output resolution: 3840×2160** (4K).
- **Add Noise: 2–3.** This is digital noise, not film grain — a small amount here helps the upscaler avoid an overly plastic result. Don't confuse this with the grain pass below.
- **Recover Detail: ON.** But don't over-sharpen. AI-generated cinematic images shouldn't come out razor-sharp — that reads as fake. Keep Recover Detail moderate.
- **Focus Fix: OFF.** Nothing in AI-generated video is actually out of focus in the optical sense, so Focus Fix has nothing correct to do and can introduce artifacts trying.
- **Input Condition: Low Quality.** This tells Topaz to expect a compressed/generated source, not a clean camera-original.
- **Tuning: Advanced Automatic Tuning.**
- **Codec: H.264.** ProRes is unnecessary unless you're doing heavy color grading downstream and need the extra bit depth headroom.
- **Bitrate: Dynamic.**

### 21:9 (anamorphic / cinematic letterbox)

- **Custom resolution: 5040×2160.**
- Same Enhancement settings as 16:9 above (Iris/Proteus, Add Noise 2–3, Recover Detail on without over-sharpening, Focus Fix off, Input Condition Low Quality, Advanced Automatic Tuning, H.264).
- **Bitrate: Constant, at 24.** (Not Dynamic — 21:9 delivery holds a constant bitrate at 24 for this recipe.)

### Grain

- **If you already add grain overlays in your NLE** (DaVinci Resolve, Premiere, etc.), **skip Topaz's grain entirely** — don't double up.
- **If you don't have an NLE grain workflow,** apply Topaz's grain in this pass:
  - **Type:** gray
  - **Amount:** ~70–80
  - **Size:** ~1.5–1.8
  - **Density:** default (this renders slower — budget the time)

### Finish

Drop the upscaled output into a 4K timeline. Add grain (if not already applied in Topaz) and a light color correction pass. Most clips already carry the look the video skill wrote into the prompt (`shotcaller`'s style prefix and light and colour sections, or `magicut`'s style section) — this is a balancing pass, not a full regrade. Joey doesn't think Seedance 2.5's "10-bit color" claim means real cinema 10-bit log footage, and he gives no grading recipe for it. After an Extend, a small contrast shift can appear; one contrast slider in post matches it.

## (c) Characters into real footage

A separate technique for compositing an AI character sheet into an actual filmed background plate (not a Topaz operation — this is a Claude + image-model compositing workflow, documented here because it sits in the same post-production neighborhood).

1. **Eligibility-check the still frame FIRST.** Some background objects in a real still break compositing in ways that aren't obvious until you try. Test the still with a simple composite attempt *before* investing in the full character-into-scene build — a failed eligibility check costs you five minutes; a failed full build costs a lot more.
2. **Inputs:** the background still + the character sheet, both fed into Claude (or your image-compositing tool of choice) together.
3. **Instruct "keep the frame locked."** Explicitly tell the model not to alter the background composition.
4. **Describe the action explicitly camera-relative.** "Walks in from camera right," not "walks in from the left" (which is ambiguous — left from whose point of view?). Always say which frame of reference a direction is in: `shotcaller` labels every direction as screen-relative or character-relative in its geometry map, and the same habit keeps a compositing instruction unambiguous.
5. **Small props must be explicitly instructed too.** Don't assume a prop carries over from the character sheet into the composite — if a held object needs to appear, describe it directly in the compositing instruction.

**For Higgsfield's Omni real-footage editing** (editing an existing real video clip rather than compositing a still): use a maximum of **10 seconds** of real footage per Omni edit, and prompt it plainly — *"keep me exactly the same, change X."* Omni responds better to a short, direct instruction than an elaborate cinematography prompt; it's an edit tool, not a generation director. Joey's later example of a video edit is Seedance 2.5 **Edit**, which removed pedestrians from a filmed plate while the cars kept moving; he gives no prompt wording or length limit for it.

## See also

- `WORKFLOW.md` Phase 7 — Post, where this pass sits in the overall pipeline
- `docs/artcraft-ui-guide.md` / `docs/higgsfield-ui-guide.md` — resolution settings at generation time (480p drafts, 720p, 1080p)
- `CLAUDE.md` — production stack table, Topaz Video's role

# ArtCraft UI Guide — How to Run a Seedance Shot

A producer's-eye walkthrough of the ArtCraft interface ([getartcraft.com](https://getartcraft.com/)) for running Seedance 2.0 shots from this pipeline. Use this when you've just signed up and you're staring at the Generate page wondering where everything is.

> **How current this guide is.** The generate-panel screens described here were last checked against the live app in July 2026 and have not been re-checked since. The model, plan and price notes were read from ArtCraft's public pages and README on 2026-12-06.

> **What ArtCraft is now:** ArtCraft has repositioned as an open-source desktop app — "the IDE for interactive AI image and video creation" ([github.com/storytold/artcraft](https://github.com/storytold/artcraft)); its site says it runs on your desktop or in the browser. It hosts many models in the same app: its README lists Seedance up to 2.0, Kling, Veo, Sora, Nano Banana Pro, GPT Image and Seedream models. As of 2026-12-06 the pricing page lists Basic at $10 a month for 1,000 credits (about 63 seconds of Seedance 2.0), Pro at $35 for 3,750 credits and Max at $60 for 6,600, with a limited-time 20% discount showing. It also says ArtCraft can be used without a subscription, and sells one-time credit packs that never expire. Prices change; check the page. The walkthrough below documents the generate-panel UI as last captured here; if the live app has moved things around, trust what's actually on screen over this guide.

> **What to plan for on ArtCraft (checked 2026-12-06).** ArtCraft's price page lists Seedance 2.0, and its studio page also names Seedance 2.5. Neither the site nor the README names MAGI-2 or Genjutsu. We could not confirm that Seedance 2.5, 480p drafts, Extend, or video references work in the ArtCraft app. So plan for **Seedance 2.0 limits** (15 seconds and 9 image references per generation) and plain `@image1`, `@image2`… tags, unless you can see otherwise in your own app. Treat `voicesheet`, `magicut` and `motiondojo` as Higgsfield paths (see `docs/higgsfield-ui-guide.md`). Tell `shotcaller` you are on Seedance 2.0 when it asks.

> **TL;DR for first-time users:** ArtCraft's generate panel is a single view. The big text field in the middle is where the prompt goes. The bar of pill-shaped buttons across the bottom is where every per-shot setting lives — model, aspect ratio, resolution, runtime, input mode, character anchoring. Everything on this page is everything you need.

## The toolbar at a glance

This is what the ArtCraft generate panel looks like:

![ArtCraft generate toolbar — Start Frame and End Frame slots at the top, the "Describe the video..." prompt field in the middle, and the controls bar across the bottom: Seedance 2.0 · 16:9 (Wide) · 720p · 5s · Keyframe · @Characters · Generate](images/artcraft-toolbar.png)

Top to bottom:

1. **Start Frame** *(left, "Animate an image")* — drop an image here when you want the video to start from that exact frame and animate forward. Most shots in this pipeline don't use this — we use **Reference mode** (covered below) for character / environment / prop anchoring instead. Leave Start Frame empty unless the orchestrator specifically tells you to animate from a still.
2. **End Frame** *(right, "How video ends," optional)* — drop an image here when you want the video to end on that exact frame. Useful for locking a final beat (a hero pose, a logo reveal, a specific look). Optional and rarely needed.
3. **Prompt field** *("Describe the video you want to generate…")* — this is where the Seedance prompt from `shotcaller` goes. `shotcaller` delivers a numbered reference list in attach order, a bolded title with the runtime, and a single code block. Paste the entire code block exactly as written, including the `@image1`, `@image2`… tags. Don't edit it down — `shotcaller` keeps its prompts within what the model reads well.
4. **Bottom toolbar** *(left to right)* — the seven controls below. Each is a pill you click to open.

## The bottom toolbar — every per-shot setting

### Seedance 2.0 (model selector)

> 📊 **Seedance 2.0** ← click this if it shows a different model.

This is the video model. **Always confirm it's set to Seedance 2.0** before generating — `shotcaller` writes for the version you told it, and on ArtCraft that is 2.0: 15 seconds and 9 image references at most per generation. If ArtCraft has defaulted to a different model, click and switch. If your model list shows a Seedance 2.5 option, ask `shotcaller` for 2.5 prompts only after you have seen it work with your references in your own app.

### 16:9 (Wide) — aspect ratio

> 🖥 **16:9 (Wide)** ← click to change

Click and pick the aspect ratio for this shot. The orchestrator will tell you which to use per shot. The prompt never carries the ratio; it is set here. Common choices:

- **16:9 (Wide)** — YouTube, TV, traditional cinema
- **9:16 (Tall)** — Instagram Reels, TikTok, YouTube Shorts, vertical mobile
- **1:1 (Square)** — Instagram feed posts
- **2.39:1 / 21:9** — anamorphic / cinematic letterbox (some hosts; check availability)
- **4:5** — Instagram portrait feed

**Set this per shot.** Don't assume the last shot's aspect ratio carries over — confirm before every generation.

### 720p — resolution

> 🖥 **720p** ← click to change

Resolution. **720p is the setting shown in the captured toolbar, and the cheaper choice.** Generating at 720p costs fewer credits than 1080p, and Topaz Video in post-production can upscale 720p to 4K; that is the budget route Joey describes (October 2026). His own later practice is to generate finals at 1080p natively and stretch them in the edit. See `docs/upscale-guide.md`. Joey's 480p draft option is a Seedance 2.5 feature on Higgsfield, and we haven't confirmed it in ArtCraft, so check the resolution pill for what your app offers.

### 5s — runtime

> ⏱ **5s** ← click to change

Per-shot runtime, in whole seconds. The orchestrator hands you the runtime for each shot from the shot list. **On Seedance 2.0 the longest generation is 15 seconds.** **Every second costs credits**, so don't over-budget — if `shotcaller` quotes 7 seconds, use 7 seconds, not 10.

### Keyframe — input mode (THIS IS HOW YOU ADD REFERENCES)

> 🕓 **Keyframe** ← click to change to **Reference**

This is the one that's hardest to find on your first shot. **By default, ArtCraft is in "Keyframe" input mode**, which means it expects Start Frame / End Frame images for first-frame and last-frame animation. To attach reference images (locked character sheets, environment plates, prop sheets — the heart of how this pipeline works), you have to switch to **Reference mode**.

**How:** click the "Keyframe" pill in the bottom toolbar. A small dropdown appears with two options:

![Input Mode dropdown — Keyframe (currently checked) and Reference; click Reference to switch to reference-image attachment mode for this shot](images/artcraft-input-mode-menu.png)

- **Keyframe** *(default, currently checked)*
- **Reference** ← **click this**

Once you switch to Reference mode, the top of the panel changes from "Start Frame / End Frame" slots into a reference upload area. **Drag your locked references into the reference slots** (character sheet, environment plate, prop sheet — whichever the shot calls for, up to 9 individual images per generation). Attach them in the order the prompt's numbered reference list gives, so the first image is `@image1`, the second `@image2`, and so on. Keeping your slot order consistent with the tags in the prompt is what prevents attaching the wrong image to the wrong anchor. (Higgsfield Element handles belong to Higgsfield; plan on plain `@imageN` tags here.) The orchestrator will tell you exactly which references to attach per shot.

This is the mode you'll use for almost every shot in the pipeline. Set it once at the start of your generate session; ArtCraft will usually remember it for subsequent shots, but **double-check** the toolbar pill says "Reference" before generating each shot — sometimes it reverts.

### Audio Ref (not used for lipsync)

> 🎵 **Audio Ref** ← lives in the same reference panel that opens when you switch to Reference mode

As last documented here, the reference panel also has an **Audio Ref** slot (3 slots × 15s total budget) beside the image slots. Don't use it for music-video lipsync. `shotcaller`'s Lipsync Protocol takes the track as a **video** reference, in whole seconds, tagged `@video1`, and its repair table names "track attached as audio instead of video" as a cause of lipsync drifting out of time. We could not confirm from the sources that ArtCraft's reference panel accepts a video reference. If yours does, follow the protocol: put the section on a black frame, export it as video (`audio/track_v01_slice_<NN>.mp4`), attach it, and give `shotcaller` its length in seconds and the lyrics for exactly that section. If it doesn't, run lipsync shots on Higgsfield (`docs/higgsfield-ui-guide.md`).

*(This slot layout reflects the ArtCraft UI as last documented here — if it looks different when you get to the Generate page, go with what's actually on screen.)*

### @Characters — identity anchoring (optional)

> 👥 **@Characters** ← click to bind a specific character identity

If you've saved characters in ArtCraft's character library (built from your locked sheets), `@Characters` lets you bind one of them by name into the shot. This forces tighter identity lock than reference images alone. **Not required** — reference images attached via Reference mode work fine on their own — but useful if you find character drift creeping in across many shots of the same person.

### Copy count (📋 1) — batch generations

> 📋 **1** ← click to bump higher for parallel generations

The little "1" with the copy icon is **how many generations to run from this single prompt**. ArtCraft will run them in parallel and let you pick the winner. **Default to 1** for cost reasons. Bump to 2 or 3 only if you know this is a hard shot that's going to need multiple attempts anyway — burning the credits upfront and picking the best of three is cheaper than re-rolling three times sequentially.

### Generate (with credit cost preview)

> 🪙 **Generate · 80** ← click when everything is set

The blue **Generate** button on the right kicks off the actual generation. The number next to it (e.g. `80`) is the **credit cost** for this specific configuration — it updates live as you change aspect ratio, runtime, resolution, and copy count. **Always glance at this number before clicking Generate** — it's your cost preview. If it's way higher than you expected (e.g. 240 when you expected 80), something's misconfigured (probably runtime too long, resolution too high, or copy count above 1).

Click Generate. Wait. The clip appears in the gallery to the right of the generate panel when it's done.

## Per-shot generation checklist

Run this mentally (or actually) every single shot:

- [ ] **Prompt pasted** into the central text field, exactly as the orchestrator wrote it
- [ ] **Seedance 2.0** confirmed in the model pill
- [ ] **Aspect ratio** set for this shot (orchestrator tells you)
- [ ] **Resolution** at the one the shot list calls for (720p is the cheaper default)
- [ ] **Runtime** set to what the shot list says, in whole seconds and no more than 15
- [ ] **Input mode** showing **Reference** (not Keyframe), references uploaded in the order the prompt's list gives (`@image1`, `@image2`…)
- [ ] **Copy count** at 1 (unless you've already accepted you need parallel attempts)
- [ ] **Credit cost** in the Generate button matches what you expected (the pricing page's 1,000 credits for about 63 seconds of Seedance 2.0 works out to about 16 credits a second, so a 5-second shot showing about 80 fits)
- [ ] Click **Generate**

Then take the result back to your conversation with the orchestrator and say "Shot N kept" (save it), "Shot N iterate" (re-roll with a tweak), or "Shot N wasted" (log and move on).

## What you don't need (skip these)

- **Extra installs beyond the app itself** — ArtCraft now ships as the open-source desktop app ([github.com/storytold/artcraft](https://github.com/storytold/artcraft)); this walkthrough was captured on the generate-panel UI, which is what you'll see whether you're running the desktop build or an in-browser preview of it. Either way, the panel layout below is what matters — don't go hunting for a separate "real" interface.
- **Other models** in the model picker — the video prompts are written for Seedance (on ArtCraft, 2.0). Don't switch models mid-project; the prompts won't translate cleanly.
- **Start Frame / End Frame slots** — these belong to Keyframe input mode (default), not Reference mode (what we use). Once you've switched to Reference mode, those slots disappear and reference slots take their place.

## When something goes wrong

- **Clip looks nothing like the references** → check the input mode pill in the toolbar. If it reverted to "Keyframe," your reference images were ignored. Switch back to Reference, re-attach, re-generate.
- **Credit cost on Generate button is way higher than expected** → check runtime (probably too long), resolution (might have flipped to 1080p), or copy count (might be above 1).
- **Character looks wrong** → check that the locked character sheet is one of the attached references. If you have a saved character in `@Characters`, bind it.
- **Wrong aspect ratio in the rendered clip** → the aspect pill must be clicked and confirmed before each generation. Don't trust the previous shot's setting to carry over.
- **Mouths not syncing to the music** → see "Audio Ref" above. The track has to reach the model as a whole-second **video** reference, the shot's runtime has to match its length, and the prompt needs the lyrics for exactly that section. If your ArtCraft panel can't take a video reference, run the shot on Higgsfield.
- **You hit the monthly Basic-tier cap mid-project** → either wait until the cycle resets (date shown in account settings), upgrade tier inside ArtCraft, or for one or two specific shots, spin up a Higgsfield Plus month and use it just for those (see `docs/higgsfield-ui-guide.md`).

## See also

- `docs/higgsfield-ui-guide.md` — same walkthrough for Higgsfield (where Seedance 2.5, drafts, Extend, MAGI-2 and Genjutsu live)
- `ai-film-director/SKILL.md` Step 5.0.1 — the orchestrator's first-time host setup walkthrough that points here
- `CLAUDE.md` — the workspace-level overview of where ArtCraft fits in the full production stack

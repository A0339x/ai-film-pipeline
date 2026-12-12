# Higgsfield UI Guide — How to Run a Video Shot

A producer's-eye walkthrough of the Higgsfield web interface ([higgsfield.ai](https://higgsfield.ai/)) for running the video shots from this pipeline: Seedance 2.0 and 2.5 (`shotcaller`), HappyWan (`happydirector`), MAGI-2 (`magicut`) and Genjutsu (`motiondojo`). Use this when you've just signed up and you're staring at the Generate / Workspace view wondering where everything is.

> **How current this guide is.** The screens and settings described here were last checked against the live product in July 2026. The feature notes added since (Elements, Seedance 2.5 drafts, Extend, Edit, MAGI-2, Genjutsu, HappyWan) come from Joey's published tutorials, August to December 2026. They describe each feature at the level he does, and they have not been checked on screen. If the live app looks different, trust the app.

> **Higgsfield is browser-only — no desktop app.** Everything you need is in the web Generate view.

> **Note on screenshots:** This guide is text-first. Screenshots will be added as we capture them — Higgsfield's UI changes often, so the textual descriptions are the durable reference. If you're a Higgsfield user and want to contribute annotated screenshots, drop them in `docs/images/higgsfield-*.png` and reference them inline.

## What the pipeline uses on Higgsfield

Higgsfield is the platform Joey works on, and the one the skills in this pipeline are written around. It runs Seedance 2.0 and 2.5. What the pipeline uses it for:

- **Elements** — saved, named references you can tag in a prompt. A video can be an Element too, which is how a `voicesheet` video character reference is kept. `shotcaller` asks for your Element handles first.
- **Seedance 2.5** — 30 seconds and up to 50 image references in one generation (Seedance 2.0 is 15 seconds and 9). Joey describes it as available on Higgsfield first, at 1080p. It brings three features: a **480p draft** option, **Extend** and **Edit** (each described below).
- **HappyWan** — Alibaba's video model, first tested on Higgsfield's Arena as "Black Falcon". Up to 45 seconds in one generation with sound, 480p / 720p / 1080p, built for big visual effects and camera work. `happydirector` writes its prompts. On 2026-12-10 Joey put it at number one in Higgsfield's Video Arena.
- **MAGI-2** — a cheaper, slower video model for B-roll, establishing shots, crowds and environments. `magicut` writes its prompts. Joey says it was exclusive to Higgsfield when he filmed his 2026-11-27 video.
- **Genjutsu** — Higgsfield's motion-transfer tool: movement or camera path copied from a reference video. `motiondojo` writes its prompts.
- **Omni** — real-footage editing, not just from-scratch generation.
- **Cinema Studio** — Joey calls it "basically an enhanced video generation project bank file structure": folders, Elements, an in-app AI Director that can plan scenes from your Elements, and sharing a project with teammates (by email invite or link).
- **Rerunning a prompt with a tweak** — iterate on the same prompt without re-pasting everything. Tightens the re-roll cycle.

**What things cost.** Plans and promotions change often; Account / Billing shows your current plan and credits. Joey's figures, as he gave them (Higgsfield sponsors many of his videos, and he says so in them): Seedance 2.5 at 1080p about 16 credits a second and MAGI-2 about 2.5 credits a second at 1080p, as of 2026-11-27, and HappyWan 6.75 credits a second at 1080p, as of 2026-12-10 (Higgsfield's own page, checked 2026-12-07, lists 1.75, 3.5 and 6.75 credits a second at 480p, 720p and 1080p, with 16:9, audio on and no references; see `pricing-2026-12.md` in this folder); "roughly $0.04 a credit" in August 2026, before sale pricing. He gives no credit price for a 480p draft or for the regeneration after it.

## The Workspace at a glance

Higgsfield organizes its tools as a left-rail navigation. The areas that matter for this pipeline:

- **Generate / Workspace (main view)** — where you compose and run video prompts. This is where Seedance 2.0 and 2.5 live.
- **Cinema Studio** — your project folders and Elements. Joey mirrors the same folder layout on his computer and in his video editor, with drafts and full-resolution takes kept apart.
- **Soul Cinema** — a Higgsfield image model. In this pipeline it is only for a first test of a brand-new face (`castkit` Step 0.1: cheap variations to pick from), never for outfits.
- **Image models** — Nano Banana Pro (the default for face locks and character sheets), GPT-2 (the sharpest read on pores, lashes and iris), Seedream 5.0 Pro (scene plates; exact colors and in-world text). `castkit` writes the character prompts and `scenecraft` the plates, and each names the model in its title line.
- **Library / Workspace history** — your previous generations, organized by project.
- **Account / Billing** — tier management. Your plan shows your monthly generation budget here.

For video shots, you'll spend nearly all your time in the **Generate / Workspace view**.

## Elements — saved references with handles

An Element is a named image (or video) you can tag in a video prompt. Joey's habit, as he describes it:

1. Make an Element from each approved image by clicking create element on it.
2. Start every Element name with a project word (he used "psycho-") so a project's Elements stay together.
3. Screenshot all the Elements, put the screenshot in the Claude project, and tell Claude to look at the images and make sure it knows what each one is tagged.

`shotcaller` asks whether you have Elements before it writes a prompt. Give it the handles exactly as they appear (a handle written on a screenshot's card counts). It never invents one. If you don't use Elements, plain image uploads are tagged `@image1`, `@image2`… in attach order, and a video you attach is `@video1`, `@video2`…

Elements are optional: Joey says you can do it either way and the skill handles both. They make multi-reference prompts easier. A video can be saved as an Element too. That is how a `voicesheet` video character reference is kept; tell Claude it is a "video character reference sheet" whenever you tag it.

## The Generate view — every per-shot setting

### Model selector

Confirm the video model matches what the prompt was written for. `shotcaller` asks once per session whether you run **Seedance 2.0 or 2.5**, because the limits differ; `happydirector` is written for **HappyWan**, `magicut` for **MAGI-2** and `motiondojo` for **Genjutsu**. Higgsfield's Workspace can also run other models (Veo, Kling, older Wan models, etc.), but the prompts in this pipeline are written for these. Switching models silently mid-project produces unpredictable drift — don't do it.

| | Seedance 2.0 | Seedance 2.5 | HappyWan | MAGI-2 |
|---|---|---|---|---|
| Longest generation | 15 s | 30 s | 45 s | 30 s |
| References | 9 images | 50 images | 50 images, 10 videos, 10 audio clips | 10 images, 5 videos, 5 audio clips |
| Resolution (as Joey describes it) | up to 4K natively | 1080p | 480p, 720p or 1080p | 1080p only |
| 480p draft | not described | yes | 480p is a setting (1.75 credits a second) | no |
| Credits a second at 1080p | not given | about 16 (Joey) | 6.75 (Joey, 2026-12-10) | 2.5 (Joey, 2026-11-27) |

### Prompt field

The main text area is where the prompt goes. `shotcaller`, `magicut` and `motiondojo` each deliver a numbered reference list in attach order, a bolded title with the runtime, and one code block. Paste the code block exactly as written. Don't truncate it. `magicut` keeps its prompts under 15,000 characters.

### Reference attachment

Look for the references panel attached to the Generate composer (it is sometimes labeled "References," "Images," "Elements" or "Inputs" depending on UI version).

- **Attach the references in the order the prompt's numbered list gives.** Element handles go in as the Element; plain uploads must line up with `@image1`, `@image2`… in that order, or the wrong image sits behind the wrong tag.
- **Caps depend on the model** (table above). Joey says he almost never uses more than 10 to 12 references even when 50 are allowed, and that high-resolution reference images give the cleanest results.
- **For a music-video lipsync shot,** the track goes in as a **video** (a whole number of seconds, tagged `@video1`), never as an audio file. See "When something goes wrong" and the Lipsync Protocol in `shotcaller`.
- **For a Genjutsu shot,** the motion video is attached separately and is never tagged in the prompt. Character and location images are numbered in attach order.

### Aspect ratio

Aspect ratio selector — options such as 16:9, 9:16, 1:1, 2.39:1 and 4:5. **Set per shot, in the tool. The prompt never carries the ratio.** The orchestrator tells you which to use for each shot. Don't trust the previous shot's setting to carry over.

### Resolution — draft first where you can

Match the resolution to the stage:

- **Seedance 2.5 draft.** Generate the shot at **480p** first and check the framing, the action and the dialogue. Joey says drafts saved him "thousands of credits" on one project. If it looks right, use the option to regenerate the same shot at a higher resolution. His description lists 720p, 1080p and 4K, though he elsewhere puts Seedance 2.5 at 1080p, so check what the picker offers. He is clear that this is **not an upscale**: it is a brand-new generation that keeps everything from the draft. Joey describes drafts as a Seedance 2.5 feature (they reached the United States by 2026-11-22); you'll find the option in the tool. Save drafts as `clips/drafts/shot_<NN>_d<NN>.mp4`.
- **Final.** Joey generates finals at 1080p and stretches them to 200% in his edit instead of upscaling. A cheaper route he names is to generate at 720p and upscale to 4K in post; see `docs/upscale-guide.md`.
- **HappyWan** renders at 24 fps only, and Joey finds it choppy at times (2026-12-10). The fix is the FPS Boost tool on Higgsfield (he recommends testing it; he gives no price) or frame interpolation in Topaz, which he leaves at about 20%. Its prompt can run to about 20,000 characters.
- **MAGI-2** has no 480p draft (1080p only, as of November 2026). It is also slow, so get the prompt right before you generate.

### Runtime

Per-shot runtime in **whole seconds**, within the model's cap (15 s on Seedance 2.0, 30 s on Seedance 2.5 and MAGI-2, 45 s on HappyWan). Use the runtime `shotcaller`, `happydirector` or `magicut` quoted for this shot. Every second is credit spend, and the prompt is calibrated for the duration it was written for. Runtime available is not runtime required. For a lipsync shot the runtime matches the track video's length, and for a Genjutsu shot it matches the motion video's length.

### Cuts inside one generation

The cuts are written into the prompt. `shotcaller`'s header states the shot count and the hard cuts ("3 shots. Total 10 seconds… Hard cuts between them") or "1 continuous shot," and `magicut` states its numbered shots the same way. Whether Higgsfield's Generate view has a separate multi-cut switch is not something Joey's tutorials or the skills cover, so this guide gives no steps for one. If you see one, test it on a single shot and compare the cut count in the result with the prompt's header before you rely on it.

### Extend

A Seedance 2.5 feature. Joey describes it this way: bring a clip (your recent generation, or any video) into the extend video section, and the model watches the whole video and knows where people are and what they look like. You can extend forward (a sequel) or backward (a prequel); his description says it pushes a clip out beyond 30 seconds. Keep your Elements attached when you paste the continuation prompt. `shotcaller` writes the continuation (its "VIDEO EXTENSION" section; it names the final frame of the clip being continued). Joey reports a small contrast shift sometimes, which one contrast slider in post fixes. You'll find Extend in the tool.

### Edit

A Seedance 2.5 video-to-video edit. The one use Joey shows is removing pedestrians from a filmed plate while the cars and everything else kept moving. He gives no prompt wording, cost or clip-length limit, so this guide doesn't either. You'll find Edit in the tool.

### Rerunning with a tweak

When a generation comes back almost right, Higgsfield lets you tweak the prompt in place and rerun without re-pasting the whole thing. Useful for tightening: "the bow color is wrong" → edit the color wording where it sits in the prompt (the ASSETS line, or LIGHT & COLOUR) → rerun. You can also ask `shotcaller` or `magicut` for the full revised prompt and paste that.

Use this for surgical iterations. For a fundamentally different take, re-paste from scratch so you're not anchored on the previous draft. Joey's advice when a result is bad: don't pile on "don't do this" lines; take the video apart yourself and say how you would film it.

### Generate (with credit cost preview)

The big Generate button. Higgsfield shows the **credit cost preview** for the configured generation before you click. **Always glance at this number before clicking** to catch misconfigurations (runtime accidentally bumped, resolution flipped to full when you meant a draft).

## HappyWan, MAGI-2 and Genjutsu

- **HappyWan** (`happydirector`). Joey's split (2026-12-10): HappyWan for the big shots (fight scenes, monsters, anime, music videos, trailers, anything blockbuster); Seedance 2.5 or MAGI-2 for dialogue and scenes that don't need the epic. He says dialogue between two or more characters is still better in Seedance 2.5, and its sound design is not strong yet (his fix: replace sound in the edit). His cost chapter: Seedance 2.5 at 1080p is 16 credits a second and HappyWan 6.75, so "a full 45 second scene is about 300 credits and 30 seconds of [Seedance 2.5] is about 480." Higgsfield sponsored that video, and he says so.
- **MAGI-2** (`magicut`). Joey's split: MAGI-2 for B-roll, establishing shots, crowds and environments; Seedance for dialogue, close-up performances and the shots that have to be perfect. As of 2026-11-27 he puts it at about a sixth of Seedance 2.5's price at 1080p, with some free generations at launch, but slower: about 15 to 18 minutes against about 5 for the same prompt. He has not shown lipsync, voice consistency, Extend or drafts on MAGI-2, so send those shots to Seedance.
- **Genjutsu** (`motiondojo`). It copies body motion, camera movement or both from a reference video onto your characters in your world. Joey's skills page says Genjutsu does not generate sound, while `motiondojo` still writes an AUDIO block for the prompt. So a Genjutsu clip may come back silent. If it does, that is expected: add sound in the edit. Joey's own costs: about 900 credits for a mirror-and-dragon scene and about 250 for a dance test. He gives no reference-video length limit, performer count or per-second price. He advises filming your own reference footage (or hiring a choreographer) rather than lifting scenes from films.

## Per-shot generation checklist

Run this mentally every shot:

- [ ] **Prompt pasted** into the central text field, exactly as the video skill wrote it
- [ ] **Model and version** confirmed in the picker (Seedance 2.0 / 2.5, HappyWan, MAGI-2, or Genjutsu), matching what the prompt was written for
- [ ] **References attached** in the order the numbered list gives (Element handles as given; plain uploads as `@image1`…; `@video1` for a track or reference video)
- [ ] **Aspect ratio** set for this shot
- [ ] **Resolution**: a 480p draft first on Seedance 2.5; full resolution once the draft looks right
- [ ] **Runtime** in whole seconds, matching the shot list (and the track video's or motion video's length where one is attached)
- [ ] **Credit cost** in the Generate button matches what you expected
- [ ] Click **Generate**

Take the result back to the orchestrator conversation: "Shot N kept" / "Shot N iterate" / "Shot N wasted." Save a draft as `clips/drafts/shot_<NN>_d<NN>.mp4` and a full take as `clips/shot_<NN>_v<NN>.mp4`, and log both in `generation-log.md`.

## What you don't need (skip these)

- **Other video models** (Veo, Kling, Wan) — the prompts are written for Seedance, HappyWan, MAGI-2 and Genjutsu. Other models won't read them the same way.
- **Other Higgsfield products** beyond what's listed above (model fine-tuning, branded asset packs, etc.) — useful in other contexts, irrelevant to this pipeline.
- **Public sharing / community feed features** — your generations are private to your workspace by default; you don't need to publish anything to use the pipeline. (Sharing a project with teammates is separate; see Cinema Studio above.)

## When something goes wrong

- **Clip looks nothing like the references** → check the references panel. If references didn't attach (occasional drag-and-drop hiccup), re-attach and re-generate. If the tag in the prompt doesn't match the real Element handle, the reference is ignored; check the handle against your list.
- **Credit cost on Generate is way higher than expected** → check runtime, resolution, and whether you accidentally bumped batch / copy count.
- **The cut count is wrong** → compare the result with the header of the prompt. Ask `shotcaller` or `magicut` for a revised prompt; don't lengthen the runtime to compensate.
- **Lipsync isn't tracking** → three things from `shotcaller`'s repair table. The track must be attached as a **video**, in whole seconds, and the shot's runtime must match its length. The prompt needs the lyrics for exactly that section, word for word. And it must name the mouth shape on the actual words. Provide the lyrics for the section when `shotcaller` asks.
- **A speaking character's voice changes from shot to shot** → build a `voicesheet` video character reference for that character, save it as an Element, and tell Claude it is a "video character reference sheet" whenever you tag it. Joey reports the voices then come out the same each time.
- **Music plays under a clip** → Joey's current position (late 2026) is that Seedance 2.5's background music can't be reliably prompted out. Split the clip into stems in post (he uses Moises), drop the music stem, and rebuild room tone and sound design over it.
- **An extension resets the scene or changes the light** → the continuation prompt didn't name the final frame of the clip, or didn't say the light continues across the join. Ask `shotcaller` to revise it.
- **Hit your monthly generation cap** → upgrade tier, or wait for the cycle to reset. To spend less on what is left: draft at 480p before the full-resolution pass (Seedance 2.5), send B-roll, establishing shots, crowds and environments to MAGI-2 through `magicut`, do image work in ChatGPT, and generate at 720p and upscale when the budget is tight (see `docs/upscale-guide.md`).

## See also

- `docs/upscale-guide.md` — resolution advice and the Topaz recipe
- `ai-film-director/SKILL.md` Step 5.0.1 — the orchestrator's first-time Higgsfield setup walkthrough that points here
- `CLAUDE.md` — the workspace-level overview of where Higgsfield fits in the full production stack
- `shotcaller/SKILL.md`, `happydirector/SKILL.md`, `magicut/SKILL.md`, `motiondojo/SKILL.md`, `voicesheet/SKILL.md` — the prompt grammars this guide's features run

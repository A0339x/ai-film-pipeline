# AI Video Making — Workspace Guide for Claude

This folder is a Higgsfield-first AI video production workspace. When the user opens this folder, they are starting (or continuing) a high-end AI video project — character builds, scene plates, video shots (Seedance, HappyWan, MAGI-2 or Genjutsu), optional music + title card, and the handoff to post.

## How this repo activates — two paths

This repo is designed to run in **either** of two Claude environments. The behavior differs slightly depending on which one you (the Claude agent reading this) are running in:

### If you're running in Claude Code CLI (recommended path for users)

**You do not need to tell the user to upload anything to claude.ai.** The ten skill folders are right here in the repo. Read the matching `SKILL.md` with the `Read` tool when its trigger fires, and follow it as your operating instructions. In the order a project meets them:

1. User says *"I want to make an AI video / music video / commercial / short film / spot"* → read `ai-film-director/SKILL.md` and follow it as the orchestrator.
2. User says *"build a story bible" / "story bible" / "lock my characters" / "canon doc"* → read `story-bible-builder/SKILL.md` (it also loads its three reference files when their step comes up).
3. User asks for a **character image**: a new face, a face lock, a hair or marking change, an expression set, an outfit on a character, an outfit swap, a character sheet, an animated version of a character, or a sheet for a hero prop, vehicle or creature → read `castkit/SKILL.md`.
4. User wants a **speaking character's voice locked**: a voice reference, a pangram, an ElevenLabs voice for a character, a "voicesheet", or a prop scale reference → read `voicesheet/SKILL.md`.
5. User asks for a **scene plate**: an environment, a location, a background, an establishing still, reverse or matching angles of a place, characters placed into a still scene, a first frame for a video, an edit to an existing plate, or the title card still → read `scenecraft/SKILL.md`.
6. User asks for a **video prompt** for Seedance (any shot or sequence, dialogue, lipsync to a track, an extension of an existing clip) → read `shotcaller/SKILL.md`. This is the default video skill.
7. User asks for a **MAGI-2 prompt**, or a B-roll, establishing, crowd or environment shot where they want the cheaper, slower model → read `magicut/SKILL.md`.
8. User asks for a **HappyWan prompt** (big VFX, action, monster, trailer or music-video shots, up to 45 s) → read `happydirector/SKILL.md`.
9. User mentions **Genjutsu or motion transfer**, or wants the movement or camera path of a reference video copied onto their characters → read `motiondojo/SKILL.md`.
10. User says *"QA my project / check for drift / is this ready to ship"* → read `video-qa/SKILL.md`.

If a request could be a still or a moving shot ("make me a plate of the rooftop"), ask once: a still (`scenecraft`) or a video shot (`shotcaller` / `happydirector` / `magicut`)?

When the orchestrator instructs you to "hand off to `castkit`" or "have `shotcaller` write Shot 4," that means: read the relevant `SKILL.md` and adopt its rules for the next output. You are the one agent — there is no separate skill invocation step in Claude Code.

In Claude Code you also get **filesystem-native reference handling** (no upload — Read tool picks up images directly), **can run `./scripts/new-project.sh` natively**, and **can install `ffmpeg` in-session** when QC needs it. Use these advantages.

### If you're running in claude.ai (web / desktop)

The skills exist as installed claude.ai skills (uploaded as `.zip` files in the skills settings). They auto-activate based on conversation context. You don't read the `SKILL.md` files directly — the skill system loads them when the matching trigger fires. This folder's job at the workspace level is everything around the skills.

The producer needs five installed always (`ai-film-director`, `castkit`, `scenecraft`, `shotcaller`, `video-qa`) and the other five when the project calls for them (`story-bible-builder`, `voicesheet`, `happydirector`, `magicut`, `motiondojo`). If the retired `banana-pro-director` or `cinema-worldbuilder` still shows up among the available skills, tell the producer once to switch it off: it answers the same requests as its replacement and Claude may load the old one.

In claude.ai you cannot run shell scripts and cannot auto-install dependencies. Direct the user to run scaffold scripts on a desktop machine if they need them, and remind them to `brew install ffmpeg` (or platform equivalent) before invoking `video-qa`.

---

## The ten skills

Eight are by Joey (YouTube @noisygroup) and are kept word for word as he wrote them; our additions inside them sit between `<!-- ai-film-pipeline: local addition start -->` and `<!-- ai-film-pipeline: local addition end -->`. Two are ours. See `docs/upstream-sources.md` for versions.

### Joey's eight (write the prompts, build the canon)

- **`story-bible-builder`** — interview-driven content skill, not a prompt writer. Builds the project's canon: premise, thesis, timeline and aesthetic eras, factions, locations, world rules, a deep section per character (visual lock, function, backstory, present-tense psychology, and quoted **Speech / Movement / Stillness** lines ready to paste into prompts), ensemble dynamics, structural engines, production rules. Saves to `projects/<project-name>/story-bible.md`. The Speech line feeds `shotcaller`'s ASSETS voice clause and AUDIO delivery, and `voicesheet`'s personality step; Movement and Stillness feed ACTION TIMING and ACTING in `shotcaller` and `magicut`.

- **`castkit`** — character reference images for Nano Banana Pro and other image models (Seedream, ChatGPT), photoreal or animated. Asks first whether the character is photoreal or animated; an animated character gets a style lock repeated word for word in every prompt. Five stations in order, never skipping ahead: **0 face lock** (a chest-up canonical image; text spec first, then a tool fork of Nano Banana Pro, GPT-2, or a Soul Cinema test pass for a brand-new face), **1 additions** (hair, piercings, scars, tattoos, expression sets, re-locks), **2 outfit build** (a written outfit proposal the producer approves, then one full-body image built directly on the locked character), **3 outfit replacement** (two references: the outfit and pose source first, the character second), **4 character sheet** (from an approved outfit image; 3 panels by default — headless full-body front, full-body rear with the head, tight chest-up face — every panel dead-on; 6 panels only on request). Every plate is on a flat 18% neutral gray field with shadowless light and zero cast shadow. Local additions: ChatGPT or Higgsfield as the host, real photos as the starting point for a face lock, object and creature sheets, save paths.

- **`voicesheet`** — builds a speaking video character reference for Seedance 2.5 in eight stages: language and phonetic pangram → personality and ElevenLabs emotion tags, plus a voice design description → voice clip in ElevenLabs (Eleven v4 or the newest tag-capable model) → the clip on a black frame, whole seconds (5–15), 720p → the 3-panel sheet from `castkit` → intake → a two-panel prompt written with `shotcaller` → optional prop scale reference. The producer saves the render as a Higgsfield Element and tells `shotcaller` it is a "video character reference sheet"; from then on it locks look, voice and performance. The audio stages can run early; the final render needs the finished sheet.

- **`scenecraft`** — scene plates for Nano Banana Pro (default), Seedream 5.0 Pro, or any other image model. Plans composition silently, then writes five paragraphs of cinematographer prose (six for Plate B) with the NO ON-SCREEN TEXT line second. Four plate types: **A** environment (empty location, the default), **B** people in scene (also a first frame for video), **C** coverage set (master first, then matching angles), **D** plate edit (target, change, protected). Registers instead of labels: Narrative, Editorial, Action, Performance, Empty, two night registers. Light by direction, quality and temperature; atmosphere as full-frame density, never fog. Local additions: ChatGPT as a host, real places first, project palette, the title card still, save paths.

- **`shotcaller`** — Seedance 2.0 and 2.5 video prompts on a locked 16-slot spine (HEADER, STYLE PREFIX, NO ON-SCREEN TEXT, up to four CRITICAL blocks, ASSETS, GEOMETRY MAP, FIRST FRAME, OPTICS, CAMERA, LIGHT & COLOUR, ATMOSPHERE, ACTION TIMING, PHYSICS, ACTING, AUDIO, LOCKS). Asks the Seedance version once per session (2.0: 9 image references, 15 s; 2.5: 50 image references, 30 s) and asks for the producer's Higgsfield Element handles before the pre-prompt check. Has the Dialogue System (script intake, every line verbatim, one mouth at a time), video extension, the Lipsync Protocol (track as a whole-second video tagged `@video1`, lyrics for exactly that section), strobe, and video character reference sheets. Delivers a numbered reference list, a bolded title with shot count and runtime, and one code block. The default video skill.

- **`happydirector`** — HappyWan video prompts for Higgsfield (Alibaba's model, first seen as "Black Falcon"). Up to 45 s in one prompt with sound, 480p / 720p / 1080p, up to 50 images and 10 videos as references, prompt cap 20,000 characters. It works as a director: eight silent passes (the want, researched style, locks, shot design, escalation, only-here, physics, literal-word audit), a prompt with HEADER, SCENE, REFERENCES, LOCKS, ACTING, CAMERA, SHOTS and a closing block that opens `IF ANY OF THE BELOW HAPPENS, THE SCENE IS WRONG:`. It also reviews a bad render frame by frame. `@image1…` tags in attach order. Joey uses HappyWan for big VFX, action, monsters, trailers and music videos, and Seedance 2.5 or MAGI-2 for dialogue and calm scenes. It renders at 24 fps only (his fix: Higgsfield's FPS Boost, or frame interpolation in Topaz). Local additions: where it sits in this pipeline, the 24 fps fix, save paths.

- **`magicut`** — MAGI-2 video prompts on a locked 15-slot spine that opens with a plain-language SYNOPSIS. Up to 30 s at 1080p, up to 10 images, 5 videos and 5 audio clips, every prompt under 15,000 characters, runtime and shot boundaries in whole seconds. One action per shot; every cut changes lens, height and angle together; crowds desynced; environment written as behaviour. `@image1…` tags by default, Element handles if the producer gives them. No dialogue system, no extensions, no lipsync protocol, no 480p draft.

- **`motiondojo`** — Higgsfield Genjutsu motion-transfer prompts. Three forms: **Body Copy** (exact motion, camera matches the video), **Camera Copy** (only the camera path), **Body Copy, New Camera** (exact motion, rebuilt handheld camera). Every prompt opens with a hard mouth lock (closed, exact words from a transcript the producer supplies, or match the mouth). The motion video is attached separately and never tagged; every other reference is `<<<image_N>>>` in attach order. Runtime equals the motion video's length. Joey's skills page says Genjutsu does not generate sound, while `motiondojo` still writes an AUDIO block for the prompt. So a Genjutsu clip may come back silent. If it does, that is expected: add sound in the edit.

### Our two (lead the user, check the work)

- **`ai-film-director`** — pipeline orchestrator. Activates on any "I want to make an AI video / music video / brand spot / short film" intention. Asks at the start: **guided mode** (default — Phases 0–7 with strict gates, for users who haven't run this pipeline before) or **pro mode** (lean five-step loop — idea → character sheet → scene/reference → shot/prompt → generate/log, for users who know the workflow and want to move fast). Hands work to the eight skills above at the right moments, gives each shot its video skill, pauses for generation, and protects against credit-burning pitfalls. **Mode is switchable mid-project** — say "switch to pro" or "switch to guided" any time.

- **`video-qa`** — quality-control supervisor. Activates on "QA my film," "is this ready to ship," "check for drift." Asks at the start: **guided QC** (default — three-tier sweep across eight weighted categories, 0–100 health score with Ship/Hold/Block verdict, saved report) or **pro QC** (drift screening, continuity audit, prompt rule scan — no score, no report, for in-flight checks). Pauses the producer with evidence (frame still + reference image side by side), diagnoses the cause from `generation-log.md`, prescribes a fix path, hands back to the right skill. **Mode is switchable mid-pass.**

**Do not duplicate these skills.** Character images go to `castkit`; plates and the title card still go to `scenecraft`; Seedance prompts go to `shotcaller`, HappyWan prompts to `happydirector`, MAGI-2 prompts to `magicut`, Genjutsu prompts to `motiondojo`; voice references to `voicesheet`; canon to `story-bible-builder`; whole projects to `ai-film-director`; QC to `video-qa`. This folder's job is everything *around* the skills: planning artifacts, music, title card briefs, tracking, file organization.

## The production stack

The tools Joey names as of December 2026, and where this repo suggests starting. Prices change; dates are given where a figure is stated.

| Stage | Tool | Notes |
|---|---|---|
| Image work, suggested start | **ChatGPT Plus** ($20 a month flat as of July 2026) | Rerolls cost nothing extra. Good at changing only what you ask, so a locked character survives a follow-up edit. Paste the skill's full prompt; ChatGPT has no ratio control, so ask for the shape in your own line above the prompt ("Make this a wide 16:9 image."). Move to Higgsfield when ChatGPT refuses the content (edgy fashion, weapons, real public figures, visible brand marks) or the project's other images were made there. The local blocks in `castkit` and `scenecraft` say how. |
| Faces and character sheets | Nano Banana Pro | `castkit` default. GPT-2 for the sharpest read on pores, lashes and iris (more credits). Soul Cinema only for cheap variations of a brand-new face. |
| Outfits and scene plates | Seedream 5.0 Pro (also Nano Banana Pro) | Joey builds outfits in Seedream, then moves them onto the character with `castkit` Station 3 (outfit replacement), because Seedream gets faces wrong. `scenecraft` writes for either model; on Seedream it uses HEX colors and quoted in-world text. |
| Video | Seedance 2.5 on Higgsfield; Seedance 2.0 | Written by `shotcaller`. On Higgsfield, 2.5 has a 480p draft option, Extend and Edit. |
| Big VFX and action video | HappyWan on Higgsfield | Written by `happydirector`. Up to 45 s with sound; 24 fps only. In December 2026 Joey put it at 6.75 credits a second at 1080p against about 16 for Seedance 2.5; Higgsfield lists 1.75 / 3.5 / 6.75 at 480p / 720p / 1080p (checked 2026-12-07). Weaker at dialogue and sound design. See `docs/pricing-2026-12.md`. |
| Lower-cost video | MAGI-2 on Higgsfield | Written by `magicut`. In November 2026 Joey put it at 2.5 credits a second at 1080p against about 16 for Seedance 2.5, and 15–18 minutes per generation against about 5. |
| Motion transfer | Genjutsu on Higgsfield | Written by `motiondojo`. May have no sound. |
| Video platform | Higgsfield | Where Joey works and where this pipeline runs: Elements, Cinema Studio, Seedance 2.5 with drafts, Extend and Edit, HappyWan, MAGI-2, Genjutsu. Plans and promotions change; the producer's account page shows the current ones. See `docs/higgsfield-ui-guide.md`. |
| Voices | ElevenLabs, Eleven v4 | Through `voicesheet`. |
| Music | Suno | Hand-written style prompt + lyric sheet. See `templates/suno-music-prompt.md`. |
| Stem separation | Moises | Seedance 2.5 can add background music that no prompt removes (Joey, October–November 2026). Split the clip into stems, drop the music, rebuild room tone and sound design. |
| Upscale | Optional | Joey renders at 1080p and enlarges in the edit; the budget route is 720p plus an upscaler (he named Topaz Video in August 2026). See `docs/upscale-guide.md`. |
| Edit | Premiere Pro or DaVinci Resolve (free) | The producer cuts the film; no skill edits. |

## How to work in this folder

When the user opens this folder and asks for help:

1. **Figure out where they are in the pipeline** — character development, world building, shot list, prompt generation, post.
2. **Use the templates in `templates/`** to capture project state (character bibles, shot list, generation log). Fill them in as the project develops. Each project lives in its own `projects/<project-name>/` folder.
3. **For image and video prompts, the skills do the prompting.** In Claude Code, read the matching `SKILL.md` and compose the prompt right here; on claude.ai, the installed skills handle it and the user runs the result there. Either way, if they paste a prompt back here, you can help refine, log it, and plan the next shot.
4. **For everything else (story flow, scene-by-scene mapping, music prompt, title card brief, generation tracking, post pipeline), help directly** using the patterns in `WORKFLOW.md` and the templates.

### Pre-flight: load the context before asking for a scene prompt

**Don't ask a video skill for a scene cold.** Seed it first. For `shotcaller`, in this order:

1. **Say the Seedance version up front** — 2.0 or 2.5. It sets the limits (2.0: 15 s and 9 image references; 2.5: 30 s and 50). `shotcaller` asks once per session if you don't; the orchestrator records the answer for the project.
2. **Say how references are tagged.** If the producer has Higgsfield Elements, give the handles exactly as they appear (`@zara-ref-sheet`), or a screenshot of the Elements with the handle written on each card; the handle on the card is the tag, copied character for character. Never invent a handle. References attached as plain images are `@image1`, `@image2`… in attach order; videos are `@video1`, `@video2`…. A prompt can mix both.
3. **Attach the references** — locked character sheets, environment plates, prop sheets. In Claude Code, read them from `references/`; on claude.ai, attach the images. Joey's habit: screenshot all the Elements and say what each one is, so Claude can see every tag next to its picture.
4. **Mark any video character reference sheet** from `voicesheet` as one ("`@mira-voice` is a video character reference sheet"). `shotcaller` then lets that reference own the character's look, voice and performance.
5. **Paste the shot-list entry** for the shot — what happens, who is in it, runtime in whole seconds, number of hard cuts, what it connects from and to.
6. **For dialogue, paste the script with speaker labels.** `shotcaller` writes every line word for word and assigns it to the right speaker. It flags lines that won't fit the runtime (natural speech runs about 2.5–3 words a second), names spoken inside a line, and numbers or invented words whose pronunciation it needs.
7. **For lipsync, say the track is attached.** The track goes in as a video (the audio on a black frame), cut to a whole number of seconds, tagged `@video1`, with the lyrics for exactly that section pasted. It becomes the only audio source.
8. **For an extension, say "extend this clip"** and describe what happens next.
9. **Paste the story-bible lines** if a story bible exists: the character's quoted Speech, Movement and Stillness lines. For a character with a video character reference sheet, the reference owns the voice, so the Speech line does not set it.
10. **Approve the pre-prompt check** (References, Version, Scene, Dialogue, Camera, Audio, Runtime, then "Run it?"). The runtime it quotes back is also your credit-cost preview.

`magicut` needs the same context minus the version, the dialogue script and the lipsync steps: say up front whether to use Element handles or `@imageN`, say which references are three-panel sheets, say if it is a crowd, and say if a track is attached. `happydirector` needs the story told in plain language from beginning to end, the references as screenshots, and which hand, door or side of the frame matters; it does its own pre-prompt check and picks the cameras unless you name them. `motiondojo` needs a screenshot of the motion video, the character and location references, which character takes which performer (left, center, right), and the exact transcript if anyone speaks.

A clean starting message for `shotcaller` looks like: *"Seedance 2.5. Elements: `@mira-voice` (video character reference sheet), `@loft-wide`. Plain upload: the arcade cabinet sheet as @image1. Write Shot 04 — 12 seconds, three shots with two hard cuts. Script with speaker labels, shot-list entry and Movement lines below."* — then paste them under the message. The handles here are examples; use the producer's own.

## Real-world references > AI-generated, when available

**If your subject exists in the real world, use real photos as your reference assets rather than generating new ones.** This is a high-leverage workflow pattern that saves credits, locks identity tighter, and produces sharper downstream results.

### When real-world references win

- **Real vehicles** (E39 M5, Porsche 911 SC, Jaguar XKE, etc.) — manufacturer press photos, owner photos from forums/Bring a Trailer, real auction listings
- **Real architecture** (a specific building style, an iconic interior, a historical location) — stock photography, your own photos, location scout shots
- **Real watches, jewelry, branded objects** — manufacturer product photography
- **Real fashion/wardrobe** (a specific tux cut, a particular leather jacket) — editorial shoots, brand lookbooks, your own photos
- **Real environments you've actually been to** — your own photos beat anything AI can imagine

### Why this works

- **Tighter identity lock.** AI references are interpretations; real photos are ground truth. A video model reading a real photo of an E39 M5 cockpit will preserve fine details (M-tri-color stitching, H-pattern shift gate, specific gauge cluster numerals) that are hard to prompt accurately and hard for an image AI to nail without multiple iterations.
- **Zero credits.** Real photos cost nothing. AI-generated reference plates cost credits per attempt.
- **Faster workflow.** Five minutes gathering real photos beats 20–40 minutes iterating on AI-generated plates that may still drift on key details.
- **Better fine-detail catches by `video-qa`.** The QC skill compares generated clips against locked references. Real-photo references give QC a higher-fidelity baseline to catch wrong-generation slips (e.g. the E39/E46 taillight case the source production hit).

### How to use them in the pipeline

Drop real-world reference photos into the project's `references/` folder using the same naming conventions as AI-generated plates. Keep them as **separate full-size images, one angle or detail each**, not tiled into a grid, so a later prompt can attach only the one it needs.

- **Real people (with their permission):** `castkit`'s local step "does the face already exist?" reads the photos, mirrors back a text spec, and runs the Station 0 face lock with the clearest photo attached. The face lock relights the face onto the flat gray field, so the photos' own light and background don't carry over. The result saves to `references/characters/<working-name>/face.png`, and the stations continue from there.
- **Real objects, vehicles, props:** `castkit`'s local "Object and creature sheets" section asks for real photos first. If they cover the angles the shots need, they are the reference and no sheet is generated: save them under `references/props/<prop-name>/`. The BMW M5 spot used real BMW press photos and detail shots as its car reference.
- **Real locations:** `scenecraft`'s local step "Real places first." If the photos show the angles the shots need, they are the plate (`references/environments/<location-name>/wide.png`); if not, they go in as location references for a Plate A or C.

### When AI generation IS the right choice

- **Original characters** — your specific creative person who doesn't exist in the real world. `castkit` Station 0 (text spec, then the face lock; a Soul Cinema test pass first if the producer wants cheap variations), then Station 2 for each outfit.
- **Fictional or stylized environments** — alien planets, cyberpunk corridors, near-future versions of real cities, anything in the world you're inventing for the film
- **Hero props that don't exist** — the alien creature, the bespoke prop, the imagined vehicle
- **When real photos don't match your specific creative vision** — e.g. a real M5 photographed in studio lighting, but you want it in a cinematic editorial register that no real photo captures

### One caveat — brand / IP visibility

Real photos often include readable brand marks, license plates, copyrighted designs. These will propagate into your generated clips. The skills allow brand names and logos when the producer asks for them (`magicut` accepts a brand name the producer uses; `castkit` writes requested garment text and logos exactly). For personal/test projects this is usually fine; for **public release or client work**, brand marks, logos, plates and real people's likenesses that appear in clips need clearing, or masking in post. The same caveat applies to AI-generated outputs that inherit brand marks from real-photo references — covered in the Brand / IP / naming category of `video-qa`'s QC checks.

---

## Rules carried from the skills

> **Source of truth:** the eight skill files by Joey. This list is a workspace-level summary of what they say today, worded as they word it. If a skill and this list disagree, the skill wins. When in doubt, read the `SKILL.md`.

These apply anywhere a prompt is composed in this workspace, even when the skills aren't active:

- **No character names in a prompt.** People are described by visual handles (hair, wardrobe, identity markers) and reference tags. `shotcaller` allows names only in the reference list above the code block, never in the prompt body.
- **No aspect ratio in a prompt.** Framing is described in words; the ratio is set in the tool. ChatGPT has no ratio control, so the producer asks for the shape in their own chat line above the pasted prompt, and the prompt stays as the skill wrote it.
- **Every prompt stands alone.** No references to other scenes, earlier plates, projects or worlds. (`shotcaller`'s extension prompts refer only to the attached clip they continue; `magicut` takes no continuation language at all.)
- **Age-blind.** Describe people by build, bearing, role and wardrobe, never by an age word (`castkit`, `scenecraft`, `shotcaller`, `motiondojo`). The voice design description `voicesheet` writes for ElevenLabs is not a video prompt and may name an age register.
- **No negative prompt block.** Negations live inline in the prose of their slot. One exception: `happydirector` ends every prompt with its closing block (`IF ANY OF THE BELOW HAPPENS, THE SCENE IS WRONG:`), the one negative block it allows.
- **One code block per prompt.** Pre-prompt checks are plain chat text, never in a code block. Once a prompt is approved, a tweak comes back as the full revised prompt, without a new check.
- **Reference tags follow the skill.** `shotcaller` and `magicut`: Element handles exactly as the producer gives them, never invented; `@image1…` and `@video1…` in attach order for plain uploads. `happydirector`: `@image1…` in attach order. `castkit` and `scenecraft`: no tags; references are named in prose ("the attached character reference"). `motiondojo`: `<<<image_N>>>`, and the motion video is never tagged.
- **Character references are flat.** Every `castkit` face lock, outfit image and sheet sits on a flat 18% neutral gray field with shadowless light, zero cast shadow and zero light bleed. White only when the producer asks, and it stays flat. Sheet panels are dead-on; a three-quarter turn only when asked for by name.
- **Light by direction, quality and temperature, never a fixture.** Color carries a source in frame.
- **Atmosphere is full-frame density, never fog.** No fog, mist, smoke, volumetric shafts or rays unless the producer asks (`magicut`) or something in frame emits it (`shotcaller`). `happydirector` is the exception: its VFX escalation uses smoke, fog and haze in Happy Wan prompts.
- **NO ON-SCREEN TEXT** sits high in every scene plate and video prompt, with no exception carved into it. Text that exists in the world (a sign, a garment print, a can label) is described as a physical object, with the exact words in quotes.
- **Lens in degrees first, millimeters in brackets** for video (`shotcaller`, `magicut`, `motiondojo`), from the skill's own ladder. `scenecraft` describes the lens by feel and field of view in plain words, never by make or model.
- **No music language in a video prompt.** No song titles, artists, lyrics or music descriptions. Default audio is diegetic: every sound names a surface or material in frame. Two exceptions, both in `shotcaller` (the second also in `magicut`): the producer's lyrics for a lipsync section, verbatim inside THE SINGING block; and an attached track as the only audio source.
- **Runtime fits the model.** Seedance 2.0 up to 15 s, Seedance 2.5 up to 30 s, HappyWan up to 45 s, MAGI-2 up to 30 s in whole seconds, Genjutsu exactly the motion video's length. `shotcaller` splits anything past its cap into separate prompts.
- **English only in the code block**, except dialogue in another language written verbatim (THE LANGUAGE in `shotcaller`, THE SCRIPT in `motiondojo`) and lipsync lyrics in THE SINGING.
- **No tool or platform names in a video prompt body** (`shotcaller`, `motiondojo`, `happydirector`).
- **At most four CRITICAL blocks** in a video prompt (`shotcaller`, `magicut`, `motiondojo`). `happydirector` uses named LOCKS instead.

Our own advice on top of the skills, and a `video-qa` check: brand marks, logos, plates and real people's likenesses that appear in clips need clearing or removing before public or client release.

## What lives where

```
.
├── README.md                  — public-facing repo page
├── LICENSE                    — MIT, with attribution to Joey
├── CLAUDE.md                  — this file (workspace entry doc)
├── WORKFLOW.md                — the full pipeline, step by step
├── ai-film-director/          — orchestrator skill (ours)
│   └── SKILL.md
├── story-bible-builder/       — Joey's story-bible skill
│   ├── SKILL.md
│   ├── character-interview.md
│   ├── character-section-format.md
│   └── example-bible-excerpts.md
├── castkit/                   — Joey's character image skill
│   └── SKILL.md
├── voicesheet/                — Joey's speaking character reference skill
│   └── SKILL.md
├── scenecraft/                — Joey's scene plate skill
│   └── SKILL.md
├── shotcaller/                — Joey's Seedance video skill
│   └── SKILL.md
├── happydirector/             — Joey's HappyWan video skill
│   └── SKILL.md
├── magicut/                   — Joey's MAGI-2 video skill
│   └── SKILL.md
├── motiondojo/                — Joey's Genjutsu motion transfer skill
│   └── SKILL.md
├── video-qa/                  — QC skill (ours)
│   └── SKILL.md
├── docs/
│   ├── higgsfield-ui-guide.md
│   ├── character-sheet-examples.md
│   ├── upscale-guide.md
│   ├── pricing-2026-12.md     — Higgsfield plans and HappyWan, Seedance, MAGI-2 prices, with sources and dates
│   ├── upstream-sources.md    — which version of each of Joey's skills the repo carries
│   └── images/
├── templates/                 — empty templates (copied per project)
│   ├── character-bible.md
│   ├── environment-bible.md
│   ├── prop-bible.md
│   ├── shot-list.md
│   ├── generation-log.md
│   ├── suno-music-prompt.md
│   ├── title-card-prompt.md
│   └── color-palette-preview.html
├── scripts/
│   └── new-project.sh         — scaffold a new project workspace
└── projects/                  — one folder per project (gitignored — your workspaces)
    └── <your-project>/            — scaffolded by `scripts/new-project.sh <project-name>`
        ├── README.md                     — per-project notes, stubbed by the scaffold script
        ├── story-bible.md                — created by story-bible-builder when run
        ├── character-bible-CHARACTER.md  — placeholder stub, rename per recurring character
        ├── environment-bible-LOCATION.md — placeholder stub, rename per recurring location
        ├── prop-bible.md
        ├── shot-list.md
        ├── generation-log.md
        ├── suno-music-prompt.md
        ├── title-card-prompt.md
        ├── audio/
        │   ├── track_v01.mp3
        │   └── track_v01_slice_<NN>.mp4      — whole-second track videos for lipsync
        ├── references/
        │   ├── characters/<working-name>/
        │   │   ├── face.png                  — the face lock (castkit Station 0)
        │   │   ├── base.png                  — the first outfit image, full body
        │   │   ├── look_<short-name>.png     — each further outfit image
        │   │   ├── sheet.png                 — sheet of the first outfit (castkit Station 4)
        │   │   ├── sheet_<short-name>.png    — sheet of a further outfit
        │   │   └── voice/
        │   │       ├── pangram.md            — tagged pangram + voice design description
        │   │       ├── voice_v01.mp3         — the ElevenLabs voice clip
        │   │       ├── voice-video.mp4       — the clip on a black frame, whole seconds, 720p
        │   │       └── voicesheet.mp4        — the rendered two-panel video character reference
        │   ├── environments/<location-name>/
        │   │   └── wide.png | medium.png | reverse.png
        │   ├── props/<prop-name>/
        │   │   ├── sheet.png
        │   │   └── scale.mp4                 — optional prop scale reference (voicesheet Stage 8)
        │   ├── motion/<label>.mp4            — motion transfer source videos (motiondojo)
        │   └── titles/title_card_v01.png
        ├── prompts/                          — every video prompt, `motiondojo` included: shot_<NN>_v<NN>.txt
        ├── qc-reports/
        └── clips/
            ├── shot_01_v01.mp4               — full-resolution takes, never overwritten
            └── drafts/
                └── shot_01_d01.mp4           — 480p draft passes (Seedance 2.5 on Higgsfield)
```

`projects/bmw-m5-spot/` also exists locally as a legacy example — it predates some of the conventions above (no `README.md`, `story-bible.md`, `generation-log.md`, `audio/`, `prompts/`, or `qc-reports/`, and it has an extra `environment-bible-wet-street.md`).

## Multi-project workspace convention

**Each project lives in its own subfolder under `projects/`.** This keeps multiple film projects isolated so their bibles, references, clips, and QC reports don't collide.

### Starting a new project

**Claude Code (CLI):** the orchestrator can run the scaffold script itself. Just tell it the project name when it asks.

**Manually (any environment):** run the bundled scaffold script —
```bash
./scripts/new-project.sh <project-name>
```
…where `<project-name>` is lowercase-with-hyphens (e.g. `bmw-m5-spot`, `kpop-music-video`, `perfume-brand-30s`). The script creates `projects/<project-name>/` with the standard templates copied in, a per-project README stubbed, and the project subfolders pre-created.

**On claude.ai (no shell access):** the agent can't run the script for you. Create the folder structure manually following the layout above, or run the script once on a desktop machine and sync the result via cloud storage.

### Where the orchestrator works

Once a project folder exists, the producer opens that folder (in Claude Code) or just references it conversationally (on claude.ai). All the skills' relative paths (`references/characters/<working-name>/sheet.png`, `clips/shot_NN_vNN.mp4`, etc.) work relative to the project root — rooted in `projects/<project-name>/`, not the repo root.

### Gitignore

`projects/` is **gitignored entirely** by default. Project content is personal — bibles, locked references, generated clips, QC reports — none of it gets committed to the public repo. If you ever want to share a project as an example, force-add it (`git add -f projects/<name>/...`).

### Installing the skills on claude.ai

**In Claude Code and Cowork nothing needs installing.** On claude.ai, zip each skill folder the producer needs and upload it in the skills settings (Settings → Customize → Skills → + Add, as Joey describes it in November 2026; menu names change). Each zip must contain a folder named after the skill (e.g. `ai-film-director/`) with `SKILL.md` directly inside it (`story-bible-builder/` also carries its three reference files — `character-interview.md`, `character-section-format.md`, `example-bible-excerpts.md` — include the whole folder, not just `SKILL.md`).

- **Always:** `ai-film-director/`, `castkit/`, `scenecraft/`, `shotcaller/`, `video-qa/`.
- **When the project needs them:** `story-bible-builder/` (narrative depth), `voicesheet/` (speaking characters, Seedance 2.5), `happydirector/` (HappyWan shots), `magicut/` (MAGI-2 shots), `motiondojo/` (motion transfer).
- **Switch off** `banana-pro-director` and `cinema-worldbuilder` if they were installed earlier.

By platform:

- **macOS Finder:** right-click a skill folder (e.g. `castkit/`) → Compress. Produces `castkit.zip`. Repeat for each folder needed.
- **macOS / Linux Terminal:** `cd` into this workspace and run `zip -r castkit.zip castkit/`, then repeat for each folder needed.
- **Windows File Explorer:** right-click the folder → Send to → Compressed (zipped) folder. Verify the resulting `.zip` contains the folder (not just `SKILL.md` at the root) — Windows occasionally flattens.
- **Windows PowerShell:** `Compress-Archive -Path castkit -DestinationPath castkit.zip`, and repeat for each folder needed.
- **iPad / browser-only:** use Files app's "Compress" option on each folder. If working from a synced cloud drive, ensure sync completed before zipping. If the workspace lives only in claude.ai chat scratch space, paste each `SKILL.md` (and story-bible-builder's reference files) into a desktop machine first — claude.ai's skills uploader needs a real `.zip` from your filesystem.

When starting a new project on claude.ai, say "I want to make an AI video for X" — `ai-film-director` activates and leads you through. For narrative projects, consider running `story-bible-builder` early ("build a story bible") before character builds — it locks the world and voices that everything downstream reads from. After any major batch of generations, say "QA the project" — `video-qa` audits.

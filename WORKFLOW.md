# The Pipeline

Built from Joey's breakdowns of his own productions, from *CTRL: Hunters* to his short films of late 2026. This is the order that wastes the fewest credits. Joey's own summary of it: idea, script, beat sheet, asset tagging, elements, prompts, generation, edit — the same order as real filmmaking.

This page is the overview. The skills hold the detail.

## Phase 0 — Discovery (concept lock, before any generation)

Write down, in plain language, what the film is. One paragraph. Joey's advice: use your own head first — the script is the only free part of the process. Then expand it into:

- **Who** — recurring characters, named in your notes (never in prompts). For each one, how many distinct looks or states they'll need across the film (a clean version and a beaten-up one count as two).
- **Where** — every distinct environment. Day or night. Interior or exterior. Establishing wide or anchored medium.
- **What** — hero props and creatures. Anything the camera lingers on.
- **Why** — one-sentence emotional throughline. The reason a viewer cares.
- **How long** — total target runtime. A set limit shows early whether the story is too thin or too crowded.

Drop these in `projects/<project-name>/shot-list.md` under the Concept section.

## Phase 1 — Worldbuilding skeleton

Translate the concept brief above into a counted, named index of every recurring character, location, and hero prop — this is also where the project workspace gets scaffolded (`./scripts/new-project.sh <project-name>`) if it hasn't been already.

### Step 1.0 — Story bible (optional, narrative projects)

For any project with recurring characters and a narrative through-line (not a single-shot brand spot), consider building the story bible *before* character builds. Say "build a story bible" — `story-bible-builder` interviews you one question at a time through premise, thesis, world timeline, factions, locations, world rules, and a deep pass per character (function, visual lock, backstory, present-tense psychology, and quoted **Speech / Movement / Stillness** lines ready for prompts), plus ensemble dynamics and production rules. Anything you haven't decided gets marked `[TBD]` rather than invented.

The bible saves to `projects/<project-name>/story-bible.md`. Once it exists, the video skills pull each character's Speech line into the voice and delivery of their lines, and the Movement and Stillness lines into how they act, so a character doesn't drift from shot to shot. Skip this step for single-scene or dialogue-free projects.

### Step 1.0.5 — Script and beat sheet (story-driven projects)

Joey's habit before any asset: write the script, boil it down to a logline (one sentence), then a synopsis (the whole story start to finish, briefly), then a beat sheet (a dense, bullet-like list of every key moment, with the important dialogue). In the beat sheet, answer *what is every character doing at this exact moment?* — fast or slow, restless or still — or they will stand and stare. Give the story room to breathe: time to walk somewhere, react, glance. Then go through the beat sheet and tag every asset it needs: main and background characters, the versions of each, locations, props.

## Phase 2 — Character builds (the part that breaks most projects)

For each recurring character, `castkit` runs its stations in order. It never skips ahead.

1. **Face lock (Station 0).** Describe the character, or attach photos of a real person (with their permission) or an earlier image. `castkit` mirrors back a text spec; iterate until it is right, because fixing a face in text is free. Then it writes the face lock: a chest-up image on a flat 18% gray field with no shadows, so no lighting is baked in. Run it in ChatGPT (the suggested start) or on Higgsfield (Nano Banana Pro by default; GPT-2 for the finest skin and eye detail; a Soul Cinema test pass first if you want cheap variations of a brand-new face). Save to `references/characters/<working-name>/face.png`.

2. **Additions (Station 1), only if needed.** A new hair color, a facial piercing or scar, or an expression set. Some changes need a fresh face lock; `castkit` says which.

3. **Outfits (Station 2 or 3).** `castkit` writes the outfit out in text first; approve it, then it builds the full-body image directly on the locked face. If the outfit already exists on someone else, Station 3 swaps your character into it (Joey builds outfits in Seedream 5.0 Pro, then moves them onto his character this way). Save the first to `base.png`, each further one to `look_<short-name>.png`. If a character carries a prop, build a version holding it so its size stays the same.

4. **Character sheet (Station 4).** From an approved outfit image: three panels — headless full-body front, full-body rear, tight chest-up face — every panel straight on. Save to `sheet.png` (first outfit) or `sheet_<short-name>.png`. Expect it to look stiff; it comes alive in the scene. An animated character runs the same stations and layouts, with its style lock repeated word for word.

5. **Voice lock (optional) — `voicesheet`.** For a character who speaks on screen in more than one shot, on Seedance 2.5 on Higgsfield. Claude writes a pangram tagged with emotions and a voice description; outside Claude you make the voice clip in ElevenLabs, put it on a black frame in a video editor (whole seconds, 720p), then render the two-panel reference on Higgsfield and save it as an Element. The audio steps can start early; the render needs the finished sheet. Files go in `references/characters/<working-name>/voice/`.

6. **Log each locked look in `projects/<project-name>/character-bible-<name>.md`.** One bible per character.

## Phase 3 — World builds

For each environment from Phase 0, `scenecraft` writes plates:

1. **Real places first.** If the location exists, real photos may be the plate already.
2. **Plate A — the empty environment.** No people. The master view of the space, built before any video: get the plate right and everything after looks better. Save to `references/environments/<location-name>/wide.png`.
3. **Plate C — coverage.** More angles of the same space (`medium.png`, `reverse.png`), each built against the approved master, with the light rewritten for the new vantage.
4. **Plate B or D as needed.** People placed into the scene (also a first frame for video), or an edit to an existing plate.
5. **Optional — Joey's 360-degree trick.** Feed one plate into Seedance as a 5-second clip in which a tripod camera in the middle of the room turns a full circle. Run it about three times at 480p, pick the best, screenshot the angle you like, and have `scenecraft` build plates from it. It shows you what the model thinks the whole room looks like.

For hero props, vehicles and creatures, `castkit`'s object section builds a 3-panel sheet on the same flat gray field (real photos first, if the object exists). Log environments in `environment-bible-<location>.md` and props in `prop-bible.md`.

**Tag your assets.** On Higgsfield, make each approved image an Element and give every name the same project prefix so they stay together. Screenshot the Elements and show them to Claude with what each one is.

## Phase 4 — Shot list (story flow lock)

Before generating a single video shot:

1. **Map the film beat by beat in `projects/<project-name>/shot-list.md`.** Every cut. Every transition. Every payoff.
2. **For each shot, write down what the viewer sees and what they hear.** If a character looks off-frame, what's she looking at? The next shot has to deliver it.
3. **Give each shot its video skill and model.** `shotcaller` (Seedance 2.0 or 2.5) is the default, and takes all dialogue, lipsync, extensions and characters with a voice reference. `happydirector` (HappyWan) suits big visual-effects shots: action, monsters, big camera moves, trailers and music videos, up to 45 s. Joey's split (December 2026): HappyWan for the big shots; Seedance 2.5 for dialogue and any scene with two or more people talking; MAGI-2 for cheap B-roll. `magicut` (MAGI-2) suits B-roll, establishing shots, crowds and environments when you want the cheaper, slower model. `motiondojo` (Genjutsu) is for a shot whose movement or camera path comes from a reference video.
4. **Set the runtime in whole seconds, within the model's limit** (Seedance 2.0: 15 s; Seedance 2.5 and MAGI-2: 30 s; HappyWan: 45 s; Genjutsu: the motion video's length), and the number of hard cuts inside it. Don't cram too much dialogue into one clip; it comes out rushed.
5. **Mark which characters and which look** appear in each shot, and the references to attach. Paste the script for dialogue shots and the lyrics for lipsync sections.
6. **Plan the cuts.** Between consecutive shots of the same subject, move the camera at least 30 degrees and change the lens. Put transitions inside an action so the edit can cut on it.

This phase is what separates a film from "the sickest poster of all time." Shots that don't follow from the shot before are wasted.

## Phase 5 — Seedance generation

For each shot in the shot list (HappyWan, MAGI-2 and Genjutsu shots run here too):

1. **Hand the shot to its video skill with the context loaded** — version, references, the shot-list entry, script or lyrics, story-bible lines (see the pre-flight list in `CLAUDE.md`). Reference tags are Element handles you give, or `@image1`, `@image2`… in attach order; Claude never invents a handle. Approve the pre-prompt check.
2. **Paste the prompt into Higgsfield and attach the references in the numbered order the skill gives.** Set the aspect ratio in the tool.
3. **Draft first where you can.** Seedance 2.5 on Higgsfield can generate at 480p; check framing, action and dialogue, then regenerate the same shot at full resolution. Joey describes the full pass as a new generation that keeps what the draft had, not an upscale. Save drafts to `clips/drafts/shot_<NN>_d<NN>.mp4` and full takes to `clips/shot_<NN>_v<NN>.mp4`, never overwriting. MAGI-2 has no draft and takes longer per generation, so get the prompt right before you run it.
4. **Extend rather than restart.** To carry a shot on, or pick up exactly where a clip ended, ask `shotcaller` to "extend this clip" and use Extend on Higgsfield. It keeps people where they were far better than a fresh prompt. Joey sometimes sees a slight contrast shift at the join, fixed with one slider in post.
5. **Log every attempt** in `projects/<project-name>/generation-log.md` with the prompt, references used, and the result filename.
6. **If it misses, rewrite instead of re-rolling.** Tell Claude how you would film it — where the camera stands, where the character starts and ends — rather than piling up "don't do this". A prompt that fails usually needs fewer words, not more. Tweaks to an approved prompt come back as the full revised prompt without a new check.

A failed generation is a take: keep the good seconds and cut them together in the edit.

## Phase 6 — Music (Suno) and title card

1. **Music via Suno.** Use your project's copy of the suno-music-prompt template for a style prompt and a lyric sheet. Save the song to `audio/track_v01.mp3`.
2. **Lipsync sections.** For each section a character sings, cut the track to exactly that section, a whole number of seconds, put it on a black frame and export it as a video. Save to `audio/track_v01_slice_<NN>.mp4`. `shotcaller` takes it as `@video1` with the lyrics for that section, as the only audio source.
3. **Title card via `scenecraft`.** Fill in your project's copy of the title-card-prompt template; `scenecraft` writes the still. To make it move, `shotcaller` animates it with the still attached.

## Phase 7 — Post

1. **QC with `video-qa`** — drift, continuity and prompt rules, against the locked references.
2. **Strip unwanted music.** Seedance 2.5 can add background music, especially under shots without dialogue, and no prompt reliably removes it. Joey splits the clip into stems in Moises, drops the music stem, keeps dialogue and effects, and rebuilds room tone and sound design over it.
3. **Edit the assembly.** A real NLE (Premiere Pro, or DaVinci Resolve for free). AI generations are clips, not the cut. Cut on action, and avoid cutting between two near-identical angles of the same subject (the 30-degree rule).
4. **Layer music + dialogue + diegetic sound effects.** Keep the generated sound that works, mute what doesn't, layer the Suno track on top.
5. **Color and finish.** Most clips are already graded; balance the assembly and match contrast across extended clips. Upscaling is optional: Joey renders at 1080p and enlarges in the edit (see `docs/upscale-guide.md`).

## Credit discipline

Joey's ways to spend less, from his 2026 videos:

- **Prep before you generate.** Script, beat sheet and assets first; it saves credits once you reach generation.
- **Draft at 480p, then regenerate** the shots that work. He says it saved thousands of credits on one short.
- **Use MAGI-2 for B-roll.** About a sixth of the Seedance 2.5 price per second as of November 2026.
- **Use HappyWan for the big effects shots.** 6.75 credits a second at 1080p against about 16 for Seedance 2.5 (Joey, 2026-12-10); Higgsfield lists 1.75, 3.5 and 6.75 at 480p, 720p and 1080p (checked 2026-12-07). Test one shot at 720p before a full 45 seconds. It renders at 24 fps; use FPS Boost or Topaz frame interpolation if the motion is choppy. Not for dialogue between two or more people. See `docs/pricing-2026-12.md`.
- **Lock each speaking voice once.** He says a voice reference cut his dialogue generations by more than half.
- **Don't treat generation like a slot machine.** If a prompt isn't working, stop, rewrite, come back to it.

Every generation should answer: *which shot in the shot list is this for, and which look from the character bible.* If you can't answer both, stop and lock that first.

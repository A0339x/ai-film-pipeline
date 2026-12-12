# AI Film Pipeline — guided skill set for high-end AI video production in Higgsfield

<p align="center">
  <a href="https://youtu.be/iwuKQpLiE6c?t=343"><img src="docs/images/hero-swing-and-a-miss.gif" width="800" alt="A four-second shot from the short film Swing and a Miss: a close-up from below of a woman with long silver-blonde hair, her head tilting back with her eyes closed as her hair lifts, against a soft blue background"></a>
</p>

<p align="center"><em>One shot from <strong>Swing and a Miss</strong>, a short film by Joey and his team, made with his Claude skills and Seedance 2.5 on Higgsfield. This repo carries those skills. <a href="https://youtu.be/iwuKQpLiE6c?t=343">Watch the film from this shot</a>.</em></p>

<p align="center">
  <img src="docs/images/ctrl-performance.jpg" width="800" alt="CTRL — on-stage performance close-up, mic and IEM, generated in Higgsfield">
</p>

<p align="center">
  <img src="docs/images/ctrl-portrait.jpg" width="600" alt="CTRL — tight subject portrait, ponytail and blunt bangs, black ribbed crop">
</p>

<p align="center">
  <img src="docs/images/ctrl-arcade.jpg" width="800" alt="CTRL — BTS arcade scene in the loft, two members at the cabinet with toy light guns, third member visible on the couch">
</p>

<p align="center"><em>Eight of the ten skills in this repo are Joey's own. He is the director behind <strong>CTRL</strong>, an AI-generated K-Pop group. On-stage performance frames, tight subject portraits, behind-the-scenes life in the loft — every shot AI-built. <a href="https://youtu.be/kIxZJL4snE0">Watch CTRL's new music video "OUR TURN" on YouTube</a> · directed by Joey (<a href="https://www.instagram.com/joeysnoisygroup/">@joeysnoisygroup</a>), NYC. If you follow him, mention that a0339x sent you.</em></p>

<p align="center">
  <img src="docs/images/hero-m5-spot.jpg" alt="BMW M5 spot — built end-to-end with this pipeline" width="540">
</p>

<p align="center"><em>A 30-second BMW E39 M5 black-tie commercial — every shot built with this pipeline. Real-photo references → ChatGPT character sheets → Seedance shots. Roughly one weekend, around $10 in generation credits.</em></p>

---

## Starting guide — read this first

**This is the only section you need to read to start using the project.** GitHub is built for developers, and it shows — the file listings, the green buttons, the talk of clones and pull requests. **You can ignore all of it.** The only piece of information you actually need is the link to this page:

```
https://github.com/A0339x/ai-film-pipeline
```

Open the **Claude desktop app** in **Cowork mode** (or run `claude` in your terminal if you're already comfortable there), start a new task, and paste a message like:

> *Hey, I want to use this https://github.com/A0339x/ai-film-pipeline to help me create a promotional BMW commercial featuring the new BMW M5 2026. Please download this repo, check out the CLAUDE.md file, get up to speed, and lead me through the creation of my commercial!*

Swap "promotional BMW commercial featuring the new BMW M5 2026" for whatever you actually want to make — a music video, a short film, a brand spot, a perfume teaser, anything. The orchestrator clones the repo, reads `CLAUDE.md`, follows the workflow, and starts asking you the right questions one at a time.

<p align="center">
  <img src="docs/images/use-it-example.png" alt="A Claude desktop Cowork session — agent has cloned the repo, read CLAUDE.md, mapped the full phase plan in the progress sidebar, and is asking the first orchestrator question (Higgsfield experience level) as a multi-choice picker" width="900">
</p>

<p align="center"><em>That's the whole onboarding. Drop the link, ask Claude to download the repo and read <code>CLAUDE.md</code>, describe your project — and watch the agent map every phase (right sidebar), then start asking the right questions one at a time. The whole pipeline runs from there.</em></p>

The rest of this README (install paths, skill anatomy, platform recommendations, file conventions) is the full reference — useful once you're deep in a project, but skippable for your first run.

---

---

End-to-end skill set for making cinema-grade AI videos in Higgsfield without burning credits on shots that drift. Ten skills work together. Eight are by Joey: seven write the image and video prompts, and one interviews you to lock your story world and characters into a canon document. Two are ours: an orchestrator that leads you through the whole project, and a quality-control (QC) supervisor that catches drift before it ships. Runs in **Claude Code (recommended — easiest install)** or **claude.ai (web/desktop app)**.

Built on the free skills of **Joey** (the creator of the AI-built K-Pop short film [*CTRL: Hunters*](https://youtu.be/sVib0X-PvsY)), with a guided orchestrator and a QC layer added to walk first-time users through the workflow.

---

## Scope — what this is and what it isn't

**This is the pre-production and asset-generation pipeline.** It gets you everything you need to assemble a finished film: locked character sheets, environment plates, hero prop sheets, video clips (from Seedance, HappyWan, MAGI-2 or Genjutsu), an original Suno music track, a title card, and a full shot list and generation log to organize it all.

**This is NOT a video editor.** The skills don't cut, color, conform, master, or assemble. Once you have your clips, music, and title card, you take them into a real NLE (DaVinci Resolve, Premiere, Final Cut, etc.) and edit the film yourself. The pipeline ends at "you have all the parts" — the assembly is on you.

Think of it as the difference between a production crew and a post-production editor: this skill set is the crew that shoots and delivers the dailies. The cut is still your job.

## What this gives you

A complete operating system for the *creation* side of AI video projects in Higgsfield:

- **Character consistency across hundreds of generations.** Lock a character once, reuse it in every shot. `castkit` builds each character in a fixed order: a face lock (a chest-up reference image of the face), then each outfit on that face, then a 3-panel character sheet (headless full-body front, full-body rear, tight chest-up face, every panel straight on). Every reference image sits on a flat 18% gray background with no shadows, so no lighting gets baked in and carried into later shots.
- **Voice consistency across an entire cast.** `story-bible-builder` interviews you into a per-character canon with prompt-ready Speech, Movement and Stillness lines, so the video prompts describe each character the same way every time. For a character who speaks in several shots, `voicesheet` goes further: it builds a short video reference that locks the face, outfit and the actual voice (made in ElevenLabs), for Seedance 2.5 on Higgsfield.
- **Cinema-grade camera grammar.** The video skills write every prompt on a fixed order of sections (16 in `shotcaller`, 15 in `magicut`; `happydirector` has its own set, closing on a list of what would make the scene wrong): who is where, what each person does second by second, the lens in degrees of field of view, how the camera moves, how light and air behave, what is heard, and what must not drift. Prompts come out looking like they were shot, not rendered.
- **Credit savings by design.** Pitfall flags fire before you generate shots that won't earn: Character not locked, Runtime overshoot, Music language in video prompt, Wrong skill for the shot. The workflow also builds in Joey's money-saving habits: a cheap 480p draft before the full-resolution take where the model offers one, and the lower-cost MAGI-2 model for B-roll. HappyWan, at 6.75 credits a second at 1080p against about 16 for Seedance 2.5 (Joey, 2026-12-10), is the cheaper way to get a long, effects-heavy shot.
- **Guided pipeline for first-timers, lean iterative loop for pros.** The orchestrator and the QC skill each have two operating modes, switchable mid-project. Newbies get walked through eight structured phases (0–7). Pros run a five-step iterative loop with just-in-time builds.
- **QC before ship.** A dedicated skill audits the project against locked bibles — eight scored categories in guided mode, three lean checks (drift screening, continuity audit, prompt rule scan) in pro mode. Pause-with-evidence, prescribed fix path, hand back to the right skill to regenerate.
- **Multi-frame drift detection.** QC uses `ffmpeg` to extract frames at 1 fps from every generated clip, then compares each frame against the locked references. Catches within-clip drift that single-thumbnail audit misses — wrong-generation prop slips (e.g. an E39 M5 with E46 taillights), identity wobble across a long take, animation artifacts at specific moments, hand-through-wheel clipping, etc. Cross-platform install paths documented; graceful fallback paths for users who can't install ffmpeg.
- **Multi-project workspace.** One repo, many films. Each project lives in its own `projects/<project-name>/` folder with isolated bibles, references, clips, and QC reports. A single `scripts/new-project.sh` command scaffolds a fresh project workspace from the bundled templates. Projects don't collide; you can be running a music video, a brand spot, and a short film concurrently without their assets stepping on each other.
- **Real-world references over AI-generated, when available.** If your subject exists in the real world — a specific car, a specific watch, a specific architectural style, a real location — **use real photos as your reference assets rather than generating new ones**. A handful of real photographs of an E39 M5 cockpit locks identity tighter than any AI-generated cockpit plate, costs zero credits, takes 5 minutes to gather, and gives you fine detail (M-tri-color stitching, H-pattern shift gate, gauge cluster numerals) that's hard to prompt accurately. The pipeline treats real-world reference photos as first-class anchors — keep them as separate full-size images and drop them into `references/` exactly as you would an AI-generated plate.

What you get out at the end: a folder of locked references, a folder of generated clips, a music track, a title card image, and the bibles + shot list + generation log that document how the project was built. You bring that bundle into your NLE of choice and cut the film.

---

## The ten skills

Listed in the order a project meets them. A prompt is the text you paste into an image or video tool.

| Skill | By | Role | What it does |
|---|---|---|---|
| **`ai-film-director`** | ours | Pipeline orchestrator | Leads you from a one-line idea through every phase of the project. Calls the other skills at the right moments, pauses while you generate on Higgsfield, tells you where to save each file, and warns before you spend credits on shots that aren't ready. Two modes: guided (phases 0–7) or pro (five-step loop). |
| **`story-bible-builder`** | Joey | Story canon | Interviews you about your world and assembles one dense canon document: premise, thesis, timeline, factions, locations, world rules, relationships, production rules, and a deep section per character with quoted Speech, Movement and Stillness lines ready to paste into prompts. Saves to `projects/<name>/story-bible.md`. Optional; most useful for a story with a recurring cast. |
| **`castkit`** | Joey | Character images | Five stations, run in order: face lock, additions (hair, piercings, tattoos, scars, expression sets), outfit build (after you approve a written outfit proposal), outfit replacement (puts your character into an outfit that exists on someone else), and character sheet (3 panels by default, all straight on; 6 panels on request). Photoreal or animated, always on a flat 18% gray field. In this repo it also builds sheets for hero props, vehicles and creatures. |
| **`voicesheet`** | Joey | Speaking character reference | Walks you from nothing to a video character reference: a pangram (a short text that uses every sound of the language) tagged with emotions, a voice clip made in ElevenLabs, the clip on a black video frame, then a two-panel Seedance 2.5 prompt written with `shotcaller`. Saved as an Element on Higgsfield, the clip locks the character's look, voice and way of speaking in later shots. Optional. |
| **`scenecraft`** | Joey | Scene plates | Writes "plates" (still images of a location) for Nano Banana Pro, Seedream 5.0 Pro or any other image model. Four types: A, an empty environment (the default); B, people placed in a scene, which can also serve as a video's first frame; C, a coverage set of several angles that agree on geometry and light; D, an edit to an existing plate. In this repo it also writes the title card still. |
| **`shotcaller`** | Joey | Seedance video prompts | The default video skill. Writes Seedance 2.0 and 2.5 prompts on a fixed 16-section structure. Handles action, performance, product shots, dialogue (every line word for word, assigned to the right speaker), lipsync to an attached track, and extensions of an existing clip. Asks the Seedance version first, because it sets the limits. |
| **`happydirector`** | Joey | HappyWan video prompts | Writes prompts for HappyWan on Higgsfield, which makes up to 45 seconds with sound in one generation. Works like a director: it picks where the camera stands, keeps each room the same room from shot to shot, pushes every effect you ask for, researches a named style before writing, and ends every prompt with a list of what would make the scene wrong. Send it a bad render and it reviews it frame by frame. Joey uses it for fight scenes, monsters, trailers, music videos and anything blockbuster. Optional. |
| **`magicut`** | Joey | MAGI-2 video prompts | Writes prompts for MAGI-2, a lower-cost, slower video model on Higgsfield, on a fixed 15-section structure: a plain synopsis at the top, one clear action per shot, a new lens, height and angle at every cut. Joey uses it for B-roll, establishing shots, crowds and environments. Optional. |
| **`motiondojo`** | Joey | Motion transfer prompts | Writes prompts for Genjutsu on Higgsfield, which copies the movement or the camera path of a reference video onto your own characters in your own world. Three forms: body copy, camera copy, or body copy with a new camera. The clip may come back with no sound. Optional. |
| **`video-qa`** | ours | QC supervisor | Audits the project against the locked character, environment and prop bibles. Uses `ffmpeg` for **multi-frame extraction at 1 fps per clip** so drift within a single shot gets caught: wrong-generation prop slips, identity wobble, animation artifacts at specific moments, hand-through-object clipping. Pauses with evidence (specific frame numbers), prescribes fixes, hands back to the right skill to regenerate. Two modes: guided (eight scored categories, Ship/Hold/Block verdict) or pro (drift screening, continuity audit, prompt rule scan; no score). Graceful fallback if ffmpeg can't be installed. |

---

## Install

Two install paths. Pick whichever matches how you already work with Claude.

### Path A — Claude desktop app, Cowork mode (recommended for first-time producers)

If you're using the Claude desktop app, run this in **Cowork mode** — it's the right fit for AI film production specifically. Three reasons:

1. **The Cowork Progress sidebar mirrors the pipeline's eight tracked phases (0–7).** Discovery → Worldbuilding → Character builds → World builds → Shot list → Generation → Music/Title → Post. Each phase shows up as a tracked step on the right-hand side as the orchestrator works through it. You always know where you are.
2. **AI film production is async-heavy.** You step away to generate in Higgsfield, edit in your NLE, run Suno, come back the next day to look at locked clips. Cowork tasks persist across that — the plan stays visible, you can queue messages while the agent works, and resuming is one click.
3. **The interactive question UI is cleaner.** The orchestrator asks a lot of structured questions (mode pick, runtime, which video skill each shot uses, recurring characters yes/no). Cowork renders these as multi-choice pickers — click instead of type.

**To use it:**

- Open the Claude desktop app and switch to the **Cowork** tab (top of the left sidebar, between Chat and Code).
- Optionally create a Project (e.g. `Video Creation`) so each film you make has its own folder + chat history.
- Start a new task and paste the prompt template from the onboarding section above (the *"Hey, I want to use this https://github.com/A0339x/ai-film-pipeline ..."* one).
- The orchestrator clones the repo, reads `CLAUDE.md`, lays out the phase plan in the Progress sidebar, and starts asking the right questions one at a time.

### Path A.2 — Claude Code in the terminal (for developers / terminal-comfortable producers)

If you live in the terminal and prefer Claude Code's CLI experience, this works too. Same skills, same workflow — just a different surface.

```bash
git clone https://github.com/A0339x/ai-film-pipeline.git
cd ai-film-pipeline
claude
```

Then in the session, describe what you want to make. Claude Code reads `CLAUDE.md` automatically, finds the ten `SKILL.md` files in their per-skill folders at the repo root, and follows the right one as its operating instructions when the matching trigger fires. Nothing needs installing; the same is true in Cowork.

Bonus: the scaffold script runs natively, `ffmpeg` (needed for QC multi-frame extraction) auto-installs in-session, and bibles/references/clips/QC reports all live in the same workspace the agent operates on with no copy-paste.

**When to pick Code mode over Cowork mode:** if you're also extending the skills themselves (editing `SKILL.md` files, debugging the orchestrator's logic, bringing in a newer version of one of Joey's skills). For *using* the pipeline to make a film, Cowork wins.

### Path B — claude.ai (web app / desktop app)

If you'd rather work in [claude.ai](https://claude.ai) (web or desktop), upload the skills you need as `.zip` files. Each zip must contain a folder named after the skill (e.g. `ai-film-director/`) with `SKILL.md` directly inside it (`story-bible-builder/` also carries three reference files — zip the whole folder, not just `SKILL.md`).

**Which skills to upload:**

| Upload | Skills |
|---|---|
| Always | `ai-film-director`, `castkit`, `scenecraft`, `shotcaller`, `video-qa` |
| When the project needs it | `story-bible-builder` (a story with a recurring cast), `voicesheet` (characters who speak in several shots, on Seedance 2.5), `happydirector` (HappyWan shots), `magicut` (MAGI-2 shots), `motiondojo` (motion transfer with Genjutsu) |

**If you installed this repo's skills before:** switch off `banana-pro-director` and `cinema-worldbuilder`. They are the older versions of `castkit` + `scenecraft` and `shotcaller`. Left on, they answer the same requests and Claude may load the old one. Switching a skill off is a single toggle in the skills list; nothing is deleted.

#### Zip each folder by platform

| Platform | Command / action |
|---|---|
| macOS Finder | Right-click each folder you need → **Compress**. Produces `<skill>.zip`. |
| macOS / Linux Terminal | `zip -r ai-film-director.zip ai-film-director/` (repeat for each folder you need, e.g. `zip -r story-bible-builder.zip story-bible-builder/`) |
| Windows File Explorer | Right-click → **Send to** → **Compressed (zipped) folder**. Verify the zip contains the folder (not just `SKILL.md` flattened). |
| Windows PowerShell | `Compress-Archive -Path ai-film-director -DestinationPath ai-film-director.zip` (repeat for each folder you need) |
| iPad / browser-only | Use the Files app's **Compress** option on each folder. Upload via claude.ai on a desktop browser. |

#### Upload to claude.ai

1. Open [claude.ai](https://claude.ai) in a browser or the desktop app.
2. Open **Settings**, find **Customize**, then the **Skills** tab. (These are the menu names Joey gives on his skills page in November 2026; they change from time to time.)
3. Use **+ Add** and upload each `.zip` file whole. Do not extract it first.
4. Skills auto-activate based on conversation context — no manual invocation needed.

Without the five required skills installed, handoffs degrade silently to generic Claude prompt-writing.

**Trade-offs vs Claude Code:** you'll attach reference images to chats manually (vs filesystem-native in Claude Code), you'll need to run the scaffold script on a separate desktop machine if you want it (or create project folders by hand), and you'll need to install `ffmpeg` yourself before invoking `video-qa` (Claude Code can do this in-session for you).

---

## Use

In a new Claude Code session (or claude.ai chat), say what you want to make:

> *"I want to make an AI music video"*
> *"Help me build a short film concept"*
> *"Make me a brand spot for [thing]"*

`ai-film-director` activates and asks two opening questions:

1. **Are the other skills available?** (In Claude Code: yes, they're sibling folders in the repo — confirm and move on. On claude.ai: are the required zips installed? If not, install them first — handoffs need them.)
2. **Pro mode or guided mode?** Guided walks you through phases 0–7 with structured gates — the right pick if it's your first time through **this pipeline** (even if you've used Higgsfield before, the workflow itself is what guided teaches). Pro runs a five-step iterative loop for producers who've already shipped a project through this pipeline and want the gates as safety rails instead of teaching.

From there, the orchestrator leads. It will:

- Help you develop characters (or lock the ones you already have from reference images)
- Build environment plates and prop sheets as shots call for them
- Map your shot list beat-by-beat
- Give each shot its video skill (`shotcaller` for Seedance by default, `happydirector` for HappyWan, `magicut` for MAGI-2, `motiondojo` for motion transfer) and call it with the right context loaded
- Pause for you to generate on Higgsfield with explicit "save to this path, return when locked" handoffs
- Warn before you torch credits on shots that aren't yet earnable

After generating a batch (or before final assembly), invoke `video-qa` to audit drift, continuity, and prompt-rule violations.

The workspace `templates/` folder gives you starting templates for character bibles, shot lists, generation logs, Suno music prompts, and title card briefs.

### Starting a new project

Each project lives in its own folder under `projects/`. The bundled scaffold script creates the structure:

```bash
./scripts/new-project.sh bmw-m5-spot
```

Replace `bmw-m5-spot` with whatever lowercase-with-hyphens working name fits your project (e.g. `kpop-music-video`, `perfume-brand-30s`, `coffee-roastery-doc`). The script:

- Creates `projects/<project-name>/` with the standard subfolder layout (`references/`, `clips/`, `audio/`, `prompts/`, `qc-reports/`; the full layout is under [File structure](#file-structure))
- Copies the empty templates from `templates/` (bibles, shot list, generation log, Suno prompt, title card brief)
- Stubs a per-project `README.md` with folder map + start-here notes

The orchestrator can also run the script for you in Claude Code — it'll ask for the project name at the start of Phase 1 and handle the scaffold automatically. On claude.ai (no shell access), run the script once on a desktop machine or create the folders manually following the layout.

**The `projects/` folder is gitignored** so each producer's work stays private. If you want to share a project as an example, force-add it (`git add -f`).

Multiple projects can coexist in one repo without colliding — switch between them by `cd`-ing into the project folder or telling the orchestrator which project you're working on.

---

## Where to generate video — Seedance, HappyWan, MAGI-2 and Genjutsu

The skills run inside Claude. The videos themselves are made on a separate platform, where you paste the prompt a skill wrote and attach your reference images. This repo documents one platform for video: **Higgsfield**. The video skills write for five models. These are their limits as the skills state them:

| Model | Skill | Longest clip | References per generation | Worth knowing |
|---|---|---|---|---|
| Seedance 2.0 | `shotcaller` | 15 seconds | 9 images | |
| Seedance 2.5 | `shotcaller` | 30 seconds | 50 images | On Higgsfield it has a draft option: a 480p pass to check framing, action and dialogue, then the same shot made again at full resolution. It can also add background music that no prompt removes; the fix is in post (see [WORKFLOW.md](WORKFLOW.md), Phase 7). |
| HappyWan | `happydirector` | 45 seconds, up to 1080p | 50 images, 10 videos, 10 audio clips (70 in all) | The most effects and camera work per credit: 1.75, 3.5 and 6.75 credits a second at 480p, 720p and 1080p (Higgsfield, checked 2026-12-07), against about 16 for Seedance 2.5 at 1080p. Makes sound, but Joey finds dialogue between two or more characters better in Seedance 2.5. 24 fps only: use Higgsfield's FPS Boost or frame interpolation in Topaz. See [docs/pricing-2026-12.md](docs/pricing-2026-12.md). |
| MAGI-2 | `magicut` | 30 seconds, 1080p | 10 images, 5 videos, 5 audio clips | About a sixth of the credit cost of Seedance 2.5, and slower to come back. No 480p draft. |
| Genjutsu | `motiondojo` | the length of your motion video | your character and location images, plus the motion video | Copies the movement or the camera path of a reference video. The clip may come back with no sound. |

### What the pipeline uses on Higgsfield

Joey works here, and this is where he shows each of these: Elements (saved references you tag by name in a prompt), Cinema Studio (projects and folders), Seedance 2.5 with drafts, Extend (continue a clip forward or backward) and Edit (change part of an existing video), HappyWan, MAGI-2, and Genjutsu. In November 2026 he put Seedance 2.5 at about 16 credits a second at 1080p and MAGI-2 at 2.5 credits a second; on 2026-12-10 he put HappyWan at 6.75. Plans and promotions change, so your account page shows what you pay. The CTRL production at the top of this README was made on Higgsfield. Higgsfield sponsors many of Joey's videos, and he says so in them. See [docs/higgsfield-ui-guide.md](docs/higgsfield-ui-guide.md).

Joey says the prompts his skills write hold on other aggregators if the format is kept (title, references, runtime, prompt in a code block). This repo documents Higgsfield.

### Ways to spend less

- **Draft at 480p first** (Seedance 2.5). Check framing, action and dialogue, then make the same shot again at full resolution.
- **Send B-roll, establishing shots, crowds and environments to MAGI-2** through `magicut`.
- **Send the big effects shots to HappyWan** through `happydirector`: fights, monsters, trailers, music videos. Joey's cost chapter: a full 45-second scene is about 300 credits, and 30 seconds of Seedance 2.5 is about 480.
- **Do the image work in ChatGPT.** The image skills say how.
- **Generate at 720p and upscale** when the budget is tight. See [docs/upscale-guide.md](docs/upscale-guide.md).

---

## Source attribution

Eight of the ten skills are by **Joey** (YouTube [@noisygroup](https://www.youtube.com/@noisygroup); his studio is NOISY GROUP), the creator of the AI-built K-pop short *CTRL: Hunters*. They are `story-bible-builder`, `castkit`, `scenecraft`, `shotcaller`, `voicesheet`, `motiondojo`, `magicut` and `happydirector`. He publishes them free on his skills page, [tinyurl.com/joey-skills](https://tinyurl.com/joey-skills), and teaches them on his channel. His terms, from his video descriptions:

> *"The skills are free and always will be. No course, no upsell, no Patreon. Take them, tweak them, make them yours."*

Joey renamed his earlier skills: Banana Pro Director became `castkit` (characters) and `scenecraft` (scene plates), and Cinema Worldbuilder became `shotcaller`. This repo carries his files word for word. Our own additions sit between marker comments so they are easy to tell apart. [docs/upstream-sources.md](docs/upstream-sources.md) records which version of each skill the repo carries and how to bring in a newer one.

The two added skills (`ai-film-director` and `video-qa`) and the workspace templates are derivative work built on top of Joey's pipeline, designed to walk first-time users through it without re-deriving the patterns from scratch.

**To learn the method from Joey himself,** start with [How We Make AI Videos In A Day](https://www.youtube.com/watch?v=LOUEH3DzLro) (October 2026), which runs the story bible, `castkit`, `scenecraft` and `shotcaller` in order, and [Expert's Only Guide to Cinematic AI Video Making](https://www.youtube.com/watch?v=8g3Z1geC8BU) (October 2026), a full short film from script to edit. His tutorials on `voicesheet`, `motiondojo`, `magicut`, `happydirector` and draft mode are listed in [docs/upstream-sources.md](docs/upstream-sources.md).

---

## File structure

```
.
├── README.md                  — this file
├── LICENSE                    — MIT
├── CLAUDE.md                  — workspace entry doc for Claude
├── WORKFLOW.md                — the full pipeline narrative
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
├── docs/                      — Higgsfield guide, sheet examples, upscale guide, upstream record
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
└── projects/                  — one folder per project (gitignored)
    └── <project-name>/        — your workspace per film
        ├── README.md
        ├── story-bible.md         — optional, built with story-bible-builder
        ├── character-bible-*.md
        ├── environment-bible-*.md
        ├── prop-bible.md
        ├── shot-list.md
        ├── generation-log.md
        ├── suno-music-prompt.md
        ├── title-card-prompt.md
        ├── audio/                 — track_v01.mp3, plus track_v01_slice_NN.mp4 for lipsync
        ├── references/
        │   ├── characters/<working-name>/
        │   │   ├── face.png, base.png, look_*.png, sheet.png, sheet_*.png
        │   │   └── voice/         — pangram.md, voice_v01.mp3, voice-video.mp4, voicesheet.mp4
        │   ├── environments/<location-name>/   — wide.png, medium.png, reverse.png
        │   ├── props/<prop-name>/              — sheet.png, scale.mp4 (optional)
        │   ├── motion/            — motion transfer source videos
        │   └── titles/            — title_card_v01.png
        ├── prompts/               — every video prompt, `motiondojo` included: shot_<NN>_v<NN>.txt
        ├── qc-reports/
        └── clips/                 — full-resolution takes
            └── drafts/            — 480p draft passes
```

---

## License

MIT. See [LICENSE](LICENSE). The eight skills by Joey (`story-bible-builder`, `castkit`, `scenecraft`, `shotcaller`, `voicesheet`, `motiondojo`, `magicut`, `happydirector`) are his original work, included here under his own terms: free, to take, tweak and make your own. The added orchestrator and QC layer plus templates are derivative work licensed under the same terms.

---

## Production stack reference

For the curious: the tools Joey names in his videos as of November 2026, and where this repo suggests starting.

| Stage | Joey's tool | Notes |
|---|---|---|
| Prompt writing | Claude, with the skills | |
| Faces and character sheets | Nano Banana Pro | Soul Cinema for cheap variations of a brand-new face. This repo suggests ChatGPT as the place to start image work. |
| Outfits and scene plates | Seedream 5.0 Pro | He moves a Seedream outfit onto his character with `castkit`'s outfit replacement. |
| Video | Seedance 2.5 on Higgsfield | 480p draft first, then the full-resolution pass. |
| Big VFX and action video | HappyWan on Higgsfield | Fights, monsters, trailers, music videos; up to 45 s, 24 fps. |
| Lower-cost video | MAGI-2 on Higgsfield | B-roll, establishing shots, crowds, environments. |
| Motion transfer | Genjutsu on Higgsfield | |
| Voices | ElevenLabs (Eleven v4) | Through `voicesheet`. |
| Music | Suno | |
| Stem separation | Moises | Removes unwanted background music from a clip. |
| Upscale | Usually none | Since October 2026 he renders at 1080p and enlarges in the edit. For a lower budget he suggests 720p and an upscaler; in August 2026 he named Topaz Video. See [docs/upscale-guide.md](docs/upscale-guide.md). |
| Edit / assembly | Premiere Pro, or DaVinci Resolve (free) | |

If Higgsfield ships UI changes or new model variants, the skills are written to flex around them as long as the underlying model behavior is intact.

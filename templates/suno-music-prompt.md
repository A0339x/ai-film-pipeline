# Suno Music Prompt

`shotcaller` and `magicut` keep music out of video prompts: no song titles, no artist references, no lyrics, no music descriptions, and audio in the prompt is diegetic by default. There are two exceptions. An attached track can be the only audio source (both skills), and `shotcaller` writes the lyrics for a lipsync section word for word inside its singing section. The score is built separately in Suno and layered in post. This template is for that separate step.

## Workflow

1. Fill in the style prompt (the production / instrumentation brief).
2. Write the lyric sheet.
3. Paste both into Suno → generate 2 variations.
4. Pick the better one. Save filename + style prompt + lyric in `generation-log.md`.
5. To sync vocals to character lip movement (music-video shots only), cut the chosen track into sections, one per shot, and hand each to `shotcaller` as a video:
   - Each section is a whole number of seconds. A cut never falls inside a sung word.
   - It goes in as a **video**, never as an audio file. Put the section over a solid black frame in any video editor and export it as video (720p MP4 is fine). Joey pulls the vocal stem first (he uses Moises) so only the singing is in it.
   - Save it as `audio/track_v01_slice_<NN>.mp4`. The full song stays at `audio/track_v01.mp3`.
   - Attach it as a video reference: `@video1`, unless you saved it as an Element with its own handle.
   - Give `shotcaller` the section's length in seconds and the lyrics for exactly that section. The shot's runtime matches the length. `shotcaller` writes the lyrics into the prompt and names the mouth shape on each word (its Lipsync Protocol). `ai-film-director` handles the orchestration in Phase 5 and Phase 6.
   - This is a `shotcaller` path on Higgsfield. `docs/artcraft-ui-guide.md` says what is and isn't confirmed on ArtCraft.

## Style prompt structure (single line, comma-separated, dense)

The breakdown's working K-pop example, annotated:

```
[genre + subgenre] [tempo BPM] [key mood — dark minor key / bright major]
[rhythm spine — kick pattern, snare, hat pattern]
[bass character — sub bass / reverse bass / detuned saw]
[hook elements — air horn stabs, sirens, vocal chops]
[lead instruments — synth lead, vocal range]
[vocalist count + character — four female vocalists korean idol style]
[arrangement notes — rap verses, sung pre-choruses, group chant hook]
[mix character — dirty low end, tight snare, hi-hat triplets]
[reference register — production reference K-pop, Pop, Dance-pop, EDM, Hip Hop]
[energy descriptors — hardstyle, baile funk, trap, reggaeton]
[texture words — saturated, gritty, pristine, lo-fi, hyperpop]
```

Working K-Pop example from the breakdown:

> aggressive k pop girl group track 150 bpm dark minor key hardstyle kick pattern with reverse bass baile funk air horn stabs in the chorus detuned saw synth sirens four female vocalists korean idol style mix of rap verses and sung pre choruses group chant hook dirty low end tight snare hi hat triplets dance edm pop hip hop reggae trap energy production reference k-pop pop dance-pop edm hip hop electropop horn stabs

## Style prompt — fill in

```
[paste your style prompt here]
```

## Lyric sheet structure

Suno reads structural tags. Use these literally:

```
[Intro]
[Verse 1]
[Pre-Chorus]
[Chorus]
[Verse 2]
[Pre-Chorus]
[Chorus]
[Bridge]
[Chorus]
[Outro]
```

Per section:

- Keep lines short. Suno phrases short lines well; long lines slur.
- Mixed-language is fine. Korean ad-libs or English hook over Korean verse, etc.
- One vocalist per line by default — Suno is smarter when you don't tell it to layer harmonies in the lyric itself. Use the style prompt for vocalist count.

## Lyric sheet — fill in

```
[Intro]


[Verse 1]


[Chorus]


[Verse 2]


[Bridge]


[Outro]

```

## Sync notes

| Shot # | Lyric line / section | Track timestamp | Track video (whole seconds) | Notes |
|---|---|---|---|---|
| Shot 05 | Chorus L1 — "we got, we got, we got control" | 0:32–0:36 | `audio/track_v01_slice_01.mp4` · 4 s | crowd POV close-up, mouth always visible |
| Shot 06 | Chorus L2 | 0:36–0:40 | `audio/track_v01_slice_02.mp4` · 4 s | finger heart on the downbeat |

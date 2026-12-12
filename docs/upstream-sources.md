# Upstream sources — Joey's skills in this repo

Eight of the ten skills in this repo are by Joey (YouTube [@noisygroup](https://www.youtube.com/@noisygroup)). This page records which version of each one the repo carries, what it replaced, and how to bring in a newer one.

## Where Joey publishes them

- Skills page: [tinyurl.com/joey-skills](https://tinyurl.com/joey-skills) (it opens [his page on Higgsfield](https://higgsfield.ai/@joeysnoisygroup/blogs/all-my-claude-skills-for-better-prompting)). Each skill is a `.zip` download, except Motiondojo, which is a single `SKILL.md`.
- Channel: [youtube.com/@noisygroup](https://www.youtube.com/@noisygroup). Instagram: [@joeysnoisygroup](https://instagram.com/joeysnoisygroup).
- His terms: *"The skills are free and always will be. No course, no upsell, no Patreon. Take them, tweak them, make them yours."*

## Versions carried

| Folder | Joey's name and version | His date | Taken | Replaced |
|---|---|---|---|---|
| `story-bible-builder/` | Story Bible Builder (unversioned) | zip dated 2026-09-23 | 2026-12-06 | the same skill, taken 2026-07-15; his text is unchanged since |
| `castkit/` | Castkit v1 (`castkit-v1`) | zip dated 2026-11-09 | 2026-12-06 | the character half of `banana-pro-director` |
| `scenecraft/` | Scenecraft v1 (`scenecraft-v1`) | zip dated 2026-11-09 | 2026-12-06 | the scene-plate half of `banana-pro-director` |
| `shotcaller/` | Shotcaller v2 (`shotcaller-v2`) | page updated 2026-11-09 | 2026-12-06 | `cinema-worldbuilder` |
| `voicesheet/` | Voicesheet v1 (`voicesheet-v1`) | page dated 2026-11-13 | 2026-12-06 | nothing (new) |
| `motiondojo/` | Motiondojo v1 (`motiondojo-v1`) | undated on his page; introduced in his 2026-09-25 video | 2026-12-06 | nothing (new) |
| `magicut/` | Magicut v1 (`magicut-v1`) | page updated 2026-11-26 | 2026-12-06 | nothing (new) |
| `happydirector/` | Happydirector v1 (`happydirector-v1`) | page updated 2026-12-09; zip dated 2026-12-09 | 2026-12-12 | nothing (new) |

Joey renamed his older skills: Banana Pro Director became Castkit and Scenecraft, and Cinema Worldbuilder (he also called it the Cinema Director skill) became Shotcaller. The frontmatter `name` in each file stays as he wrote it (for example `castkit-v1`); the folder name has no version number.

**Latest check of the hub:** 2026-12-12. His page (headed "updated December 9, 2026") lists Happydirector v1 (new) and, as before, Magicut v1 (updated Nov 26, 2026), Shotcaller v2 (Nov 9, 2026) and Voicesheet v1 (Nov 13, 2026). We downloaded every file on the page and compared it with ours with our marked additions removed. Castkit v1, Scenecraft v1, Shotcaller v2, Magicut v1, Voicesheet v1 and Motiondojo v1 are word for word the same as the versions carried above (only a final newline differs). Story Bible Builder differs from ours only on the lines listed under "Edits to Joey's own sentences". Happydirector is the only change. His page now says Motiondojo has "no audio block, since Genjutsu doesn't generate sound", while his Motiondojo file still writes an AUDIO block; the file is unchanged, so we keep our note.

**Previous sync:** 2026-07-15, to his v3.0 Banana Pro Director and Cinema Worldbuilder Pro, and the first Story Bible Builder.

## How our additions are marked

Every block we added sits between two comment lines:

```
<!-- ai-film-pipeline: local addition start -->
<!-- ai-film-pipeline: local addition end -->
```

Everything outside those lines is Joey's text, word for word. To see exactly what we changed, compare our file with his, for example:

```bash
diff <(unzip -p castkit-v1.zip castkit-v1/SKILL.md) castkit/SKILL.md
```

## Edits to Joey's own sentences

Outside the marked blocks, these are the only changes:

- **`story-bible-builder/SKILL.md`**
  - The lines that pair the bible with a video director skill (lines 36, 41–45, 47, 159–160 and 164) name `shotcaller` and `magicut` instead of his older `cinema-worldbuilder-pro-20`, and use Shotcaller's slot names (ASSETS voice clause, AUDIO, ACTION TIMING, ACTING, STYLE PREFIX, LIGHT & COLOUR, GEOMETRY MAP, LOCKS) instead of the old block names (Sound Bed, Subject Lock, World Plate, Cross-Frame Rules). Line 164 also names this repo's companion skills.
  - Paths to the three reference files drop the `references/` prefix (lines 68, 93, 109, 178, 190–192), because his zip keeps those files beside `SKILL.md`.
  - The save instruction (lines 166–168) adds this repo's path, `projects/<project-name>/story-bible.md`, next to his claude.ai path.
- **`story-bible-builder/character-section-format.md`**: lines 35–37, the same pairing change (`shotcaller` or `magicut`; Speech to the ASSETS voice clause, AUDIO and `voicesheet`; Movement and Stillness to ACTION TIMING and ACTING).
- **`shotcaller/SKILL.md`, `magicut/SKILL.md`, `voicesheet/SKILL.md`**: a newline added at the very end of the file, so the last marked block sits on its own lines.
- **`castkit/SKILL.md`, `scenecraft/SKILL.md`, `motiondojo/SKILL.md`**: none.
- **`happydirector/SKILL.md`**: a newline added at the very end of the file, so the marked block sits on its own lines. Joey's zip is `happydirector-v1.zip` (one file, `SKILL.md`, dated 2026-12-09), downloaded from the same page.

## Bringing in a newer version

1. Download the new file from his skills page.
2. Replace Joey's text in our file with his new text, keeping his wording, order and frontmatter as they are.
3. Put back each marked block where it still fits, and check it against his new text. Where they disagree, his text wins; change or drop our block.
4. Re-apply the edits listed above only if a file path or sibling skill name would otherwise be wrong in this repo.
5. Update the table on this page, and check `CLAUDE.md`'s rules list, `ai-film-director` and `video-qa` against what changed.

## Joey's tutorials since the previous sync

All on YouTube.

| Date | Video | Covers |
|---|---|---|
| 2026-08-02 | [the AI video explainer you were looking for](https://www.youtube.com/watch?v=fMU7Ku8ma4A) | the Cinema Director skill, voice change, lipsync |
| 2026-08-07 | [if you were waiting on a sign, this is it](https://www.youtube.com/watch?v=ZkI0ffqr6-0) | what to look for in production prompts |
| 2026-08-18 | [Prompt Like a Director, Not a Prompt Engineer](https://www.youtube.com/watch?v=5dWgZDka3Ww) | Seedance 2.5, scene plates, Extend |
| 2026-09-25 | [Stop Stealing Movie Scenes with AI. Do This Instead.](https://www.youtube.com/watch?v=yNMPr6oBozg) | Genjutsu and Motiondojo |
| 2026-10-01 | [I Was Completely Wrong About AI Motion Design](https://www.youtube.com/watch?v=r2UTG2ZyZTU) | After Effects; outside this pipeline |
| 2026-10-14 | [How We Make AI Videos In A Day](https://www.youtube.com/watch?v=LOUEH3DzLro) | Story Bible, Castkit, Scenecraft, Shotcaller in order |
| 2026-10-31 | [Expert's Only Guide to Cinematic AI Video Making](https://www.youtube.com/watch?v=8g3Z1geC8BU) | a full short film, script to edit |
| 2026-11-14 | [The Free Claude Skill That Gives AI Characters a Real Voice](https://www.youtube.com/watch?v=r2K2ZvJio7I) | Voicesheet |
| 2026-11-22 | [How We Make AI Films Faster and Save Thousands of Credits](https://www.youtube.com/watch?v=s5lhrzcRNqc) | draft mode, organising a project |
| 2026-11-27 | [I Found a Cheaper Way to Make AI Films](https://www.youtube.com/watch?v=-Jm16O41Q1Q) | MAGI-2 and Magicut |
| 2026-12-10 | [Steal my Claude skill that makes HappyWan consistent](https://www.youtube.com/watch?v=7ms6Z7zmY6U) | HappyWan and Happydirector. Higgsfield sponsors it, and he says so. Cost chapter: HappyWan 6.75 credits a second at 1080p against 16 for Seedance 2.5 |

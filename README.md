# design-taste

A private agent skill that applies taste rules learned from design examples Shashank bookmarks on X. Neon will rewrite this repo's skill; this is the first full version.

## What counts
Only actual design examples: a UI, motion, visual, layout, or product/hardware design shown in the post and learnable from it. Announcements, lists of tools/skills/plugins, design-model news and opinion without a shown design are skipped and listed in `sources.md` under "Skipped".

## Layout
- `SKILL.md`: the skill (name `design-taste`): how to use, taste rules (each backed by 2+ cards), Watching list, Never list, pre-ship checklist.
- `examples/<yyyy-mm-dd>-<handle>-<id>.md`: one card per example (15 so far): look, what to steal, where it applies, tags, media paths, code snippets (reconstructions, not the authors' code).
- `examples/media/`: images (each at most 400 KB) and `manifest.json` (source media URLs, mp4 links for videos).
- `taste-log.md`: Shashank's A-or-B picks.
- `state.json`: processed bookmark ids (all 74 as of the 6 Dec 2026 pull) and last run time (IST).
- `sources.md`, `bookmarks.md`: where everything came from; skipped posts with reasons.
- `HANDOFF.md`: the build brief and status. `drafts/`: raw material from earlier drafts.

## Nightly update (planned, not set up yet)
At 23:00 IST a job should read bookmarks, take ids not in `state.json`, keep only actual design examples, write cards, and open a PR to `main` with proposed rule changes for Shashank to review. It never merges. If nothing is new it stays quiet. Where it runs is an open question in `HANDOFF.md`.

## Install as an agent skill
Copy `SKILL.md` as `design-taste/SKILL.md`, with `examples/` beside it so the grep-by-tag step works.

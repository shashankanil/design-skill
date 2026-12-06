# design-taste

A private agent skill that applies taste rules learned from design examples Shashank bookmarks on X. Neon will rewrite this repo's skill; this is the first full version.

## What counts
Only actual design examples: a UI, motion, visual, layout, type, brand or product design that the post itself SHOWS and that is worth copying. Announcements, lists of tools/skills/plugins, design-model news, DIY hacks, tutorials and opinion without a shown design are skipped and listed in `sources.md` under "Skipped (not an example)". Check the video keyframes before keeping a card.

## Self-contained by design
Other agents cannot open X links (or many web links). Every card therefore holds, inside this repo: the post's full text (long-post text included), the author's thread replies, any quoted post, a screenshot of the tweet, every photo, the video as an mp4 with 3-6 keyframes, and a snapshot of every linked page. URLs stay only as attribution. SKILL.md says so.

## Layout
- `SKILL.md`: the skill (name `design-taste`): how to use, taste rules (each backed by 2+ cards), Watching list, Never list, pre-ship checklist.
- `examples/<yyyy-mm-dd>-<handle>-<id>.md`: one card per example (12 so far): full post text, thread, quoted post, media, look and motion (written from keyframes), what to steal, where it applies, tags, snippets (reconstructions unless marked as the author's open skill).
- `examples/media/`: photos and stills (each at most 400 KB), `<handle>-<id>-tweet.png` tweet screenshots (each at most 600 KB), `video/` (H.264 mp4, at most 720p, each well under 50 MB), `keyframes/` (3-6 jpg per video), `manifest.json`.
- `snapshots/`: local copies of every linked page (text + hero screenshot), linked posts with their videos, and `never-sources/` (verbatim Never-list sources with licences). `snapshots/README.md` is the index.
- `tools/`: `tweet_screenshot.py` (tweet PNGs via the X embed) and `snapshot_page.py` (page snapshots).
- `taste-log.md`: Shashank's A-or-B picks.
- `state.json`: processed bookmark ids (all 74 as of the 6 Dec 2026 pull) and last run time (IST).
- `sources.md`, `bookmarks.md`: where everything came from; skipped posts with reasons.
- `HANDOFF.md`: the build brief and status. `drafts/`: raw material from earlier drafts.

## Update job (live)
Every two days at 23:00 IST a Grok Bot routine (dr eggbot, "design-skill update (every 2 days)") first syncs `main`'s SKILL.md into the Grok skill `design-taste`, then reads bookmarks, takes ids not in `state.json`, keeps only actual design examples, writes cards, and opens a PR to `main` (branch `design-update-<date>`) with proposed rule changes for Shashank to review. It never merges. If nothing is new it stays quiet.

## Card checklist (the update job does all of it)
1. Look at the video keyframes; keep the card only if the post shows a design worth copying.
2. Inline full post text (use `note_tweet` when present), author self-replies (search `conversation_id:<id> from:<handle>`), and any quoted post's text.
3. Download every photo (`name=orig`, compress to 400 KB) and the best mp4 variant; transcode to H.264 at most 720p (aim 15 MB; never commit a file over 95 MB); extract 3-6 keyframes; describe motion from them.
4. **Tweet screenshots:** run `tools/tweet_screenshot.py <handle>:<id>`; it renders `platform.twitter.com/embed/Tweet.html?id=<id>&theme=light` in headless Chrome at 2x and saves `examples/media/<handle>-<id>-tweet.png` (at most 600 KB). If the embed fails, render an HTML card from the API data (avatar, name, handle, date, full text, first media) and write "rendered from API data, not an X screenshot" in the card.
5. Fetch every linked page into `snapshots/<slug>.md` (+ `snapshots/media/`) with `tools/snapshot_page.py`; save its og:image or a rendered hero.
6. Reference local paths first and the URL as "source" only. Update `sources.md`, `examples/media/manifest.json`, `snapshots/manifest.json`, `state.json`.

## Install as an agent skill
Copy `SKILL.md` as `design-taste/SKILL.md`, with `examples/` and `snapshots/` beside it so the grep-by-tag step and the local paths work.

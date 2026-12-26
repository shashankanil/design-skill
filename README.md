# design-taste

A private agent skill that applies taste rules learned from design examples Shashank bookmarks on X (`shashankanil/design-skill`).

## What counts
Only actual design examples: a UI, motion, visual, layout, type, brand, or product design that the post itself **shows** and that is worth learning from. Announcements, lists of tools/skills/plugins, design-model news, DIY hacks, tutorials, and opinion without a shown design are skipped and listed in `sources.md` under "Skipped (not an example)". Always check video keyframes before keeping a card.

## Self-contained by design
Many agents cannot open X links (or external web links). Every card therefore stores inside this repo: the post's full text (long-post text included), author thread replies, any quoted post, a tweet screenshot, every photo, the video as an mp4 with 3–6 keyframes, and a local snapshot of every linked page (`snapshots/`). URLs remain as attribution only.

## Layout
- `SKILL.md`: the runtime agent skill (`design-taste`) — Build/Review workflows, task-to-rule routing table, taste rules R1–R8 (each backed by 2+ cards), Watching list, Never list, pre-ship checklist, and Card Index.
- `examples/<yyyy-mm-dd>-<handle>-<id>.md`: one card per example (32 so far): full post text, thread, quoted post, media, look and motion (written from keyframes), what to steal, where it applies, tags, and snippets (marked as reconstructions unless from the author's open skill or open source).
- `examples/media/`: photos and stills (≤ 400 KB each), `<handle>-<id>-tweet.png` tweet screenshots (≤ 600 KB each), `video/` (H.264 mp4, ≤ 720p, well under 50 MB each), `keyframes/` (3–6 jpg per video), and `manifest.json`.
- `snapshots/`: local copies of every linked page (text + hero screenshot), linked posts with their videos, and `never-sources/` (verbatim Never-list sources with licenses). `snapshots/README.md` is the index.
- `tools/`: `tweet_screenshot.py` (tweet PNGs via the X embed) and `snapshot_page.py` (page snapshots).
- `taste-log.md`: Shashank's A-or-B picks (outrank bookmark-derived rules when they disagree).
- `state.json`: processed bookmark IDs (all 92 as of the 17 Dec 2026 pull, plus the two Cloud Lab posts carded by hand on 20 Dec 2026) and the update job's last run time (IST).
- `sources.md`, `bookmarks.md`: provenance log and skipped posts with reasons.
- `HANDOFF.md`: build brief, gotchas, and open questions. `drafts/`: earlier raw drafts.

## Maintenance & promotion rules
- A rule in `SKILL.md` requires **2+ agreeing cards**; single-example patterns go under **Watching** until a second card agrees.
- Keep `SKILL.md` strictly runtime-focused and path-relative (no hardcoded machine paths, CLI workarounds, or curation process notes).
- When adding a card, add its row to the **Card Index** in `SKILL.md` and update the relevant rule's `Cards:` list and routing table.
- New bookmarks arrive as cards plus rule proposals in a PR to `main` for Shashank to review; never merge automatically.

### Core tag vocabulary
Every card in `examples/*.md` must include at least one tag from the fixed core vocabulary so `grep -l "tags:.*<tag>" examples/*.md` stays reliable:
- **Surface / theme**: `dark`, `light`, `texture`, `dither`, `3d`, `line-art`
- **Context / layout**: `landing-page`, `hero`, `tool-ui`, `app-shell`, `component`, `branding`, `typography`, `data-viz`
- **Interaction / media**: `motion`, `destructive-action`, `waveform`

Additional descriptive tags (e.g., `hold-to-confirm`, `layout-stability`, `empty-state`) are fine as secondary tags after the core tags.

## Update job (live)
Every two days at 23:00 IST a Grok Bot routine (`dr eggbot`, "design-skill update (every 2 days)") syncs `main`'s `SKILL.md` into the Grok skill `design-taste`, reads new bookmarks not in `state.json`, keeps only actual design examples, writes cards, and opens a PR to `main` (branch `design-update-<date>`) with proposed rule changes for Shashank to review. It never merges and stays quiet when nothing is new.

If cloning on the box where an invalid `GH_TOKEN` env var overrides login:
```bash
env -u GH_TOKEN gh repo clone shashankanil/design-skill /workspace/design-skill
```

## Card checklist (for new bookmarks)
1. Inspect the video keyframes; keep the card only if the post shows a design worth copying.
2. Inline full post text (use `note_tweet` when present), author self-replies (`conversation_id:<id> from:<handle>`), and any quoted post's text.
3. Download every photo (`name=orig`, compress to ≤ 400 KB) and the best mp4 variant; transcode to H.264 ≤ 720p (aim ≤ 15 MB; never commit > 95 MB); extract 3–6 keyframes; describe motion from them.
4. **Tweet screenshots**: run `tools/tweet_screenshot.py <handle>:<id>` (renders `platform.twitter.com/embed/Tweet.html?id=<id>&theme=light` in headless Chrome at 2x, saving `examples/media/<handle>-<id>-tweet.png` ≤ 600 KB). If the embed fails, render an HTML card from API data and note *"rendered from API data, not an X screenshot"* in the card.
5. Fetch every linked page into `snapshots/<slug>.md` (+ `snapshots/media/`) with `tools/snapshot_page.py`; save its `og:image` or a rendered hero.
6. Reference local paths first and the URL as attribution only. Update `SKILL.md` (Card Index + rules/Watching), `sources.md`, `examples/media/manifest.json`, `snapshots/manifest.json`, and `state.json`.

## Install as an agent skill (lightweight vs. full)
- **Lightweight bundle (recommended for most agents)**: Copy `SKILL.md`, `taste-log.md`, `examples/*.md`, `examples/media/*.{jpg,png}`, `examples/media/keyframes/`, and `snapshots/` (excluding `*.mp4` videos). This keeps the skill fast and compact while preserving all text, tweet screenshots, and keyframes.
- **Full bundle**: Include `examples/media/video/` and `snapshots/media/*.mp4` if your agent inspects raw video.
- **Repo scaling note**: At 12 cards the repo is ~39 MB (mostly `.mp4` files). Once the library passes ~25–30 cards, track `examples/media/video/*.mp4` and `snapshots/media/*.mp4` with Git LFS (`git lfs track "**/*.mp4"`) to keep clones fast.

# Handoff: design-taste skill (for Neon)

## Status
The `design-taste` skill has been rewritten and cleaned up (`SKILL.md`, `README.md`, `taste-log.md`) on top of the 6 Dec 2026 build in private `shashankanil/design-skill`. The update job is live as a Grok Bot routine every two days at 23:00 IST (see `README.md`).

### Changes applied in this rewrite
- Stripped hardcoded machine paths (`/workspace/design-skill`), `GH_TOKEN` workarounds, and repo-maintenance notes out of `SKILL.md` and moved them to `README.md`.
- Split `SKILL.md` into explicit **Build mode** and **Review mode** workflows, added a **Task-to-Rule Routing** table, and prioritized reading card text before opening media/keyframes.
- Tightened rule boundaries (explicit *When to skip* on R1 and R5/R6/Never balance) and replaced inline URL clutter with compact card IDs + a structured **Card Index** preserving all IDs, local paths, and attribution URLs.
- Standardized the 17-tag **Core tag vocabulary** in `README.md` and `SKILL.md`, and separated Shashank's active override picks from author reference picks in `taste-log.md`.
- Documented lightweight skill installation (excluding raw `.mp4` videos) and Git LFS guidance for scaling past ~25–30 cards.

## What counts
Only actual design examples: a UI, motion, visual, layout, type, brand or product design that the post itself SHOWS and that is worth copying. Skip announcements, lists of tools/skills/plugins, design-model news, DIY hacks, tutorials and opinion without a shown design. Skipped posts are listed in `sources.md` ("Skipped (not an example)"): @skirano Juice-1 (2128907172826288167), both @samuelbushii skill lists (2128508141612519484, 2126343336160055689), the cat video (2127680176507281703, excluded by Shashank), and, cut on the 6 Dec strict re-audit after viewing their keyframes: @RjeyTech notch question (1448282300945416193), @Wilf_Lin DIY laptop dock (2125963673420079234), @PrajwalTomar_ opinion/tutorial (2010358938693427673).

## Self-contained repo (Shashank's rule, 6 Dec 2026)
Other agents cannot open X links or many web links. Every card must carry, inside the repo: the post's full text, author thread replies, quoted post text, a tweet screenshot (`examples/media/<handle>-<id>-tweet.png`), all photos, the video as mp4 plus keyframes, and `snapshots/` copies of every linked page. Links are attribution only. The nightly job must do all of this for each new card (checklist in `README.md`, scripts in `tools/`).

## Goal
`design-taste`: an agent skill that learns from Shashank's X bookmarks (X: @shashankmay6, id 1192112192285368325). A scheduled job reads new bookmarks, writes example cards and proposes rule changes.

## Decisions
- Hybrid: concise runtime `SKILL.md`; each taste rule backed by 2+ example cards; single-example ideas go in Watching; Never (anti-slop) list; pre-ship checklist; Card Index.
- Cards in `examples/` (look, what to steal, where it applies, tags, media, snippets marked as reconstructions).
- `taste-log.md` for A-or-B picks (Shashank's active picks outrank bookmark rules; author picks are reference-only).
- Update job every two days at 23:00 IST (live, Grok Bot routine): pull new bookmarks, write cards, open a PR to `main` with rule proposals for Shashank; never merge; quiet when nothing is new; `state.json` holds processed ids.

## What is built (6 Dec 2026)
- 12 cards (all rule-backing), 6 rules, 5 Watching items, Never list verified against saved sources, checklist.
- Media per card: tweet screenshot (12 real X embed renders, 0 fallbacks), photos, 10 mp4 videos (`examples/media/video/`) with 60 keyframes, plus 4 linked-post videos in `snapshots/media/`.
- `snapshots/`: 24 page/post snapshots and `never-sources/` (verbatim, with licences). `snapshots/manifest.json` and `examples/media/manifest.json` list everything.
- `sources.md`, `bookmarks.md` (first-pass list of 18), `state.json` (all 74 ids; only 12 have cards), `drafts/` (older ui-design-craft draft, unreviewed; old README).
- Inputs elsewhere: board Page https://cursor.com/canvas/store-a63377ef-d7f5-4fb5-a0fe-9b5d88e683c3/85f78ef5-2e92-496e-86b9-bb89b0dbf74a ; Nov notes Page https://cursor.com/canvas/store-a63377ef-d7f5-4fb5-a0fe-9b5d88e683c3/b8759508-b59d-4d89-bad1-4d4db4effe0e ; raw pulls on the box in `/workspace/x-design-saves/` (may be replaced).
- Card descriptions are written from the video keyframes, not from a single still.

## Known gotchas

- **Likes pagination is huge** (about 100 likes a day, 46 pages for 4,565 likes, still had a next token). Bookmarks (74) fit in one page of 100. The nightly job should read bookmarks only; if likes are ever added, cap the pages.
- **Long posts:** bookmarks and `get_posts_by_ids` did not return a long-post field, but `search_posts_all` did return `note_tweet` (that is how @MengTo's full text was found). Public syndication JSON (`https://cdn.syndication.twimg.com/tweet-result?id=<id>&token=a`) returns the full text, entities, quoted tweet and media variants without auth; use it to cross-check. On 20 Dec 2026 it returned `{"error":"Forbidden."}` for every token tried; `https://api.fxtwitter.com/<handle>/status/<id>` returned the full text, quote and mp4 variants instead, and the X embed still rendered.
- **Thread replies:** search `conversation_id:<id> from:<handle>`; keep replies by the author. X allows about 30 reads a minute and 1000 a day.
- **Video-only posts** have no text and no alt. Download the best mp4 variant and extract keyframes; a single preview still can mislead (the @sucodeee A and B stills looked identical; the video shows ASCII vs dot waveforms).
- **Only the post's own media comes back.** Linked sites must be fetched separately and saved under `snapshots/` (`tools/snapshot_page.py`). t.co links in author replies can be resolved with `curl -sI https://t.co/<code>`; some pages (threeui) are JavaScript-only, so render them in headless Chrome.
- **Downloads:** check each mp4 against Content-Length (truncated downloads cause ffmpeg "partial file" errors). MJPEG keyframes need `format=yuvj420p` in the ffmpeg filter.
- **Tweet screenshots:** Playwright with `executable_path=/usr/bin/google-chrome` (no browser download needed), embed URL `platform.twitter.com/embed/Tweet.html?id=<id>&theme=light`, 2x, `article` element. All 12 embeds rendered on 6 Dec 2026.
- **X MCP:** use the `user-X` plugin (OAuth). Use `get_users_me` for the id, `get_users_bookmarks` with `max_results` 100, and ask for `attachments.media_keys` plus `media.fields` url, preview_image_url, type, alt_text, variants. Result files can be truncated previews; read the "Full text:" sidecar path.
- **Photo URLs:** append `name=orig` for full size.
- **`gh` on the box:** an invalid `GH_TOKEN` env var overrides the login. Run `env -u GH_TOKEN gh ...`. `shashankanil` is the active account (`gh auth status` confirmed); `shashank-kenpath` is logged out/invalid. Use `env -u GH_TOKEN gh auth setup-git` for the https remote.
- **Dates:** always Asia/Calcutta (IST). `created_at` from X is UTC.
- **Don't invent** posts, numbers or code authorship. Vendor benchmark claims (Juice-1) are claims.

## Open questions (remaining)

1. Should the update job run in Grok Bot as a routine, a GitHub Action, or both? Where do X credentials live?
2. If a PR is rejected, should the job record that in a `rejected` list so it doesn't re-propose?
3. Do older Nov design posts that were only liked (not bookmarked) belong as cards?
4. Should a card's code snippet be required for every motion/component post, or only when a rule needs it?
5. When should Git LFS be turned on for `**/*.mp4` (recommended once the library reaches ~25–30 cards)?

## Next
1. Populate `taste-log.md` as Shashank makes A/B picks.
2. Decide whether the update job should also exist as a GitHub Action (currently a Grok Bot routine).
3. Promote Watching items when a second agreeing example arrives.

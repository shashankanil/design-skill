# Handoff: design-taste skill (for Neon)

## Status
The first full version is built and pushed to private `shashankanil/design-skill` (see README.md for layout). Shashank said he will get the skill rewritten; the repo holds everything for that. The update job is live as a Grok Bot routine every two days at 23:00 IST (see README.md).

## What counts
Only actual design examples: a UI, motion, visual, layout, or product/hardware design shown in the post and learnable from it. Skip announcements, lists of tools/skills/plugins, design-model news, and opinion without a shown design. Skipped posts are listed in `sources.md` ("Skipped (not an example)"): @skirano Juice-1 (2128907172826288167), both @samuelbushii skill lists (2128508141612519484, 2126343336160055689), and the cat video (2127680176507281703, excluded by Shashank). Borderline posts kept as Watching: @RjeyTech notch, @Wilf_Lin dock, @PrajwalTomar_ scroll, @sucodeee A/B.

## Goal
`design-taste`: an agent skill that learns from Shashank's X bookmarks (X: @shashankmay6, id 1192112192285368325). A nightly job reads new bookmarks, writes example cards and proposes rule changes.

## Decisions
- Hybrid: short `SKILL.md`; each taste rule backed by 2+ example cards; single-example ideas go in Watching; Never (anti-slop) list; pre-ship checklist.
- Cards in `examples/` (look, what to steal, where it applies, tags, media, snippets marked as reconstructions).
- `taste-log.md` for A-or-B picks (outranks bookmark rules).
- Update job every two days at 23:00 IST (live, Grok Bot routine): pull new bookmarks, write cards, open a PR to `main` with rule proposals for Shashank; never merge; quiet when nothing is new; `state.json` holds processed ids.

## What is built (6 Dec 2026)
- 15 cards (11 rule-backing, 4 Watching; see each card's `status`), 23 images + `examples/media/manifest.json`, 6 rules, 4 Watching items, Never list, checklist.
- `sources.md`, `bookmarks.md` (first-pass list of 18), `state.json` (all 74 ids; only 15 have cards, the rest are non-design or skipped), `drafts/` (older ui-design-craft draft, unreviewed; old README).
- Inputs elsewhere: board Page https://cursor.com/canvas/store-a63377ef-d7f5-4fb5-a0fe-9b5d88e683c3/85f78ef5-2e92-496e-86b9-bb89b0dbf74a ; Nov notes Page https://cursor.com/canvas/store-a63377ef-d7f5-4fb5-a0fe-9b5d88e683c3/b8759508-b59d-4d89-bad1-4d4db4effe0e ; raw pulls on the box in `/workspace/x-design-saves/` (may be replaced).
- Card descriptions were written from one still per post (video frames), so motion is described from author text where possible; check the videos (post URLs) before relying on them.

## Known gotchas

- **Likes pagination is huge** (about 100 likes a day, 46 pages for 4,565 likes, still had a next token). Bookmarks (74) fit in one page of 100. The nightly job should read bookmarks only; if likes are ever added, cap the pages.
- **No `note_post` field** came back on any of the 74 bookmarks or on `get_posts_by_ids`. Long posts stay truncated (for example @PrajwalTomar_). Work from visible text and the media; never invent the rest.
- **Video-only posts** have no text and no alt. Use `preview_image_url` for the still and the post URL for watch. Some stills are weak (the @sucodeee A and B look almost identical).
- **Only the post's own media comes back.** Linked sites (uxpilot.ai/labs, tryjuice.ai, threeui.com/cloud-pass, bluma.design) must be fetched separately.
- **X MCP:** use the `user-X` plugin (OAuth). Use `get_users_me` for the id, `get_users_bookmarks` with `max_results` 100, and ask for `attachments.media_keys` plus `media.fields` url, preview_image_url, type, alt_text, variants. Result files can be truncated previews; read the "Full text:" sidecar path.
- **Photo URLs:** append `name=orig` for full size.
- **`gh` on the box:** an invalid `GH_TOKEN` env var overrides the login. Run `env -u GH_TOKEN gh ...`. `shashankanil` is the active account (`gh auth status` confirmed); `shashank-kenpath` is logged out/invalid. Use `env -u GH_TOKEN gh auth setup-git` for the https remote.
- **Dates:** always Asia/Calcutta (IST). `created_at` from X is UTC.
- **Don't invent** posts, numbers or code authorship. Vendor benchmark claims (Juice-1) are claims.

## Open questions for Neon (and Shashank)

1. Should the nightly job run in Grok Bot as a routine, a GitHub Action, or both? Where do X credentials live?
2. If the PR is rejected, should the job remember that (a `rejected` list) so it doesn't re-propose?
3. Do older Nov design posts that were only liked (not bookmarked) belong as cards? The brief says bookmarks only; confirm.
4. Should a card's code snippet be required for every motion/component post, or only when a rule needs it?
5. How are tags kept consistent (fixed vocabulary in README vs free-form)?
6. How should Shashank's own A-or-B picks in `taste-log.md` weigh against bookmark-derived rules when they disagree?
7. Cap on repo size: images are ≤ 400 KB each; is Git LFS wanted if the library grows?

## 7. Next
1. Rewrite SKILL.md/README (Neon). 2. Watch the videos behind each card and correct descriptions. 3. Decide whether the update job should also exist as a GitHub Action (it runs as a Grok Bot routine today). 4. Promote Watching items when a second example arrives.

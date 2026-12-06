---
name: design-taste
description: Use when building or reviewing any UI, landing page, app chrome, motion or visual asset, to apply taste rules learned from Shashank's bookmarked design examples.
---

# design-taste

Rules here come from design examples Shashank bookmarked on X. Source of truth: private repo `shashankanil/design-skill` (clone at `/workspace/design-skill`); relative paths below (`examples/`, `snapshots/`, `taste-log.md`, `sources.md`) are in that repo. If the clone is missing, `env -u GH_TOKEN gh repo clone shashankanil/design-skill /workspace/design-skill`. Every rule is backed by 2+ example cards in `examples/`.

**Everything needed is in this repo; do not rely on following links.** Each card holds the post's full text, the author's thread replies, any quoted post, a screenshot of the tweet, every photo, the video (mp4) with keyframes, and local copies of the linked pages (`snapshots/`). URLs are attribution only, and many agents cannot open X links anyway.

## What counts
Only actual design examples: a UI, motion, visual, layout, type, brand or product design that is shown in the post and can be learned from. Announcements, tool/skill/plugin lists, design-model news, DIY hacks, tutorials and opinion without a shown design are not examples (see `sources.md`, "Skipped (not an example)").

## 1. How to use
1. Name what you are making, then find cards by tag:
   `grep -l "tags:.*dither" examples/*.md` (also: `dark`, `light`, `landing-page`, `tool-ui`, `app-shell`, `motion`, `component`, `branding`, `typography`, `texture`, `3d`, `hero`, `destructive-action`, `data-viz`, `waveform`, `line-art`).
2. Open the matching card, then its media: the tweet screenshot (`examples/media/<handle>-<id>-tweet.png`), the video (`examples/media/video/*.mp4`) and keyframes (`examples/media/keyframes/`), the photos in `examples/media/`. Read "The look and motion", "What to steal", "Where it applies". Linked pages are in `snapshots/` (see `snapshots/README.md`).
3. Apply the rules below; say which card ids you borrowed from.
4. Snippets in cards are reconstructions unless a card says "from the author's open skill"; they are not the authors' code.
5. Read `taste-log.md` for Shashank's own A/B picks; they outrank anything here.

## 2. Taste rules
Each rule lists backing cards: local path first, source URL after.

### R1. Texture is the surface
Use dither, dot-grid, letter-grid or particle waveforms for backgrounds, bars, empty states and transitions instead of gradients or shadows. Keep text on flat panels. Give animated texture an off switch and honour `prefers-reduced-motion` (if you must cut motion, drop particles and glow first and keep the progress fill and hover states).
Backed by: `examples/2026-12-03-_crisjav-2128203597745934750.md` (source https://x.com/_crisjav/status/2128203597745934750) (author offered a toggle) · `examples/2026-11-21-morrre_dsgn-2123935510276288717.md` (source https://x.com/morrre_dsgn/status/2123935510276288717) · `examples/2026-10-01-winglee-2105712328272675109.md` (source https://x.com/winglee/status/2105712328272675109) · `examples/2026-11-12-designbyaron-2120901935129657517.md` (source https://x.com/designbyaron/status/2120901935129657517) · `examples/2026-11-12-kshvbgde-2120782192385355974.md` (source https://x.com/kshvbgde/status/2120782192385355974) (author says drop particles and glow for reduced motion) · `examples/2026-11-25-sucodeee-2125331380058091832.md` (source https://x.com/sucodeee/status/2125331380058091832) (ASCII vs dot waveform)

### R2. Glanceable: one number or shape, then a sentence that states the consequence
Lead with one big value or one visual, align like things, and close with a plain sentence or action ("Caches are using 46.8 GB...", "Night for London (05:00)...", "Your 412 links and 38 collections go with it.").
Backed by: `examples/2026-11-12-kshvbgde-2120782192385355974.md` (source https://x.com/kshvbgde/status/2120782192385355974) · `examples/2026-12-02-PostiauxCharles-2128120147001163989.md` (source https://x.com/PostiauxCharles/status/2128120147001163989) · `examples/2026-11-03-kshvbgde-2117502283894362219.md` (source https://x.com/kshvbgde/status/2117502283894362219) · `examples/2026-12-03-_crisjav-2128203597745934750.md` (source https://x.com/_crisjav/status/2128203597745934750) ("24 of 24 passed", "Rollback 2.4.3, one click")

### R3. One element is the loudest
On a neutral field, one hue or one high-contrast control marks the selection or the action: a blue outline on the shared slot, orange chips on grey, one orange accent per line drawing, a single white pill on a dark card. Do not add a second accent.
Backed by: `examples/2026-12-02-PostiauxCharles-2128120147001163989.md` (source https://x.com/PostiauxCharles/status/2128120147001163989) · `examples/2026-11-12-designbyaron-2120901935129657517.md` (source https://x.com/designbyaron/status/2120901935129657517) · `examples/2026-12-03-_crisjav-2128203597745934750.md` (source https://x.com/_crisjav/status/2128203597745934750) · `examples/2026-12-03-leodev-2128258242983940245.md` (source https://x.com/leodev/status/2128258242983940245) (one orange element per drawing; one real button beside the install pill)

### R4. Motion states a fact about the interaction
Animate to show progress, state or stability: hold-to-delete heat, a switch that changes the scene, a toggle that leaves the tabs where they are, a waveform that turns into text, a card that resolves into its success state. Not to decorate scroll.
Backed by: `examples/2026-11-03-kshvbgde-2117502283894362219.md` (source https://x.com/kshvbgde/status/2117502283894362219) · `examples/2026-11-11-AidiSummer-2120499148252438985.md` (source https://x.com/AidiSummer/status/2120499148252438985) · `examples/2026-11-21-diegohaz-2124186265461707055.md` (source https://x.com/diegohaz/status/2124186265461707055) · `examples/2026-11-25-sucodeee-2125331380058091832.md` (source https://x.com/sucodeee/status/2125331380058091832) · `examples/2026-12-03-_crisjav-2128203597745934750.md` (source https://x.com/_crisjav/status/2128203597745934750) · `examples/2026-11-12-kshvbgde-2120782192385355974.md` (source https://x.com/kshvbgde/status/2120782192385355974)

### R5. Give the product its own world
Build visuals from the product's subject: its vocabulary as pattern, its landscape as the control, a camera move through its setting, line art in one language, a mascot that reacts on hover. No stock hero.
Backed by: `examples/2026-11-12-designbyaron-2120901935129657517.md` (source https://x.com/designbyaron/status/2120901935129657517) · `examples/2026-11-11-AidiSummer-2120499148252438985.md` (source https://x.com/AidiSummer/status/2120499148252438985) · `examples/2026-10-01-winglee-2105712328272675109.md` (source https://x.com/winglee/status/2105712328272675109) · `examples/2026-11-26-MengTo-2125995984400654658.md` (source https://x.com/MengTo/status/2125995984400654658) · `examples/2026-12-03-leodev-2128258242983940245.md` (source https://x.com/leodev/status/2128258242983940245)

### R6. Big, confident type on a quiet field
One headline in a single face, few other elements, generous space; small pills for secondary controls.
Backed by: `examples/2026-11-12-designbyaron-2120901935129657517.md` (source https://x.com/designbyaron/status/2120901935129657517) · `examples/2026-11-26-MengTo-2125995984400654658.md` (source https://x.com/MengTo/status/2125995984400654658) · `examples/2026-12-03-leodev-2128258242983940245.md` (source https://x.com/leodev/status/2128258242983940245)

## 3. Watching (one example each; promote when a second card agrees)
- Show variants A and B side by side, labelled, and say which you picked: `examples/2026-11-25-sucodeee-2125331380058091832.md` (source https://x.com/sucodeee/status/2125331380058091832).
- Voice waveform that hands its particles to the transcribed text: `examples/2026-11-25-sucodeee-2125331380058091832.md` (source https://x.com/sucodeee/status/2125331380058091832) (inspiration saved in `snapshots/Jakubantalik-2123457524070273426.md`).
- Line-art isometric illustrations in one language with one orange accent replacing a 3D hero: `examples/2026-12-03-leodev-2128258242983940245.md` (source https://x.com/leodev/status/2128258242983940245).
- Time-of-day control that re-lights a 3D scene while the UI stays fixed: `examples/2026-11-26-MengTo-2125995984400654658.md` (source https://x.com/MengTo/status/2125995984400654658).
- Slow-motion (0.1x) annotated breakdown with a measurable label ("0 px") as the acceptance test: `examples/2026-11-21-diegohaz-2124186265461707055.md` (source https://x.com/diegohaz/status/2124186265461707055).

## 4. Never (AI-slop patterns)
Sourced from skills Shashank bookmarked. The source texts are saved verbatim in `snapshots/never-sources/` (see `ATTRIBUTION.md` there for licences). Each line below was re-checked against those files on 6 Dec 2026; the file after each line names the passage.
- Accenting a single word or phrase in a headline (one word in italic, bold or a different colour); all-caps labels; unnecessary typographic labels above content; numbered markers (01 / 02 / 03) when the content is not a sequence. `anthropic-frontend-design-SKILL.md`, "Avoid these default typographic treatments" and "Visual structure is information".
- Default palettes and kits used without a reason: warm cream (~#F4F1EA) with a high-contrast serif and a terracotta accent (~#D97757); near-black with one acid-green or vermilion accent; broadsheet layouts with hairline rules and zero radius; identical rounded cards with one radius and the same grey shadow; template chrome (tracked ALL-CAPS eyebrow over every heading, middle-dot meta strings, "WORD — fragment" labels, tinted near-black, mono small labels, "→" on every link). The brief's own words win: if the brief asks for one of these looks, do it. Same file, "Process" (the numbered list of five clusters).
- Fade-and-slide-up entrance on every section and hover transitions on every card. Same file, "Design principles" (motion paragraph); also `emilkowalski-skills-README.md` (remove-animations: "fade-ins on every section").
- Tooltips that delay every time: the first tooltip delays, adjacent ones in a group open instantly with no animation. `emilkowalski-emil-design-eng-SKILL.md`, "Tooltips: skip delay on subsequent hovers".
- Ease-in on UI motion, especially entrances. Use ease-out (strong custom curve, e.g. `cubic-bezier(0.23, 1, 0.32, 1)`); ease-in-out for things moving on screen. `emilkowalski-animate-SKILL.md` ("Never `ease-in` on UI") and `emilkowalski-emil-design-eng-SKILL.md`.
- Pending that looks the same as active; title and button fighting for the eye (one should win); decorative pulsing dots. Impeccable's own demo lists the tells "AI beige, italic serif, side-tab, pulsing dot" and critiques "Pending looks the same as Active" and "Title and button fight for the eye. Only one should win." `impeccable-style-homepage-text.txt`.
- Invented metrics, testimonials, logo walls or case-study counts; facts are never inferred, and a picture not supplied is a stand-in in a slot, not a made-up photo. `nutlope-hallmark-SKILL.md` (rule 8: "Never an invented metric, testimonial, logo wall or case-study count.") and `nutlope-hallmark-README.md`.
- Shader grounds, scroll scenes and procedural 3D on pages that are not software, tech or gaming (cafes, shops, hotels, studios and other services get none); at most one effect per page, within a small WebGL-context budget, with static phone and reduced-motion fallbacks. `leonxlnx-taste-skill-SKILL.md` and `leonxlnx-taste-skill-README.md` (FAQ: "When does a page get shaders or scroll effects?").

## 5. Pre-ship checklist
- [ ] Open in a browser at about 390px and 1440px wide: no horizontal scroll, nothing clipped.
- [ ] Toggle every collapsible panel or sidebar: nothing else moves (R4, 2124186265461707055).
- [ ] Each decorative texture or animation has an off switch and stops under `prefers-reduced-motion` (R1).
- [ ] Body text contrast at least 4.5:1, large text 3:1; a visible focus ring on every control.
- [ ] One primary action per screen; pending and active states differ.
- [ ] Entering elements use ease-out; no section-by-section fade on scroll.
- [ ] Test empty, one item, 500 items, a 60-character name.
- [ ] Reserve space for images and async content so layout does not shift.
- [ ] No invented numbers, testimonials, logo walls or case-study counts; unsupplied pictures are stand-ins.
- [ ] If the palette is a "Never" default, the brief justifies it in one sentence.
- [ ] Name the example card ids you borrowed from.

## 6. Maintenance note
A rule needs 2+ agreeing cards; otherwise it goes under Watching. Only actual design examples become cards or rules (see "What counts"). Every card must be self-contained: full post text, thread replies, quoted post, tweet screenshot (`<handle>-<id>-tweet.png`), all photos, the video as mp4 with 3-6 keyframes, and a snapshot of every linked page (`snapshots/`). New bookmarks arrive as cards plus rule proposals in a PR for Shashank to review; never merge automatically. Neon will rewrite this file; keep ids, local paths and source URLs on every rule. See `HANDOFF.md` for the nightly job.

---
name: design-taste
description: Use when building or reviewing any UI, landing page, app chrome, motion or visual asset, to apply taste rules learned from Shashank's bookmarked design examples.
---

# design-taste

Rules here come from design examples Shashank bookmarked on X. Source of truth: private repo `shashankanil/design-skill` (clone at `/workspace/design-skill`); relative paths below (`examples/`, `taste-log.md`, `sources.md`) are in that repo. If the clone is missing, `env -u GH_TOKEN gh repo clone shashankanil/design-skill /workspace/design-skill`. Every rule is backed by 2+ example cards in `examples/`; each card links its source post.

## What counts
Only actual design examples: a UI, motion, visual, layout, or product/hardware design that is shown in the post and can be learned from. Announcements, tool/skill/plugin lists, design-model news and opinion without a shown design are not examples (see `sources.md`, "Skipped").

## 1. How to use
1. Name what you are making, then find cards by tag:
   `grep -l "tags:.*dither" examples/*.md` (also: `dark`, `light`, `landing-page`, `tool-ui`, `app-shell`, `motion`, `component`, `branding`, `typography`, `texture`, `3d`, `hero`, `destructive-action`, `data-viz`, `hardware`).
2. Open the matching cards and their images in `examples/media/` (paths are in each card's frontmatter). Read "What to steal" and "Where it applies".
3. Apply the rules below; say which card ids you borrowed from.
4. Snippets in cards are reconstructions, not the authors' code.
5. Read `taste-log.md` for Shashank's own A/B picks; they outrank anything here.

## 2. Taste rules
Each rule lists backing cards (id -> source URL).

### R1. Texture is the surface
Use dither, dot-grid or letter-grid for backgrounds, bars and empty states instead of gradients or shadows. Keep text on flat panels. Give animated texture an off switch and honour `prefers-reduced-motion`.
Backed by: 2128203597745934750 https://x.com/_crisjav/status/2128203597745934750 (author offered a toggle) · 2123935510276288717 https://x.com/morrre_dsgn/status/2123935510276288717 · 2105712328272675109 https://x.com/winglee/status/2105712328272675109 · 2120901935129657517 https://x.com/designbyaron/status/2120901935129657517 · 2120782192385355974 https://x.com/kshvbgde/status/2120782192385355974

### R2. Glanceable: one number or shape, then a sentence that states the consequence
Lead with one big value or one visual, align like things, and close with a plain sentence or action ("Caches are using 46.8 GB...", "Night for London (05:00)...", "Your 412 links and 38 collections go with it.").
Backed by: 2120782192385355974 https://x.com/kshvbgde/status/2120782192385355974 · 2128120147001163989 https://x.com/PostiauxCharles/status/2128120147001163989 · 2117502283894362219 https://x.com/kshvbgde/status/2117502283894362219 · 2128203597745934750 https://x.com/_crisjav/status/2128203597745934750 ("24 of 24 passed")

### R3. One element is the loudest
On a neutral field, one hue or one high-contrast control marks the selection or the action: a blue outline on the shared slot, orange chips on grey, a single white pill on a dark card. Do not add a second accent.
Backed by: 2128120147001163989 https://x.com/PostiauxCharles/status/2128120147001163989 · 2120901935129657517 https://x.com/designbyaron/status/2120901935129657517 · 2128203597745934750 https://x.com/_crisjav/status/2128203597745934750 · 2128258242983940245 https://x.com/leodev/status/2128258242983940245 (white Sign up, "before" frame)

### R4. Motion states a fact about the interaction
Animate to show progress, state or stability: hold-to-delete heat, a switch that changes the scene, a toggle that leaves the tabs where they are. Not to decorate scroll.
Backed by: 2117502283894362219 https://x.com/kshvbgde/status/2117502283894362219 · 2120499148252438985 https://x.com/AidiSummer/status/2120499148252438985 · 2124186265461707055 https://x.com/diegohaz/status/2124186265461707055

### R5. Give the product its own world
Build visuals from the product's subject: its vocabulary as pattern, its landscape as the control, a camera move through its setting, a mascot that reacts on hover. No stock hero.
Backed by: 2120901935129657517 https://x.com/designbyaron/status/2120901935129657517 · 2120499148252438985 https://x.com/AidiSummer/status/2120499148252438985 · 2105712328272675109 https://x.com/winglee/status/2105712328272675109 · 2125995984400654658 https://x.com/MengTo/status/2125995984400654658 · 2128258242983940245 https://x.com/leodev/status/2128258242983940245 (day-4 quote: https://x.com/leodev/status/2112942644196516135)

### R6. Big, confident type on a quiet field
One headline in a single face, few other elements, generous space; small pills for secondary controls.
Backed by: 2120901935129657517 https://x.com/designbyaron/status/2120901935129657517 · 2125995984400654658 https://x.com/MengTo/status/2125995984400654658 · 2128258242983940245 https://x.com/leodev/status/2128258242983940245

## 3. Watching (one example each; promote when a second card agrees)
- Chrome that eats content: 1448282300945416193 https://x.com/RjeyTech/status/1448282300945416193 (a display notch; the post only asks the question).
- Design the object around its moment of use: 2125963673420079234 https://x.com/Wilf_Lin/status/2125963673420079234 (under-desk laptop dock; hardware, may not belong here).
- Scroll-scrubbed image sequence for a hero object: 2010358938693427673 https://x.com/PrajwalTomar_/status/2010358938693427673
- Show variants A and B side by side and pick: 2125331380058091832 https://x.com/sucodeee/status/2125331380058091832 (difference not visible in the still).

## 4. Never (AI-slop patterns)
Sourced from skills Shashank bookmarked (https://x.com/samuelbushii/status/2126343336160055689, https://x.com/samuelbushii/status/2128508141612519484). Quotes are paraphrased from the repos' text read on 6 Dec 2026; re-verify when rewriting.
- One italic or coloured word in a headline; ALL-CAPS eyebrow labels on everything; numbered markers when the content is not a sequence. https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md
- Default palettes used without a reason: cream plus terracotta, acid-green on black. Same source. (If the subject earns it, say why.)
- Fade-and-slide on every section; delaying every tooltip. https://github.com/emilkowalski/skills
- Ease-in on elements that enter. Use ease-out. https://github.com/emilkowalski/skills
- Pending and active states that look the same; two equal primary actions on one screen; pulsing dots as decoration. https://impeccable.style
- Invented photos, logos or facts. https://github.com/Nutlope/hallmark
- Shaders and heavy effects on pages that are not tech or gaming; no reduced-motion fallback. https://github.com/Leonxlnx/taste-skill

## 5. Pre-ship checklist
- [ ] Open in a browser at about 390px and 1440px wide: no horizontal scroll, nothing clipped.
- [ ] Toggle every collapsible panel or sidebar: nothing else moves (R4, 2124186265461707055).
- [ ] Each decorative texture or animation has an off switch and stops under `prefers-reduced-motion` (R1).
- [ ] Body text contrast at least 4.5:1, large text 3:1; a visible focus ring on every control.
- [ ] One primary action per screen; pending and active states differ.
- [ ] Entering elements use ease-out; no section-by-section fade on scroll.
- [ ] Test empty, one item, 500 items, a 60-character name.
- [ ] Reserve space for images and async content so layout does not shift.
- [ ] No invented photos, logos, numbers or testimonials.
- [ ] If the palette is a "Never" default, the brief justifies it in one sentence.
- [ ] Name the example card ids you borrowed from.

## 6. Maintenance note
A rule needs 2+ agreeing cards; otherwise it goes under Watching. Only actual design examples become cards or rules (see "What counts"). New bookmarks arrive as cards plus rule proposals in a PR for Shashank to review; never merge automatically. Neon will rewrite this file; keep ids and URLs on every rule.

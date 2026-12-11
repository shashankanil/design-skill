---
name: design-taste
description: Use when building or reviewing any UI, landing page, app chrome, motion, or visual asset to apply taste rules, anti-slop guardrails, and pre-ship checks learned from Shashank's bookmarked design examples.
---

# design-taste

Taste rules distilled from real UI, motion, typography, and brand examples curated in this skill (`examples/`, `snapshots/`, `taste-log.md`). Every rule is backed by 2+ example cards.

**Everything needed is stored locally.** Each card contains the full post text, author thread replies, quoted post, tweet screenshot, photos, video keyframes, and local snapshots of linked pages (`snapshots/`). Treat external URLs as attribution only—do not rely on opening them.

## 1. Workflow

### Build mode (creating or redesigning UI)
1. **Route your task**: Pick the matching row in the [Task-to-Rule Routing](#2-task-to-rule-routing) table, or find cards by core tag:
   `grep -l "tags:.*<tag>" examples/*.md`
   (Core tags: `dither`, `dark`, `light`, `landing-page`, `tool-ui`, `app-shell`, `motion`, `component`, `branding`, `typography`, `texture`, `3d`, `hero`, `destructive-action`, `data-viz`, `waveform`, `line-art`.)
2. **Check `taste-log.md`**: Read the **Shashank's picks** table first. Any explicit pick there outranks bookmark-derived rules below. (Ignore rows under *Author reference picks* or empty templates.)
3. **Read matching cards (text first)**: Open the relevant `examples/*.md` cards and read **The look and motion**, **What to steal**, and **Where it applies**. Only open screenshots (`examples/media/*-tweet.png`) or keyframes (`examples/media/keyframes/*.jpg`) when visual proportions, color, or motion detail remain ambiguous—do not burn context opening raw `.mp4` files unless strictly needed.
4. **Apply rules & guardrails**: Follow R1–R6 (respecting each rule's *When to skip* boundary) and avoid every pattern in [Never](#5-never-ai-slop-patterns). Note that code snippets inside cards are reconstructions unless explicitly marked *"from the author's open skill"*.
5. **Verify & cite**: Run the [Pre-ship checklist](#6-pre-ship-checklist) and state which card IDs you borrowed from.

### Review mode (auditing an existing UI or PR)
1. **Check violations first**: Scan the UI against [Never](#5-never-ai-slop-patterns) and the [Pre-ship checklist](#6-pre-ship-checklist). Flag concrete failures (layout shift on toggle, competing accents, `ease-in` entrances, invented metrics, missing reduced-motion fallbacks).
2. **Score against R1–R6**: Identify where the UI loses hierarchy, glanceability, or motion clarity—without forcing R1 texture or R5 custom worlds onto screens where they don't belong.
3. **Prescribe with cards**: For each major fix, cite a specific card ID from the [Card Index](#7-card-index) that demonstrates the target pattern.

## 2. Task-to-Rule Routing

| What you are building or reviewing | Primary rules | Start with these cards |
| --- | --- | --- |
| Landing page / hero section | R5, R6, R3 | `2128258242983940245`, `2125995984400654658`, `2120901935129657517` |
| Dashboard / tool UI / usage or data summary | R2, R3, R1 | `2120782192385355974`, `2128120147001163989` |
| App shell / sidebar / tabs / native chrome | R4, R1, R3 | `2124186265461707055`, `2105712328272675109` |
| Confirmation / deploy / destructive action | R4, R2, R3 | `2117502283894362219`, `2128203597745934750` |
| Interactive control / toggle / voice input | R4, R5, R1 | `2120499148252438985`, `2125331380058091832` |
| Story-led brand or craft page (scroll chapters) | R5, R6, R3 | `2130355135712743776`, `2130405009238139291`, `2125995984400654658` |
| Brand visual / launch graphic / background | R1, R5, R6 | `2120901935129657517`, `2123935510276288717` |

## 3. Taste Rules

### R1. Texture is the surface
Use dither, dot-grid, letter-grid, or particle waveforms for backgrounds, progress bars, empty states, and state transitions instead of generic gradients or heavy drop shadows. Keep resting text on flat, readable panels. Always give animated texture an off switch and honor `prefers-reduced-motion` (drop particles and glow first; keep progress fills and hover states).
- **When to skip**: Dense forms, data tables, settings pages, or plain utility screens where texture competes with scannability.
- **Cards**: `2128203597745934750`, `2123935510276288717`, `2105712328272675109`, `2120901935129657517`, `2120782192385355974`, `2125331380058091832`

### R2. Glanceable: one number or shape, then a sentence stating the consequence
Lead with one large value or clear visual, align comparable items, and close with a plain-English sentence or direct action (e.g., *"Caches are using 46.8 GB..."*, *"Night for London (05:00)..."*, *"Your 412 links and 38 collections go with it."*, *"24 of 24 passed"* / *"Rollback 2.4.3, one click"*).
- **Cards**: `2120782192385355974`, `2128120147001163989`, `2117502283894362219`, `2128203597745934750`

### R3. One element is the loudest
On a neutral field, one hue or one high-contrast control marks the selection or primary action: a single blue outline on the shared slot, orange chips on grey, one orange accent per line drawing, or a single white pill on a dark card. Do not add a competing second accent.
- **Cards**: `2128120147001163989`, `2120901935129657517`, `2128203597745934750`, `2128258242983940245`

### R4. Motion states a fact about the interaction
Animate only to show progress, state change, or layout stability: hold-to-delete heat, a switch that changes the scene, a sidebar toggle that leaves tabs completely still (`0 px` shift), a waveform that hands off into text, or a card resolving into its success state. Never animate purely to decorate scroll.
- **Cards**: `2117502283894362219`, `2120499148252438985`, `2124186265461707055`, `2125331380058091832`, `2128203597745934750`, `2120782192385355974`

### R5. Give the product its own world
Build visuals from the product's actual subject: its vocabulary as pattern, its landscape as the control, a camera move through its setting, bespoke line art in one consistent language, or a mascot that reacts on hover. No stock heroes.
- **Balance with R6 & Never**: Keep surrounding chrome quiet, and never use shaders, scroll scenes, or procedural 3D on non-software/tech/gaming sites (cafes, shops, hotels, studios, or general services).
- **Cards**: `2120901935129657517`, `2120499148252438985`, `2105712328272675109`, `2125995984400654658`, `2128258242983940245`, `2130405009238139291`, `2130355135712743776`

### R6. Big, confident type on a quiet field
Use one headline in a single typeface, few competing elements, generous negative space, and small pills for secondary controls.
- **Cards**: `2120901935129657517`, `2125995984400654658`, `2128258242983940245`, `2130355135712743776`

## 4. Watching (single example; promote when a second card agrees)

- Present A and B variants side by side, clearly labeled, and state which you picked (`2125331380058091832`).
- Voice waveform that hands its particles directly into the transcribed text (`2125331380058091832`; inspiration in `snapshots/Jakubantalik-2123457524070273426.md`).
- Isometric line-art illustrations in one consistent language with a single orange accent replacing a 3D hero (`2128258242983940245`).
- Time-of-day control that re-lights a 3D scene while UI chrome stays fixed (`2125995984400654658`).
- Scroll story in 2–3 cut-out image planes: a title-card cover with no chrome, then one chapter per step or product, chrome reduced to a corner wordmark and 1–2 pills (`2130355135712743776`, `2130405009238139291`). Both come from the same open skill (`snapshots/github-google-gemini-demolab-nano-banana-parallax.md`), so they count as one source, and both are non-tech brand sites, which the Never item *Misplaced shaders / 3D* forbids. Promote only after an independent card agrees and Shashank decides whether illustrated image-plane parallax is exempt from that item.
- One craft material as the rendering style for every illustration, pattern and the wordmark (cross-stitch, `2130405009238139291`).
- Slow-motion (0.1x) annotated breakdown with a measurable label (`0 px`) as the motion acceptance test (`2124186265461707055`).

## 5. Never (AI-slop patterns)

Verified against verbatim sources in `snapshots/never-sources/` (see `snapshots/never-sources/ATTRIBUTION.md`). **The brief's own words win**: if the user explicitly requests one of these aesthetics, follow the brief and note the exception in one sentence.

- **Headline gimmicks & label clutter**: Accenting a single word in a headline (one word in italic, bold, or a different color); tracked ALL-CAPS eyebrow labels above every heading; unnecessary labels above content; numbered markers (`01 / 02 / 03`) on non-sequential items. (`anthropic-frontend-design-SKILL.md`)
- **Unmotivated default kits**: Warm cream (`~#F4F1EA`) + high-contrast serif + terracotta (`~#D97757`); near-black + acid-green or vermilion; broadsheet hairline rules with zero radius; identical rounded cards with uniform grey shadows; template chrome (middle-dot meta strings, `"WORD — fragment"` labels, mono micro-labels, `"→"` on every link). (`anthropic-frontend-design-SKILL.md`)
- **Gratuitous scroll/hover motion**: Fade-and-slide-up entrances on every section and uniform hover lifts on every card. (`anthropic-frontend-design-SKILL.md`, `emilkowalski-skills-README.md`)
- **Repeated tooltip delays**: Only the first tooltip in a group delays; adjacent tooltips open instantly with no animation. (`emilkowalski-emil-design-eng-SKILL.md`)
- **`ease-in` on UI motion**: Never use `ease-in`, especially on entrances. Use strong `ease-out` (e.g., `cubic-bezier(0.23, 1, 0.32, 1)`) for entrances and `ease-in-out` for on-screen movement. (`emilkowalski-animate-SKILL.md`, `emilkowalski-emil-design-eng-SKILL.md`)
- **Ambiguous states & competing hierarchy**: Pending states that look identical to active states; title and button fighting for attention; decorative pulsing status dots. (`impeccable-style-homepage-text.txt`)
- **Fabricated proof**: Invented metrics, testimonials, logo walls, or case-study counts. Never infer facts; use clean stand-in slots when real photography isn't supplied. (`nutlope-hallmark-SKILL.md`, `nutlope-hallmark-README.md`)
- **Misplaced shaders / 3D**: Shader grounds, scroll scenes, or procedural 3D on non-software/tech/gaming pages. Even when appropriate, use at most one effect per page within a small WebGL budget, with static mobile and reduced-motion fallbacks. (`leonxlnx-taste-skill-SKILL.md`, `leonxlnx-taste-skill-README.md`)

## 6. Pre-ship Checklist

- [ ] Tested at ~390px and 1440px wide: no horizontal scroll, nothing clipped.
- [ ] Toggled every collapsible panel or sidebar: surrounding controls do not shift (R4, `2124186265461707055`).
- [ ] Every decorative texture or animation has an off switch and stops under `prefers-reduced-motion` (R1).
- [ ] Body text contrast ≥ 4.5:1, large text ≥ 3:1, and visible focus rings on every interactive control.
- [ ] One primary action per screen; pending and active states are visually distinct.
- [ ] Entering elements use `ease-out`; no section-by-section fade-in on scroll.
- [ ] Checked edge states: empty, 1 item, 500 items, and a 60-character name.
- [ ] Space is reserved for images and async content to prevent layout shift.
- [ ] Zero invented metrics, testimonials, logo walls, or case-study counts; unsupplied images are stand-ins.
- [ ] If any "Never" palette or pattern is used, the brief justifies it in one sentence.
- [ ] Cited the example card IDs borrowed from.

## 7. Card Index

| ID | Example | Core tags | Local path | Source (attribution only) |
| --- | --- | --- | --- | --- |
| `2105712328272675109` | GPUI native chat app & dither empty state | `light`, `dither` | `examples/2026-10-01-winglee-2105712328272675109.md` | https://x.com/winglee/status/2105712328272675109 |
| `2117502283894362219` | Hold-to-delete account heat & consequence copy | `light`, `motion`, `destructive-action` | `examples/2026-11-03-kshvbgde-2117502283894362219.md` | https://x.com/kshvbgde/status/2117502283894362219 |
| `2120499148252438985` | Seasonal scene switch with sound | `light`, `component`, `motion` | `examples/2026-11-11-AidiSummer-2120499148252438985.md` | https://x.com/AidiSummer/status/2120499148252438985 |
| `2120901935129657517` | Glyph/text pattern branding (ArkLink) | `dark`, `branding`, `typography`, `texture` | `examples/2026-11-12-designbyaron-2120901935129657517.md` | https://x.com/designbyaron/status/2120901935129657517 |
| `2120782192385355974` | Glanceable storage scanner with pixel bars | `dark`, `tool-ui`, `data-viz`, `dither`, `motion` | `examples/2026-11-12-kshvbgde-2120782192385355974.md` | https://x.com/kshvbgde/status/2120782192385355974 |
| `2124186265461707055` | Zero-shift sidebar toggle (app shell) | `dark`, `app-shell`, `motion` | `examples/2026-11-21-diegohaz-2124186265461707055.md` | https://x.com/diegohaz/status/2124186265461707055 |
| `2123935510276288717` | Dither & halftone backgrounds | `texture`, `dither` | `examples/2026-11-21-morrre_dsgn-2123935510276288717.md` | https://x.com/morrre_dsgn/status/2123935510276288717 |
| `2125331380058091832` | A/B voice input waveform to text | `dark`, `component`, `waveform`, `dither`, `motion` | `examples/2026-11-25-sucodeee-2125331380058091832.md` | https://x.com/sucodeee/status/2125331380058091832 |
| `2125995984400654658` | Endless three.js motorcycle ride ("Cloud Pass") | `landing-page`, `3d`, `hero`, `motion` | `examples/2026-11-26-MengTo-2125995984400654658.md` | https://x.com/MengTo/status/2125995984400654658 |
| `2128120147001163989` | Timezone meeting planner | `dark`, `tool-ui`, `data-viz` | `examples/2026-12-02-PostiauxCharles-2128120147001163989.md` | https://x.com/PostiauxCharles/status/2128120147001163989 |
| `2128203597745934750` | Dither wave state transitions on dark cards | `dark`, `dither`, `texture`, `motion` | `examples/2026-12-03-_crisjav-2128203597745934750.md` | https://x.com/_crisjav/status/2128203597745934750 |
| `2128258242983940245` | Instabox landing-page redesign (line art) | `dark`, `landing-page`, `hero`, `line-art` | `examples/2026-12-03-leodev-2128258242983940245.md` | https://x.com/leodev/status/2128258242983940245 |
| `2130355135712743776` | Kazemori layered illustrated scroll story (washi and kites) | `light`, `landing-page`, `hero`, `motion`, `typography` | `examples/2026-12-08-JackWoth98-2130355135712743776.md` | https://x.com/JackWoth98/status/2130355135712743776 |
| `2130405009238139291` | Veil & Bloom cross-stitch fragrance scroll story | `dark`, `light`, `landing-page`, `hero`, `texture`, `branding`, `motion` | `examples/2026-12-09-thtbee_-2130405009238139291.md` | https://x.com/thtbee_/status/2130405009238139291 |

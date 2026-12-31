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
   (Core tags: `dither`, `dark`, `light`, `landing-page`, `product-ui`, `tool-ui`, `app-shell`, `motion`, `component`, `branding`, `typography`, `texture`, `3d`, `hero`, `destructive-action`, `data-viz`, `waveform`, `line-art`.)
2. **Check `taste-log.md`**: Read the **Shashank's picks** table first. Any explicit pick there outranks bookmark-derived rules below. (Ignore rows under *Author reference picks* or empty templates.)
3. **Read matching cards (text first)**: Open the relevant `examples/*.md` cards and read **The look and motion**, **What to steal**, and **Where it applies**. Only open screenshots (`examples/media/*-tweet.png`) or keyframes (`examples/media/keyframes/*.jpg`) when visual proportions, color, or motion detail remain ambiguous—do not burn context opening raw `.mp4` files unless strictly needed.
4. **Apply rules & guardrails**: Follow R1–R9 (respecting each rule's *When to skip* boundary) and avoid every pattern in [Never](#5-never-ai-slop-patterns). Note that code snippets inside cards are reconstructions unless explicitly marked *"from the author's open skill"* or *"from the author's open source"*.
5. **Verify & cite**: Run the [Pre-ship checklist](#6-pre-ship-checklist) and state which card IDs you borrowed from.

### Review mode (auditing an existing UI or PR)
1. **Check violations first**: Scan the UI against [Never](#5-never-ai-slop-patterns) and the [Pre-ship checklist](#6-pre-ship-checklist). Flag concrete failures (layout shift on toggle, competing accents, `ease-in` entrances, invented metrics, missing reduced-motion fallbacks).
2. **Score against R1–R9**: Identify where the UI loses hierarchy, glanceability, or motion clarity—without forcing R1 texture or R5 custom worlds onto screens where they don't belong.
3. **Prescribe with cards**: For each major fix, cite a specific card ID from the [Card Index](#7-card-index) that demonstrates the target pattern.

## 2. Task-to-Rule Routing

| What you are building or reviewing | Primary rules | Start with these cards |
| --- | --- | --- |
| Landing page / hero section | R5, R7, R6, R3 | `2128258242983940245`, `2131046813415170149`, `2125995984400654658`, `2120901935129657517` |
| Product hero or launch film that shows the real UI | R7, R5, R6 | `2131046813415170149`, `2130729364656709791`, `2131033191956000855`, `2130735479788372340`, `2136514671033331735` |
| Dashboard / tool UI / usage or data summary | R2, R3, R1 | `2120782192385355974`, `2128120147001163989`, `2131033191956000855`, `2131419411852493147`, `2132864395357442438`, `2134237364851740680`, `2135028312904814732`, `2136624883949842679`, `2137500366803714526` |
| Progress / loading / several jobs running | R1, R4, R2 | `2131007582081040889`, `2120782192385355974`, `2128203597745934750` |
| App shell / sidebar / tabs / native chrome | R4, R1, R2, R3 | `2124186265461707055`, `2134237364851740680`, `2105712328272675109`, `2137500366803714526` |
| Confirmation / deploy / destructive action | R4, R2, R3 | `2117502283894362219`, `2128203597745934750`, `2135028312904814732` |
| Interactive control / toggle / voice input / mobile onboarding | R4, R5, R3, R1, R8 | `2120499148252438985`, `2125331380058091832`, `2136280056049856848`, `2134559676234969494`, `2135347831326302366`, `2135028312904814732`, `2138587958630285533` |
| Story-led brand or craft page (scroll chapters) | R5, R6, R3, R9 | `2130355135712743776`, `2130405009238139291`, `2125995984400654658`, `2137254338087338438` |
| Brand visual / launch graphic / background | R1, R5, R6 | `2120901935129657517`, `2123935510276288717`, `2131033191956000855`, `2131178477298864165`, `2136514671033331735`, `2137254338087338438` |
| Interactive scientific or technical visualization (simulation, renderer, explainer) | R8, R3, R4 | `2131825651758125216`, `2132864395357442438` |
| Series of products, merch or collection chapters | R9, R5, R6 | `2137269023096336678`, `2130405009238139291`, `2136624883949842679`, `2138213062759084507` |
| AI chat / generative answers | R2, R1, R4, R5, R9 | `2138213062759084507`, `2105712328272675109`, `2136280056049856848` |

## 3. Taste Rules

### R1. Texture is the surface
Use dither, halftone, dot-grid, letter-grid, or particle waveforms for backgrounds, hero objects, progress fills, empty states, and state transitions instead of generic gradients or heavy drop shadows. Keep resting text on flat, readable panels. Always give animated texture an off switch and honor `prefers-reduced-motion` (drop particles and glow first; keep progress fills and hover states).
- **When to skip**: Dense forms, data tables, settings pages, or plain utility screens where texture competes with scannability.
- **Cards**: `2128203597745934750`, `2123935510276288717`, `2105712328272675109`, `2120901935129657517`, `2120782192385355974`, `2125331380058091832`, `2131007582081040889`, `2131033191956000855`, `2131178477298864165`, `2132864395357442438`, `2134237364851740680`, `2135028312904814732`, `2135661345726947384`, `2136049172000469145`, `2136514671033331735`, `2136280056049856848`, `2137500366803714526`, `2137254338087338438`, `2138213062759084507`

### R2. Glanceable: one number or shape, then a sentence stating the consequence
Lead with one large value or clear visual, align comparable items, and close with a plain-English sentence or direct action (e.g., *"Caches are using 46.8 GB..."*, *"Night for London (05:00)..."*, *"Your 412 links and 38 collections go with it."*, *"24 of 24 passed"* / *"Rollback 2.4.3, one click"*, *"34.3B"* / *"+5.2% this month"*).
- **Cards**: `2120782192385355974`, `2128120147001163989`, `2117502283894362219`, `2128203597745934750`, `2131033191956000855`, `2131007582081040889`, `2131419411852493147`, `2134237364851740680`, `2135028312904814732`, `2135661345726947384`, `2136049172000469145`, `2136624883949842679`, `2137500366803714526`, `2138587958630285533`, `2138213062759084507`

### R3. One element is the loudest
On a neutral field, one hue or one high-contrast control marks the selection or primary action: a single blue outline on the shared slot, orange chips on grey, one orange accent per line drawing, a single white pill on a dark card. Do not add a competing second accent.
- **Cards**: `2128120147001163989`, `2120901935129657517`, `2128203597745934750`, `2128258242983940245`, `2131033191956000855`, `2130735479788372340`, `2131419411852493147`, `2132864395357442438`, `2131825651758125216`, `2134237364851740680`, `2134559676234969494`, `2135028312904814732`, `2135661345726947384`, `2136049172000469145`, `2138587958630285533`

### R4. Motion states a fact about the interaction
Animate only to show progress, state change, or layout stability: hold-to-delete heat, a switch that changes the scene, a sidebar toggle that leaves tabs completely still (`0 px` shift), a waveform that hands off into text, a card resolving into its success state, a template disk that slides into the computer and opens the template page, or seed shapes that assemble into a cloud as a slider moves and settle on their true positions. Never animate purely to decorate scroll.
- **Cards**: `2117502283894362219`, `2120499148252438985`, `2124186265461707055`, `2125331380058091832`, `2128203597745934750`, `2120782192385355974`, `2131007582081040889`, `2131046813415170149`, `2132864395357442438`, `2131825651758125216`, `2135028312904814732`, `2135347831326302366`, `2135661345726947384`, `2136049172000469145`, `2136280056049856848`, `2137254338087338438`, `2138587958630285533`, `2138213062759084507`

### R5. Give the product its own world
Build visuals from the product's actual subject: its vocabulary as pattern, its landscape as the control, a camera move through its setting, bespoke line art in one consistent language, or a mascot that reacts on hover. No stock heroes.
- **Balance with R6 & Never**: Keep surrounding chrome quiet, and never use shaders, scroll scenes, or procedural 3D on non-software/tech/gaming sites (cafes, shops, hotels, studios, or general services).
- **Cards**: `2120901935129657517`, `2120499148252438985`, `2105712328272675109`, `2125995984400654658`, `2128258242983940245`, `2130405009238139291`, `2130355135712743776`, `2131046813415170149`, `2130735479788372340`, `2131033191956000855`, `2134559676234969494`, `2135347831326302366`, `2136514671033331735`, `2137269023096336678`, `2137254338087338438`, `2138587958630285533`, `2138213062759084507`

### R6. Big, confident type on a quiet field
Use one headline in a single typeface, few competing elements, generous negative space, and small pills for secondary controls.
- **Cards**: `2120901935129657517`, `2125995984400654658`, `2128258242983940245`, `2130355135712743776`, `2131046813415170149`, `2131033191956000855`, `2134559676234969494`, `2135347831326302366`, `2136624883949842679`, `2138213062759084507`

### R7. Put the real UI inside the art
Show the actual product UI, crisp and readable, set into the hero art or scene: a device floating in a world made from what the product makes, a dashboard sitting behind foreground hills, UI cards on the brand texture, phone mockups that are the live front-end rather than PNGs. The art carries the mood; the UI carries the proof. Art may overlap the UI's edge for depth, never its content.
- **When to skip**: Brand or craft pages with no software UI. The art still follows R5: stock statues and generic landscapes are not the product's world.
- **Cards**: `2131046813415170149`, `2130729364656709791`, `2131033191956000855`, `2130735479788372340`, `2136514671033331735`

### R8. Same subject, new condition
When a control changes a condition (the light, the time of day, the scenario), keep the same subject, marks and chrome on screen, so what changes is that condition's effect: re-light the same object, or move the same marks to their new positions, instead of swapping in a new scene or redrawing the chart. The control itself does not reset the camera, axes or layout; motion already running, such as a slow camera drift, may continue.
- **When to skip**: Controls that change the subject itself (another cloud family, another dataset) may reset the framing. Reset cleanly rather than keep a camera that no longer fits.
- **Cards**: `2125995984400654658`, `2131825651758125216`, `2132864395357442438`, `2135028312904814732`, `2138587958630285533`

### R9. One frame for a series
When presenting a series (products, merch, chapters, recap slides), repeat the same layout and placement for every item and vary the artwork, palette or content within it. Ten garments shown as worn-in-context on the left and a product shot on the same neutral ground on the right, three brand chapters with copy left and object right, and recap slides with headline and chart each read as one collection.
- **When to skip**: A single hero or unrelated screens that serve different tasks.
- **Cards**: `2137269023096336678`, `2130405009238139291`, `2136624883949842679`, `2138213062759084507`

## 4. Watching (single example; promote when a second card agrees)

- Present A and B variants side by side, clearly labeled, and state which you picked (`2125331380058091832`).
- Voice waveform that hands its particles directly into the transcribed text (`2125331380058091832`; inspiration in `snapshots/Jakubantalik-2123457524070273426.md`).
- Isometric line-art illustrations in one consistent language with a single orange accent replacing a 3D hero (`2128258242983940245`).
- Scroll story in 2–3 cut-out image planes: a title-card cover with no chrome, then one chapter per step or product, chrome reduced to a corner wordmark and 1–2 pills (`2130355135712743776`, `2130405009238139291`). Both come from the same open skill (`snapshots/github-google-gemini-demolab-nano-banana-parallax.md`), so they count as one source, and both are non-tech brand sites, which the Never item *Misplaced shaders / 3D* forbids. Promote only after an independent card agrees and Shashank decides whether illustrated image-plane parallax is exempt from that item.
- One craft material as the rendering style for every illustration, pattern and the wordmark (cross-stitch, `2130405009238139291`).
- Write the landing as a story arc first (what it is → why different → why safe → start), then allow at most two "wow" moments and keep everything else calm (`2131046813415170149`).
- Countable texture: every dot or dash is a stated unit ("each dash is 10M proofs", "each dot is a node"), explained in one footnote (`2131033191956000855`).
- One texture material per concurrent job, so parallel progress bars differ by pattern, not only hue (`2131007582081040889`).
- Slow-motion (0.1x) annotated breakdown with a measurable label (`0 px`) as the motion acceptance test (`2124186265461707055`).
- Notched dial gauge: fine notches in one accent hue over a neutral track, one big number and a short label in the middle; the fill sweeps with no bounce and ruler ticks brighten as it passes; the gallery also offers patterned and dither fills (`2131419411852493147`).
- One pixel or tile unit as the whole motion vocabulary of a brand film (dot-matrix globe, symbol-tile tunnel, orbiting squares on thin dotted paths): flat pastel units on grainy near-black, with a hard cut to an off-white world. The post names no product, so there is no product world behind it yet (`2131178477298864165`).
- Brush to filter a chart: drag a dashed box, a live range label pinned to its edge ("7.5%–8.9% · $52–$188"), marks outside dim, release zooms the axes to the box (`2132864395357442438`).
- Pipeline inspector that explains from live data and says what is approximated: numbered diagnostic views in build order (seed geometry → distance field → voxels → erosion → shadows → scattering → composite), each with a heading, a formula, a data line, a graph read back from the live buffers, and only the controls that stage uses; a Compare slider wipes between the stage and the final image with a thin divider. Derive on-screen numbers from the code (Cloud Lab computes its counts and graph live but types its grid sizes as strings), and name the paper behind each term, where the code approximates it, and what is not simulated ("no fluid solver") (`2131825651758125216`).
- Option previews on the user's own subject: the Lighting picker re-renders each rig on the current formation and settings in a separate small context, so the main view is not interrupted (`2131825651758125216`).
- Point at the thing to set it: drag in the sky to place the sun (pointer → azimuth and elevation); exact sliders stay in the Adjust panel, and the tool's label follows the rig (Sun → Moon) (`2131825651758125216`).
- Cheap while dragging, sharp at rest: low quality and a smaller pixel budget during an edit, average frames when paused and stop drawing once converged; reduced motion starts paused, and no WebGL 2 shows a message plus a film. Cloud Lab has no static mobile fallback, which the Never list still asks for (`2131825651758125216`).
- Live workspace sidebar: pair quiet navigation with 1–2 domain-specific glanceable micro-widgets (dot-matrix heatmap, tick-bar target, pipeline bar, sparklines, or mini waveform player) and a pinned primary CTA or operational footer inside a ~240–280px neutral rail (`2134237364851740680`).
- Single-CTA mobile onboarding rhythm: keep every step on the same white canvas with one pinned dark pill CTA and one muted reassurance line beneath it (*"Change these anytime"*), reserving color for a single tactile centerpiece per screen (`2134559676234969494`).
- 2D-to-3D POV preview with a floating 2D HUD: tilt a 2D seat or floor-plan selector smoothly into eye-level 3D view while keeping a translucent 2D mini-map at the bottom so users can switch positions without leaving preview (`2135028312904814732`).
- Persistent 3D hero artifact across states: carry one physicalized object (a sticker-covered suitcase) continuously across loading, home hero, bottom-sheet picker, and reward slap-on so the product feels like one continuous space (`2135347831326302366`).

- Collapsed-to-expanded agent swimlane card: a compact summary row (title, progress pill, runtime, overlapping 3×3 pixel-glyph agent avatars) expanding into a scrolling Gantt timeline with a live playhead, orthogonal handoff connectors, and a 2×2 metadata footer (`2135661345726947384`).
- Borderless TUI telemetry with dot-matrix waveforms and ASCII train progress bars: one plain-English thermal verdict (`"getting warm"` → `"fine"`), monochrome chrome with color reserved for pressure peaks, and ASCII locomotive tracks that explicitly label `"slowed"` or `"waiting"` jobs (`2136049172000469145`).
- One mascot carried through every scene of a brand film: hard cuts between an icon orbit, a product screen, a folded-paper scene and a scrolling category list, tied together by the same character, ending on a quiet lockup (mascot, wordmark with one coloured full stop, URL in small grey type) (`2136514671033331735`).
- One finding per slide in a recap story: each full-bleed slide is a new flat colour with a faint grid, the headline is a sentence with the number in it, one small line gives the raw figure, and the chart is drawn from blocks, dots or tiles; ends on a persona and a stat collage (`2136624883949842679`).

- Fixed illustrated banner pinned above a scrolling, narrow text column: the banner dissolves into a new scene in the same rendering style for each section, and its edges fade into the page as sparse pixels (`2137254338087338438`).
- Merch with a quiet front and an expressive back: a small chest wordmark, and one large back graphic built from the brand mark in the garment's own material (appliqué, knit, piping, print) (`2137269023096336678`).
- Nested sidebar navigation drawn as a thin branching guide, with dark readable child labels and right-aligned counts; the redesign fixes spacing and alignment before changing icons and colours (`2137500366803714526`).

- Sunlight rendered onto the seat map: as a flight advances on the satellite map, the same 3D seats change from pale to amber light; the selected seat turns blue, its column letter gets a white circle, and the pinned button names the seat ("Choose seat 31F") (`2138587958630285533`).
- Live answer while typing: a small dotted shape above the chat input grows into the answer before sending; dots rearrange to explain the result, such as one disc splitting into four for a shared bill (`2138213062759084507`).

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
| `2130729364656709791` | Art-directed SaaS heroes: classical art and landscapes behind real UI | `light`, `dark`, `landing-page`, `hero`, `product-ui`, `typography` | `examples/2026-12-09-uisabor-2130729364656709791.md` | https://x.com/uisabor/status/2130729364656709791 |
| `2130735479788372340` | Clonk launch teaser: product UI floating in the world it makes | `dark`, `hero`, `motion`, `3d`, `product-ui` | `examples/2026-12-10-0xPaulius-2130735479788372340.md` | https://x.com/0xPaulius/status/2130735479788372340 |
| `2131007582081040889` | Texture progress cards: one material per task | `dark`, `component`, `texture`, `motion`, `data-viz` | `examples/2026-12-10-abu_uiuxdesign-2131007582081040889.md` | https://x.com/abu_uiuxdesign/status/2131007582081040889 |
| `2131033191956000855` | Fermah halftone glass ribbon brand motion and UI cards | `dark`, `light`, `branding`, `dither`, `texture`, `data-viz`, `tool-ui`, `motion`, `3d`, `product-ui` | `examples/2026-12-10-AdelineAstraOS-2131033191956000855.md` | https://x.com/AdelineAstraOS/status/2131033191956000855 |
| `2131046813415170149` | tuyo landing: floppy-disk templates, mascots, code-built mockups | `light`, `landing-page`, `hero`, `motion`, `branding`, `product-ui` | `examples/2026-12-10-owisixseven-2131046813415170149.md` | https://x.com/owisixseven/status/2131046813415170149 |
| `2131419411852493147` | Bklit UI notched gauges: one number in a dial | `dark`, `light`, `component`, `data-viz`, `texture`, `dither`, `tool-ui` | `examples/2026-12-11-uixmat-2131419411852493147.md` | https://x.com/uixmat/status/2131419411852493147 |
| `2131178477298864165` | Dot-and-tile brand motion: globe, tunnel and orbit from one pixel unit | `dark`, `light`, `dither`, `texture`, `motion`, `branding`, `3d` | `examples/2026-12-11-madtirth-2131178477298864165.md` | https://x.com/madtirth/status/2131178477298864165 |
| `2132864395357442438` | Particle DCF chart: scenario reflow and brush-to-zoom | `dark`, `data-viz`, `tool-ui`, `motion`, `texture` | `examples/2026-12-15-UXzadriel-2132864395357442438.md` | https://x.com/UXzadriel/status/2132864395357442438 |
| `2131825651758125216` | Cloud Lab: volumetric clouds with a stage-by-stage inspector, re-lighting and flight | `dark`, `3d`, `data-viz`, `tool-ui`, `motion` | `examples/2026-12-13-OdinLovis-2131825651758125216.md` | https://x.com/OdinLovis/status/2131825651758125216 |
| `2134237364851740680` | Live workspace sidebars: 10 domain-tailored rails with micro-widgets | `light`, `dark`, `app-shell`, `tool-ui`, `data-viz`, `dither`, `waveform` | `examples/2026-12-19-stopslopai-2134237364851740680.md` | https://x.com/stopslopai/status/2134237364851740680 |
| `2134559676234969494` | Milo AI companion mobile onboarding: 6 white screens, tactile mascots | `light`, `product-ui`, `motion`, `component`, `typography`, `branding` | `examples/2026-12-20-heysatya_-2134559676234969494.md` | https://x.com/heysatya_/status/2134559676234969494 |
| `2135028312904814732` | Four dark-mode interactions: caffeine dot-matrix chart, 3D cinema seat POV, lift-to-pay, permissions graph | `dark`, `product-ui`, `tool-ui`, `data-viz`, `dither`, `motion`, `component`, `3d` | `examples/2026-12-21-PostiauxCharles-2135028312904814732.md` | https://x.com/PostiauxCharles/status/2135028312904814732 |
| `2135347831326302366` | Travel app interactions: persistent 3D sticker suitcase across sheet, loading, and reward | `light`, `product-ui`, `motion`, `3d`, `component`, `typography`, `branding` | `examples/2026-12-22-PostiauxCharles-2135347831326302366.md` | https://x.com/PostiauxCharles/status/2135347831326302366 |
| `2135661345726947384` | Agent swimlane card (collapsed summary to Gantt handoff timeline) | `dark`, `light`, `component`, `tool-ui`, `motion`, `data-viz` | `examples/2026-12-23-flohoeller-2135661345726947384.md` | https://x.com/flohoeller/status/2135661345726947384 |
| `2136049172000469145` | Ahenobarbus TUI: dot-matrix CPU/heat telemetry and ASCII train job bars | `dark`, `tool-ui`, `data-viz`, `dither`, `motion`, `typography` | `examples/2026-12-24-farilyaz-2136049172000469145.md` | https://x.com/farilyaz/status/2136049172000469145 |
| `2136514671033331735` | Cue brand film: one mascot through every scene, orbit of UI glyphs, black end lockup | `branding`, `motion`, `dark`, `light`, `component`, `product-ui`, `typography` | `examples/2026-12-25-Alok619308-2136514671033331735.md` | https://x.com/Alok619308/status/2136514671033331735 |
| `2136280056049856848` | Voice AI input, A/B: character-heap and dot-matrix waveforms handing particles into the transcript | `component`, `dark`, `ab-test`, `input`, `voice`, `waveform`, `particles`, `dither`, `motion` | `examples/2026-12-25-linziyan0410-2136280056049856848.md` | https://x.com/linziyan0410/status/2136280056049856848 |
| `2136624883949842679` | T3 Code Wrapped: one finding per slide, a new flat colour per slide, block-and-dot charts | `data-viz`, `wrapped`, `color`, `typography`, `charts`, `motion`, `summary` | `examples/2026-12-26-theo-2136624883949842679.md` | https://x.com/theo/status/2136624883949842679 |
| `2137254338087338438` | funinkina.com: fixed stippled landscape banner morphing between sections on scroll | `light`, `landing-page`, `hero`, `motion`, `texture`, `dither`, `typography`, `portfolio` | `examples/2026-12-27-funinkina-2137254338087338438.md` | https://x.com/funinkina/status/2137254338087338438 |
| `2137269023096336678` | AI-brand merch: small chest marks, large back graphics, repeated worn-and-flat diptych | `branding`, `texture`, `typography`, `line-art`, `product-design`, `merch` | `examples/2026-12-28-ethanplusai-2137269023096336678.md` | https://x.com/ethanplusai/status/2137269023096336678 |
| `2137500366803714526` | FinTrack dashboard redesign: measured spacing fixes, tinted sidebar and dotted balance chart | `light`, `product-ui`, `tool-ui`, `app-shell`, `data-viz`, `dither`, `motion`, `before-after` | `examples/2026-12-28-stopslopai-2137500366803714526.md` | https://x.com/stopslopai/status/2137500366803714526 |
| `2138587958630285533` | Flight seat picker: sunlight moves across the cabin as the flight advances | `dark`, `product-ui`, `component`, `motion`, `3d` | `examples/2026-12-31-PostiauxCharles-2138587958630285533.md` | https://x.com/PostiauxCharles/status/2138587958630285533 |
| `2138213062759084507` | AI chat: dotted answer illustrations form while the user types | `light`, `dark`, `product-ui`, `component`, `motion`, `texture`, `data-viz`, `typography` | `examples/2026-12-31-startlinebuilds-2138213062759084507.md` | https://x.com/startlinebuilds/status/2138213062759084507 |

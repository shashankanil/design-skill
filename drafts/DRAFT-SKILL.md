> Draft material only. It predates the strict audit; parts cite cut posts (Rjey, Wilf, Prajwal) and are not rules.

<!-- DRAFT: earlier ui-design-craft draft, NOT final, NOT reviewed. Superseded by the hybrid plan in HANDOFF.md (name will be design-taste). Rules here are single-source claims; many cite linked skills, not the bookmarks' images. -->
---
name: ui-design-craft
description: >-
  Use when building or revising UI, a landing page, visual motion, or app
  chrome — typography, spacing, sidebars, taste, and anti-slop checks drawn
  from the owner's X design bookmarks.
---

# UI design craft

These are checkable rules from design posts bookmarked on the owner's X account, plus the articles and skills those posts link to. Apply them when you are building or revising an interface. They do not replace an existing design system, and they are not a theme pack. If a rule fights a written brand system, the brand system wins.

Cite the source post when a choice comes from one. Full list: `sources.md`.

## Before you draw

- Name the subject, the audience, and the one job of this screen. Visual choices come from that, not from a default kit. Design is a set of decisions fitted to a goal and an industry, not typography and grids in the abstract. ([Juice-1](https://x.com/skirano/status/2128907172826288167), [tryjuice.ai/manifesto](https://tryjuice.ai/manifesto); [Anthropic frontend-design](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md) via [this](https://x.com/samuelbushii/status/2126343336160055689))
- If a design system already exists, obey it. A model can rebuild an expensive-looking scroll in minutes; that is enough for an MVP, not a substitute for a real system. ([Prajwal Tomar](https://x.com/PrajwalTomar_/status/2010358938693427673))
- Give the product a personality that belongs to it. A cloud-sandbox company can have mascots that move on hover and actual clouds on the page — not a generic SaaS hero. ([leodev, day 4](https://x.com/leodev/status/2112942644196516135), [day 5](https://x.com/leodev/status/2128258242983940245))

## App chrome and layout

- A sidebar toggle must not jump the rest of the app shell. Reserve the width, overlay, or animate the column without shifting the content origin. Dynamic tabs plus a collapsible sidebar is the pattern to study. ([Haz](https://x.com/diegohaz/status/2124186265461707055))
- Do not add chrome that steals the content area. Users feel a notch, a fat status column, or a wasted side rail immediately. ([RjeyTech](https://x.com/RjeyTech/status/1448282300945416193))
- Tool UIs — planners, scanners, consoles — should make the job glanceable and feel worth using, not like a settings dump. ([timezone planner](https://x.com/PostiauxCharles/status/2128120147001163989), [storage scanner](https://x.com/kshvbgde/status/2120782192385355974))
- Fix layout shift at the cause (reserved space, stable metrics) rather than hiding it with a fade. ([Haz](https://x.com/diegohaz/status/2124186265461707055); Emil Kowalski `fix-layout-shift` via [this](https://x.com/samuelbushii/status/2128508141612519484))
- Stress the UI with worst-case data before you ship: long names, empty lists, huge counts, one-letter names, overflowing labels. (Emil `break-ui` via the same post)

## Type, brand, and surface

- Letterforms and glyphs can *be* the brand, not a logo pasted on a stock layout. Explore repeating typographic patterns before you reach for a generic mark. ([designbyaron](https://x.com/designbyaron/status/2120901935129657517))
- Backgrounds and texture do real work. A dark UI can use dither or pixel-wave texture; if the texture can distract, give a control to turn it off. ([morrre](https://x.com/morrre_dsgn/status/2123935510276288717), [dither waves](https://x.com/_crisjav/status/2128203597745934750), [free at UX Pilot Labs](https://uxpilot.ai/labs), toggle offered in a follow-up reply by the author)
- Do not use typographic slop: one italic or colored word in a headline, ALL-CAPS eyebrows above every heading, fake `01 / 02 / 03` markers when the content is not a sequence, or line lengths much over 80 characters. ([Anthropic frontend-design](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md), [Impeccable](https://impeccable.style), [Hallmark](https://github.com/Nutlope/hallmark) via [this](https://x.com/samuelbushii/status/2126343336160055689) and [this](https://x.com/samuelbushii/status/2128508141612519484))

## Motion and interaction

- Motion should answer a person's action, or be one orchestrated moment. Do not fade-and-slide every section, delay every tooltip in a group, or animate keyboard shortcuts. Enter animations use ease-out, not ease-in. Prefer a semi-transparent shadow over a hard border when the goal is depth. ([Emil Kowalski skills](https://github.com/emilkowalski/skills) via [this](https://x.com/samuelbushii/status/2128508141612519484); Anthropic frontend-design)
- A control can carry meaning: a switch that moves you through seasons, with sound; account deletion as a considered visual moment, not a generic confirm dialog. ([AidiSummer](https://x.com/AidiSummer/status/2120499148252438985), [kshvbgde](https://x.com/kshvbgde/status/2117502283894362219))
- Spatial motion (parallax, fisheye, scroll-dolly) is for a specific journey, not garnish. Cap WebGL, and ship a static fallback for phones and `prefers-reduced-motion`. ([MengTo](https://x.com/MengTo/status/2125995984400654658), [Cloud Pass](https://threeui.com/cloud-pass); Taste Skill's WebGL cap via [this](https://x.com/samuelbushii/status/2126343336160055689))
- Gestures track the finger 1:1, keep release velocity, and can be caught mid-animation. (Emil `gestures` via [this](https://x.com/samuelbushii/status/2128508141612519484))
- Honor `prefers-reduced-motion`. This is a floor, not a polish pass. (Hallmark Floor, Taste Skill, Anthropic frontend-design)

## Design engineering

- If you are choosing a desktop stack for how it looks, the bar is native-quality chrome, not default Electron or Tauri blandness. ([winglee](https://x.com/winglee/status/2105712328272675109))
- Polish the small utility as if it were the product. If you would not want to use the storage scanner, the details are not done. Then be willing to rebuild it natively. ([scanner](https://x.com/kshvbgde/status/2120782192385355974))
- Build and look at the component in a real browser, then change it in place. Do not ship from a CSS review alone. ([Bluma](https://bluma.design) via [sucodeee](https://x.com/sucodeee/status/2125331380058091832); browser checks in Hallmark, Taste Skill, and Impeccable)
- For a physical or hardware object, design around the actual device and the moment of connect or eject, not a generic enclosure. ([Wilf Lin](https://x.com/Wilf_Lin/status/2125963673420079234))

## AI-generated UI: fail these and start over

A general coding model regresses to the mean. Run a taste pass — this skill, a slop lint, or a design-taste review — before merge. Treat a vendor's own "slop-free" benchmark as a claim, not proof. ([Juice-1](https://x.com/skirano/status/2128907172826288167), [Slop Off](https://tryjuice.ai/slop-off))

Do not ship if you see:

- A warm cream background (near `#F4F1EA`) with terracotta or clay accents, or a near-black field with one acid-green, used regardless of the brief
- The SaaS-card kit: identical rounded cards, one radius on everything, the same soft grey shadow, gradient washes as decoration
- AI beige, italic serif used as a "premium" tell, pulsing status dots, or side-tabs as default chrome
- A hero that is a big number, a small label, and a gradient, unless that really is the content
- An email signup at the end of every page, or a form that says thanks without sending
- Invented photographs, fake addresses, or stock passed off as the product
- Pending and Active (or any two states that need different next actions) looking the same
- A title and a button fighting for the eye when one action should win
- Copy that sells instead of naming the action (`Submit` instead of `Save changes`; vague apologetic errors; empty states with no next step)

Sources for this list: [Impeccable](https://impeccable.style) (62 detector checks, `/impeccable polish`), [Hallmark](https://github.com/Nutlope/hallmark) (Floor / Reflex / Finish gates), [Taste Skill](https://github.com/Leonxlnx/taste-skill), [Anthropic frontend-design](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md), all bookmarked via [Nov 27](https://x.com/samuelbushii/status/2126343336160055689) and [Dec 3](https://x.com/samuelbushii/status/2128508141612519484). Also [Uizze](https://uizze.com) and [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) from those posts — use them as references, do not install five overlapping skills and hope.

## Process

1. Write a short plan: 4–6 named hex colors, type roles, a one-sentence layout plus an ASCII wireframe, and one memorable element with everything around it quiet.
2. Review the plan against the brief. If you would produce the same plan for any other product, revise that part and say why.
3. Build with real content and real numbers. Nothing invented.
4. Check in a real browser at a mobile width and a desktop width: contrast, visible focus, reduced motion, layout shift, empty and overflow states.
5. Record the decisions in `DESIGN.md` so the next pass does not regress. (Impeccable `/document`, Emil `learn-taste`)

Do not stack every design skill the bookmarks mention. Extract the rule, apply it, and move on.

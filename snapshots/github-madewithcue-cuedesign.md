# GitHub - madewithcue/cuedesign: 75+ free React components, for everyone who can't afford premium but deserves quality. 400+ pro ones on cue · GitHub

- Source URL: https://github.com/madewithcue/cuedesign
- Final URL: https://github.com/madewithcue/cuedesign
- Fetched: 2026-12-26 (IST)
- Rendered screenshot: [media/github-madewithcue-cuedesign-hero.jpg](media/github-madewithcue-cuedesign-hero.jpg)

---

Skip to content
Navigation Menu
Products
Developers
Businesses
Resources
Pricing
Search
/
Sign in
Sign up
madewithcue
cuedesign
Repository navigation
Code
Issues
Pull requests
Actions
Projects
Security and quality
Insights
cuedesign
Public
Notifications
Fork23
 (23)
Star236
 (236)
main
1 Branch
0 Tags
Code
Latest commit
madewithcue
and
claude
License: credit is required
1853d27
 · 
History
18 Commits
Folders and files
Name	Last commit message	Last commit date

assets
	
README: remove the old Cue icon
	

components
	
License: credit is required
	

scripts
	
License: credit is required
	

LICENSE
	
License: credit is required
	

README.md
	
License: credit is required
	

registry.json
	
Add a shadcn registry: install any React component with one command
	
Repository files navigation
README
License

Cue free components

77 free UI components for React and the web. Each one comes with its code and the AI prompt to rebuild it.

   

Website · Live previews · Cue Sounds

These 77 are free, forever. They're my contribution for everyone who can't afford premium resources but still deserves quality.

Building something bigger? See 400+ pro components on cuedesign.space →

Why Cue
One file each. Copy a .tsx file into your project and it works. No design system to install.
A prompt for every component. Paste PROMPT.md into Cursor, Claude Code, v0 or Bolt and get the same component rebuilt in your stack.
Made to drop in. Most components show a demo on a grey page. In your app pass backdrop={false} and you get just the component.
Props for everything. Text, images, colours and timing are props, and every action has an on... callback.
Use a component

Every React component installs with the shadcn CLI. It copies the code into your project and adds the packages it needs:

npx shadcn@latest add madewithcue/cuedesign/agent-budget

Change agent-budget to the folder name of the component you want. The full command is under each component below.

Then render it with your own content. In most components backdrop={false} removes the demo background:

import AgentBudget from "@/components/AgentBudget";

export default function Page() {
  return <AgentBudget backdrop={false} />;
}

No shadcn? Open a folder in components/, copy the .tsx file into your app (React 18 or 19) and install any package imported at the top.

Prefer to build it yourself? Paste the folder's PROMPT.md into your AI coding agent.

New

The latest free components, newest first.

Preview	Component	Added
	Agent Budget
A small card that shows what each AI model has spent. Drag the line to change the limit, and the agent stops and asks before it goes over.	2026-12-26
	Radial Wave Day/Night CTA
A button that sends a ring of colour across the page and turns it from light to dark, with letters that ripple to invite the press.	2026-12-26
	Drip Share
A photo that melts at its edge into liquid share drops for WhatsApp, Gmail, X, Telegram and copy, in light and dark themes.	2026-12-26
	Coupon Wave
An order card with a discount code field that sends a liquid rainbow ripple across the card when the code is applied, in light and dark themes.	2026-12-25
	AgentFleet Branch Tree
A draggable branch-tree visualization of an AI agent fleet with live spend, model logos, approvals, and run simulation.	2026-12-25
	Team Sprint Progress Graph
A card showing per-person sprint progress lines with avatar endpoints, task lists, and add/toggle task controls in light or dark mode.	2026-12-25
	AI Email Edit Review
An email draft window where AI-suggested phrase edits can be accepted or rejected inline with animated diffs and undo.	2026-12-24
	Bell Notification Panel
A header bell with a sliding-tab panel for approving, declining, replying to, or opening notifications inline.	2026-12-24
Components

By category, newest first.

3D & WebGL
Preview	Component	Stack
	Cloth Card
Description: This is a picture printed on a piece of woven cloth that hangs from two pins. It runs a real cloth simulation: The cloth sags between the pins and sways in a soft wind. It ripples when the mouse sweeps across it. You can grab it and drag to stretch it. Tap it and the pins let go. The cloth falls away and the next picture drops in on new pins. The fabric has a fine plain weave and a soft sheen that catches the light on the folds.
npx shadcn@latest add madewithcue/cuedesign/cloth-card	
	Portal Card Flythrough
A glass card revealing a layered 3D dusk world that turns toward the cursor and flies through on click into an immersive look-around scene.
npx shadcn@latest add madewithcue/cuedesign/portal-card-flythrough	React, TypeScript, Three.js
	GlassButterfly Interactive Sculpture
A physically-rendered 3D glass butterfly with flapping wings that floats, turns, and reacts to mouse or touch input.
npx shadcn@latest add madewithcue/cuedesign/glassbutterfly-interactive-sculpture	React, TypeScript, Three.js
	Interactive Card Sphere
A draggable, flickable sphere of flat SVG/HTML cards that coasts to a stop with one hero card centered, no photos or gradients.
npx shadcn@latest add madewithcue/cuedesign/interactive-card-sphere	React, TypeScript
	Nomad Studio Cinematic Intro
A three-stage cinematic intro—hand-drawn mark, draggable 3D iPod, and 3D camera handoff—dissolving into an infinite draggable grid of looping film tiles.
npx shadcn@latest add madewithcue/cuedesign/nomad-studio-cinematic-intro	React, TypeScript, Three.js
	3D Book Carousel Reading Mode
A perspective-driven CSS 3D shelf of books that morphs spines into covers as you scroll, opening into a two-phase rise-and-swing reading spread.
npx shadcn@latest add madewithcue/cuedesign/3d-book-carousel-reading-mode	React, CSS
	Fisheye Chromatic Card Grid
An infinitely wrapping draggable 5×5 grid of image cards rendered in Three.js with a custom shader that bulges edges and splits RGB channels.
npx shadcn@latest add madewithcue/cuedesign/fisheye-chromatic-card-grid	Three.js, WebGL, GLSL
	3D Envelope Stamp Collector
Two tilted envelopes with opening doors, physics-arc stamp card flight, swap mechanics, and per-envelope color and texture controls.
npx shadcn@latest add madewithcue/cuedesign/3d-envelope-stamp-collector	React, TypeScript
	Helix Ribbon Portfolio Scroll
A looping 3D ribbon of poster cards threads through giant background typography, flowing on scroll or drag with a toggle to double-roller mode.
npx shadcn@latest add madewithcue/cuedesign/helix-ribbon-portfolio-scroll	React, TypeScript, Three.js
	Paper Fold Showcase
A single-poster editorial gallery where clicking triggers a diagonal cloth-physics paper fold rendered via custom shader, revealing the next chapter.
npx shadcn@latest add madewithcue/cuedesign/paper-fold-showcase	React, TypeScript, Three.js
Landing Sections
Preview	Component	Stack
	FAQ Card With Contact
A white FAQ card pairing a heading and blue contact button with numbered questions that expand into smoothly animated answers.
npx shadcn@latest add madewithcue/cuedesign/faq-card-with-contact	React, TypeScript
	MotionFlow Feature Grid Showcase
A three-card feature grid with masked split-line headline reveal, staggered fade-ups, and live animated UI mockups per card.
npx shadcn@latest add madewithcue/cuedesign/motionflow-feature-grid-showcase	CSS, JavaScript
	Stacker Style Bento Grid
A white-page features section with a masked headline reveal and a 3/2/2/3 bento grid of animated flowchart, profile, and network cards.
npx shadcn@latest add madewithcue/cuedesign/stacker-style-bento-grid	GSAP, ScrollTrigger, Tailwind CSS
	Split Panel Image-Synced FAQ/Features
A two-panel FAQ accordion where opening a question cross-fades a de-blurring poster-style image on the right using pure CSS grid-row transitions.
npx shadcn@latest add madewithcue/cuedesign/split-panel-image-synced-faq-features	HTML, CSS, JavaScript
	Flex-Grow Benefits Reveal
A four-card benefits row where hovering expands a card via flex-grow and cross-fades from a mosaic closed state to a detailed opened pane.
npx shadcn@latest add madewithcue/cuedesign/flex-grow-benefits-reveal	React, Tailwind CSS, CSS
	Sticky Cascade Services & Timeline
A sticky-cascade services deck with file-folder tab cards paired with a blur-reveal about section and scroll-drawn timeline.
npx shadcn@latest add madewithcue/cuedesign/sticky-cascade-services-timeline	React, Framer Motion, Tailwind CSS, Next.js
	Sticker Collage Peel Footer
A fixed blue footer with hand-drawn CSS stickers and a giant springy letter-pop wordmark is revealed as the main content peels upward on scroll.
npx shadcn@latest add madewithcue/cuedesign/sticker-collage-peel-footer	HTML, CSS, JavaScript, React
	Morphing Blob Testimonial Cards
A horizontal testimonial card row where each card reveals an organic, breathing gradient blob on hover, with live color-theme and light/dark toggles.
npx shadcn@latest add madewithcue/cuedesign/morphing-blob-testimonial-cards	React, TypeScript
Navigation
Preview	Component	Stack
	ShopMenu Header With Cart
A 42px shop navbar with three menu styles, an animated add-to-cart flight, and a full checkout flow in light and dark themes.
npx shadcn@latest add madewithcue/cuedesign/shopmenu-header-with-cart	React, TypeScript
	Magnetic Pill Tab Bar
A tab bar where a soft pill glides magnetically to the hovered item with springy edges and a short click sound.
npx shadcn@latest add madewithcue/cuedesign/magnetic-pill-tab-bar	React, TypeScript, Web Audio API
	Ascii Wordmark Footer Ripple
A footer with a full-width ASCII wordmark that scrambles on hover and ripples a blue theme-switch wave through its characters.
npx shadcn@latest add madewithcue/cuedesign/ascii-wordmark-footer-ripple	React, Canvas
	Layer Context Menu Preview
A dark right-click layer menu with animated tabs, sliding row highlight, and a live looping preview card for each action.
npx shadcn@latest add madewithcue/cuedesign/layer-context-menu-preview	React, TypeScript, CSS
	Upward Profile Menu
An account card in a sidebar that expands upward into a grouped menu with a sliding hover highlight and a light/dark/system theme switch.
npx shadcn@latest add madewithcue/cuedesign/upward-profile-menu	React
	Scrollspy Line Navigation
A fixed left-side nav of expanding line indicators that track scroll position and trigger custom eased smooth-scrolling to blog sections.
npx shadcn@latest add madewithcue/cuedesign/scrollspy-line-navigation	React, TypeScript
	Gradient-Ring Profile Dropdown
A hover-triggered profile dropdown with a gradient-ring avatar, staggered menu item slide-ins, a PRO badge, and a springy dark-mode toggle.
npx shadcn@latest add madewithcue/cuedesign/gradient-ring-profile-dropdown	React, TypeScript
	Expanding Pill Navbar System
A top-center capsule navbar that expands into a menu panel with theme switching, a live clock, and a background demo toggle.
npx shadcn@latest add madewithcue/cuedesign/expanding-pill-navbar-system	React, TypeScript
AI & Agents
Preview	Component	Stack
	Agent Budget
A small card that shows what each AI model has spent. Drag the line to change the limit, and the agent stops and asks before it goes over.
npx shadcn@latest add madewithcue/cuedesign/agent-budget	React, TypeScript, Canvas
	AgentFleet Branch Tree
A draggable branch-tree visualization of an AI agent fleet with live spend, model logos, approvals, and run simulation.
npx shadcn@latest add madewithcue/cuedesign/agentfleet-branch-tree	React, TypeScript
	AI Email Edit Review
An email draft window where AI-suggested phrase edits can be accepted or rejected inline with animated diffs and undo.
npx shadcn@latest add madewithcue/cuedesign/ai-email-edit-review	React, TypeScript
	Cloud Voice Orb
A talk-to-AI voice card with a soft blue orb that has white clouds slowly flowing inside it. Tap Talk and it splits into Mute, Pause and End. The orb swells with your voice while listening, swirls while thinking and turns lavender while speaking. You can drive the state and loudness from your app.
npx shadcn@latest add madewithcue/cuedesign/cloud-voice-orb	React, TypeScript, WebGL2
	Thinking Bot
An AI "working…" indicator with a tiny bot hiding in it. Three dots pulse next to a label like "Thinking", with a darker band gliding through its letters. When the agent moves to its next step, the label rolls to the new word (Reading, Searching, Writing) and a small bot pops out of the middle dot to act it out: Thinking: a light bulb pops on above its head. Reading: it puts on round glasses. Searching: it holds up a magnifier. Writing: it wears a tilted scholar cap. Then it hops back into the dot. Hover the dots and it peeks out with a random face: wink, happy, squint or surprised. You can drive it from your agent's real steps.
npx shadcn@latest add madewithcue/cuedesign/thinking-bot	
	Minimal AI Dev Workspace
A clean, off-white developer copilot workspace with sidebar navigation, chat history, and a code-aware chat input box.
npx shadcn@latest add madewithcue/cuedesign/minimal-ai-dev-workspace	HTML, CSS, JavaScript
	Dynamic Notch Activity Indicator
A macOS-style notch that morphs width and accent color to visualize live agent states like reading, writing, and running commands.
npx shadcn@latest add madewithcue/cuedesign/dynamic-notch-activity-indicator	React, CSS
Cards & Widgets
Preview	Component	Stack
	Painted Orb Sound Picker
A card pairing a shader-painted orb with an arced, scrollable list of sound names that play on selection or click.
npx shadcn@latest add madewithcue/cuedesign/painted-orb-sound-picker	React, TypeScript, WebGL2
	CD Peek Music Card
A white music card with a vinyl-like CD peeking from the top that spins, blurs with motion and expands into a full-card player on tap.
npx shadcn@latest add madewithcue/cuedesign/cd-peek-music-card	React, TypeScript, CSS
	Live Huddle Call Card
A live group-call card showing talking avatars that splits its Join button into mic, camera, share, and leave controls.
npx shadcn@latest add madewithcue/cuedesign/live-huddle-call-card	React, TypeScript
	Cell-to-Card Calendar Expansion
A themeable weekly calendar grid where clicking an event cell performs a FLIP animation into a centered detail card with backdrop blur.
npx shadcn@latest add madewithcue/cuedesign/cell-to-card-calendar-expansion	React, TypeScript
	Voice-Wired Day Planner Card
A filterable daily timeline card with completed/active/faded states, a dashed connector line, a voice-note waveform player, and a fully functional calendar modal.
npx shadcn@latest add madewithcue/cuedesign/voice-wired-day-planner-card	React, TypeScript
Forms & Inputs
Preview	Component	Stack
	SiteFill Brand Autofill Card
A white form card that scrapes a pasted website and fills brand fields one by one with shimmering, pixel-decoding text reveals.
npx shadcn@latest add madewithcue/cuedesign/sitefill-brand-autofill-card	React, CSS
	Blue Shade Star Rating
A draggable 1-5 star rating bar whose fill gradient deepens from pale to royal blue as value increases, with spring-popping stars.
npx shadcn@latest add madewithcue/cuedesign/blue-shade-star-rating	React, TypeScript
	Dynamic Island Feedback Notch
A header-mounted notch that drops down, expands into a hoverable emoji poll, then slides away after submission with mode and theme switching.
npx shadcn@latest add madewithcue/cuedesign/dynamic-island-feedback-notch	React, CSS
	Expandable Book Search Palette
An expandable search bar that reveals a filterable genre grid via a grid-rows accordion trick, styled with clean editorial typography.
npx shadcn@latest add madewithcue/cuedesign/expandable-book-search-palette	React, CSS
	Add Product Wizard Modal
A 4-step product-creation modal with drafts, drag-drop image upload, toggle settings, and an animated success screen.
npx shadcn@latest add madewithcue/cuedesign/add-product-wizard-modal	React, Next.js, CSS
Gallery & Images
Preview	Component	Stack
	Drip Share
A photo that melts at its edge into liquid share drops for WhatsApp, Gmail, X, Telegram and copy, in light and dark themes.
npx shadcn@latest add madewithcue/cuedesign/drip-share	React, TypeScript, WebGL
	Arc Fan Card Stack
A stacked deck of picture cards that fans into an arc on hover or focus, with clickable lift and numbered labels.
npx shadcn@latest add madewithcue/cuedesign/arc-fan-card-stack	React, TypeScript, CSS
	Pill Hover Lightbox
An image card that reveals a glass pill toolbar on hover and expands into a full-screen zoomable, draggable viewer on click.
npx shadcn@latest add madewithcue/cuedesign/pill-hover-lightbox	React, TypeScript
	Sketch-To-Photo Reveal Slider
A draggable before/after image slider where a hand-drawn pencil sketch morphs into the finished photo along a springy, bending divider line.
npx shadcn@latest add madewithcue/cuedesign/sketch-to-photo-reveal-slider	React, TypeScript, Canvas
	Phantom Infinite Gallery
An infinite draggable/throwable image grid with cursor spotlight, 3D arc tilt, and a typewriter-caption focus mode on click.
npx shadcn@latest add madewithcue/cuedesign/phantom-infinite-gallery	HTML, CSS, JavaScript
	Collapsing Cards Accordion
A five-image horizontal accordion where hovering a card expands it with smooth flex transitions while others collapse to vertical wordmarks.
npx shadcn@latest add madewithcue/cuedesign/collapsing-cards-accordion	HTML, CSS, JavaScript
Buttons
Preview	Component	Stack
	Radial Wave Day/Night CTA
A button that sends a ring of colour across the page and turns it from light to dark, with letters that ripple to invite the press.
npx shadcn@latest add madewithcue/cuedesign/radial-wave-day-night-cta	React, TypeScript, WebGL
	Morphing Pop Like Heart
A like button whose heart outline fills and morphs through a frame-accurate pop animation with a pink hover halo and tooltip.
npx shadcn@latest add madewithcue/cuedesign/morphing-pop-like-heart	React, TypeScript, CSS
	CopyPlus Dual Copy Button
A pixel-precise copy button with a dropdown for copying text only or text plus images, featuring an animated check state and swapping timestamp note.
npx shadcn@latest add madewithcue/cuedesign/copyplus-dual-copy-button	React, TypeScript
	Glossy Slider Call Button
A dark pill button whose acid-green slider expands on hover, swapping a dotted arrow icon for a phone icon while the label fades away.
npx shadcn@latest add madewithcue/cuedesign/glossy-slider-call-button	CSS
	Isometric Mechanical Keycap
A pure CSS/JS button styled as a physically extruded mechanical keycap in an isometric socket, with a snappy spring-press animation and theme-switchable colors.	HTML, CSS, JavaScript
Dashboards & Apps
Preview	Component	Stack
	Team Sprint Progress Graph
A card showing per-person sprint progress lines with avatar endpoints, task lists, and add/toggle task controls in light or dark mode.
npx shadcn@latest add madewithcue/cuedesign/team-sprint-progress-graph	React, TypeScript
	Expressive Mail Empty States
A mail app's empty and full folder screens come alive with an animated envelope, storage meter, and blur transitions between states.
npx shadcn@latest add madewithcue/cuedesign/expressive-mail-empty-states	React, TypeScript
	Cohort Retention Chart
An interactive cohort retention chart pairing a triangular heatmap grid with an above-grid curve, narrating insights through a dynamic headline.
npx shadcn@latest add madewithcue/cuedesign/cohort-retention-chart	React, TypeScript
Text Animations
Preview	Component	Stack
	Line-By-Line Scroll Reveal
A paragraph that splits into lines and rises into view on scroll, tinting into color with a staggered caption fade, reversible on scroll-up.
npx shadcn@latest add madewithcue/cuedesign/line-by-line-scroll-reveal	React, TypeScript
	Burn Reveal Text Scene
A scroll-pinned hero where paragraphs zoom in, hold, then dissolve glyph-by-glyph into fire with chromatic split and grain overlay.	HTML, CSS, JavaScript
	Dot-Matrix Cascade Typography
A canvas-based engine converts typed text into scanline dot arrays that cascade outward from a central axis with wave-eased timing and drifting hue color.
npx shadcn@latest add madewithcue/cuedesign/dot-matrix-cascade-typography	React, TypeScript
Hero Sections
Preview	Component	Stack
	Dot Matrix Charm Reveal
A full-screen hero where a glowing digit-matrix dissolves into a physically simulated 3D charm on a swinging chain.
npx shadcn@latest add madewithcue/cuedesign/dot-matrix-charm-reveal	React, TypeScript, Three.js
	Ferrum Infrastructure SaaS Hero
A fixed brushed-steel hero with a scrollable grey card that reveals word-by-word, anchored by character-blur H1 animation and a 4-column stat strip.
npx shadcn@latest add madewithcue/cuedesign/ferrum-infrastructure-saas-hero	React, TypeScript
Notifications & Feedback
Preview	Component	Stack
	Bell Notification Panel
A header bell with a sliding-tab panel for approving, declining, replying to, or opening notifications inline.
npx shadcn@latest add madewithcue/cuedesign/bell-notification-panel	React, TypeScript
	Notification Pile Drop
A folded stack of notification cards that drops open into a sequenced, bouncy list with edge blur and a collapsible toggle.
npx shadcn@latest add madewithcue/cuedesign/notification-pile-drop	React, TypeScript
Scroll Animations
Preview	Component	Stack
	Stacked Deck Scroll Reveal
A pinned scroll sequence where staggered cards stack, then fly out one by one to reveal an editorial case-study deck.
npx shadcn@latest add madewithcue/cuedesign/stacked-deck-scroll-reveal	GSAP, ScrollTrigger, Lenis, HTML/CSS
	Diagonal Field Journal Scroll
A pinned diagonal scroll through three vintage postage stamps, with a self-inking dotted trail and handwritten labels appearing like field notes.
npx shadcn@latest add madewithcue/cuedesign/diagonal-field-journal-scroll	React, TypeScript
Sign-up & Waitlist
Preview	Component	Stack
	SetupZoom Onboarding Flow
A multi-step onboarding card that visually zooms into a live inbox mockup to preview each setup answer, with light and dark themes.
npx shadcn@latest add madewithcue/cuedesign/setupzoom-onboarding-flow	React, TypeScript
	Orbit Welcome Pentagon Card
A square welcome card where five painted orbs fly in, ride a circle, spiral into a pentagon, then reveal a get-started prompt.
npx shadcn@latest add madewithcue/cuedesign/orbit-welcome-pentagon-card	React, TypeScript, WebGL2
Sliders & Marquees
Preview	Component	Stack
	Chained Spring Arc Carousel
A 10-card fanned wheel carousel where scroll input triggers a chained spring ripple, propagating tension outward from the leading card like a plucked string.
npx shadcn@latest add madewithcue/cuedesign/chained-spring-arc-carousel	HTML, CSS, JavaScript
	Tilt Stack Drop Cards
Seven portrait cards stacked with alternating tilts cycle forward via a downward drop-and-tumble, looping seamlessly with a teleport-reset trick.
npx shadcn@latest add madewithcue/cuedesign/tilt-stack-drop-cards	React, TypeScript
Commerce & Payments
Preview	Component	Stack
	Coupon Wave
An order card with a discount code field that sends a liquid rainbow ripple across the card when the code is applied, in light and dark themes.
npx shadcn@latest add madewithcue/cuedesign/coupon-wave	React, TypeScript, WebGL
	Expandable Product Grid
A calm, filterable product grid where the selected card expands in place to reveal details, with light and dark theme support.
npx shadcn@latest add madewithcue/cuedesign/expandable-product-grid	React, TypeScript
Full Pages
Preview	Component	Stack
	Phone-Shaped Magazine Reader
A phone-sized scrollable reading experience with cover, article view, parallax photos and a pull-to-reveal next-article transition.
npx shadcn@latest add madewithcue/cuedesign/phone-shaped-magazine-reader	React, TypeScript
Hover & Cursor
Preview	Component	Stack
	Mouse-Trail Image Bounce
Photos spawn and launch under the moving pointer, bounce once on the floor, tilt and drop away over centered text.
npx shadcn@latest add madewithcue/cuedesign/mouse-trail-image-bounce	React, TypeScript
Pricing
Preview	Component	Stack
	Lime Retainer Pricing & Reserve Modal
A two-tab retainer pricing block with a budget slider, chip selectors, and a drift-rotate modal entrance that feels alive without being fidgety.
npx shadcn@latest add madewithcue/cuedesign/lime-retainer-pricing-reserve-modal	React, TypeScript
Video & Audio
Preview	Component	Stack
	Synt-X Hardware Media Player
A pixel-perfect, physical-feeling audio-visual player device with debossed branding, dot-matrix grille, hardware buttons, and cursor-driven 3D tilt.
npx shadcn@latest add madewithcue/cuedesign/synt-x-hardware-media-player	HTML, CSS, JavaScript
Visual Effects
Preview	Component	Stack
	Gooey Liquid Feedback Drop
A scroll-triggered liquid blob simulated with a custom RAF physics engine and SVG gooey filter that bounces, morphs into a dark feedback modal, and rockets away on submit.	JavaScript, SVG, CSS, requestAnimationFrame
Need more?

You've seen the 77 free ones. There are 400+ pro components at cuedesign.space, each with live previews, full code and the AI prompt. Going Pro also keeps the free ones coming every week.

Browse all 400+ →

License

MIT + Commons Clause. See LICENSE.

Yes: use the components for free in any website, app or client project, including ones you sell.
Credit is required: add a visible link to cuedesign.space in your footer, about page, credits screen or README, and keep the Cue line at the top of each file.
No: don't sell or redistribute the components themselves, alone or in a kit, library or template pack.

The license covers the component code and prompts only. The avatar at the top of this page and the Cue name and logo are not part of it: © 2026 Alok Srivastava, all rights reserved. Please don't copy, edit or reuse them.

Demo photos in the components link to third-party images and are there for the demo only. They are not covered by the license; replace them with your own.

About

75+ free React components, for everyone who can't afford premium but deserves quality. 400+ pro ones on cue

cuedesign.space
Topics
ai-prompts
animation
component-library
copy-paste
free
nextjs
react
threejs
typescript
ui-components
Resources
Readme
License
Activity
Stars
236 stars
Watchers
1 watching
Forks
23 forks
Report repository
Releases
No releases published
Contributors
2
 (2)
madewithcueCue
claudeClaude
Languages
TypeScript
98.5%
HTML
1.3%
JavaScript
0.2%
Footer
© 2026 GitHub, Inc.
Footer navigation
Terms
Privacy
Security
Status
Community
Docs
Contact
Manage cookies
Do not share my personal information

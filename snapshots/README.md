# snapshots/

Local copies of every page a bookmarked post or card links to, so an agent never has to open a link. Each `.md` has the source URL, fetch date (6 Dec 2026, IST) and the page's text; pages that need JavaScript were rendered in headless Chrome and also have a 1440x900 screenshot in `media/`. Posts linked from other posts (inspiration, quoted posts) are saved with their video (`media/*.mp4`, 720p) and keyframes (`media/keyframes/`).

| File | What | Used by |
|---|---|---|
| threeui-cloud-pass.md | Cloud Pass landing page (rendered; the HTML is only a loader) | MengTo card |
| mengto-skill-scroll-fisheye-dolly-zoom.md, mengto-skill-endless-riding-parallax.md, mengto-skill-ride-particles-and-clouds.md | MengTo's three open skills, full SKILL.md text (MIT) | MengTo card |
| hi_personality-2123931908027646007.md | "feeling free" video quoted by MengTo (+ mp4, keyframes) | MengTo card |
| designcode-io.md | MengTo's course promo | MengTo card (not design) |
| uxpilot-labs.md | UX Pilot Labs (Pixel dither waves entry) | _crisjav card |
| bluma-design.md | Bluma component library | sucodeee card |
| Jakubantalik-2123457524070273426.md | Voice-input inspiration (+ mp4, keyframes) | sucodeee card |
| Lattice_Node-2119622784729096453.md | Pixel-room volume slider inspiration (+ mp4, keyframes) | AidiSummer card |
| leodev-2112942644196516135.md | Day-4 Freestyle redesign quoted by leodev (+ mp4, keyframes) | leodev card |
| zeronsh-zeron-readme.md | Zeron README (+ app screenshot) | winglee card |
| kshv-me.md, clove-kshv-me.md | Author site and the Clove app that shipped the storage bar | kshvbgde scanner card |
| charlespostiaux-com.md | Author portfolio | PostiauxCharles card |
| ariakit-newsletter.md | Ariakit newsletter | diegohaz card (promo) |
| pixelorb-book-a-call.md | Studio booking page (Cal.com embed) | designbyaron card (promo) |
| tryjuice-ai.md, tryjuice-manifesto.md, tryjuice-slop-off.md, uizze-com.md | Reference pages from skipped posts / drafts | sources.md (not examples) |
| github-google-gemini-demolab-nano-banana-parallax.md | nano-banana-parallax skill (directory + full SKILL.md, Apache-2.0) | thtbee_ and JackWoth98 cards |
| tuyo-com.md | tuyo landing, live result linked in the thread (+ hero screenshot) | owisixseven card |
| clonk-ai.md | Clonk product page linked in the author's reply (hero caught mid intro animation) | 0xPaulius card |
| AdelineAstraOS-2130636611977126272.md | Author's process post + full X article text (API data; + cover image) | AdelineAstraOS card |
| bklit-gauge-chart.md | Bklit UI gauge gallery linked by the post (+ hero screenshot and og image in `media/`) | uixmat card |
| cloud-lab-lovis-vercel-app.md | Cloud Lab live studio, rendered with WebGL 2 (+ 7 screenshots: hero, lighting picker, three inspector stages, 390 px, no-WebGL fallback), inspector stage table, browser checks, studio code notes | OdinLovis card |
| github-lovisdotio-cloud-lab.md, github-lovisdotio-cloud-lab-source.md | Cloud Lab repo: facts, both READMEs and the engine, example and test source verbatim (MIT, commit `ca81df1`), plus what was checked against the three cited papers and a local run of the engine tests (+ page screenshot and `preview.jpg`) | OdinLovis card |
| cuedesign-space.md | Cue component library site linked by @Alok619308 (+ hero screenshot) | Alok619308 card |
| github-madewithcue-cuedesign.md | Cue open-source repo linked by @Alok619308 (+ hero screenshot) | Alok619308 card |
| theo-2136618120941093268.md | T3 Code Wrapped video quoted by @theo's release post (+ mp4, keyframes) | theo card |
| funinkina-2137220815355834541.md | Personal site revamp photo quoted by @funinkina (+ photo) | funinkina card |
| KarstenPalmer-2137972444304466076.md | Instant AI responses explainer quoted by @startlinebuilds (+ videos, keyframes, author replies) | startlinebuilds card |
| never-sources/ | Verbatim Never-list sources with licences (see ATTRIBUTION.md) | SKILL.md section 4 |

Re-create with `tools/snapshot_page.py <slug>=<url>`.

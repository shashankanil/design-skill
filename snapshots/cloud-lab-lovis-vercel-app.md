# Cloud Lab · Volumetric skies

- Source URL: https://cloud-lab-lovis.vercel.app
- Final URL: https://cloud-lab-lovis.vercel.app/
- Fetched: 2026-12-20 (IST)
- Rendered screenshot: [media/cloud-lab-lovis-vercel-app-hero.jpg](media/cloud-lab-lovis-vercel-app-hero.jpg)

Rendered in headless Chrome with WebGL 2 on (ANGLE Metal, Apple M2), 1440x900 unless noted. The page is one WebGL 2 canvas with a glass HUD. Its raw HTML holds the HUD markup and the help dialog, and the scene needs JavaScript and WebGL. The studio UI code is served from this site and is **not in the GitHub repo**. No licence file covers it, so this snapshot describes it and quotes short excerpts only. The engine it imports is the MIT repo (`github-lovisdotio-cloud-lab-source.md`).

## Screenshots (local)

| File | State |
| --- | --- |
| [hero](media/cloud-lab-lovis-vercel-app-hero.jpg) | Opening view `?pause`: Cumulus, Golden hour, seed 18 |
| [lighting picker](media/cloud-lab-lovis-vercel-app-lighting-picker.jpg) | Lighting strip open: seven rigs, each a still of the same cumulus |
| [inspect: ellipsoids](media/cloud-lab-lovis-vercel-app-inspect-ellipsoids.jpg) | `?inspect&pass=5`: stage 01, seed ellipsoids as ring wireframes |
| [inspect: section](media/cloud-lab-lovis-vercel-app-inspect-section.jpg) | `?inspect&pass=2&slice=0.43`: stage 04 Erosion, volume section. The left column has only a soft radial scrim (`#probe:before`) that fades out where the slider values sit, so they collide with the bright section at this size |
| [inspect: compare](media/cloud-lab-lovis-vercel-app-inspect-compare.jpg) | `?inspect&pass=4&reveal=0.5`: stage 06 Scattering, compare wipe. Direct sun beam only on the left (multiple scattering, neighbour light and sky/bounce fill switched off; haze and post-processing still on), final image on the right, thin white divider (`abs(edgeX)<1.`, about 2 px) |
| [mobile 390](media/cloud-lab-lovis-vercel-app-mobile-390.jpg) | 390x844 at 2x: opening view and inspect stage 05. Pickers lose thumbnails, Motion/Inspect/Adjust become icons, the inspector drops its graph and the stage strip wraps to two rows without numbers |
| [no WebGL](media/cloud-lab-lovis-vercel-app-no-webgl.jpg) | Chrome with WebGL disabled: "Cloud Lab needs WebGL 2. Enable graphics acceleration and reload." and a "Watch the film" button |

## Page text (rendered)

- `<title>` Cloud Lab · Volumetric skies. Meta description: "Fly inside procedural clouds in WebGL 2. Sculpt the wind, move the sun and see how volume rendering works." OG description: "Eight cloud families, seven lights and a flight through the heart of a cumulus."
- Canvas label: "Volumetric clouds. Drag to orbit, scroll to fly closer. Right-drag to move the sun." Loading text: "Preparing the sky…". WebGL context lost: "Restoring the sky…".
- Header: Cloud Lab (opens the help dialog), Film. Mode switch: Orbit · Sun · Fly. Actions: Play/Pause (Space), Reset camera (R), "Save clean PNG · 3840 px (P)", "Fullscreen (F) · Hide interface (H)".
- Footer: Clouds [thumbnail, Cumulus] · Lighting [thumbnail, Golden hour] · Seed 18 [dice: New seed (N)] · Motion · Inspect · Adjust.
- Clouds library: Cumulus, Cumulonimbus, Cirrus, Lenticular, Mammatus, Stratocumulus, Supercell, Sea of clouds. Lighting strip: High altitude, Silver lining, Pastel dawn, Golden hour, Afterglow, Storm light, Moonlight.
- Motion panel: Experiences (Sun gate, Updraft, Mesocyclone, Solar tide, Standing wave, Cathedral), Timeline (rewind, seconds readout, 0–54 s scrubber), Flight ×, Clouds ×, Shear, Updraft, Swirl, "Record a 12 s clip".
- Adjust panel: Reset · Volume (Seed, Density, Erosion) · Light (Azimuth °, Elevation °, Scattering, Shafts, Haze) · Camera (EV, Field of view °). Every control is a slider plus a number field, except Seed, which is a number field only.
- Help dialog, "Flight controls": Orbit: "Drag to rotate. Scroll or pinch to move." Sun: "Drag the light onto the sky. Right-drag works in any mode." Fly: "Start a guided flight. Drag or move to take over. Tap Fly again to restart." W A S D: fly. Q / E: "Descend or climb. Shift boosts speed." M: "Scrub a flight, change camera speed or shape the airflow." I: "Inspect the field and light. Use ← / → to step between passes or presets." Space: "Pause the clouds and guided flight." R / N: "Reset camera or try another seed." H / F: "Hide controls or enter fullscreen. Double-tap or Esc to return." P: "Save a clean PNG at the current aspect ratio." Links: "Cloud Lab on GitHub ↗", "Download WebGL engine" (CloudEngine.zip).
- Mode hints: Sun shows "Drag anywhere in the sky to place the light". Fly shows "Guided flight · Drag to steer or use WASD". With the Moonlight rig the Sun tool is relabelled "Moon".

## Inspector stages (Inspect, `I`)

The bottom strip lists seven numbered stages in pipeline order. The left column shows a kicker (`CUMULUS / 0018`, family and zero-padded seed), a heading, the stage's formula, a data line, a live graph and only the controls that stage uses. "Done" returns to the final image. Headings, formulas and graph names come from the `passes` array in the MIT `examples/experiences.mjs`. The data lines and control visibility come from the studio's `probe.mjs`.

| # | Stage | Heading | Formula | Data line | Graph | Controls shown |
| --- | --- | --- | --- | --- | --- | --- |
| 01 | Ellipsoids | Seed geometry | dᵢ = rₘᵢₙ (1 − ‖(p − cᵢ) / rᵢ‖) | `225 primitives` (counted from the lobe buffer) | Lobe radius / km, histogram 0–2 km | Assembly |
| 02 | Distance | Smooth union | max(a,b) + h² / (4k) | `112 × 80 × 112 / SDF` | Field / X transect | Height Y, Compare |
| 03 | Voxels | Density samples | ρ = smoothstep(−.018, .181, d) | `160 × 112 × 160 / RG8` | Density / X transect | Section Z, Compare |
| 04 | Erosion | Volume section | d′ = d + ε · Δd | `160 × 112 × 160 / RG8` | Density / X transect, −5.8 km to +5.8 km | Section Z, Compare, Erosion |
| 05 | Shadows | Sun transmittance | T = exp(−∫ σₜ ρ ds) | `96 × 72 × 96 / RGBA8` | Transmission / sun ray (ρ density, T transmittance) | Compare, Azimuth °, Density |
| 06 | Scattering | Scattering orders | Σ wᵢ exp(−kᵢ τ) | `k = 0.320, 0.094, 0.034` | Transmission / sun ray | Compare |
| 07 | Composite | Radiance | L = Σ Tᵢ αᵢ Lᵢ + Tₙ Lsky | `σₜ = 36.00 km⁻¹` (density × the family's extinction) | Transmission / sun ray | Scattering |

The `SDF` label on stage 02 is the field's role; the texture is stored as `R8`. Stages 03 and 04 plot two curves (shape distance in ice, eroded density in amber) with no key; only stages 05–07 show one ("ρ density, T transmittance").

How the numbers relate to the engine (checked against the MIT source at `ca81df1`):

- **Computed live:** the primitive count, σₜ and the graph. The graph is a 256-sample line read back from the GPU (`renderer.profile()`) and redrawn each frame. The probe shader turns the light cache back into transmittance (`exp(-tau)`); the studio then draws three of the four channels as 0–1 curves (lit mass is read but not drawn). Stages 02–04 label the axis with the cloud's extent in km (`±span/2` from the cloud family); stages 05–07 show a ρ / T key instead. The stage 01 histogram's `0–2 km` label is fixed, and its data is the lobe list from the CPU, not the readback. The stage 01 histogram bins each lobe's smallest radius, `min(rx, ry, rz)`, and fills with a linear version of the Assembly animation's staggered timing (the wireframes use `smoothstep`).
- **Typed strings that match the code:** the grid sizes and the k values are literals in `probe.mjs`. They equal the engine's constants: `grid=[112,80,112]`, `shapeSize=[160,112,160]` stored as `RG8`, `lightSize=[96,72,96]` as `RGBA8`, and `exp(-.32*tau)`, `exp(-.094*tau)`, `exp(-.034*tau)` in `scatter`. The 01, 02, 03 and 06 formulas match `forms.mjs`, `volume.glsl` and `trace.glsl`.
- **Left out of the on-screen formula:** the stage 07 equation shows front-to-back compositing only. The image also adds haze, sun shafts in the air, tone mapping, bloom and grain (engine README, "Inside a frame").
- **Illustrative layers:** stage 01 Assembly scatters the ellipsoids and shrinks their rings, then settles them on the true centres and radii at 1.0. Stage 05 draws a sheet of parallel "test rays" whose brightness is the cached transmission and whose glint moves with time. The dotted lab backdrop is decoration.

## Behaviour checked in the browser (20 Dec 2026 IST)

- `prefers-reduced-motion: reduce` starts paused: the play button's label is "Play" (normal load: "Pause"). Source: `playing:!query.has('pause')&&!matchMedia('(prefers-reduced-motion: reduce)').matches`.
- With WebGL disabled, the loader shows the WebGL 2 message and a "Watch the film" button (film.mp4).
- 390x844: `scrollWidth` 390, so no horizontal scroll.
- With seed 19, all seven lighting thumbnails became fresh `data:image/jpeg` renders, not the bundled atlas. Source comment in `previews.mjs`: "The shipped atlas is rendered once for the opening seed. A custom seed or adjustment uses an independent small context, so previews never replace the live canvas or reset its accumulation." (288x162 canvas, last 64 kept.)
- Choosing Moonlight kept seed 18 and relabelled the Sun tool "Moon" (the camera was not measured). From the source: `choose()` in `controls.mjs` sets only `lighting`, `bearing` and `elevation` for a rig, so the camera stays and any dragged sun position is replaced by the rig's default. Choosing another cloud family resets the camera to that family's framing (`rig.reset(id)`).
- One failed request: `poster.jpg` (the film's poster) returned 404.

## Studio code read on 20 Dec 2026 (short excerpts; no licence stated)

Modules: `src/lab.mjs`, `controls.mjs`, `probe.mjs`, `previews.mjs`, `record.mjs`, `lab.css`. `src/experiences.mjs` and `src/camera.mjs` are the repo's `examples/` files with different import paths.

- Quality follows interaction: `const moving=ms-lastEdit<165;` then `const quality=moving?0:app.playing?1:2;`. While dragging, frames render fast at a smaller pixel budget. When paused, jittered frames are averaged (the engine resets accumulation for passes 5 and 6, the point views) and drawing stops after 16 stable frames (`if(!app.playing&&!moving&&stable>=16)return;`). While playing with a still camera, each frame blends with a decaying history; any camera move, including guided flight, calls `invalidate()` and restarts refinement. The live pixel budget starts at 1,150,000 pixels on every device, shrinks by 22% when the mean frame time passes 48 ms and grows by 12% under 27 ms; paused frames use 3,480,000.
- Sun placement: `aim(rig.view, x, y, aspect)` converts the pointer position into azimuth and elevation, rounded to 0.1°. The Adjust sliders update to match. The repo's tests cover `aim` ("Orbit and inverse screen projection agree at any aspect ratio").
- PNG export: 3840 px on the long side, 8 accumulated passes, saved as `Cloud-Lab-<cloud>-<lighting>-<seed>.png`.
- URL state: `cloud`, `lighting`, every slider's key (seed, density, erosion, bearing, elevation, scattering, rays, haze, exposure, fov, pace, wind, shear, lift, swirl, assembly, slice, reveal), plus `pass`, `inspect`, `experience`, `t`, `pause`, `cinema`, `film`, `mode`. `mode` only acts on `mode=flight`, and a valid `experience` applies its own recipe over the other scene parameters. The URL is read on load only.
- Four inspector controls (Erosion, Scattering, Azimuth, Density) are clones of the Adjust controls bound to the same state. `probe.mjs` hides every one that the selected stage does not use. Assembly, Height Y / Section Z and Compare are inspector-only.
- Palette: amber `#ffb173` and ice `#94dcff` for graph lines; glass panels with `backdrop-filter: blur(24px) saturate(1.28)`; muted text `#ffffffac`; hairlines `#ffffff26`; edges `clamp(16px,2.25vw,38px)` with safe-area insets.

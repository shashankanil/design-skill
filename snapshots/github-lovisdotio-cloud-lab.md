# GitHub - lovisdotio/cloud-lab: Volumetric clouds in WebGL 2. Seeded formations, animated airflow and a real-time lighting pipeline. · GitHub

- Source URL: https://github.com/lovisdotio/cloud-lab
- Final URL: https://github.com/lovisdotio/cloud-lab
- Fetched: 2026-12-20 (IST)
- Rendered screenshot: [media/github-lovisdotio-cloud-lab-hero.jpg](media/github-lovisdotio-cloud-lab-hero.jpg)
- Repo preview image (`preview.jpg`, MIT): [media/github-lovisdotio-cloud-lab-preview.jpg](media/github-lovisdotio-cloud-lab-preview.jpg)
- Full source, verbatim at commit `ca81df1`: `github-lovisdotio-cloud-lab-source.md`

---

## Repository facts (GitHub API and `git log`, 20 Dec 2026 IST)

- Description: "Volumetric clouds in WebGL 2. Seeded formations, animated airflow and a real-time lighting pipeline."
- Homepage: https://cloud-lab-lovis.vercel.app (local snapshot: `cloud-lab-lovis-vercel-app.md`)
- Licence: MIT. Created 2026-12-12; last push 2026-12-14; 931 stars when fetched.
- No agent skill files: the repo holds the engine, one flight example and tests. Neither the README nor the commits name a skill.
- Commits (author time, US Pacific):

| Commit | Date | Message |
| --- | --- | --- |
| `1e33b90` | 2026-12-12 09:52 | Introduce Cloud Lab and document the rendering pipeline |
| `829d637` | 2026-12-12 09:53 | Add the WebGL 2 cloud renderer, flight example and tests |
| `f248776` | 2026-12-12 10:52 | Keep thin cloud edges stable in flight and expose volume inspection passes |
| `b797aa0` | 2026-12-13 13:33 | Document cloud motion and license Cloud Lab under MIT |
| `ca81df1` | 2026-12-14 11:06 | Merge pull request #3 from lovisdotio/docs/cloud-motion |

- Files: `engine/` (index.mjs, library.mjs, forms.mjs, samples.mjs, noise.mjs, volume.glsl, bake.glsl, trace.glsl, cells.dat, README.md), `examples/` (index.html, camera.mjs, experiences.mjs), `tests/` (engine.test.mjs, stability.mjs, stability.html), README.md, LICENSE, package.json, preview.jpg. No build step and no runtime dependencies.

## Research papers linked from the README (not saved here)

All three links returned a PDF on 20 Dec 2026. The PDFs are third-party copyright, so only the citation and what was checked are kept.

| Paper | What the README says Cloud Lab takes | Checked on 20 Dec 2026 |
| --- | --- | --- |
| Henyey and Greenstein, *Diffuse radiation in the Galaxy*, ApJ 93, 1941. https://articles.adsabs.harvard.edu/pdf/1941ApJ....93...70H | The phase function in `forwardPhase`; several lobes mixed, normalisation folded into the light weights | `forwardPhase` is `(1-g²)/(1+g²-2gμ)^1.5`, the Henyey–Greenstein form without the 1/4π factor. `integrate` mixes `.22 + .335·HG(.64) + .043·HG(.89) + .13·HG(-.28)`. |
| Bouthors, Neyret, Max, Bruneton, Crassin, *Interactive Multiple Anisotropic Scattering in Clouds*, 2008. https://www-evasion.imag.fr/Publications/2008/BNMBC08/clouds.pdf | The contribution of separate scattering orders; Cloud Lab approximates them with a few attenuation terms and a 3D lighting cache | The abstract estimates transport per order through a "collector area" on the lit surface and "does not require slicing or marching through the volume". Cloud Lab does not implement that: it ray-marches a voxel volume with a baked light cache, as the README says. |
| Wrenninge, *Art-Directable Multiple Volumetric Scattering*, SIGGRAPH 2015 Talks. https://history.siggraph.org/wp-content/uploads/2022/10/2015-Talks-Wrenninge_Art-Directable-Multiple-Volumetric-Scattering.pdf | Scaled optical depths for cloud contrast; see `scatter` in trace.glsl | The talk's Equation 1 scales extinction, scattering and phase eccentricity per bounce (`a^i`, `b^i`, `c^i`). Its method path-traces multi-bounce diffusion (Fig. 1 uses 16 bounces and 256 rays per pixel). Cloud Lab borrows only the idea that each order sees a shorter optical depth: three terms `exp(-0.32τ)`, `exp(-0.094τ)`, `exp(-0.034τ)` with shrinking weights and flatter, linear-in-μ lobes. The k values are not one geometric series, so this is an approximation in the spirit of Eq. 1, not Eq. 1 itself. No path tracing. |

## Local check: engine tests (20 Dec 2026)

`node --test tests/engine.test.mjs` on the clone at `ca81df1` (Node v26.5.0). The tests run on the CPU (scaffold hashes, camera maths, the volume tile, the inspector's primitives). They do not render pixels; `tests/stability.html` needs a GPU and was not run.

```
✔ Every family works with every lighting rig and preserves the seed
✔ Scaffolds are occupied, repeatable and different for each recipe and seed
✔ No interface or external packages are required by the renderer
✔ Orbit and inverse screen projection agree at any aspect ratio
✔ All camera routes loop without a jump and pass inside their volume
✔ Guided flight hands over to independent first-person movement
✔ Volume tile has four channels and a seamless 96-cube layout
✔ The inspector sees the primitives used to construct the volume
ℹ tests 8
ℹ pass 8
ℹ fail 0
```

## Links in the archived READMEs

The READMEs below are verbatim, so their relative links point into the GitHub repo. Local copies: `preview.jpg` → `media/github-lovisdotio-cloud-lab-preview.jpg`; `engine/README.md` → the second README below; `LICENSE`, `engine/`, `engine/trace.glsl`, `examples/experiences.mjs`, `examples/index.html` and `tests/stability.html` → `github-lovisdotio-cloud-lab-source.md`.

---

## README.md (verbatim, MIT)

# Cloud Lab

A real-time volumetric cloud renderer for WebGL 2. Fly through a seeded formation, move the light across its rim, or take a section through the density field.

[Open Cloud Lab](https://cloud-lab-lovis.vercel.app/) · [Fly through the sunset](https://cloud-lab-lovis.vercel.app/?experience=tide&cinema=1) · [Watch the film](https://cloud-lab-lovis.vercel.app/?film=1)

![Sunlight on an eroded cumulus rendered by Cloud Lab](preview.jpg)

**Eight cloud families × seven lighting rigs.** The form is independent of the light. Change from a silver backlight to moonlight without losing the seed, camera or phase of the wind.

**Clouds move even with a fixed camera.** Pass time in seconds to `renderer.draw` and tune [`wind`, `shear`, `lift` and `swirl`](engine/README.md#inputs) to shape the motion.

## Use the renderer

Copy [engine](engine/) into a static site. Serve the directory over HTTP and keep the GLSL and noise volume next to the JavaScript modules. No build step or runtime package dependencies.

```html
<canvas id="sky" width="1280" height="720"></canvas>
<script type="module">
  import { createCloudRenderer, scene, frame } from './engine/index.mjs'

  const canvas = document.querySelector('#sky')
  const renderer = await createCloudRenderer(canvas)
  const sky = scene({ cloud: 'cumulus', lighting: 'gold', seed: 18 })
  const camera = frame(sky.cloud, canvas.width / canvas.height)

  function draw(ms) {
    renderer.draw(sky, camera, ms / 1000)
    requestAnimationFrame(draw)
  }
  requestAnimationFrame(draw)
</script>
```

The renderer owns the canvas context. You own time and the camera. Call `renderer.dispose()` when finished. To use it as a sky in another renderer, pass a separate canvas as a texture. The output includes tone mapping.

## Explore

* [Renderer reference](engine/README.md) covers units, parameters, integration, resource ownership and limitations.
* [Flight example](examples/index.html) shows one way to put the camera inside the cloud. From the repository root run `python3 -m http.server 8765 --bind 127.0.0.1` and open http://127.0.0.1:8765/examples/ .
* [Motion presets](examples/experiences.mjs) pair six formations and lights with camera paths and airflow.
* Run `node --test tests/*.test.mjs` for the deterministic geometry and camera tests. Open [the WebGL stability test](tests/stability.html) via HTTP to check light variation across ten frames of a moving backlit wisp.

## Inside a frame

| Stage | What happens |
| --- | --- |
| Scaffold | Seeded ellipsoids form a 112 × 80 × 112 distance field. |
| Erosion | Family-specific functions and tileable 3D noise shape a 160 × 112 × 160 volume. |
| Visibility | A 96 × 72 × 96 cache stores optical depth, upper and lower visibility, and illuminated mass. |
| Ray march | Local extinction, forward scattering and diffuse light are integrated along the view ray. |
| Finish | Air shafts, temporal accumulation, tone mapping, bloom and grain. |

Set `sky.pass = 2` and `sky.slice = 0.45` for a cutaway. Set `sky.pass = 4` and `sky.reveal = 0.5` to compare direct illumination with the final composite. Multiple scattering is approximated by successive orders and filtered light from neighbouring cells. Motion uses a time-varying coordinate field, with no fluid solver.

The density texture is warped by erosion and motion, so its values cannot bound the distance to the next cloud. The renderer keeps the same sampling intervals through clear air to avoid missing thin backlit filaments. Set `sky.pass = 5` to see the seed ellipsoids and `sky.pass = 6` for a voxel section.

### Research connections

* [Henyey and Greenstein, Diffuse radiation in the Galaxy (1941)](https://articles.adsabs.harvard.edu/pdf/1941ApJ....93...70H) describes the phase function used in `forwardPhase`. The shader mixes several lobes and absorbs the normalization factor into the light weights.
* [Bouthors et al., Interactive Multiple Anisotropic Scattering in Clouds (2008)](https://www-evasion.imag.fr/Publications/2008/BNMBC08/clouds.pdf) studies the contribution of different scattering orders. Cloud Lab approximates these contributions with a few attenuation terms and a 3D lighting cache.
* [Wrenninge, Art-Directable Multiple Volumetric Scattering (2015)](https://history.siggraph.org/wp-content/uploads/2022/10/2015-Talks-Wrenninge_Art-Directable-Multiple-Volumetric-Scattering.pdf) describes how scaled optical depths affect cloud contrast. See `scatter` in [trace.glsl](engine/trace.glsl) for this renderer's real-time approximation.

Cloud Lab is built by [Lovis Odin](https://github.com/lovisdotio) and released under the [MIT License](LICENSE).

---

## engine/README.md (verbatim, MIT)

# Cloud Lab renderer

Copy the entire `engine` folder next to your entry module and serve both over HTTP. The runtime uses WebGL 2 and native ES modules. It loads the GLSL and the noise tile relative to `index.mjs`. No installation, external requests or framework are required.

## Minimal integration

```html
<canvas id="view" width="1280" height="720"></canvas>
<script type="module">
  import {createCloudRenderer, scene, frame} from './engine/index.mjs';

  const canvas = document.querySelector('#view');
  const clouds = await createCloudRenderer(canvas);
  const state = scene({cloud: 'cumulus', lighting: 'gold', seed: 18});
  const camera = frame(state.cloud, canvas.width / canvas.height);

  function animate(ms) {
    clouds.draw(state, camera, ms / 1000);
    requestAnimationFrame(animate);
  }
  requestAnimationFrame(animate);
</script>
```

The engine owns the WebGL state of its canvas. For integration into a separate 3D renderer, use an independent canvas or OffscreenCanvas and upload its image as a background texture. The returned image is opaque, display-referred RGB. It already includes the sky, haze, tone mapping and lens pass. Avoid a second tone map. The renderer never installs event listeners or starts its own clock.

## Inputs

`clouds` and `lighting` export separate catalogs. Use the keys below when calling `scene`.

| Cloud | Form |
| --- | --- |
| cumulus | Rising cells separated by entrained air |
| cumulonimbus | Deep updrafts and a sheared anvil |
| cirrus | Thin ice streamers and falling fibres |
| lenticular | Curved, stacked wave lenses |
| mammatus | Pouches beneath a broad canopy |
| stratocumulus | Broken rows of shallow cells |
| supercell | Rotating shelves and a lower wall cloud |
| sea | Rolling deck with emergent towers |

Light keys are `alpine`, `silver`, `dawn`, `gold`, `ember`, `storm` and `moon`. For a new light with its own angles, create a fresh scene or assign the new bearing and elevation along with the key.

```js
import {lighting} from './engine/index.mjs';
const {bearing, elevation} = lighting.silver;
Object.assign(state, {lighting: 'silver', bearing, elevation});
```

| Property | Studio range | Meaning |
| --- | --- | --- |
| seed | 0 … 4294967295 | Unsigned 32-bit seed |
| density | 0.15 … 2.5 | Extinction multiplier |
| erosion | 0.25 … 2.2 | Edge breakup and porosity |
| wind | 0 … 24 | Time multiplier. Zero freezes the volume. |
| shear | −2 … 2 | Signed horizontal transport, stronger at the top |
| lift | 0 … 2 | Convection amplitude |
| swirl | 0 … 2 | Rotation and small eddies |
| pass | 0 … 6 | Composite, distance field, density, sun visibility, direct light, primitives, voxels |
| assembly | 0 … 1 | Fraction of the assembly animation for pass 5 |
| slice | 0 … 1 | Section coordinate along Z in density and voxel views, Y in field view |
| reveal | 0 … 1 | Screen fraction occupied by the diagnostic view |
| bearing | −180 … 180 | Azimuth in degrees from +Z towards +X |
| elevation | −35 … 89 | Light elevation in degrees |
| scattering | 0.12 … 2 | Multiple scattering and diffuse fill |
| rays | 0 … 3 | Volumetric and fine shaft intensity |
| haze | 0 … 2.5 | Atmospheric depth |
| exposure | −2.5 … 2.5 | Stops |

Use `frame(cloud, aspect)` for the authored view, or `orbit(target, distance, yaw, pitch, fov)` for a custom camera. A camera is a plain object with `position: [x,y,z]` in kilometres, `yaw`, `pitch` and optional `roll` in radians, and `fov` in vertical degrees. Y is up. The camera looks along +Z at zero rotation. Each cloud exposes its centre of interest in `clouds[id].focus`.

## Render calls

* `renderer.draw(state, camera, seconds, {quality: 1, accumulate: true, history: 0.88})` returns the canvas. Quality 0 favours motion, 1 favours live detail and 2 favours stills. Camera and appearance edits clear the temporal history. Pass `accumulate: false` on a time jump.
* `renderer.still(state, camera, seconds, 8)` resets history and integrates eight jittered passes at the canvas dimensions. For a 4K frame, set width to 3840 and height to 2160 before calling it.
* `renderer.dispose()` releases the engine's GPU resources. Recreate it after context loss.

## Time and inspection

A scene has no implicit clock. The renderer samples a deformation of the density and lighting coordinates, with secondary erosion moving at three scales. For interactive speed control, keep `wind: 1` and integrate a simulation clock with `seconds += dt * speed`. For a movie, pass `frameIndex / fps` and call `renderer.still(state, camera, seconds, 3)` once per frame.

Set `pass: 2, slice: 0.44` for a section through the eroded volume. Warm colours mark the intersection, blue shows mass beyond it. Pass 1 contours the coarse distance field. The grid is drawn in world space. Pass 3 maps cached optical thickness to colour. Pass 4 removes the multiple-scattering and fill terms. Set `reveal: 0.5` to compare the selected pass on the left with the complete image on the right.

### Inspect the data

Pass 5 renders parametric rings from the exact ellipsoid centres and radii emitted by the seed recipe. The assembly control separates the centres and scales the rings before settling them at their original values. Pass 1 shows the smooth union sampled on the coarse grid. Pass 6 projects samples from the 160 × 112 × 160 density texture. These three views show the construction space before advection. Pass 2 adds motion and fine erosion, with an optional cutaway. In pass 3, lines run along the direction of the sun and are attenuated using the optical depth cache.

After drawing, `renderer.profile()` reads one 256-sample line from the GPU. The returned `lobes` array holds groups of seven floats (centre XYZ, radii XYZ and blend width). Each group of four bytes in `values` encodes distance, density, light transmittance and illuminated mass. Divide bytes by 255, then convert the first channel to kilometres with `(x − 0.5) × 1.68`. The sample axis is X for the construction views and the incident light direction for the shading views. Samples describe the stored fields, before camera-dependent detail. Copy the array if you need to retain it. GPU readback can stall drawing, so the studio only requests a profile when the inspector is open.

## How the light is built

The CPU builds an ellipsoidal distance field per seed. A GPU pass carves its 160 × 112 × 160 density volume. Another pass integrates visibility along the light direction and builds diffuse upper and lower visibility cones in a 96 × 72 × 96 cache. Mip levels of illuminated mass estimate light arriving from neighbouring lobes. The camera pass resolves fine erosion, local shadows and Beer–Lambert transmission. Multiple scattering uses successively broader phase terms and reduced optical depths. A separate integration samples shadows in the air. The lens pass uses the transmittance image for fine shafts, with a soft bloom and grain.

These are real-time approximations. The light cache follows advected geometry and resolves fine motion in the camera pass. A dense core can still become opaque. Wide layers use mirrored tiles with distant haze. The same seed reproduces the same form, with small pixel differences possible across GPU drivers.

The optional Node script `node engine/noise.mjs` regenerates `cells.dat` locally.

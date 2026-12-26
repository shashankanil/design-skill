# React Gauge Examples | Bklit UI

- Source URL: https://bklit.com/charts/gauge-chart
- Final URL: https://bklit.com/charts/gauge-chart
- Fetched: 2026-12-12 (IST)
- Rendered screenshot: [media/bklit-gauge-chart-hero.jpg](media/bklit-gauge-chart-hero.jpg)

---

Bklit
UI
Docs
Components
Recipes
New
Charts
Studio
⌘
K
2.1k
React Gauge Examples

Copy-paste gauge examples for React and shadcn/ui. Preview each one live, copy the code or open it in Studio.

Area Chart
Bar Chart
Box Plot Chart
New
Candlestick Chart
Choropleth Chart
Composed Chart
Funnel Chart
Gantt Chart
New
Gauge
Heatmap Chart
Line Chart
Live Line Chart
Pie Chart
Radar Chart
Radial Chart
Ring Chart
Scatter Chart
Sankey Chart
Sparkline
Sunburst Chart
Waterfall Chart
New

On this page

Gauge
Featured
Classic notches
Dial with ruler
Gradient needle
Triangle needle
Polygon needle
Solid arc, outer ruler, red zone
Speedometer: glow, zone fill, progress dots
Conic sector, progress ring, labelled ruler
Radial gradient sector
Patterned sector
Progress dots
Tight arc, filleted corners
Dual arc gradients
Pattern foreground, dim solid track
Sparse ring, quarter sweep
Same density, bottom half sweep
Flipped sweep (270° → 450°)
Soft fillets, full depth
Short notches, bold corners
Near-circular notches
Linear notch track
Linear with label below
Linear dual gradients
Dither
Gauge

Fine notches over an inner ruler with a line needle. The fill sweeps to the value without bounce; ruler ticks brighten as it passes.

Open docs
Open in Studio
Won vs. lost deals
<Gauge
  centerValue={53.3}
  defaultLabel="Won vs. lost deals"
  endAngle={392}
  formatOptions={{ minimumFractionDigits: 1, maximumFractionDigits: 1 }}
  inactiveFillOpacity={0.7}
  needle="line"
  notchCornerRadius={2}
  notchLengthPercent={34}
  ruler
  spacing={40}
  startAngle={148}
  suffix="%"
  totalNotches={72}
  value={53.3}
/>
View code

Trending up by 5.2% this month

Gauge — classic notches

Notch arc with PieCenter-style NumberFlow, theme fills, optional patterns in defs, and separate active / inactive arc gradients when enabled.

Open docs
Open in Studio
<Gauge
  centerValue={428_000}
  defaultLabel="ARR run rate"
  formatOptions={{ style: "currency", currency: "USD", maximumFractionDigits: 0 }}
  inactiveFillOpacity={0.4}
  spacing={25}
  value={66}
/>
// Omit width and height for a responsive layout (min-width 300px by default).
View code
Gauge — dial with ruler

Fine notches over an inner scale. Ticks brighten as the fill sweeps past them; majors every 10%.

Open docs
Open in Studio
<Gauge
  centerValue={53.3}
  defaultLabel="Won vs. lost deals"
  endAngle={392}
  formatOptions={{ minimumFractionDigits: 1, maximumFractionDigits: 1 }}
  inactiveFillOpacity={0.7}
  notchCornerRadius={2}
  notchLengthPercent={34}
  ruler
  spacing={40}
  startAngle={148}
  suffix="%"
  totalNotches={72}
  value={53.3}
/>
View code
Gauge — gradient needle

A tapered needle that fades in toward its tip, floating clear of the center label. Sweeps in sync with the fill.

Open docs
Open in Studio
<Gauge
  centerValue={53.3}
  defaultLabel="Won vs. lost deals"
  endAngle={392}
  formatOptions={{ minimumFractionDigits: 1, maximumFractionDigits: 1 }}
  inactiveFillOpacity={0.7}
  needle
  notchCornerRadius={2}
  notchLengthPercent={34}
  ruler
  spacing={40}
  startAngle={148}
  suffix="%"
  totalNotches={72}
  value={53.3}
/>
View code
Gauge — triangle needle

Slim acute-triangle pointer.

Open docs
Open in Studio
<Gauge
  centerValue={53.3}
  defaultLabel="Won vs. lost deals"
  endAngle={392}
  formatOptions={{ minimumFractionDigits: 1, maximumFractionDigits: 1 }}
  inactiveFillOpacity={0.7}
  needle="triangle"
  notchCornerRadius={2}
  notchLengthPercent={34}
  ruler
  spacing={40}
  startAngle={148}
  suffix="%"
  totalNotches={72}
  value={53.3}
/>
View code
Gauge — polygon needle

Slender diamond pointer with a long tail, no ruler.

Open docs
Open in Studio
<Gauge
  centerValue={53.3}
  defaultLabel="Won vs. lost deals"
  endAngle={392}
  formatOptions={{ minimumFractionDigits: 1, maximumFractionDigits: 1 }}
  inactiveFillOpacity={0.7}
  needle={{ variant: "polygon", length: 0.5 }}
  notchCornerRadius={2}
  notchLengthPercent={34}
  spacing={40}
  startAngle={148}
  suffix="%"
  totalNotches={72}
  value={53.3}
/>
View code
Gauge — solid arc, outer ruler, red zone

One rounded stroke instead of notches. Ruler rings the outside with end labels; a zone band marks the red line and a short line needle sits just inside the ring.

Open docs
Open in Studio
<Gauge
  activeFill="var(--foreground)"
  arcStyle="solid"
  centerValue={72}
  defaultLabel="Duty %"
  formatOptions={{ maximumFractionDigits: 0 }}
  inactiveFillOpacity={0.6}
  needle={{ variant: "line", length: 0.22, width: 5 }}
  ruler={{ position: "outside", ticks: 20, majorEvery: 5, labels: "ends" }}
  value={72}
  zones={[{ from: 80, to: 100, color: "#ef4444" }]}
/>
View code
Gauge — speedometer: glow, zone fill, progress dots

Dense notches that switch to the zone colour past 80%, a soft glow on the lit notches, and rings of dots that light up behind the fill.

Open docs
Open in Studio
<Gauge
  activeFill="#38bdf8"
  centerValue={228}
  defaultLabel="km/h"
  dots={{ color: "#ef4444", rings: 6 }}
  formatOptions={{ maximumFractionDigits: 0 }}
  glow
  inactiveFillOpacity={0.25}
  notchCornerRadius={1}
  notchLengthPercent={55}
  ruler={{ position: "outside", ticks: 26, majorEvery: 2, highlightActive: false }}
  spacing={35}
  totalNotches={90}
  value={(228 / 260) * 100}
  zoneDisplay="fill"
  zones={[{ from: 78, to: 100, color: "#ef4444" }]}
/>
View code
Gauge — conic sector, progress ring, labelled ruler

No track: a conic-gradient wedge brightens toward the value, a thin ring traces progress, the ruler is labelled in real units, and a disc frames the readout.

Open docs
Open in Studio
<Gauge
  arcStyle="none"
  centerDisc
  centerValue={518}
  defaultLabel="tonnes per day"
  formatOptions={{ maximumFractionDigits: 0 }}
  needle={{ variant: "triangle", tip: "outer", length: 0.62, width: 8 }}
  progressRing={{ color: "#38bdf8" }}
  ruler={{ ticks: 16, majorEvery: 2, labels: { min: 0, max: 800 } }}
  sector={{ color: "#38bdf8" }}
  value={(518 / 800) * 100}
/>
View code
Gauge — radial gradient sector

Sector filled with a radial gradient that glows toward the rim, under a thin solid arc and a line needle.

Open docs
Open in Studio
<Gauge
  arcStyle="solid"
  arcThickness={0.02}
  centerValue={64}
  defaultLabel="Capacity"
  formatOptions={{ maximumFractionDigits: 0 }}
  inactiveFillOpacity={0.6}
  needle={{ variant: "line", tip: "outer", length: 0.5 }}
  sector={{ gradient: "radial", innerRadius: 0.3 }}
  suffix="%"
  value={64}
/>
View code
Gauge — patterned sector

Any SVG paint works as the sector colour — here a PatternPreset passed as a child, with a progress ring outside.

Open docs
Open in Studio
<Gauge
  arcStyle="none"
  centerValue={41}
  defaultLabel="Storage used"
  formatOptions={{ maximumFractionDigits: 0 }}
  progressRing
  sector={{ gradient: "none", color: "url(#gauge-sector-pattern)", innerRadius: 0.5, opacity: 1 }}
  suffix="%"
  value={41}
>
  <PatternPreset color="var(--chart-1)" id="gauge-sector-pattern" preset="diagonal-up" />
</Gauge>
View code
Gauge — progress dots

Just dots: concentric rings that light up to the value, fading toward the centre, with a progress ring to anchor the sweep.

Open docs
Open in Studio
<Gauge
  arcStyle="none"
  centerValue={83}
  defaultLabel="Uptime score"
  dots={{ rings: 7, spacing: 0.032, radius: 2.2 }}
  formatOptions={{ maximumFractionDigits: 0 }}
  progressRing
  value={83}
/>
View code
Gauge — tight arc, filleted corners

No spacing between notches, 7px corner radius, custom sweep from 140° to 400°.

Open docs
Open in Studio
<Gauge
  centerValue={428_000}
  defaultLabel="ARR run rate"
  endAngle={400}
  formatOptions={{ style: "currency", currency: "USD", maximumFractionDigits: 0 }}
  inactiveFillOpacity={0.4}
  notchCornerRadius={7}
  spacing={0}
  startAngle={140}
  value={66}
/>
View code
Gauge — dual arc gradients

Foreground and background notches each get their own hex ramp along the arc (requires useGradient).

Open docs
Open in Studio
<Gauge
  activeGradient={["#a855f7", "#06b6d4"]}
  centerValue={428_000}
  defaultLabel="ARR run rate"
  endAngle={400}
  formatOptions={{ style: "currency", currency: "USD", maximumFractionDigits: 0 }}
  inactiveFillOpacity={0.4}
  inactiveGradient={["#334155", "#38bdf8"]}
  notchCornerRadius={7}
  spacing={0}
  startAngle={140}
  useGradient
  value={66}
/>
View code
Gauge — pattern foreground, dim solid track

Diagonal-up PatternPreset on active notches; inactive track uses chart-1 at 0.4 fill opacity.

Open docs
Open in Studio
<Gauge
  activeFill="url(#gauge-gallery-ex3-fg)"
  centerValue={1840}
  defaultLabel="Trials converted (30d)"
  endAngle={400}
  formatOptions={{ maximumFractionDigits: 0 }}
  inactiveFill="var(--chart-1)"
  inactiveFillOpacity={0.4}
  notchCornerRadius={7}
  spacing={0}
  startAngle={140}
  value={66}
>
  <PatternPreset
    color="var(--chart-1)"
    id="gauge-gallery-ex3-fg"
    preset="diagonal-up"
  />
</Gauge>
View code
Gauge — sparse ring, quarter sweep

Fewer notches, wide spacing, sharp corners, 90° → 270° sweep — reads like a progress ring segment.

Open docs
Open in Studio
<Gauge
  centerValue={12}
  defaultLabel="Active squads"
  endAngle={270}
  formatOptions={{ maximumFractionDigits: 0 }}
  inactiveFillOpacity={0.4}
  spacing={60}
  startAngle={90}
  totalNotches={33}
  value={66}
/>
View code
Gauge — same density, bottom half sweep

Same notch layout as the sparse ring example, but the arc runs 180° → 360° (lower semicircle emphasis).

Open docs
Open in Studio
<Gauge
  centerValue={12}
  defaultLabel="Active squads"
  endAngle={360}
  formatOptions={{ maximumFractionDigits: 0 }}
  inactiveFillOpacity={0.4}
  spacing={60}
  startAngle={180}
  totalNotches={33}
  value={66}
/>
View code
Gauge — flipped sweep (270° → 450°)

Same spacing and notch count as the quarter sweep, rotated so the gap sits on the opposite side of the ring.

Open docs
Open in Studio
<Gauge
  centerValue={12}
  defaultLabel="Active squads"
  endAngle={450}
  formatOptions={{ maximumFractionDigits: 0 }}
  inactiveFillOpacity={0.4}
  spacing={60}
  startAngle={270}
  totalNotches={33}
  value={66}
/>
View code
Gauge — soft fillets, full depth

Default notch length with an 8px corner radius — smooth joints without going fully pill-shaped.

Open docs
Open in Studio
<Gauge
  centerValue={428_000}
  defaultLabel="ARR run rate"
  formatOptions={{ style: "currency", currency: "USD", maximumFractionDigits: 0 }}
  inactiveFillOpacity={0.4}
  notchCornerRadius={8}
  notchLengthPercent={100}
  spacing={25}
  value={66}
/>
View code
Gauge — short notches, bold corners

Radial depth at 38% with a 12px fillet — stubbier ticks that still read soft at the tips.

Open docs
Open in Studio
<Gauge
  centerValue={428_000}
  defaultLabel="ARR run rate"
  formatOptions={{ style: "currency", currency: "USD", maximumFractionDigits: 0 }}
  inactiveFillOpacity={0.4}
  notchCornerRadius={12}
  notchLengthPercent={38}
  spacing={25}
  value={66}
/>
View code
Gauge — near-circular notches

Full default depth with a 22px corner radius (geometry-clamped) for a capsule / almost-round look.

Open docs
Open in Studio
<Gauge
  centerValue={428_000}
  defaultLabel="ARR run rate"
  endAngle={400}
  formatOptions={{ style: "currency", currency: "USD", maximumFractionDigits: 0 }}
  inactiveFillOpacity={0.4}
  notchCornerRadius={22}
  notchLengthPercent={100}
  spacing={0}
  startAngle={140}
  value={66}
/>
View code
Gauge — linear notch track

Horizontal notch bar via orientation="linear" — same fill model as the arc gauge, responsive parent width.

Open docs
Open in Studio
<Gauge
  orientation="linear"
  value={72}
  totalNotches={72}
  spacing={0}
  notchCornerRadius={3}
  notchLengthPercent={38}
  inactiveFillOpacity={0.4}
  useGradient
/>
View code
Gauge — linear with label below

Optional centerValue and labelPlacement for linear gauges — same placement model as chart legend.

Open docs
Open in Studio
<Gauge
  orientation="linear"
  value={72}
  centerValue={428_000}
  defaultLabel="ARR run rate"
  labelPlacement="bottom"
  labelAlign="center"
  formatOptions={{ style: "currency", currency: "USD", maximumFractionDigits: 0 }}
  totalNotches={72}
  spacing={0}
  notchCornerRadius={3}
  inactiveFillOpacity={0.4}
  useGradient
/>
View code
Gauge — linear dual gradients

Active and inactive notches each interpolate along their own hex ramp when useGradient is enabled.

Open docs
Open in Studio
<Gauge
  orientation="linear"
  value={72}
  totalNotches={72}
  spacing={0}
  notchCornerRadius={3}
  notchLengthPercent={38}
  inactiveFillOpacity={0.4}
  activeGradient={["#a855f7", "#06b6d4"]}
  inactiveGradient={["#334155", "#38bdf8"]}
  useGradient
/>
View code
Gauge - Dither

A flat dither tone as the sector paint, with a progress ring outside

Open docs
Open in Studio
import { DitherPattern } from "@bklitui/ui/charts";
<Gauge
  arcStyle="none"
  centerValue={64}
  defaultLabel="CPU load"
  formatOptions={{ maximumFractionDigits: 0 }}
  progressRing
  sector={{ gradient: "none", color: "url(#gauge-dither)", innerRadius: 0.5, opacity: 1 }}
  suffix="%"
  value={64}
>
  <DitherPattern color="var(--chart-1)" from={0.5} id="gauge-dither" kind="flat" />
</Gauge>
View code

Gauge draws around the middle of its box, not (0, 0), so use a flat tone here rather than a radial ramp.

Bklit UI

Open-source React charts and React Native charts. Copy-paste components for shadcn/ui, built with d3 and Tailwind CSS.

Product

Docs
Components
Chart Examples
Recipes
New
Blocks
Studio
Showcase
Effects
New
Benchmarks

React Charts

Area Chart
Bar Chart
Line Chart
Pie Chart
Candlestick Chart
Composed Chart
Radar Chart
Ring Chart
Scatter Chart
Choropleth Chart
Funnel Chart
Gantt Chart
New
Gauge Chart
Heatmap Chart
Live Line Chart
Profit/Loss Line
Radial Chart
Sankey Chart
Sparkline
Sunburst Chart

Resources

Installation
React Native Charts
Beta
Theming
Agent Skills
Compare Libraries
Recharts Alternative
Migrate from Recharts
Migrate from Chart.js
Migrate from visx
Changelog
RSS Feed
llms.txt

Community

GitHub
Discord
X / Twitter
Sponsor
Chart components are MIT licensed and free to use.
Built by uixmat

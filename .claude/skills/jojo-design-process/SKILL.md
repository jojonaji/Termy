---
name: jojo-design-process
description: How Jojo designs and what they expect. Use when designing, reviewing or iterating on any website, app screen, logo or motion piece for Jojo (Termy and similar), or when turning reference sites into a build. Captures their taste, their feedback style, and the technical traps found while building the Termy canvas.
---

# Jojo's design process

Learned while building Termy (a school register app for Nigerian schools) on a Design canvas, Nov 2026. Update this file whenever Jojo's taste or feedback pattern shows something new.

## 1. How Jojo works

- **Reference first.** Jojo brings real sites and images and names the exact mechanic they like from each one, not "make it like X". Treat each reference as a list of separate mechanics and rebuild each mechanic, not the whole site.
  - Primer: hairline grid, huge tight headlines, rows split by rules, pixel-grid CTA band, big-wordmark footer.
  - Dropship: skeleton cards that fill with data as they cross a beam, tilted floating cards, glossy gradient buttons, glass panels, grain, arc of app icons.
  - PI Planning: stepped vertical-band hover wipe on the headline, bento grid of cards, scroll word-fill statement, comparison table with a highlighted column, trailing cursor.
  - LegacyBridge: bold type, a heavy footer.
  - Glass 3D marks (blue glass, prismatic, frosted jelly): the direction for logo and brand objects.
- **Show, then iterate in small comments.** Feedback arrives as terse, typo-heavy comments pinned to elements ("remove just line", "chnage to yellow bg whenb hovered"). Read the anchor, guess the target, act, and say which target you guessed. Do not ask first. Reply in the comment thread, one short note.
- **Wants everything, fast.** "All of it" means all of it. Build the full set of screens or states in one pass, then refine.
- **Checks by feel in the browser.** Reports are about how it moves ("not working", "jumps", "should be fluid"), so motion and hover behaviour must be right, not just present.
- **Honesty about gaps.** When something can't be matched (3D, scripts, a site that can't be read), say so and give the nearest thing.

## 2. Taste

- **Shape:** square corners, minimum spacing. Grids sit on 2px hairline gaps. Round only glass panels and app icons.
- **Colour:** brand blue and gold as the base. Whites are never pure grey: use `#fcfdff` surfaces and a `#f3f6fd` page ground (white with a touch of blue). Dark is a blue navy (`#0d1330`), not black or plum.
- **Type:** DM Sans 800 for headings with tight tracking (-0.04 to -0.05em). Space Grotesk for people's names and the school name. Instrument Sans for body. Huge headlines, generous scale contrast.
- **Surfaces:** glass (blur, bright top edge, soft shadow), grain overlay, slowly drifting blue / red / yellow glows, glossy Apple-style squircle icons with a highlight and inner shadow.
- **Buttons:** primary is a glossy blue gradient. Black buttons turn yellow on hover. Cards that are blue turn white on hover.
- **Content:** local and honest. Nigerian names, day/month/year dates, three terms, 1366x768 first. No invented quotes, stats or logos. Comparison tables give rivals ticks where they really do the job.

## 3. Motion rules

- One easing: `cubic-bezier(.16,1,.3,1)` (expo out), long durations (0.6 to 1.3s). Smooth and fluid, never snappy or bouncy.
- Ambient motion loops forever and never needs a trigger (belts, glows, floats).
- Hover motion must not move the text under the pointer. Overlay copies need identical layout (split letters identically in both copies).
- Cursor: dark dot plus a gold trail that only shows while moving, scaling up over links.
- Cards that "shoot out" get motion blur at the start, sharp at rest, then fade.
- Always add `prefers-reduced-motion`.

## 4. Technical traps (Design canvas, .dc.html)

- **Do not trust CSS animation alone for hero loops.** If a loop looks frozen, drive it with a `requestAnimationFrame` loop that sets `transform` from elapsed time. Get the root through a `ref` callback, not `document`.
- **Seamless belts:** the track width must include the last gap (`padding-right` equal to the gap) or the loop jumps.
- **Hover vs inline style:** inline styles beat class hover rules. Use `!important` in the hover rule.
- **Canvas is scaled:** convert pointer coordinates with `rect.width / el.offsetWidth`. `position: fixed` is unreliable, use absolute inside a relative root.
- **Layout:** pages fill the viewer's window. Use CSS grid (`repeat(auto-fit, minmax(...))`), not `flex-wrap`, or sections stack full width on narrower windows.
- **Unique ids** for SVG filters (`grn`, `grn2`...). Do not use a `data:` URI for assets.
- **Re-read before editing.** Jojo edits the live canvas by hand. Read the published file first and build on that, and tell them if a publish replaced a file.
- **Python generation:** never use `%` formatting on strings that contain CSS percentages. Use token replace.
- **Scroll-driven animation** (`animation-timeline: view()`) works in focused view, can look gray in a zoomed-out canvas. Keep a visible fallback.
- **3D glass mark:** stack 20+ translucent SVG slices on `translateZ` inside `preserve-3d`, front face gradient, sweeping highlight, rainbow edge strokes, slow tilt keyframes.

## 5. Research method

- Use the headless browser (Playwright) to scrub reference sites: screenshots over time, computed fonts and colours, `@keyframes` names, `document.getAnimations()`, libraries on `window` (gsap, ScrollTrigger, THREE, SplitType).
- Allow hosts through the environment network settings before fetching. If a download is blocked by policy, stop and ask. Do not work around it.
- Screenshots Jojo sends beat anything scraped. Use them.

## 6. Delivery checklist

1. Re-read the live file. 2. Build all of the asked scope. 3. Publish. 4. Reply in each comment thread, short, saying what you guessed. 5. Say what was not checked in a browser. 6. End with a numbered "your move" of 2 to 3 options.

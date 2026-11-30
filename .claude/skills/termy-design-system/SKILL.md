---
name: termy-design-system
description: Termy's visual rules (colours, type, cards, icons, charts, calendar, nav bar) as settled through Jojo's comments in Nov 2026. Use before designing or changing any Termy screen, desktop or mobile, so new work matches what Jojo already approved.
---

# Termy design system

## Brand

- Navy `#0d1330` (text), blue `#2746fb` (primary), gold `#efbc2c` (accent, "Take register"), ink `#16181f` (dark buttons, dark tiles).
- Type: DM Sans for headings and numbers, Instrument Sans for body, Space Grotesk for names and codes.
- Easing `cubic-bezier(.16,1,.3,1)`.
- Copy: plain, short sentences; Nigerian school context (terms, JSS/SS classes, Naira). No lorem ipsum.

## Mobile app look (the "soft" redesign, approved)

- **Page ground**: flat `#f4f6fa`. No gradient wash, no grid pattern.
- **Cards**: white, 28px radius, **no drop shadow, no border**. Row cards hug their content.
- **Stat tiles**: pastel blue `#c9d6fd` / `#dfe8fe`, pastel yellow `#fbf1c7`; one bold blue tile (`#2746fb`) or dark tile (`#16181f`) per group. Blue/dark tiles get only a very soft shadow.
- **Icons**: never in a circle, square or bubble. Just the line icon, coloured by meaning: blue default, green present/success, red absent/alert, amber warning, white on blue tiles, gold on dark tiles.
- **Header**: logo + class chip; bell with **no circle and no border** (red count dot only); avatar circle on the right. Back = round white button with a chevron.
- **Buttons**: pills. Primary dark ink; "Take register" gold; secondary white with a 1px outline.
- **Filters/tabs**: pills; selected = black. If a set must fit the screen, use equal-width columns with short labels (All / To mark / Absent/late); otherwise scroll with an edge fade.
- **Charts**: line graphs, not bars (smooth curve, blue gradient stroke, white dots, dashed comparison line, dashed grid, no area fill). Card stays pure white.
- **Calendar**: shadcn style: white card, no grid lines, rounded day cells, muted weekday header, today in black, status as subtle tints (green present, amber late, red absent, grey future).
- **Light tints over solid colour** for status blocks (e.g. admin class grid): tint background + thin border + coloured text.
- **Avatars**: always perfect circles (watch inherited `min-height`).
- **Action bars** (Save, Preview): sit at the end of the page, never floating over content.
- **Nav bar**: floating white pill; the open tab grows into a grey capsule with its label; other tabs are blue icons only. No glass lens, no shrink on scroll.
- **Notifications**: unread marker is a round red dot.
- Register rows: no grey stripe for unmarked; green/red/gold stripe once marked.

## Desktop website

- Header and footer run edge to edge at any width (square header, padding `max(40px,4vw)`); the content column widens up to about 1880px on very large screens.
- Round blue "Try the demo app" button fixed bottom right.

## Process rules

- Follow the jojo-design-process skill for how Jojo gives feedback.
- A comment on one screen usually means "everywhere": apply the rule app-wide and say so in the reply.
- The desktop web app has the soft look too (`app/soft.py`, appended last in `base.write()`). Change rules there, run `python3 app/build.py` from `app/`, copy `app/out/*.dc.html` into `canvas/project/`.
- Muted text is `#5f6577` (passes 4.5:1 on tints); never `#71717a` or lighter on tinted backgrounds.

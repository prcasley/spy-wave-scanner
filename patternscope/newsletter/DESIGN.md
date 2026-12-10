# Swing Scorecard — Design System

Reference: professional market-data terminals and institutional research reports. Tokens are adapted
from the Binance DESIGN.md (awesome-design-md) dark/light pair; structure follows research-report
conventions (numbered exhibits, source lines, contents page). This file is binding for every Swing Scorecard product.

## Principles
1. Data first. Every page leads with a real figure, table or chart. No decoration without data.
2. Hard edges. Radius 0 (2px on small tags only). No shadows, no glow, no gradients, no scanlines.
3. Hairlines, not boxes. Structure comes from 1px rules and a 12-column grid, not from cards.
4. One accent. Amber marks what the reader should act on. Green and red mean up and down only.
5. Numbers are monospace with tabular figures, right-aligned, always with sign and unit.

## Colour
| Role | Dark (terminal, screen PDFs) | Light (print PDFs) |
|---|---|---|
| canvas | #0b0e11 | #ffffff |
| panel (table header, chart ground) | #12161c | #fafafa |
| hairline | #2b3139 | #dfe2e7 |
| ink | #eaecef | #181a20 |
| ink-strong | #ffffff | #000000 |
| muted | #848e9c | #707a8a |
| accent (amber) | #f0b90b | #b88700 |
| up | #0ecb81 | #0a8f5b |
| down | #f6465d | #cf304a |
| brand mark | #7132f5 square, logo only | same |

Verdict colours: Confirmed = up, Promising = ink, Watchlist only / Faded / Costs kill it = amber, No edge = down, Too few = muted.
Violet appears only in the 10px brand square. Never as text, fill, border or chart colour.

## Type
- Sans: IBM Plex Sans 400 / 500 / 600. Mono: IBM Plex Mono 400 / 500 / 600.
- Display 64/1.0/600/-1.5px · H1 30/1.15/600/-0.5px · H2 15/1.3/600 · Body 11.5/1.5/400 (print: 10.5)
- Label: mono 8.5px, 500, uppercase, tracking 0.08em, muted. Table figures: mono 10.5px.
- No italics. No all-caps sentences; caps are for labels of four words or fewer.

## Layout
- Screen PDF page 11 x 8.5in landscape; print PDF 8.5 x 11in portrait. Margins 36px, 12 columns, 12px gutter.
- Spacing scale 4 / 8 / 12 / 16 / 24 / 32 / 48.
- Header strip 28px: brand square, product name, page code, data date, page number. Footer 22px: section keys, disclaimer.
- Exhibits are titled "EXHIBIT n" + a one-line statement of what it shows, and end with a source line.

## Components
- Table: header row on panel colour with label type; rows 22px, hairline between; zebra never.
- Tag: 2px radius, 1px border in the verdict colour, mono 8.5px. Stamp: solid verdict colour, canvas-colour text.
- Chart: panel ground, hairline grid, 1px axis, mono tick labels, direct labels in ink (never in series colour).
- Bar: flat fill, square ends, baseline hairline.

## Do not
Rounded cards, drop shadows, gradient or glow backgrounds, emoji, icon decoration, centred body text,
coloured body text, more than one accent per page, invented figures.

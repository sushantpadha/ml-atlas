# Handoff — Combined ML Atlas UI/UX Work

**Worktree:** `/home/dietcoke/.t3/worktrees/ml2/ui-perf-refine`  
**Branch:** `ui-perf-refine`  
**Status:** Merged cleanly, `npm run check` passes (`237 chapters, 81 tour stops`, `178 chapter scripts and samples passed`, `vite build` green).

---

## What Was Done (Two Sessions Merged)

### 1. Parent Session (`7be005c`, `404b1d8`, plus earlier Batch 2 `fcc8b77`)
- **Batch 2 UI, accessibility, and perf refinements** (`fcc8b77`): search keyboard nav/pagination, reader/notes focus restoration, idle prefetching, throttled scroll persistence.
- **Prototypes 1–5** (`7be005c`):
  - `Cmd/Ctrl+K` or `/` command & notation palette (`src/symbols.ts`, `src/main.tsx`).
  - Dark-mode SVG legibility support (`vite.config.ts`).
  - Milestone progress & tour navigation (`src/views.ts`, `src/Map.tsx`).
  - Quote jump-back + passage flash from note cards (`src/Notes.tsx`, `src/notes.css`).
  - WIP prerequisite bar (`src/main.tsx`, `src/style.css`).
- **Sol review fixes** (`404b1d8`): mobile selection, silent prefetch, detour stack, palette focus trap, a11y, JSX lazy `img`.

### 2. Design/UX Hill-Climb Session (`95aad36`, merged at `e8daac4`)
Two rounds of research (Tufte, Butterick, Distill, Ciechanowski, Gwern, Stripe Press/Increment, Linear/Craft) + `gpt-6.2-sol` critique + interactive HTML prototypes. Approved direction ("yes to all defaults"):
- **Hairline inline SVG icon system** (`src/icons.tsx`): `16×16`, `stroke-width: 1.3`, rounded caps/joins, `fill: none`. Replaces Unicode glyphs (`○ ◐ ✓ ✎ + − ← → # ?`) and text theme toggle across `Map.tsx`, `main.tsx`, `shared.tsx`.
- **Reserved teal rule enforced everywhere:** Teal (`#006e69` light / `#79d6c7` dark) appears **only** inside the TinyCLIP tour (`.tour`). Zero `--accent` references remain in `src/notes.css` (also cleaned up `.atlas-editor-quote` and `.atlas-passage-flash` from `7be005c`). Tour badges, stop numbers, and edges are hidden in *All chapters* and *Modern LLMs*.
- **Calm reading plate & editorial marginalia** (`src/style.css`, `src/notes.css`, `src/Notes.tsx`, `src/main.tsx`):
  - Static `Source Serif 4` weight `400` (no `380`), `17px/1.64`, `max-width: 62ch`, `overflow-wrap: break-word`.
  - Soft `color-mix` link underlines, `tabular-nums` on counters/stop numbers, full-strength `--muted` inactive TOC items (no `opacity: 0.45`).
  - Saved-quote highlight: quiet `9% --ink` wash (`14%` dark mode), no underline competing with blue links.
  - Borderless note cards with hairline top rules, ghost text actions (`Edit` / `Delete` / `Cancel`), flat `--ink` `Save note`.
  - Completion toggles use the hairline SVG circle over an accessible visually hidden `<input type="checkbox">` with sentence-case labels.
  - Hover/focus-reveal `#` permalinks on desktop (always visible on touch/small screens).
- **Cartographic map & steady tour** (`src/Map.tsx`, `src/style.css`):
  - Flat `--paper` ground (dot grid removed).
  - Adaptive horizontal cubic Bézier tree edges (`dx = Math.max(28, (q.x - x) * 0.48)`), `1px` `--line` tree edges, `1.25px` dashed `--link` cross-links at `65%` opacity.
  - Crisp `2px`-radius nodes, `inset 0 0 0 1px var(--ink)` selection ring, soft `6% --link` `.lit` trace wash.
  - All pulsing keyframes, `route-glow`, and marching ants removed.
  - Compact `36px` tour banner strip, joined hairline segmented view switcher, header active nav underline, search input with hairline magnifier + `<kbd>/</kbd>` keycap (full-width on mobile).

### Prototypes (Reference)
- `/home/dietcoke/.t3/userdata/providers/antigravity/ac0a3dfd6dddb20962cecff6ee5fe65e19d3923be20e52c5ab52ff877f7e4c32/antigravity-acp/brain/e0b4dfdc-8aa0-43b5-881c-0aa23b279b3e/prototypes/reader-and-notes.html`
- `/home/dietcoke/.t3/userdata/providers/antigravity/ac0a3dfd6dddb20962cecff6ee5fe65e19d3923be20e52c5ab52ff877f7e4c32/antigravity-acp/brain/e0b4dfdc-8aa0-43b5-881c-0aa23b279b3e/prototypes/map-and-icons.html`

---

## Blockers Cleared
- **T3 browser sandbox fixed:** `t3 browser setup --base-dir /home/dietcoke/.t3` ran and loaded the AppArmor profile (`t3-chrome-headless-shell`). `npm run browser` and `html_preview` should now work.
- **GitHub issue specs accessible via:** `gh issue list -R sushantpadha/ml-atlas` (or `gh issue view <num> -R sushantpadha/ml-atlas`).

---

## Next Issues & Key Constraints (from `sushantpadha/ml-atlas`)

| Issue | Scope | Best Order / Dependency |
|---|---|---|
| **#6 Minimap** | Right-side numbered section list above notes in the reader; tick/note indicators; active section highlight; slim sticky bar on phone; remove left "In this chapter" list; cover in `checks/reader.mjs`. | **Start first** (self-contained UI, builds cleanly on the calm reader + `icons.tsx` + `notes.css`). |
| **#3 Mega map** | Single map of all 9 parts with distinct non-teal colors + text labels; cross-part arrows without hover; richer relation kinds with one-sentence `why` + sources; filters/bundling; cycle check only on `needs`; outline text form at 390 px; `npm run check` validation. | **Second** (major `Map.tsx` + `graph.ts` work; keep teal reserved for TinyCLIP tour!). |
| **#7 Glossary** | Entries with one-sentence definition, symbol, aliases, key chapters, and build-time section occurrences; linked from notation/search/mega map. | UI shell anytime; full content best after chapter rewrite (#4). |
| **#5 Own figures** | Redraw 47 `public/figures/*/*.webp` source figures as our own SVGs / scripted plots / open renders; credit `"Ours, after ..."`; legibility at 390 px in both themes. | Independent content/SVG track; best after #4 settles which figures each chapter keeps. |

---

## Verification Checklist for Next Agent
- Work in `/home/dietcoke/.t3/worktrees/ml2/ui-perf-refine` (branch `ui-perf-refine`).
- Read `AGENTS.md`, `docs/WORK.md`, `docs/STYLE.md`, and run `npm run browser` once to visually verify the merged UI at 390 px and 1440 px (light & dark) before starting #6.
- Preserve the **reserved teal rule** (`--accent` = TinyCLIP tour only) and **hairline inline SVG icon set** (`src/icons.tsx`) in all new UI.
- Note: `ui-perf-refine` has not yet been pushed or merged into `main` / `atlas/main`. Push/merge only after owner approval or per `AGENTS.md` once checks + browser pass.

# `exam` Rules
> Full CSS/UI specs: [docs/AGENTS_DETAILED_SPEC.md](docs/AGENTS_DETAILED_SPEC.md), [RULES.md](RULES.md).

## 1. Answer Format
- No dense prose in tables/solutions/cards; use vertical lists (`.table-list`, `.sol-list`, `.sol-item-row`), dedicated example lines (`<span class="example-tag">Eg</span>`/`.sol-example`), and numbered headings (`1.`, `2.`) with sub-items (`a.`, `b.`, `&bull;`).
- 2M answers: direct engineering facts only (bold title + 1-line definition + `Example:` line, numbered points, or Given → Formula → Result with units).
- Solution sub-labels upright (`font-style: normal !important`, `font-weight: 600`); conclusions/checks use `--ans-muted-*`, `.sol-badge-safe`, `.sol-ans-tag`, `.sol-item-final`.

## 2. Visuals & Motion
- Themes via `globals.css` vars (`geotech_theme`): `light` (`#fbfaf8`/`#ffffff`/`#f3f1ec`) and `dark` (`#09090b`/`#141416`/`#1c1c1f`). Never hardcode colors.
- No 1px structural borders: closed cards (`.q-item`, `.checklist-card`) use `--card` + `--shadow-sm`; expanded (`.is-open`) reset to `transparent` + `box-shadow: none`; solution rows (`.sol-item-row`) have no sub-card boxes.
- Typography: `--font-size-h1..h6`, `body-large/medium/small`, `24px` stats, `11px` uppercase overlines, `820px–1160px` max-width; never monospace on stats, marks pills, or formula descriptions/units.
- Hugeicons via `src/components/ui/icons.tsx`; zero sparkles (`hgi-star` only). Sliding pill uses `.layout-pill-indicator` (`cubic-bezier(0.16,1,0.3,1)`, `0.28s`) with transparent active button bg.

## 3. KaTeX & Formulas
- Never apply `border: none !important` on `*`/`*::before`/`*::after` (breaks `\frac`); preserve `.katex .mfrac .frac-line`.
- Strip HTML entities/tags before KaTeX, escape `\%` and `\&`, brace negative exponents (`10^{-3}`). Pass `npm run test:formulas` after formula/data edits.

## 4. Pipeline, Views & Git
- Data source: `subjects/<id>/` + `subjects/registry.json`; run `npm run export:data` to regenerate `src/data/*.json`. Keep scripts in `scripts/`, none in root.
- Git & verify: stay on `main` only (no branches/worktrees). Run `npx tsc --noEmit` + `npm run build` (+ `npm run test:formulas` for data changes) before finishing.
- Nav: auto-hide sticky header (`scrollY <= 64`), 4 1-word tabs (`Questions`, `Checklist`, `Formulas`, `Timetable`; no `Notes`), pure numeric badges, `<DropdownMenuSeparator />` + distinct selected bg in subject switcher, mobile bottom nav (`<=768px`) + back-to-top button.
- Questions/Checklist: start with 3-col `.control-panel` (`Year`, `Unit`, `Repeated`, `Type`, `Status`, `Marks`), no recessed pill tracks, all 4 years (`2025`–`2022`) active, `Most Repeated` ordered `4x`→`3x`→`2x` (`clusterYears.length >= 2`), pastel year badges w/ hover tooltip, left checkbox, right icon-only `.action-island`, bottom `View Answer`. Exclude `Later` items (`0.65` opacity) from all denominators.
- Notes/Formulas/Timetable: hide `.sol-view-switch-row` without note; auto-default to `My Answer` when saved (`table-layout: fixed`, pre-extracted display math, `localStorage` + `/api/progress`). Formulas: minimal `.formula-control-bar` (cards only, 3-col `.formula-param-grid`, no Exam Insight). Timetable: `src/data/timetable.json` + `civil_exam_timetable_custom_v1`, blue today highlight, muted green `✓ Done`.

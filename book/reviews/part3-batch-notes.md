# Part 3 review notes & UI audit

Reviewed `atlas/duet/part3-attention` (`7d95cb1`, 28 commits: 27 chapters drafted + 1 fix commit).
`main` remains clean at `893a2b5` until batch verification promotes chapters.

## Audit summary

- **Scope discipline:** 87 files changed, 0 unrelated app/CSS/finished-chapter files touched.
- **Status hygiene:** All 27 chapters are marked `"status": "drafted"` in `book/chapter-plans/<id>.md` with candid `book/reviews/<id>.md` handoff notes.
- **Self-correction:** `7d95cb1` fixed an inaccurate neighbouring-token routing claim in `moe.mdx` after opening Mixtral section 5, plus two figure labels.
- **Deep reads verified:** `attention.mdx` (full), `rope.mdx` (standard), `mla.mdx` (short). All derivations, sign conventions, and numbers verified by hand:
  - `rope.mdx`: `q^T R((n-m) theta) k`, cosine form `|q||k| cos((m-n) theta + phi_q - phi_k)`, 30° lead -> peak at `m-n=1`, slowest period at `d_h=128` (~54,407 tokens).
  - `mla.mdx`: absorption trick, why RoPE breaks absorption (shared 64-dim RoPE key), 60-layer 131,072-token fp16/bf16 cache (8.4 GiB vs 480 GiB).
  - `attention.mdx`: Gaussian kernel equivalence with equal-key-norm assumption, 3-token example, shape-annotated pseudocode, "remove a piece" check questions.

## Items for Astra's batch verification

1. **Run local checks on `duet/part3-attention`:**
   - `npm run check`
   - `python3 checks/<id>.py` across all 27 new scripts
   - `npm run browser` (390 px and 1440 px, light and dark) — Duet did not have local Chrome.
2. **Visual spots to inspect closely:**
   - `rope.mdx`: `60°` arc labels (`x="124" y="84"`, `x="240" y="117"`) for overlap.
   - `rmsnorm.mdx`, `moe.mdx`, and other table-based figures at `390 px` width.
3. **Citations / deepening pass (later):**
   - `attention.mdx`: open and cite the 1964 Nadaraya-Watson papers if keeping "1960s".
   - `rope.mdx`: cross-link / cite long-context frequency adjustments once Part 7's `long-context` lands.
   - `mla.mdx`: optionally add query compression (`1536`) and output-side absorption (`W_UV` into `W_O`) when deepening.
   - `moe.mdx`: note symbol reuse (`E` = experts here vs. embedding matrix earlier).
   - `rmsnorm.mdx`: confirm the "comparable quality" wording directly against the Zhang & Sennrich abstract.

## UI & app observations (do NOT block Part 3/7 drafting)

Save these for a single cleanup pass after Part 3 + Part 7 drafts are verified:

1. **Bundle size & eager chapter loading (`src/main.tsx`):**
   - `import.meta.glob("../book/chapters/*.mdx", { import: "default", eager: true })` bundles every chapter into one `index-*.js` chunk (~1.4 MB min / 302 KB gzip with only 7 chapters).
   - With ~73 chapters after Part 3 + Part 7, switch chapter bodies to lazy imports while keeping a lightweight search index.
2. **Default route & landing focus (`src/Map.tsx`, `src/main.tsx`):**
   - The map currently highlights the TinyCLIP tour by default (`Follow TinyCLIP tour`). Once Part 3 + Part 7 are promoted, add an optional "Attention -> Modern LLMs" reading view or start focus on `attention` / Part 3.
3. **Minor reader polish (`src/main.tsx`):**
   - The `[url]` effect writes `progress` inside its closure when auto-marking a chapter `"reading"`; use a functional updater (`setProgress((p) => ...)`) when cleaning up UI later.
4. **Palette & typography (`src/style.css`):**
   - Warm-paper light (`#faf8f1`) and slate dark (`#141b21`) themes, `Source Serif 4` + `IBM Plex Sans`, clean spacing and focus rings — no rework needed.

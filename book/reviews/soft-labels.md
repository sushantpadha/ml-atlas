PASS: every remaining claim is supported by a source, a derivation or `checks/soft-labels.py`. Nothing was built or rendered.

## Checked

- Rederived equations (1) to (8), the tied-logit optimum, the range bound, the coercivity argument, the linear span argument and the decoupled Hessian. `checks/soft-labels.py` passes.
- Checked against source text: Bucila section 2.3 and Tables 2-3; Ba and Caruana section 2.2; Hinton sections 2, 2.1 and 3; Muller section 4 and Figure 5; Menon Figure 1, Lemma 1 and Proposition 3; Cho and Hariharan Tables 3 and 8; Zhao Table 1, Table 8 and appendix; Stanton Figure 1 and pp. 8-9; Phuong and Lampert Theorem 1; TinyCLIP section 3.1.
- Compared the chapter with `3162774` after the rewrite, including the edit in `aedd2c4`.

## Fixed

- The abstract now states that the squared-error limit needs $T\to\infty$. It no longer says the approximation requires large $T$, since large $T$ relative to the logit ranges is what makes our bound tight.
- The Zhao ablation now states that labelled cross-entropy was also used, with weight one.
- Restored claims that `aedd2c4` dropped: the ensemble can label further inputs, the student has little incentive to fit tiny probabilities, temperature raises them, logit regression reappears as a limit, the most accurate teacher in Menon's plot did not give the best student, and TinyCLIP's temperature is fixed and separate from the large-$T$ limit.
- Defined "transfer set" at first use, and clarified two hidden answers, two captions and one Hessian sentence.

## Added claims

- The deepest teacher in Menon's Figure 1 gave the least accurate student (read from the plot).
- TinyCLIP uses a fixed temperature (section 4 gives the default, and the supplement lists its reciprocal as 50).

## Unverified

- Minor: no published version of the two-sided range bound or the decoupled convexity condition was found by the source pack. Both were rederived here.

## Where to look

- The body is shorter than the guide's 6,000-word figure for `full`. No length was added.
- `menon-teacher-depth.webp` is CC BY-NC-SA 4.0 according to the source pack; the licence page was not reopened.

Strict review (issue #9, 2026-12-30): marked the last stub as an appendix. No change to the argument.

Figure permissions update (issue #5, Batch C): replaced CC BY-NC-SA 4.0 `menon-teacher-depth.webp` with original qualitative SVG `menon-teacher-depth.svg` (no digitised axis values) and removed 5 confirmed-unused `.webp` files in `public/figures/soft-labels/`. No third-party artwork remains.

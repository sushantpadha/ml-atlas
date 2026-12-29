PASS. Every remaining claim is supported or listed below as minor and unverified. Tier standard. Reviewed 2026-12-30.

Checked: Hewitt and Liang table 1 and section 3 (ELMo1), Meng et al. section 2 and figure 2, the Anthropic report (method, feature assessment, coverage, limitations), Alain and Bengio, Vig et al. abstract, Elazar et al. abstract and control, Makelov et al. introduction, Elhage et al. on superposition, Cunningham et al. abstract. All were fetched and converted to text. `checks/interpretability.py` passed.

Fixed: the control task tags word types, not words; selectivity is no longer read as what the network may be credited with; Meng's "helped most" and "far more than attention" replaced by the two sites and the figures 8.7, 6.6 and 1.6; "about 65%" of variance is "at least 65%"; superposition is stated as a hypothesis.

Added claims: probe and mediation history, amnesic probing, the SAE equations and loss, coverage and limitation figures, the dormant-pathway example (our small version of Makelov et al., computed in the check), a fourth question.

Unverified, minor: "language researchers then probed for parts of speech and syntax" rests on Hewitt and Liang's introduction. The warnings on fresh inputs and large interventions are methodological advice without a citation.

Where to look: `npm run check` was not run. The six new links need `npm run bib`. Check the two tables at 390 px.

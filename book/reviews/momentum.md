PASS. Every claim is supported or listed below as unverified.

Checked: buffer sums and filter gains, characteristic roots, stability range, tuned quadratic rate, Nesterov shift of variables, noise floor, and both PyTorch updates, by hand and in `checks/momentum.py`. Sutskever et al. pp. 1-4, Kidambi et al. proposition 3, Lessard et al. section 4.6, Goyal et al. p. 4, Shallue et al. section 4.4 and the PyTorch 2.15 SGD page were read.

Fixed: Kidambi's lower bound is "at most a constant factor over SGD", not "no better than SGD". The counterexample to the quadratic rate uses the tuning for mu=1, L=25 and particular starting points. The abstract now says the square-root rate needs tuned parameters. Internal word "anchor" removed.

Added claim: the three-cycle of the counterexample, now computed in the check.

Unverified: the 1964 and 1983 dates rest on Sutskever et al.'s attributions; Polyak and Nesterov were not opened. The Kidambi proof was not checked.

Where to look: `book/chapters/sgd.mdx` section `momentum` still says stochastic heavy ball "does no better than SGD for any choice of its parameters", which overstates the same proposition.

Strict review for issue #9 (2026-12-30): read in full. The hidden questions now have their own "Check yourself" section. No claims changed.

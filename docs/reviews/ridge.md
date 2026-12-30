PASS. Every remaining claim is supported or listed below as minor and unverified.

Checked: every number and derivation (`python3 checks/ridge.py` passed); Bishop 3.1.4 and equations 1.65 to 1.67; The Elements of Statistical Learning section 3.4.1, read in the book; Dive into Deep Learning 3.7, read from the repository; Loshchilov and Hutter cited for decoupled decay (not reopened).

Fixed: "removes noise and leaves the signal nearly alone" replaced by the exact bounds; positivity of lambda and the unpenalised offset made explicit; "never exactly zero" narrowed; "every large model uses it" removed; prose rewritten to STYLE.

Added claims: abstract and core statement; Hoerl and Kennard 1970 and their motivation, as reported by Hastie et al.; shrinking towards earlier weights (checked in the script).

Unverified (minor): "widely used in training neural networks" rests on d2l's remark.

Where to look: the figure and the prediction on the two weights are unchanged.

Strict review for issue #9 (2026-12-30): read in full. The opening names two noisy measurements of one quantity in place of two surveyors.

PASS. Every remaining claim is supported or listed below as minor and unverified.

Checked: InstructGPT pages 6-9, 17 and table 6 (data, 16 epochs, validation loss, compute), LIMA abstract, data table and section 5, Gekhman et al. sections 4 and 5 (PDF). Script checks the masked loss, gradients and the frequency claim.

Fixed: demonstrations were written by labelers, not "taken from earlier models"; the frequency property holds for one division over all tokens, not per-conversation averaging; the quantity ablation is on 7B graded by ChatGPT; removed "one of the most common bugs"; sampled versus greedy decoding of mixed styles; "sampled outputs" in distillation.

Added claims: the 3:1 answers example under per-conversation averaging (script).

Rewrite added: chain rule identity, the KL argument for the frequency fit with its prefix condition, the multi-turn exercise.

Unverified, minor: the pretrained model's reply to the egg question is illustrative.

Where to look: the SVG text at 390 px (npm run browser not run).

Strict review (issue #9, 2026-12-30): states what the LIMA ablations found (section 5), which the text had only mentioned.

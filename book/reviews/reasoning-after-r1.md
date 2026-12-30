PASS: every remaining claim is supported by the cited reports or the check script, apart from the minor items under Unverified.

Checked: Qwen3 v1 (modes, budget), GLM-5 v2 (thinking modes, GRPO, HLE rows and limits), Kimi K3 v2 (section 4.1.2, evaluation settings), downloaded as PDFs; Raschka's overview through a web fetch. checks/reasoning-after-r1.py passed.

Fixed: Qwen3's budget is manual truncation with a stop instruction, not training; GLM-5's HLE pair also differs in length limit; removed "the first reasoning models always thought" and the claim that maximum effort is worth more than a year of progress; weakened the stated reason for Kimi's merging.

Added claims: Qwen3 sec. 4 (budget emerges without training); GLM-5 length limits; Kimi K3 over-budget reward -1 and annealed multiplier; marginal tokens per extra solved question (check script).

Unverified: the selection of three systems is ours. Models A and B are invented.

Where to look: the table and the last two paragraphs of section compare.

Strict review (issue #9, 2026-12-30): two chapter links were broken. Reports are cited at the claim. Added our own model of a token cap against a token price (check script). Still short for its tier.

First reading pass (2026-12-31). Checked the nine teachers and on-policy distillation against section 4.1.3 of the Kimi K3 report.

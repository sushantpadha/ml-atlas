PASS: every remaining claim is supported by a cited page or the check script, apart from the minor items under Unverified.

Checked: OpenAI's post of 12 September 2024 (AIME rows, appendix pass@1, training and hiding claims) and the ARC Prize report with its updates, both through a web fetch summariser; DeepSeek-R1 AIME figures in the extracted paper. checks/o1-generation.py passed.

Fixed: table rows are o1, not the released o1-preview (44.6%); GPT-4o is 12% in the post's text and 9.3% in its appendix; removed the uncited minute-long pause and product-emphasis remark; the first step of the table no longer attributed to training alone; ARC training data stated as 75% of the public training set; one data point no longer presented as a general law; dropped the claim that simple requests only lose time.

Added claims: o1-preview 44.6% and GPT-4o 9.3% (OpenAI appendix); 100 semi-private tasks (ARC); raters did not prefer o1-preview on some language tasks (OpenAI); R1 reported comparable scores without search or process rewards (R1 paper).

Unverified: quotations came through a summariser, since openai.com pages are not extracted locally. The function of two budgets is our summary of two plots.

Where to look: the table caption and the paragraph after it.

Strict review (issue #9, 2026-12-30): five chapter links were broken. Replaced a reference to three columns that no longer exist.

DRAFTED (awaiting review): Standard tier. About 3,400 words of main text, including the review questions and excluding the appendices.

Numbers checked against `.sources/packs/rag.md` on 2026-12-30. The cited papers were not reopened.

Checks run: `checks/rag.py` recomputes BM25, the toy and latent examples, the accuracy identity and the cost table.

Not rerun: the DPR scores 72.29, 57.46 and 58.35 and the Flan-T5 outputs. They come from the pack's local run (`checks/rag.py --models DIR`), and the model snapshots are not on this machine.

Double-check:

- "When to use which" is our synthesis.
- The reading of the story-generation failure through the latent gradient is ours, not Lewis et al.'s.
- The prefix-posterior form of the sequence model and the two-passage example are ours.
- Chen et al. (2017), Voorhees and Tice (1999) and Contriever are credited through the papers that cite them.
- No source later than 2024 was read.

Style check (issue #9, 2026-12-30): too long for its pack, so the body was cut from about 5,100 to 4,500 words. The cost arithmetic and the fine-tuning detail moved to appendices, repeated results were removed, and hit rate is the one name for that quantity. Facts still await review. A follow-up cut the body to the pack target and brought the marginal prefill estimate back into the main text.

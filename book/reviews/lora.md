PASS. Checked Hu et al. sections 4.1 and 4.2 and Figure 1. Rederived both gradients and the counts. The opening now starts from the memory that full fine-tuning needs. Added the first step in the effective weight, which shows what the rank limit costs, and tested it. The Adam remark carries the paper's condition on initialisation, and the backward pass allows recomputation. The GPT-3 sizes are the authors' numbers. The dropout condition on merging is our reasoning, since section 4.1 does not mention dropout.

Sources opened: Hu et al., LoRA (arXiv 2106.09685) pp. 4-5, sections 4.1 and 4.2. Read from the PDF text.

Figure: `parallel.webp`, Hu et al., Figure 1, https://arxiv.org/abs/2106.09685. arXiv non-exclusive distribution licence (http://arxiv.org/licenses/nonexclusive-distrib/1.0/).

Final edit: unslop and technical-writing passes done.

Checks: `checks/lora.py` compares both gradients with autograd, checks the B=0 start, the first step in the effective weight, the rank bound, the merge and the counts.

Strict review (issue #9, 2026-12-30): added an abstract, renamed four section titles, wrapped the pseudocode.

- 2026-12-31 (#5): Replaced `parallel.webp` with original SVG diagram (`parallel.svg`). Updated caption to note redrawn provenance.

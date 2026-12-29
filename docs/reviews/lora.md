DRAFTED (needs review): Tier full (heavy form).

Sources opened: Hu et al., LoRA (arXiv 2106.09685) pp. 4-5, sections 4.1 and 4.2. Read from the PDF text.

Figure: `parallel.webp`, Hu et al., Figure 1, https://arxiv.org/abs/2106.09685. arXiv non-exclusive distribution licence (http://arxiv.org/licenses/nonexclusive-distrib/1.0/).

Final edit: unslop and technical-writing passes done.

Checks: `checks/lora.py` compares both gradients with autograd, checks the B=0 start, the rank bound, the merge and the counts.

Double-check:

- GPT-3 memory and checkpoint sizes are the authors' numbers.
- The dropout condition on merging is our own reasoning; pp. 4-5 do not mention dropout.

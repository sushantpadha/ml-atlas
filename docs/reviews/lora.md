DRAFTED (needs review): Tier full (heavy form).

Sources opened: Hu et al., LoRA (arXiv 2106.09685) pp. 4-5, sections 4.1 and 4.2. Read from the PDF text.

Figure: `parallel-path.svg` is our own, computed by `checks/lora.py`, after Figure 1 of the paper (idea only, no artwork copied). No third-party licence.

Final edit: unslop and technical-writing passes done.

Checks: `checks/lora.py` compares both gradients with autograd, checks the B=0 start, the rank bound, the merge and the counts.

Double-check:

- GPT-3 memory and checkpoint sizes are the authors' numbers.
- The dropout condition on merging is our own reasoning; pp. 4-5 do not mention dropout.

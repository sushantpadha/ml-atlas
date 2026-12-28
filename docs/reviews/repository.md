DRAFTED (needs review): Tier full.

Sources opened: TinyCLIP code at ad981bf (`script/auto_weight_inherit_100to75.sh`, `src/training/{params,main,train,optimizer,scheduler,data}.py`, `src/open_clip/{clip_soft_loss,loss,model,l0module}.py`), TinyCLIP paper section 3.1 and 4.1, supplement Appendix B Table 8.

Figure: `gather.svg` is our own, drawn by `checks/repository.py`. No third-party licence.

Final edit: unslop and technical-writing passes done.

Checks: `checks/repository.py` tests loss averaging, the factor 2 against Eq. 1, cross-worker key gradients, the logit gradient and the identical-input floor on CPU. Nothing ran on the repository itself. No browser pass.

Double-check (read from code, not run):

- The first forward pass uses student scale 1/0.07 (model default; only encoder weights are inherited, and the reset to 50 follows the optimiser step).
- Without `--gather-with-grad` no key carries a gradient under `--local-loss` (`loss.py` `gather_feature`).
- The synthetic dataset gives identical inputs.
- Line numbers in the flag table.

PASS. Reread every cited line at ad981bf: the flags and defaults, the loss, the gather, the pruning step, the optimiser rebuild and both scale writes. Main.py copies only encoder tensors, so the first student pass does use 1/0.07. L0module.py counts only attention and feed-forward weights, and the penalty is now described as an estimate over that budget. Added the observation that student and teacher start from the same checkpoint. The repository itself was not run.

Sources opened: TinyCLIP code at ad981bf (`script/auto_weight_inherit_100to75.sh`, `src/training/{params,main,train,optimizer,scheduler,data}.py`, `src/open_clip/{clip_soft_loss,loss,model,l0module}.py`), TinyCLIP paper section 3.1 and 4.1, supplement Appendix B Table 8.

Figure: `gather.svg` is our own, drawn by `checks/repository.py`. No third-party licence.

Final edit: unslop and technical-writing passes done.

Checks: `checks/repository.py` tests loss averaging, the factor 2 against Eq. 1, cross-worker key gradients, the logit gradient and the identical-input floor on CPU. Nothing ran on the repository itself.

Second opinion (Astra, 2026-12-29), checked and corrected: an Adam restart affects more than one update.

# Part 7 notes

Details that left the old chapter-plans and are in no chapter text. None of these chapters has a pack. Ids in code are source ids in `book/sources.json`.

## chinchilla

- On the loss law `L = E + A P^-a + B D^-b` with `C = 6PD`: at a fixed `C`, `L - E` is a sum of two exponentials in `log P`, so it is strictly convex and the minimum is unique. At the minimum `L - E` falls as `C^(-ab/(a+b))`.
- On the refitted constants, a factor of two in size costs about 0.005 nats at 5.9e23 operations (in the text) and about 0.002 at 3.8e25 (ours).
- Sources the text does not use: `bahri2021explaining` pp. 1-4, a theory of the exponents. `ssbd` 5.2 p. 64, approximation and estimation error. `murphy` (library text `pml-book`) p. 572 only names the scaling hypothesis. Rosenfeld et al. (2019) and earlier learning-curve work were not opened, so claim no priority.

## training-compute

- With `C = 6PD` from the model and `C = ntFu` from the hardware, errors and growth rates add in logarithms.
- A regression over many runs averages out independent errors. It does not remove a shared bias in the achieved fraction, or the selection of record runs.
- `caqa6`: pp. 36-37 and 90 on the end of Dennard scaling, p. 61 on energy per operation, pp. 515-516 on power usage effectiveness. No second textbook was found.

## algorithmic-progress

From the training-compute plan.

- Let `C_i(l)` be the compute method `i` needs for loss `l`, with strictly decreasing loss curves. The saving `C_0(l)/C_1(l)` equals one constant `A` at every `l` exactly when `L_1(C) = L_0(AC)`, a pure shift in `log C`. For `L_i = E + k_i C^-g_i` the saving varies as `(l-E)^(1/g_1 - 1/g_0)`, so different exponents make it depend on scale. Proof: invert the curves. The result is elementary, and we did not search for its first statement.
- `gundlach2025origin` pp. 1-5 tests the eight-month halving and finds that efficiency gains depend on compute scale.

## flops-dollar

From the training-compute plan.

- `trainingcost` pp. 1-5: the amortised cost of the most compute-intensive training runs grew 2.4 times a year since 2016 (90% interval 2.0 to 2.9). The text quotes Epoch's later figure of 3.5 since 2020.
- Dividing Epoch's compute growth by cost growth mixes different samples. Treat it as a check only.

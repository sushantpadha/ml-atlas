# Soft labels survey finish

Compared the full style diff from `099f6a8` to `1f8ac6e`, including conditions, displayed equations, section IDs and citations. The tied-logit example keeps the explicit choice of $y=1$. The ImageNet paragraph now attributes the 29.16% error to dropping the distillation term early during student training. Cho and Hariharan report 29.02% in the separate run with a 50-epoch ResNet-34 teacher. [Cho and Hariharan, section 5.3 and Tables 3 and 8](https://arxiv.org/pdf/1910.01348).

## Checks

- Recomputed the teacher table at $T=1,4,20$, the tied-logit residuals of 0.01754 and 0.01307 nats, and the fixed student's KL of 0.018579 nats. Checked both conditional KL rows using full-precision probabilities before rounding.
- Checked both logit-segment identities by differentiating log-sum-exp and by numerical quadrature. The covariance quadratic form is the minimum over constant offsets of the weighted squared error. The pointwise probability bounds hold for each offset, so taking minima gives both sides of the range bound. Checked the bounds at all three temperatures and both fixed-logit limits at $T=10000$.
- Solved the mixed loss with one logit fixed and checked the full gradient at the solution. With class 3 as the label and weight one, the prediction moves from class 3 at $T=1$ to class 1 at $T=4$.
- Checked the decoupled Hessian by automatic differentiation below, at and above $\beta=\alpha(1-p_y)$ for $\alpha=1$. The proof uses the nonnegative covariance coefficients for sufficiency. For necessity, a direction orthogonal to the binary log-odds gradient leaves only the conditional curvature, which is negative below the threshold when $q_y$ is close enough to one.
- Checked the linear span argument against Theorem 1. Gradients lie in the span and the empirical Hessian is positive definite when restricted to that span. Full-support targets give bounded sublevel sets there, so the Hessian has a positive lower eigenvalue bound on the trajectory's sublevel set. The script tests the projection and full-recovery cases with discrete gradient steps. [Phuong and Lampert, Theorem 1](https://proceedings.mlr.press/v97/phuong19a/phuong19a.pdf).
- Checked the MNIST counts and temperatures, the CIFAR-100 conditional-loss ablation and the ImageNet comparison in the cited papers. [Hinton et al., section 3](https://arxiv.org/pdf/1503.02531) and [Zhao et al., Tables 1 and 8](https://arxiv.org/pdf/2203.08679).
- The chapter script checks the generated `wrong-classes.svg` byte for byte. It also preserves the earlier rounding check for teacher A at $T=1$, where the unrounded class-1 probability is 0.946499 and rounds to 0.946 at three decimal places.

## Figures and gaps

`wrong-classes.svg` is generated from the chapter's example. `menon-teacher-depth.webp` stacks panels from Menon et al., Figure 1. The source pack records CC BY-NC-SA 4.0 for the Menon figure. The other prepared source figures are outside this chapter.

Hinton et al. give no labelled-loss weight or variation across seeds in the reported MNIST run. The full technical review and batch browser pass are pending. The graph check still reads the previous chapter's `done` status. Integration will set the new survey to `drafted`.

# Chapter plans

## scaling

Why does changing width sharpen attention? Independent products add variance. Hold a three-key row at one standard deviation on either side of zero and plot both softmax rows. Separate typical spread from a bound on the maximum.

Vaswani et al., section 3.2.1, equation 1 and footnote 4 give the scaled lookup, saturation motivation and independence argument. checks/scaling.py verifies the example, derivative and variance. The figure plots the illustrative scores directly.

## online-softmax

How do we combine tiles when the maximum changes? Rescale the old mass before adding the new one. Step through scores 2, 1 and 4 and show what a missing correction does. Separate a streaming normaliser from a streaming probability vector.

Milakov and Gimelshein, Algorithm 3 gives the running maximum and denominator and the second pass for probabilities. Dao et al., Algorithm 1 combines partial attention outputs. Use an unnormalised vector numerator here. Compare against direct softmax and its gradients in checks/online-softmax.py.

# Notation

Read shapes left to right. The last axis holds features unless a figure labels it otherwise. In a batch of sequences, $X$ has shape $B \times N \times d$. Each row at a fixed batch index describes one token.

| Symbol | Meaning |
| --- | --- |
| $B$ | Examples in the physical batch |
| $N$ | Tokens in one sequence |
| $d$ | Model width |
| $h$ | Attention heads |
| $d_h$ | Width of a query or key in one head |
| $Q,K,V$ | Queries, keys and values |
| $\tau$ | CLIP temperature. The logit scale is $1/\tau$. |
| $T$ | Distillation temperature |
| $\log$ | Natural logarithm |

For equal heads with $d=h d_h$, split the feature axis into $h$ groups and move the head axis before the tokens. Queries now have shape $B \times h \times N \times d_h$. Multiplying by the transpose of the last two key axes produces $B \times h \times N \times N$ scores. Softmax runs across keys.

The chapters on training with several GPUs follow the papers they discuss. There $N$ counts the GPUs that share a collective and $n$ the tokens on each GPU.

CLIP instead compares every image with every text. With one pair per example, the score matrix has shape $B \times B$. A row fixes an image. A column fixes a text.

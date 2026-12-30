# Sources without a local copy

## Books and papers to look up

Every paper or book that a chapter cites and we do not have. Most cited first.
Each is cited by one chapter.

| Title | Authors | Year | DOI or ISBN | Cited in | Why it matters |
|---|---|---|---|---|---|
| Deep Learning (id dlbook) | Goodfellow, Bengio, Courville | 2016 | ISBN 9780262035613 | mlp | Section 6.1 gives the XOR construction. Free to read online as HTML. |
| Greedy Function Approximation: A Gradient Boosting Machine (id friedman) | Friedman | 2001 | 10.1214/aos/1013203451 | boosting | States gradient boosting for a general loss. |
| A characterization of limiting distributions of regular estimates (id hajek70) | Hajek | 1970 | 10.1007/BF00533669 | mle | The convolution theorem, pages 324-325. |
| Theory of Reproducing Kernels (id aronszajn50) | Aronszajn | 1950 | 10.1090/S0002-9947-1950-0051437-7 | kernels | General theory of reproducing kernels. |
| Roofline: An Insightful Visual Performance Model for Multicore Architectures (id doi1498765) | Williams, Waterman, Patterson | 2009 | 10.1145/1498765.1498785 | attention-io | Section 3 is cited. We have the 2008 technical report (id roofline-paper), which may number sections differently. |
| Algorithm 799: Revolve: An Implementation of Checkpointing for the Reverse or Adjoint Mode of Computational Differentiation (id doi347837) | Griewank, Walther | 2000 | 10.1145/347837.347846 | checkpointing | An early checkpointing schedule. |

## Mentioned only in packs, reviews or scripts

| Title | Authors | Year | DOI | Mentioned in |
|---|---|---|---|---|
| Application of the Logistic Function to Bio-Assay | Berkson | 1944 | 10.1080/01621459.1944.10500699 | logistic pack |
| The regression analysis of binary sequences | Cox | 1958 | 10.1111/j.2517-6161.1958.tb00292.x | logistic pack |
| On the Existence of Maximum Likelihood Estimates in Logistic Regression Models | Albert, Anderson | 1984 | 10.1093/biomet/71.1.1 | logistic pack |
| Fisher and Regression | Aldrich | 2005 | 10.1214/088342305000000331 | linear pack |
| Expected Information as Expected Utility | Bernardo | 1979 | 10.1214/aos/1176344689 | cross-entropy pack |
| Understanding throughput-oriented architectures | Garland, Kirk | 2010 | 10.1145/1839676.1839694 | roofline pack |
| Unknown title (OpenReview forum W2gO9bYYG5P) | unknown | unknown | none | vit pack |

`python3 tools/sources.py missing` also lists records that no chapter, pack,
review or script mentions.

## Cited sources that need no copy

- library and vendor docs: 38
- code: 22
- blog posts: 16
- web pages: 16
- free online books and notes (web chapters): 18
- data sets: 4

## Partial or different copies

- An Introduction to Statistical Learning (id isl): the local copy is the 2023 Python edition, not the cited 2021 one.
- Owen, Monte Carlo Theory (id owen-mc): only two chapters are local.
- library/other/bad/esl/esl.pdf and library/other/bad/rhul/rhul.pdf are HTML pages saved as PDF. ESL has a good copy in library/papers/esl-book.
- library/other/bad/minderer21/ holds a different paper. The correct one is in library/papers/minderer21/.

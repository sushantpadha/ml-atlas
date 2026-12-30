import type ledger from "./sources.json";
export const parts = [
  "Mathematics",
  "Classical ML",
  "Deep networks",
  "Attention and transformers",
  "Contrastive and multimodal learning",
  "Model compression",
  "GPUs and memory",
  "Scale and frontier models",
  "TinyCLIP",
] as const;
type Part = 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8;
type Link = { id: string; why: string };
type Source = keyof typeof ledger;
export const relationKinds = [
  "needs",
  "sameIdea",
  "fixes",
  "generalises",
  "specialCaseOf",
  "tradesOff",
  "replaced",
  "makesPractical",
] as const;
export type RelationKind = (typeof relationKinds)[number];
export const relationLabels: Record<RelationKind, string> = {
  needs: "Needs",
  sameIdea: "Same idea",
  fixes: "Fixes a problem in",
  generalises: "Generalises",
  specialCaseOf: "Special case of",
  tradesOff: "Trades off against",
  replaced: "Replaced",
  makesPractical: "Makes practical",
};
export type Relation = {
  from: string;
  to: string;
  kind: RelationKind;
  why: string;
  source?: Source;
};
export type Chapter = {
  id: string;
  part: Part;
  tier: "full" | "standard" | "short";
  onRoute: boolean;
  parent: string | null;
  needs: string[];
  title: string;
  question: string;
  idea: string;
  sameIdeaAs: Link[];
  leadsTo: Link[];
  sources: Source[];
  year?: number;
};
type Row = [
  id: string,
  part: Part,
  tier: Chapter["tier"],
  route: 0 | 1,
  parent: string,
  needs: string[],
  title: string,
  question: string,
  idea: string,
];
// prettier-ignore
const rows:Row[]=[
["shapes", 0, "full", 1, "part0", [], "Shapes, batching and broadcasting", "How can an output have the right shape but use the wrong examples?", "Broadcasting aligns axes from the right. A singleton tells the operation which input to reuse."],
["dot", 0, "full", 1, "shapes", ["shapes"], "Vectors and dot products as similarity", "Why does a dot product measure alignment?", "It sums pairwise coordinate products, so unit vectors have a larger dot product when their directions align."],
["matmul", 0, "full", 1, "dot", ["dot", "shapes"], "Matrices as maps and matmul as many dot products", "What does one entry of a matrix product compute?", "Entry i,j is the dot product of row i of the left matrix and column j of the right matrix."],
["projections", 0, "standard", 0, "dot", ["dot"], "Projections", "What is the closest point to a vector on a line?", "The projection is its component along the line, found by a dot product divided by the line vector's squared norm."],
["least-squares", 0, "standard", 0, "projections", ["projections", "matmul"], "Least squares", "How do we fit a linear map when equations conflict?", "Choose parameters that minimize the sum of squared residuals, or project the targets onto the design matrix's column space."],
["eigenvectors", 0, "standard", 0, "matmul", ["matmul"], "Eigenvectors", "Which directions keep their direction under a square linear map?", "An eigenvector changes only by its eigenvalue when the matrix acts on it."],
["svd", 0, "standard", 0, "eigenvectors", ["matmul", "eigenvectors"], "Singular value decomposition", "How can we describe the main directions of a rectangular matrix?", "SVD rotates into input directions, scales by singular values, then rotates into output directions."],
["low-rank", 0, "standard", 0, "svd", ["svd"], "Low-rank approximation", "How can we store an approximate matrix with fewer numbers?", "Keep the largest singular values and their vectors to get the best rank-k approximation in Frobenius norm."],
["gradients", 0, "full", 1, "part0", ["shapes","dot","matmul"], "Gradients", "Which change to a parameter lowers a scalar loss fastest locally?", "The negative gradient is the direction of steepest local decrease under Euclidean distance."],
["chain", 0, "full", 1, "gradients", ["gradients", "matmul"], "Chain rule and Jacobian-vector products", "How does a change in an early layer affect a later loss?", "Compose local derivatives. A Jacobian-vector product propagates a perturbation without forming the full Jacobian."],
["curvature", 0, "standard", 0, "chain", ["gradients", "chain"], "Curvature and conditioning", "Why can one learning rate work in one direction but fail in another?", "Unequal curvature makes gradient steps oscillate along steep directions and crawl along flat ones."],
["random-variables", 0, "full", 1, "part0", [], "Random variables", "How do we represent an uncertain outcome numerically?", "A random variable maps each possible outcome to a number and has a probability distribution."],
["expectation", 0, "full", 1, "random-variables", ["random-variables"], "Expectation", "What single number averages outcomes according to their probabilities?", "Expectation is the probability-weighted average of a random variable's values."],
["variance", 0, "full", 1, "expectation", ["expectation"], "Variance", "How do we measure typical squared spread around an average?", "Variance is the expected squared deviation from the mean."],
["gaussians", 0, "standard", 0, "variance", ["variance"], "Gaussians", "Why are mean and variance enough to specify a normal distribution?", "A Gaussian density is determined by its mean and covariance."],
["bayes", 0, "standard", 0, "random-variables", ["random-variables"], "Bayes' rule", "How do new observations change a prior probability?", "Posterior probability is proportional to likelihood times prior probability."],
["sampling", 0, "full", 1, "expectation", ["random-variables", "expectation"], "Sampling", "How can we approximate a distribution without listing every outcome?", "Draw outcomes according to their probabilities and use the draws to estimate quantities."],
["monte-carlo", 0, "full", 1, "sampling", ["sampling", "expectation", "variance"], "Monte Carlo estimates", "How can sampled values estimate an intractable expectation?", "Average a function over independent draws. The standard error falls roughly as one over the square root of sample count."],
["entropy", 0, "full", 1, "random-variables", ["random-variables", "expectation"], "Entropy", "How much uncertainty does a probability distribution contain?", "Entropy is the expected negative log probability of an outcome."],
["cross-entropy", 0, "full", 1, "entropy", ["entropy"], "Cross-entropy", "How costly is it to predict distribution q when outcomes follow p?", "Cross-entropy is the expected negative log probability assigned by q to outcomes drawn from p."],
["kl", 0, "full", 1, "cross-entropy", ["cross-entropy", "entropy"], "KL divergence", "How much extra log loss does q incur relative to p?", "KL divergence is cross-entropy of p against q minus entropy of p."],
["mle", 0, "full", 1, "cross-entropy", ["cross-entropy", "sampling"], "Maximum likelihood", "How do we fit model parameters to observed examples?", "Choose parameters that maximize the observed data's probability or density, equivalently minimize negative log likelihood."],
["priors-map", 0, "standard", 0, "bayes", ["bayes", "mle"], "Priors and MAP", "How does a prior affect a fitted parameter?", "MAP maximizes likelihood times prior, adding the negative log prior to the loss."],
["statistical-bias-variance", 0, "standard", 0, "variance", ["expectation", "variance"], "Statistical bias and variance", "Why can a noisy estimator be accurate on average yet unreliable?", "Bias is the gap between its mean estimate and the target. Variance measures spread around that mean."],
["sgd", 0, "full", 1, "part0", ["gradients", "sampling"], "Gradient descent and SGD", "How can a model improve without evaluating the entire dataset each step?", "SGD updates parameters using a gradient estimated from a sampled batch."],
["momentum", 0, "full", 1, "sgd", ["sgd"], "Momentum", "How can an optimizer reduce zigzagging across a narrow valley?", "It adds a geometrically weighted sum of past gradients to each update."],
["adam", 0, "full", 1, "momentum", ["momentum", "variance"], "Adam", "How can step sizes adapt to each parameter's recent gradients?", "Adam divides a bias-corrected first-moment estimate by the square root of a bias-corrected second-moment estimate."],
["adamw", 0, "full", 1, "adam", ["adam"], "AdamW", "Why separate weight decay from Adam's gradient update?", "AdamW shrinks parameters outside the adaptive gradient step, so decay does not depend on Adam's per-parameter scaling."],
["warmup", 0, "full", 1, "sgd", ["sgd"], "Learning rate warmup", "Why begin training below the planned learning rate?", "Warmup raises the rate over early steps while optimizer statistics and activations settle."],
["decay", 0, "full", 1, "warmup", ["sgd", "warmup"], "Learning rate decay", "Why lower the learning rate later in training?", "Smaller late steps let parameters refine a solution after larger steps made initial progress."],
["recipe", 1, "full", 1, "part1", ["sgd", "mle"], "The model, loss and optimizer recipe", "What must a training loop specify before it can learn?", "A model makes predictions, a loss scores them against targets, and an optimizer changes parameters using gradients."],
["linear", 1, "full", 1, "recipe", ["recipe", "matmul", "variance"], "Linear regression", "How do we predict a continuous target from measured features?", "Fit a weighted sum of features by minimizing squared prediction error."],
["ridge", 1, "standard", 0, "linear", ["linear"], "Ridge regression", "How can we discourage large linear-regression coefficients?", "Add the squared coefficient norm to the fit loss."],
["lasso", 1, "standard", 0, "linear", ["linear"], "Lasso regression", "How can a linear model set some coefficients exactly to zero?", "Add the absolute coefficient norm to the fit loss."],
["logistic", 1, "full", 1, "linear", ["linear", "mle", "gradients"], "Logistic regression", "How can a linear score predict a binary probability?", "Pass the score through a sigmoid and fit it with Bernoulli negative log likelihood."],
["softmax", 1, "full", 1, "logistic", ["logistic", "cross-entropy", "matmul"], "Softmax regression", "How can a linear classifier choose among several classes?", "Compute one score per class, normalize their exponentials, and fit with cross-entropy."],
["discriminative-generative", 1, "standard", 0, "recipe", ["recipe", "random-variables"], "Discriminative and generative models", "What does each type of classifier learn?", "A discriminative model learns a target given input. A generative model learns a joint distribution or class-conditioned inputs."],
["naive-bayes", 1, "standard", 0, "discriminative-generative", ["discriminative-generative", "bayes"], "Naive Bayes", "How can we classify using simple class-conditional feature counts?", "Assume features are conditionally independent given the class and compare class posterior probabilities."],
["gda", 1, "short", 0, "discriminative-generative", ["discriminative-generative", "gaussians", "bayes"], "Gaussian discriminant analysis", "How can Gaussian class models produce a classifier?", "Fit a Gaussian density for each class and compare prior-weighted class likelihoods."],
["svm", 1, "standard", 0, "linear", ["linear"], "SVMs and margins", "Why prefer one separating hyperplane over another?", "An SVM seeks a wide margin while penalizing margin violations."],
["kernels", 1, "full", 1, "recipe", ["dot", "recipe"], "Kernels", "How can a learner compare examples through implicit features?", "A valid kernel computes an inner product in a feature space without explicitly constructing those features."],
["kernel-approximation", 1, "standard", 0, "kernels", ["kernels"], "Kernel approximation", "How can a kernel method be used when there are too many examples for a Gram matrix?", "Replace the implicit feature map by an explicit one with few coordinates whose dot products approximate the kernel."],
["ntk", 1, "standard", 0, "kernels", ["kernels", "gradients"], "Neural tangent kernels", "When does training a network amount to regression with a fixed kernel?", "The gradients of the output define a kernel that governs training. In a certain infinite-width limit it stops changing."],
["kernel-regression", 1, "full", 1, "kernels", ["kernels", "expectation"], "Kernel regression, Nadaraya-Watson", "How can nearby training targets predict a new target?", "Take a nonnegative kernel-weighted average of training targets, normalized by the total weight."],
["nearest-neighbours", 1, "standard", 0, "kernels", ["dot"], "Nearest neighbours", "How can we predict without fitting model parameters?", "Use the labels or targets of the closest stored examples under a chosen distance."],
["metric-learning", 1, "standard", 0, "nearest-neighbours", ["nearest-neighbours", "gradients"], "Metric learning", "How can a model learn which examples should count as close?", "Train an embedding so relevant pairs have smaller distances than irrelevant pairs."],
["k-means", 1, "standard", 0, "nearest-neighbours", ["nearest-neighbours", "expectation"], "K-means", "How can we divide points into groups around representative centers?", "Alternate assigning each point to its closest center and replacing each center with its assigned points' mean."],
["em", 1, "standard", 0, "k-means", ["mle", "expectation"], "Expectation-maximization", "How can we fit a latent-variable model when assignments are unknown?", "Alternate estimating latent assignments under current parameters and maximizing expected complete-data log likelihood."],
["pca", 1, "standard", 0, "part1", ["svd", "variance"], "Principal component analysis", "Which lower-dimensional directions retain the most sample variance?", "Project centered data onto the leading right singular vectors."],
["trees", 1, "standard", 0, "recipe", ["recipe"], "Decision trees", "How can a model make predictions with nested feature tests?", "Split examples recursively by feature rules, then predict from the examples in each leaf."],
["boosting", 1, "standard", 0, "trees", ["trees", "gradients"], "Boosting", "How can many small trees correct one another's errors?", "Fit each new tree to the current loss gradient and add it to the ensemble."],
["generalisation", 1, "full", 1, "recipe", ["recipe", "sampling"], "Train and test error", "How do we tell whether a model learned beyond its training examples?", "Compare training performance with an independent held-out sample drawn from the target distribution."],
["bias-variance-tradeoff", 1, "standard", 0, "generalisation", ["generalisation", "statistical-bias-variance"], "Bias-variance tradeoff", "Why can a more flexible model have lower training error yet worse test error?", "Greater flexibility can reduce systematic error while increasing sensitivity to the sampled training set."],
["double-descent", 1, "short", 0, "bias-variance-tradeoff", ["bias-variance-tradeoff"], "Double descent", "Why can test error fall again as a model grows beyond interpolation?", "In some settings, test error peaks near interpolation and then falls as further capacity changes the fitted solution."],
["mlp", 2, "full", 1, "part2", ["matmul", "shapes", "linear"], "MLPs as learned features", "Why add hidden layers to a linear model?", "Nonlinear hidden layers learn features that a single linear map cannot express."],
["backprop", 2, "full", 1, "mlp", ["gradients", "chain", "mlp"], "Backprop and autodiff", "How do we find every weight gradient without repeating the whole calculation?", "Reverse-mode differentiation reuses intermediate derivatives while passing gradients backward through the computation graph."],
["activations", 2, "full", 1, "mlp", ["mlp", "gradients"], "Activations and saturation", "Why does an MLP need nonlinear activations, and when do they block learning?", "Activations make composed layers nonlinear. Saturated units have small derivatives and pass little gradient backward."],
["initialisation", 2, "full", 1, "activations", ["mlp", "activations", "variance"], "Initialisation and variance", "Why can a deep network fail before its first update?", "Weights that are too large or small make signals and gradients explode or vanish across layers."],
["convolution", 2, "standard", 0, "part2", ["matmul", "shapes"], "Convolution", "How can one image feature detector work at every location?", "A convolution applies the same local weights across spatial positions, sharing parameters and preserving spatial structure."],
["lenet", 2, "short", 0, "convolution", ["convolution"], "LeNet", "What did early convolutional networks combine for image recognition?", "LeNet combined local convolutions, subsampling and a classifier for handwritten digits."],
["alexnet", 2, "full", 0, "convolution", ["convolution", "activations", "sgd"], "AlexNet and the 2012 shift", "Why did AlexNet outperform earlier ImageNet systems in 2012?", "Large labelled data, GPU training, ReLUs and regularisation let a deeper convolutional network learn useful image features."],
["vgg", 2, "short", 0, "alexnet", ["alexnet"], "VGG", "What did repeated small convolutions buy VGG?", "Stacks of 3 by 3 convolutions increased receptive field and depth while keeping a simple architecture."],
["inception", 2, "short", 0, "alexnet", ["alexnet"], "Inception", "How can a network process several visual scales without an uncontrolled parameter count?", "Inception combines parallel filter paths and uses 1 by 1 projections to control channel cost."],
["residual", 2, "full", 1, "mlp", ["mlp", "backprop"], "Residual connections", "How can a deep stack keep an easy path for signals and gradients?", "A residual block adds its input to a learned update, so identity behavior remains available."],
["batchnorm", 2, "standard", 0, "residual", ["mlp", "variance", "backprop"], "Batch norm", "How can a layer keep its activation scale manageable during training?", "Batch norm standardises each feature using batch statistics, then learns a scale and offset."],
["layernorm", 2, "full", 1, "residual", ["mlp", "variance", "backprop"], "Layer norm", "How can each token control its own feature scale without batch statistics?", "Layer norm standardises features within each token and learns a scale and offset."],
["regularisation", 2, "standard", 0, "part2", ["generalisation", "mlp"], "Regularisation", "How can a high-capacity network fit training data without relying on brittle details?", "Regularisation changes training so solutions that generalise better become more likely."],
["augmentation", 2, "standard", 0, "regularisation", ["generalisation", "regularisation"], "Data augmentation", "How can known image invariances become extra training examples?", "Label-preserving transformations expose a model to variations it should treat alike."],
["word2vec", 2, "standard", 0, "part2", ["matmul", "sgd"], "Word2vec", "How can word vectors encode context from raw text?", "Predicting nearby words or their contexts trains embeddings that reflect co-occurrence patterns."],
["rnn", 2, "standard", 0, "word2vec", ["mlp", "backprop"], "RNNs", "How can a model process a sequence one item at a time?", "An RNN updates a shared hidden state using the current input and previous state."],
["lstm", 2, "standard", 0, "rnn", ["rnn", "backprop"], "LSTMs", "How can a recurrent model preserve information across many time steps?", "An LSTM uses gates and a cell state to control writing, keeping and reading information."],
["seq2seq", 2, "standard", 0, "lstm", ["rnn", "lstm"], "Sequence to sequence models", "How can one network turn an input sequence into an output sequence?", "An encoder represents the input and a decoder generates output tokens conditioned on that representation."],
["bahdanau-attention", 2, "standard", 0, "seq2seq", ["seq2seq", "softmax"], "Bahdanau attention", "Why should a decoder revisit different source positions for each output token?", "The decoder scores encoder states and uses their softmax-weighted sum as a step-specific context."],
["autoencoders", 2, "short", 0, "part2", ["mlp", "backprop"], "Autoencoders", "How can a model learn a compact representation without class labels?", "An encoder compresses an input and a decoder reconstructs it from the code."],
["vae", 2, "short", 0, "autoencoders", ["autoencoders", "variance"], "VAEs", "How can an autoencoder generate new samples from a usable latent space?", "A VAE trains a probabilistic encoder and decoder with reconstruction and latent regularisation terms."],
["gan", 2, "short", 0, "part2", ["mlp", "backprop"], "GANs", "How can a generator learn to produce samples without a tractable likelihood?", "A generator learns against a discriminator that tries to distinguish generated samples from real ones."],
["diffusion", 2, "standard", 0, "part2", ["variance", "backprop"], "Diffusion models", "How can a model generate data by reversing a noise process?", "A denoiser learns to remove noise at successive levels so decoder-sampling can turn noise into data."],
["tokens", 3, "full", 1, "part3", ["shapes"], "Tokens", "What units does a transformer process after text or images enter it?", "A tokenizer or patchifier converts input into discrete tokens or image patches that the model can index as a sequence."],
["embeddings", 3, "full", 1, "tokens", ["tokens", "matmul", "shapes"], "Embeddings", "How does a discrete token become a vector a network can use?", "An embedding lookup selects a learned vector for each token id. Image patches can use a learned linear projection."],
["attention", 3, "full", 1, "embeddings", ["embeddings", "dot", "matmul", "softmax", "kernel-regression"], "Attention as a soft lookup", "How can one token retrieve information from relevant tokens?", "A query scores keys, softmax turns scores into weights, and their weighted sum retrieves values."],
["scaling", 3, "full", 1, "attention", ["attention", "variance", "softmax"], "Why we divide by the square root of d_h", "Why divide query-key dot products by the square root of head width?", "With independent, centred, unit-variance coordinates, the dot product has variance d_h. Dividing by its square root restores unit variance."],
["heads", 3, "full", 1, "attention", ["attention", "matmul", "shapes"], "Multi-head attention", "Why split attention into several heads?", "Separate learned projections let heads form different retrieval patterns. Their outputs are concatenated and projected."],
["masks", 3, "full", 1, "attention", ["attention", "softmax"], "Causal and padding masks", "How do we prevent attention from reading future or padded positions?", "Set forbidden logits to minus infinity before softmax so their weights are zero in every nonempty row."],
["positions", 3, "full", 1, "embeddings", ["embeddings", "attention"], "Position information", "Why does attention need a way to distinguish token order?", "Content-only self-attention is permutation equivariant, so position signals let the model use order and distance."],
["transformer-mlp", 3, "full", 1, "attention", ["mlp", "activations", "shapes"], "The transformer MLP", "What computation does a transformer perform on each token after attention mixes tokens?", "A shared two-layer nonlinear map transforms each token's features independently."],
["block", 3, "full", 1, "attention", ["attention", "scaling", "heads", "masks", "positions", "transformer-mlp", "residual", "layernorm"], "The pre-LN transformer block", "How do attention, an MLP, normalisation and residual paths fit together?", "A pre-LN block applies layer norm before attention and before its MLP, adding each output back to its input."],
["vit", 3, "full", 1, "block", ["block", "embeddings", "positions"], "Vision Transformer", "How can a transformer classify an image?", "ViT projects image patches into tokens, runs transformer blocks and uses a readout token or pooled features for classification."],
["bert", 3, "standard", 0, "block", ["block", "tokens", "embeddings"], "BERT", "How can a transformer learn bidirectional text representations?", "BERT trains a bidirectional encoder with masked-token prediction and uses its contextual token representations downstream."],
["gpt", 3, "full", 0, "block", ["block", "tokens", "embeddings", "masks"], "GPT", "How can a transformer generate text one token at a time?", "GPT trains a causal decoder to predict the next token from previous tokens."],
["tokenisers", 3, "standard", 0, "tokens", ["tokens"], "Tokenisers", "How does raw text become a sequence of model inputs?", "A tokeniser segments text and maps each segment to an integer id in a fixed vocabulary."],
["bpe", 3, "short", 0, "tokenisers", ["tokenisers"], "Byte pair encoding", "How can a vocabulary represent common strings without giving every word its own id?", "BPE repeatedly merges frequent adjacent units, producing reusable subword units."],
["decoding", 3, "standard", 0, "gpt", ["gpt", "softmax"], "Decoding", "How does a language model turn next-token scores into a sequence?", "A decoder repeatedly selects a token from the next-token distribution and feeds it back as context."],
["decoder-sampling", 3, "standard", 0, "decoding", ["decoding", "softmax"], "Sampling strategies", "How can generation balance variety and likely outputs?", "Temperature and probability truncation change which tokens can be sampled and how strongly high scores dominate."],
["rope", 3, "standard", 0, "positions", ["positions", "attention"], "RoPE", "How can position enter attention scores through relative offsets?", "RoPE rotates query and key coordinates by position, making their dot product depend on relative position."],
["rmsnorm", 3, "short", 0, "block", ["layernorm", "variance"], "RMSNorm", "How can a layer control activation scale without subtracting the mean?", "RMSNorm divides features by their root mean square and applies a learned scale."],
["swiglu", 3, "short", 0, "transformer-mlp", ["transformer-mlp", "activations"], "SwiGLU", "How can a gated MLP change which features pass through?", "SwiGLU multiplies one linear branch by a SiLU-gated branch before projecting back to model width."],
["mqa", 3, "standard", 0, "heads", ["heads", "attention"], "Multi-query attention", "How can decoding use less key-value cache memory?", "MQA shares one key head and one value head across all query heads."],
["gqa", 3, "standard", 0, "mqa", ["mqa", "heads"], "Grouped-query attention", "How can a model trade key-value cache size against the flexibility of many key-value heads?", "GQA shares each key-value head among a group of query heads."],
["mla", 3, "short", 0, "gqa", ["gqa", "attention"], "Multi-head latent attention", "How can attention store a compressed key-value representation during decoding?", "MLA caches a lower-dimensional latent state and reconstructs head-specific key and value information when needed."],
["sliding-window", 3, "standard", 0, "attention", ["attention", "masks"], "Sliding-window attention", "How can attention cost grow linearly with a fixed context window?", "Each query attends only to nearby positions, limiting interactions to a fixed window per token."],
["sparse-attention", 3, "standard", 0, "sliding-window", ["sliding-window", "attention"], "Sparse attention", "How can selected long-range links supplement local attention?", "A sparse pattern computes attention only for chosen query-key pairs, reducing work when the pattern stays sparse."],
["linear-attention", 3, "standard", 0, "attention", ["attention", "kernel-regression"], "Linear attention", "When can attention avoid materialising every query-key score?", "A factorised positive kernel lets the model aggregate keys and values before applying each query, with a different normalisation from softmax attention."],
["state-space-models", 3, "standard", 0, "part3", ["rnn", "matmul"], "State space models", "How can a sequence model carry history with a compact recurrent state?", "A learned state update compresses past inputs, and structured versions support parallel training scans."],
["hybrids", 3, "short", 0, "state-space-models", ["state-space-models", "attention"], "Attention and state space hybrids", "Why mix attention layers with state space layers?", "Attention supplies direct content-based retrieval while state space layers carry history with bounded state size."],
["moe", 3, "standard", 0, "transformer-mlp", ["transformer-mlp", "softmax"], "Mixture of experts", "How can a model raise parameter count without using every parameter for each token?", "A router sends each token to a small subset of expert MLPs, so active compute grows slower than total parameters."],
["representation", 4, "full", 1, "part4", ["dot"], "Representation learning", "Which features should two views share?", "Train an encoder to preserve what predicts a match across views."],
["triplet", 4, "standard", 0, "representation", ["representation"], "Triplet loss", "How far away should a wrong match be?", "A margin asks the negative to sit farther from the anchor than the positive does."],
["infonce", 4, "full", 1, "representation", ["representation", "softmax", "cross-entropy"], "InfoNCE", "How can a batch supply a classification task?", "Ask which candidate came paired with the query and train on the index of that candidate."],
["temperature", 4, "full", 1, "infonce", ["infonce"], "Temperature", "Why does the same ranking give different gradients?", "Dividing scores by a smaller temperature concentrates probability on the highest scores and changes the gradient scale."],
["infonce-bound", 4, "standard", 0, "infonce", ["infonce", "kl"], "What does the InfoNCE bound measure?", "Which part of the gap between InfoNCE and mutual information can a better score close?", "The number of candidates sets one gap and the error of the score sets another."],
["simclr", 4, "standard", 0, "infonce", ["infonce"], "SimCLR", "Where do positive pairs come from without labels?", "Two random crops of one image supply a pair, while views of other images compete with it."],
["moco", 4, "standard", 0, "infonce", ["infonce"], "MoCo", "How can a small batch supply many negatives?", "Queue keys across steps and update the key encoder slowly to limit drift."],
["dino", 4, "standard", 0, "moco", ["moco", "vit", "cross-entropy"], "Self-distillation and DINO", "Who teaches when labels are missing?", "A moving average of the student provides targets across different views."],
["masked-image", 4, "short", 0, "representation", ["representation", "vit", "bert"], "Masked image modelling", "What can hidden patches teach an encoder without labels?", "Encode visible patches and score the decoder on the pixels the encoder could not see."],
["clip", 4, "full", 1, "infonce", ["temperature", "vit", "block"], "CLIP and its two towers", "How can images and sentences share a classifier?", "Each tower embeds its input. Rows and columns of the similarity matrix give two matching tasks."],
["zero-shot", 4, "full", 1, "clip", ["clip"], "Zero-shot classification", "How do you add a class without training a new head?", "Encode a description of the class and compare it with the image in the shared space."],
["metrics", 4, "full", 1, "zero-shot", ["zero-shot", "generalisation"], "Top-1 and recall at K", "What counts as success when several captions fit?", "Check the first class prediction for classification and look for a valid match among the first K retrievals."],
["noise", 4, "full", 1, "clip", ["clip"], "Web pairs and false negatives", "What if another caption also fits?", "A diagonal target penalises plausible off-diagonal pairs, even when their meaning agrees."],
["siglip", 4, "standard", 0, "clip", ["clip", "logistic"], "SigLIP", "Must every caption compete for one unit of probability?", "A sigmoid loss judges each pair independently with a shared bias."],
["vlm", 4, "standard", 0, "clip", ["clip", "gpt"], "Vision-language models", "How does a decoder read an image?", "A connector maps visual features into inputs the language model can use."],
["redundancy", 5, "full", 1, "part5", ["block"], "Where the parameters go", "Which parts of a block can we afford to shrink?", "Count the matrix entries and their uses separately before choosing a width or depth."],
["magnitude", 5, "standard", 0, "redundancy", ["redundancy"], "Magnitude pruning", "Can small weights go first?", "Rank weights by size and test the loss after zeroing the smallest."],
["lottery", 5, "short", 0, "magnitude", ["magnitude", "initialisation"], "Lottery tickets", "Does initialisation matter after pruning?", "Reset surviving weights and compare their training with a fresh random start."],
["structured", 5, "full", 1, "redundancy", ["redundancy", "heads"], "Structured pruning", "Why can sparse weights leave runtime unchanged?", "Removing whole heads or channels shrinks the dense operations themselves."],
["learned-masks", 5, "full", 1, "structured", ["structured", "backprop"], "Learnable masks", "Can training choose which channels survive?", "Optimise gates under a size constraint, then remove the gated units."],
["factorisation", 5, "short", 0, "redundancy", ["redundancy", "low-rank"], "Factoring a deployed layer", "When does factoring a weight save work?", "Replace a dense map by two smaller products and test which input directions the replacement preserves."],
["soft-labels", 5, "full", 1, "redundancy", ["softmax", "entropy"], "Soft labels", "What does a teacher know beyond the right answer?", "Its probabilities tell the student which wrong answers resemble the right one."],
["t-squared", 5, "full", 1, "soft-labels", ["soft-labels", "chain", "kl"], "The squared temperature factor", "Why do gradients shrink at high temperature?", "For fixed logits, softening shrinks both the probability gap and the derivative of scaled logits."],
["families", 5, "full", 1, "soft-labels", ["soft-labels"], "Distillation families", "What can a student copy?", "Match predictions, internal features or relations among examples."],
["fitnets", 5, "full", 1, "families", ["families", "mlp"], "FitNets and feature matching", "How can layers of different widths agree?", "Learn a projection into the teacher's feature space and penalise the residual."],
["transfer", 5, "standard", 0, "families", ["fitnets"], "Attention transfer", "Where does the teacher respond most strongly?", "Aggregate channels into spatial maps and match their normalised patterns."],
["relational", 5, "standard", 0, "families", ["families"], "Relational distillation", "Can we agree without sharing coordinates?", "Compare distances or angles between examples in each representation."],
["crd", 5, "standard", 0, "families", ["families", "infonce"], "Contrastive representation distillation", "How can the student identify its teacher counterpart?", "Score paired features against mismatches with a contrastive objective."],
["decoupled", 5, "standard", 0, "families", ["families"], "Decoupled distillation", "Why separate the true class from the others?", "Weight confidence in the label separately from the distribution over wrong classes."],
["deit", 5, "standard", 0, "families", ["vit", "families"], "The DeiT distillation token", "Can a transformer learn two readouts?", "Give a separate token the job of predicting the teacher's decision."],
["patient", 5, "short", 0, "families", ["families", "augmentation"], "Patient and consistent teachers", "What happens if the teacher sees a different crop?", "Match both views during a long training run so that the target describes the student's input."],
["sequence-kd", 5, "standard", 0, "families", ["families", "gpt"], "Sequence distillation", "Can a teacher supply a simpler translation target?", "Train on complete sequences selected by the teacher."],
["reverse-kl", 5, "standard", 0, "sequence-kd", ["kl", "sequence-kd"], "Forward and reverse KL", "Whose mistakes get the most weight?", "The first distribution in KL determines which outcomes contribute most often to the expectation."],
["on-policy", 5, "standard", 0, "sequence-kd", ["sequence-kd"], "On-policy distillation", "Who chooses the prefixes during training?", "Let the student generate prefixes and ask the teacher about the states the student visits."],
["traces", 5, "standard", 0, "sequence-kd", ["sequence-kd"], "Reasoning traces", "What can an intermediate solution teach?", "Training on worked steps supplies targets before the final answer, including any mistakes in the trace."],
["affinity", 5, "full", 1, "families", ["clip", "families", "t-squared"], "Affinity mimicking", "What if the classes change every batch?", "Match the teacher's distributions across the current images and texts in both directions."],
["inheritance", 5, "full", 1, "structured", ["learned-masks", "affinity"], "Weight inheritance", "Must the smaller tower start from scratch?", "Copy a compatible subset of teacher layers and channels before fitting the student."],
["stages", 5, "full", 1, "inheritance", ["inheritance"], "Progressive compression", "Why shrink a model in stages?", "Intermediate students can recover useful features between pruning steps."],
["clip-kd", 5, "full", 1, "affinity", ["affinity", "fitnets", "metrics"], "Comparing CLIP distillation methods", "How can we tell which loss helped?", "Hold the data, initialisation, student and budget fixed when comparing teacher signals."],
["mobileclip", 5, "standard", 0, "affinity", ["clip", "affinity"], "MobileCLIP", "Can we move some teacher work out of the training loop?", "Store teacher outputs and extra captions with the training data for reuse."],
["formats", 5, "standard", 0, "redundancy", ["precision"], "Number formats", "Which numbers fit in a fixed bit budget?", "Exponent bits buy range and fraction bits buy local precision."],
["ptq", 5, "standard", 0, "formats", ["formats"], "Post-training quantisation", "How do we choose a scale after training?", "Use calibration values to trade rounding error against clipping."],
["qat", 5, "standard", 0, "ptq", ["ptq"], "Quantisation-aware training", "Can weights adapt to rounding?", "Simulate rounding in the forward pass and approximate its derivative during training."],
["throughput", 6, "full", 1, "part6", [], "Throughput and latency", "Why can a GPU finish more training examples even if one job starts slower?", "Training rewards many completed operations per second, so parallel throughput matters more than one operation's latency."],
["cpu-gpu", 6, "full", 1, "throughput", ["throughput"], "CPU and GPU", "Why do CPUs and GPUs allocate silicon differently?", "CPUs spend more hardware on low latency control while GPUs devote more to parallel arithmetic."],
["simt", 6, "full", 1, "cpu-gpu", ["cpu-gpu"], "SIMT execution", "How does one instruction run across many data elements?", "SIMT issues one instruction to a group of threads, with divergence serialising different paths."],
["warps", 6, "full", 1, "simt", ["simt"], "Warps and SMs", "Where do GPU threads actually execute?", "A streaming multiprocessor schedules instructions for groups of CUDA threads called warps."],
["memory", 6, "full", 1, "warps", ["warps"], "The GPU memory hierarchy", "Why can the same computation be fast or slow depending on data placement?", "Registers and shared memory are small and fast. Device memory is larger but costly to access."],
["bandwidth", 6, "full", 1, "memory", ["memory"], "Bandwidth in numbers", "How do we judge whether a GPU can feed its arithmetic units?", "Compare bytes per second at each memory level using measured bandwidth for the actual device."],
["arithmetic-intensity", 6, "full", 1, "bandwidth", ["bandwidth"], "Arithmetic intensity", "Which ratio connects a kernel's work to data movement?", "Arithmetic intensity is useful FLOPs divided by bytes transferred from the memory level being studied."],
["roofline", 6, "full", 1, "arithmetic-intensity", ["arithmetic-intensity"], "The roofline model", "When does moving bytes limit performance more than arithmetic?", "Attainable FLOPs per second cannot exceed the lower of peak compute and bandwidth times arithmetic intensity."],
["cuda-kernel", 6, "standard", 0, "warps", ["warps"], "CUDA kernels", "What does launching a GPU function create?", "A kernel launch creates a grid of thread blocks that execute the same device function."],
["profiling", 6, "standard", 0, "roofline", ["roofline", "cuda-kernel"], "Profiling GPU work", "How do we tell what actually limits a kernel?", "Measure time, memory traffic, occupancy and kernel launches before matching them to a performance model."],
["cuda-blocks", 6, "standard", 0, "cuda-kernel", ["cuda-kernel"], "CUDA blocks and grids", "Why group threads into blocks?", "Threads in a block can cooperate through shared memory and barriers on one SM."],
["shared-memory", 6, "standard", 0, "cuda-blocks", ["cuda-blocks", "memory"], "Shared memory", "How can cooperating threads reuse data without returning to device memory?", "Threads in a block stage a tile in on-chip shared memory and read it repeatedly."],
["synchronisation", 6, "standard", 0, "shared-memory", ["shared-memory"], "GPU synchronisation", "When must threads wait before consuming a shared tile?", "A block barrier makes prior shared-memory writes visible before participating threads read them."],
["occupancy", 6, "standard", 0, "cuda-blocks", ["cuda-blocks", "warps"], "Occupancy", "Why can a kernel with few active warps stall?", "Register and shared-memory use limit resident warps, leaving fewer ready warps to hide latency."],
["coalescing", 6, "standard", 0, "cuda-blocks", ["cuda-blocks", "memory"], "Coalesced access", "Why does the address pattern of neighboring threads matter?", "Contiguous accesses by a warp combine into fewer memory transactions."],
["naive-matmul", 6, "standard", 0, "part6", ["matmul", "cuda-kernel"], "Naive matmul", "How much data does a threadwise matrix product reread?", "A simple output-per-thread kernel reloads input elements across many outputs instead of reusing tiles."],
["cache-tiled-matmul", 6, "standard", 0, "naive-matmul", ["naive-matmul", "memory"], "Matmul tiled for caches", "How does blocking reduce matrix traffic on a CPU?", "Compute a block of outputs while its input blocks remain in cache."],
["gpu-tiled-matmul", 6, "standard", 0, "cache-tiled-matmul", ["naive-matmul", "shared-memory", "synchronisation", "coalescing", "profiling"], "Matmul tiled for GPUs", "How does a block reuse matrix values across GPU threads?", "A block loads input tiles into shared memory and accumulates many output products."],
["tensor-cores", 6, "standard", 0, "gpu-tiled-matmul", ["gpu-tiled-matmul"], "Tensor cores", "Why can suitable matrix products run much faster than scalar arithmetic?", "Tensor cores perform matrix multiply-accumulate on small tiles with supported data types."],
["precision", 6, "full", 1, "part6", ["matmul", "memory"], "Mixed precision", "How does reduced precision fit larger training runs on a small GPU?", "Lower precision reduces storage and often speeds matrix arithmetic while sensitive operations keep enough range and accuracy."],
["loss-scaling", 6, "standard", 0, "precision", ["precision"], "Loss scaling", "How can half precision preserve small gradients?", "Scale the loss before backpropagation and unscale gradients before the optimiser step."],
["checkpointing", 6, "full", 1, "memory", ["backprop", "memory"], "Activation checkpointing", "How can training retain fewer intermediate activations?", "Save selected boundaries and recompute omitted activations during backward to trade compute for memory."],
["accumulation", 6, "full", 1, "part6", ["sgd", "gradients"], "Gradient accumulation", "How can several microbatches make one optimiser update without adding CLIP negatives?", "Sum or average microbatch gradients before stepping. Separate contrastive losses still see only their own negatives."],
["effective-batch", 6, "full", 1, "accumulation", ["accumulation", "clip"], "Effective batch and contrastive negatives", "When does a larger effective batch enlarge the CLIP similarity matrix?", "Only a loss computed jointly across examples can use the extra cross-microbatch negatives."],
["attention-io", 6, "standard", 0, "part6", ["attention", "memory"], "Attention reads and writes", "What data movement does ordinary attention perform?", "Materialising scores and probabilities writes and rereads N by N values for each head."],
["attention-matrix", 6, "standard", 0, "attention-io", ["attention-io"], "The matrix that does not fit", "Which intermediate makes long attention costly in fast memory?", "The N by N score or probability matrix grows quadratically with sequence length."],
["attention-tiling", 6, "standard", 0, "attention-matrix", ["attention-matrix", "shared-memory"], "Tile attention", "How can attention avoid storing the full score matrix?", "Process query and key blocks in fast memory and accumulate output blocks incrementally."],
["softmax-tiling-problem", 6, "standard", 0, "attention-tiling", ["attention-tiling", "softmax"], "The softmax obstacle", "Why can we not normalise each key tile independently?", "The denominator and maximum must cover all keys for each query row."],
["online-softmax", 6, "full", 0, "softmax-tiling-problem", ["softmax-tiling-problem"], "Online softmax", "How can one row's softmax be updated after a new tile arrives?", "Maintain a running maximum and rescaled exponential sum, then update the weighted value sum with the same rescaling."],
["flashattention", 6, "full", 0, "online-softmax", ["online-softmax", "attention-tiling"], "FlashAttention", "How does exact attention avoid quadratic intermediate traffic?", "Tile Q, K and V, update online softmax statistics, and write the final output without materialising N by N probabilities."],
["flashattention-backward", 6, "standard", 0, "flashattention", ["flashattention", "checkpointing"], "FlashAttention backward", "How can backward use less saved activation memory?", "Save compact row statistics and recompute score tiles during backward instead of storing attention probabilities."],
["flashattention-2", 6, "standard", 0, "flashattention-backward", ["flashattention"], "FlashAttention-2", "What bottlenecks remained after avoiding the N by N tensor?", "Better work partitioning and fewer non-matmul operations improve parallelism and utilisation."],
["flashattention-3", 6, "standard", 0, "flashattention-2", ["flashattention-2"], "FlashAttention-3", "What changed for newer GPU hardware?", "It overlaps data movement with computation and uses hardware support for asynchronous operations and low-precision matrix arithmetic."],
["flashattention-later", 6, "short", 0, "flashattention-3", ["flashattention-3"], "After FlashAttention-3", "How should later attention kernels be compared?", "Compare exactness, supported masks and head sizes, memory traffic, hardware targets, and measured speed on the intended workload."],
["triton", 6, "standard", 0, "part6", ["cuda-kernel", "gpu-tiled-matmul"], "Triton", "How can a kernel author express tiled GPU work above raw CUDA threads?", "Triton programs operate on blocks of tensor elements and compile to GPU kernels."],
["torch-compile", 6, "standard", 0, "triton", ["triton"], "torch.compile", "When can graph compilation reduce PyTorch overhead?", "Compilation captures operations and can fuse kernels, reducing launches and intermediate memory traffic."],
["interconnects", 6, "standard", 0, "part6", ["memory"], "GPU interconnects", "What limits communication between GPUs?", "Link bandwidth and latency determine the cost of moving tensors between devices."],
["collectives", 6, "standard", 0, "interconnects", ["interconnects"], "Collective communication", "How do many GPUs combine or distribute tensors?", "All-reduce, reduce-scatter and all-gather move and combine data across a device group."],
["data-parallel", 6, "standard", 0, "collectives", ["collectives", "accumulation"], "Data parallelism", "How can GPUs train on different examples while sharing one model?", "Each GPU computes local gradients and the group reduces them before a common update."],
["zero", 6, "standard", 0, "data-parallel", ["data-parallel"], "ZeRO", "How can data parallel training avoid replicating every training state?", "Shard optimiser state, gradients and, at higher stages, parameters across workers."],
["fsdp", 6, "standard", 0, "zero", ["zero"], "Fully sharded data parallelism", "How does PyTorch shard a model while retaining data parallel updates?", "FSDP gathers parameter shards for computation and reshards them after use."],
["tensor-parallel", 6, "standard", 0, "collectives", ["collectives", "matmul"], "Tensor parallelism", "How can one layer span several GPUs?", "Split its weight operations across devices and communicate partial results where required."],
["pipeline-parallel", 6, "standard", 0, "collectives", ["collectives", "block"], "Pipeline parallelism", "How can different GPUs hold different layer groups?", "Pass microbatches through layer stages while scheduling stages to reduce idle time."],
["expert-parallel", 6, "standard", 0, "collectives", ["collectives", "moe"], "Expert parallelism", "How can a mixture of experts place different experts on different GPUs?", "Route tokens to the devices that hold their selected experts and return outputs."],
["pretraining-data", 7, "standard", 0, "part7", [], "Pretraining data", "Which properties of a corpus matter beyond its token count?", "Coverage, duplication, quality, licensing and contamination change what training can teach and how results should be read."],
["kaplan-scaling", 7, "standard", 0, "part7", ["pretraining-data"], "Kaplan scaling laws", "How did early language model studies relate loss to model size, data and compute?", "Empirical power laws described loss trends over the studied ranges and suggested compute allocations."],
["chinchilla", 7, "standard", 0, "kaplan-scaling", ["kaplan-scaling"], "Chinchilla compute allocation", "Why did later scaling work favor more training tokens per parameter?", "Under its compute budget and assumptions, a smaller model trained on more tokens achieved lower loss."],
["scaling-after-chinchilla", 7, "standard", 0, "chinchilla", ["chinchilla"], "Scaling after Chinchilla", "Why can the best training allocation differ from the best deployed model?", "Inference demand, data limits and hardware costs change the objective beyond training loss at fixed compute."],
["evaluation", 7, "standard", 0, "scaling-after-chinchilla", ["scaling-after-chinchilla", "generalisation"], "Model evaluation", "How can a benchmark result be made comparable?", "Specify dataset, prompt, sampling, tools, compute budget and scoring procedure."],
["contamination", 7, "standard", 0, "evaluation", ["evaluation", "pretraining-data"], "Benchmark contamination", "Why can a held-out benchmark still overstate generalisation?", "Training data may contain test items or near duplicates, so audit overlap and use fresh evaluations."],
["emergence", 7, "standard", 0, "contamination", ["contamination"], "Emergent abilities debate", "Does a sudden benchmark jump prove a sudden change in capability?", "A thresholded metric can look abrupt even when an underlying score improves smoothly. Test with multiple metrics."],
["training-compute", 7, "standard", 0, "part7", ["roofline"], "Training compute by year", "What does a training compute timeline measure?", "It estimates total arithmetic used in selected training runs and must state its estimation method and uncertainty."],
["flops-dollar", 7, "standard", 0, "training-compute", ["training-compute"], "FLOPs per dollar", "Why does hardware cost per operation matter to model scale?", "Falling cost per usable operation can raise affordable training compute, subject to utilisation and system costs."],
["power", 7, "standard", 0, "training-compute", ["training-compute"], "Power and energy", "What physical costs accompany more accelerator FLOPs?", "Training energy depends on device power, run duration and supporting infrastructure."],
["algorithmic-progress", 7, "standard", 0, "training-compute", ["training-compute", "scaling-after-chinchilla"], "Algorithmic progress", "Can the same capability require less compute over time?", "Better algorithms, data and training recipes can reduce compute needed for a fixed measured result."],
["compute-milestones", 7, "standard", 0, "algorithmic-progress", ["training-compute", "algorithmic-progress"], "What compute jumps enabled", "How can we link a compute jump to a new result?", "Compare dated systems and evaluations while separating compute effects from data and algorithm changes."],
["sft", 7, "standard", 0, "part7", ["gpt"], "Supervised fine-tuning", "What does a model learn from demonstration responses?", "SFT maximises the likelihood of selected responses under prompts."],
["lora", 7, "standard", 0, "sft", ["sft", "low-rank", "backprop"], "LoRA", "How can we train a large layer with fewer gradients?", "Freeze the base matrix and learn a low-rank update through two narrow factors."],
["reward-models", 7, "standard", 0, "sft", ["sft"], "Reward models", "How can pairwise preferences guide response quality?", "A reward model learns to score preferred responses above rejected ones from comparison data."],
["policy-gradients", 7, "full", 0, "reward-models", ["gradients", "monte-carlo", "gpt"], "Policy gradients", "How can a sampled response change the probability of future responses?", "The score-function estimator weights the gradient of log response probability by a reward or advantage."],
["ppo", 7, "standard", 0, "policy-gradients", ["policy-gradients"], "PPO", "Why limit how far each policy update moves?", "PPO clips a probability-ratio objective to constrain overly large updates from sampled data."],
["rlhf", 7, "standard", 0, "ppo", ["sft", "reward-models", "ppo"], "RLHF", "How do demonstrations and human preferences shape a language model?", "A common pipeline uses SFT, a preference-trained reward model, then policy optimisation with a reference constraint."],
["dpo", 7, "standard", 0, "rlhf", ["rlhf"], "DPO", "Can preference pairs train a policy without fitting a separate reward model?", "DPO optimises a preference objective using policy and reference log probabilities directly."],
["constitutional", 7, "standard", 0, "rlhf", ["sft"], "Constitutional methods", "How can written principles supply training feedback?", "A model critiques or revises responses against stated principles, and those judgments can train the policy."],
["chain-of-thought", 7, "standard", 0, "part7", ["gpt"], "Chain of thought", "Why can intermediate reasoning text change a model's answer?", "Intermediate steps give the model more tokens to carry out a multi-step computation before answering."],
["self-consistency", 7, "standard", 0, "chain-of-thought", ["chain-of-thought"], "Self-consistency", "How can several reasoning samples improve a final answer?", "Sample multiple paths and aggregate their final answers when independent paths can converge."],
["verifiers", 7, "standard", 0, "chain-of-thought", ["chain-of-thought"], "Verifiers", "How can a system choose among candidate solutions?", "A verifier scores or checks candidate answers separately from the model that proposed them."],
["process-rewards", 7, "standard", 0, "verifiers", ["verifiers"], "Process rewards", "What changes when feedback scores intermediate steps?", "A process reward model evaluates partial reasoning steps rather than only final answers."],
["search", 7, "standard", 0, "verifiers", ["verifiers", "process-rewards"], "Search over reasoning", "How can a model explore alternatives before answering?", "Generate candidate steps or solutions, score them, and expand promising branches under a compute budget."],
["rlvr", 7, "standard", 0, "policy-gradients", ["policy-gradients", "verifiers"], "RL on verifiable rewards", "When can an objective checker replace human preference labels?", "Tasks with checkable answers can supply rewards from exact tests or programmatic verification."],
["grpo", 7, "full", 0, "rlvr", ["rlhf", "rlvr"], "GRPO", "How can policy updates use several responses to one prompt?", "GRPO compares rewards within a sampled group to form relative advantages, often without a learned value model."],
["test-time-compute", 7, "standard", 0, "search", ["self-consistency", "search"], "Test-time compute", "What can extra inference compute buy after training stops?", "More samples, verification or search can improve a fixed model's answer within a latency and cost budget."],
["o1-generation", 7, "standard", 0, "test-time-compute", ["test-time-compute", "rlvr"], "The o1 generation", "What changed when reasoning time became a visible model capability?", "Reasoning-focused systems used additional inference computation and training to improve multi-step tasks. Public details vary by system."],
["r1-generation", 7, "standard", 0, "o1-generation", ["o1-generation", "grpo"], "The R1 generation", "What did open reasoning-model reports make easier to study?", "Published recipes and weights exposed parts of the reasoning training and distillation pipeline for independent inspection."],
["reasoning-after-r1", 7, "short", 0, "r1-generation", ["r1-generation"], "Reasoning after R1", "How should later reasoning models be compared?", "Date each system and compare documented training, inference budget, tool use and evaluation conditions."],
["kv-cache", 7, "standard", 0, "part7", ["attention", "masks"], "KV cache", "Why avoid recomputing past keys and values during generation?", "Store past keys and values and append new ones so decoding attends to the history without rebuilding it."],
["prefill-decode", 7, "standard", 0, "kv-cache", ["kv-cache"], "Prefill and decode", "Why do prompt processing and token generation stress hardware differently?", "Prefill processes many tokens in parallel. Decode adds tokens one at a time and repeatedly reads cached state."],
["continuous-batching", 7, "standard", 0, "prefill-decode", ["prefill-decode"], "Continuous batching", "How can a server keep GPUs busy as requests finish at different times?", "Admit and remove sequences between decoding steps instead of waiting for a fixed batch to finish."],
["paged-attention", 7, "standard", 0, "continuous-batching", ["kv-cache", "continuous-batching"], "Paged attention", "How can a server allocate KV cache without large contiguous blocks?", "Store cache in fixed-size blocks and map logical token positions to physical blocks."],
["speculative-decoding", 7, "standard", 0, "prefill-decode", ["prefill-decode"], "Speculative decoding", "How can a small draft model reduce target-model decoding calls?", "A draft proposes tokens that the target checks in parallel while preserving the target distribution under the acceptance rule."],
["long-context", 7, "standard", 0, "kv-cache", ["kv-cache", "positions", "memory"], "Long context", "What makes a very long prompt costly even with a KV cache?", "Prefill attention and stored KV state grow with context length, while usable recall requires separate evaluation."],
["rag", 7, "standard", 0, "long-context", ["long-context", "infonce", "metrics"], "Retrieval-augmented generation", "How can a model answer from a text it was not trained on, and how do we tell that it did?", "Rank passages against the question and test retrieval, correctness and support separately."],
["agents-tools", 7, "standard", 0, "part7", ["gpt"], "Agents and tool use", "How does a language model act beyond one text response?", "A controller lets the model select tools, observe results and decide subsequent actions within a task loop."],
["interpretability", 7, "standard", 0, "part7", ["mlp", "attention"], "Interpretability", "What can internal measurements tell us about model behavior?", "Probes and interventions can test hypotheses about internal features, but correlation alone does not establish cause."],
["frontier-today", 7, "short", 0, "part7", ["evaluation", "reasoning-after-r1"], "The frontier today", "How should we report the current leading models?", "Use dated primary reports for published facts and label outside estimates as inferences."],
["tour", 8, "full", 1, "part8", [], "A tour of TinyCLIP", "What has to survive when two encoders shrink?", "Follow a photograph and its caption through both towers and watch which pairs still rank together."],
["paper", 8, "full", 1, "tour", ["stages", "clip-kd", "noise"], "Read the TinyCLIP paper", "Which experiment supports each design choice?", "Separate the evidence for the loss, the starting weights and the compression schedule."],
["repository", 8, "full", 1, "paper", ["paper"], "Trace the official code", "Where does a launch flag change a gradient?", "Follow the launch script through argument parsing into the loss and optimiser."],
["a0", 8, "full", 1, "tour", ["block", "vit"], "A0. Attention and a ViT block", "How do you isolate a faulty head reshape?", "Compare intermediate shapes and outputs with a reference layer using the same weights."],
["a1", 8, "full", 1, "tour", ["zero-shot", "metrics"], "A1. Zero-shot CIFAR", "How do you check a classifier built from text?", "Verify class order, preprocessing and normalisation before comparing accuracies."],
["data", 8, "full", 1, "tour", ["noise", "shapes"], "Data. COCO and Flickr30k", "How do you preserve every valid caption?", "Keep stable image identifiers when expanding annotations into pairs."],
["experiment", 8, "full", 1, "paper", ["repository", "a0", "a1", "data", "precision", "checkpointing", "accumulation", "roofline", "adamw", "decay", "effective-batch"], "Plan a small experiment", "Which comparison fits in laptop memory?", "Budget weights, optimiser state and saved activations before choosing a physical batch."],
["results", 8, "full", 1, "experiment", ["experiment", "metrics"], "Read the results", "Was a gain worth the extra work?", "Compare held-out retrieval and classification alongside memory, time and variation across runs."],
];
const reading: Source[][] = [
  ["mml"],
  ["isl"],
  ["d2l"],
  ["transformer", "d2l"],
  ["clip"],
  ["survey", "kd"],
  ["gpu"],
  ["llm"],
  ["tiny", "repo"],
];
const specific: Record<string, Source[]> = {
  scaling: ["transformer"],
  sgd: [
    "bcn18",
    "goyal17",
    "shallue19",
    "mccandlish18",
    "sutskever13",
    "lessard16",
    "kidambi18",
    "sgdr",
    "smith18",
    "keskar17",
    "dinh17",
    "zhang-heavytail",
    "rr20",
    "bottou-bousquet",
    "robbins-monro",
    "murphy",
    "ssbd",
  ],
  recipe: ["bishop", "linreg", "gpt2", "karpathy-recipe", "christiano17"],
  linear: ["bishop", "cs229", "linreg", "legendre05", "gauss09", "stigler81", "convexbook", "ridgeless"],
  ridge: ["bishop", "esl", "ridgeesl", "weightdecay", "adamw"],
  lasso: ["lasso", "esl", "bishop", "zouhastie", "zhaoyu", "beckteboulle", "monosemantic", "gaosae"],
  logistic: ["bishop", "cramer02", "candes-sur", "sur-candes", "guo17", "niculescu05", "minderer21", "bai21", "gneiting07", "buja05", "efron75", "ngjordan", "kingzeng01", "owen07", "minka03", "isl", "cs229"],
  softmax: ["bishop", "d2lsoftmax", "clip", "blanchard-lse", "blanc-rendle", "softmax-bottleneck"],
  "discriminative-generative": ["bishop", "ngjordan", "cs229", "efron75"],
  "naive-bayes": ["cs229", "bishop", "ngjordan", "niculescu05"],
  gda: ["bishop", "cs229"],
  svm: ["svm", "boser92", "rhul", "bishop", "soudry"],
  "cross-entropy": [
    "gneiting07",
    "dawid-local",
    "parry12",
    "shannon48",
    "bishop",
    "murphy",
    "ssbd",
    "stats311",
    "deletang23",
    "hui-belkin",
  ],
  kernels: [
    "mercer09",
    "aronszajn50",
    "hofmann08",
    "aizerman64",
    "kimeldorf71",
    "boser92",
    "kpca",
    "shs01",
    "argyriou09",
    "ssbd",
    "bishop",
    "murphy",
    "belkin18",
    "bengio-curse",
  ],
  "kernel-approximation": [
    "williams-seeger",
    "randomfeatures",
    "sutherland15",
    "rudi-rosasco",
    "yang-nystrom",
    "murphy",
  ],
  ntk: [
    "ntk",
    "lewkowycz20",
    "chizat-lazy",
    "arora-cntk",
    "lee-finite",
    "shankar-kernels",
    "fort-kernel",
    "ghorbani-outperform",
    "allenzhu-li",
    "yang-hu",
    "bishop",
  ],
  "kernel-regression": ["bishop", "pooling", "esl", "coverhart", "beyer99"],
  "nearest-neighbours": ["bishop", "coverhart", "knnlm", "esl", "beyer99"],
  "metric-learning": ["lmnn", "facenet", "xing02", "chopra05", "hermans17", "musgrave20"],
  "k-means": ["bishop", "kmeanspp", "vqvae", "pq", "jukebox"],
  em: ["bishop", "restem", "kingma-welling"],
  pca: ["bishop", "lora"],
  trees: ["bishop", "esl", "tabular"],
  boosting: ["friedman", "xgboost", "esl", "bishop"],
  generalisation: ["randomlabels", "recht", "d2lgeneral", "ssbd", "esl", "blumhardt", "dworkholdout"],
  "bias-variance-tradeoff": ["bishop", "d2lgeneral", "esl"],
  "double-descent": ["belkin", "nakkiran", "ridgeless", "loog"],
  fsdp: ["fsdp-paper", "zero-paper", "scaling-gpus"],
  zero: ["zero-paper", "parameter-server", "cross-replica-sharding", "scaling-gpus"],
  "expert-parallel": ["scaling-gpus", "sparsemoe", "gshard", "switch", "deepseekv3"],
  "pipeline-parallel": ["gpipe", "pipedream", "megatron2", "scaling-gpus", "llama3"],
  "tensor-parallel": ["megatron", "meshtf", "scaling-gpus", "llama3", "zero-paper"],
  "data-parallel": ["scaling-gpus", "zero-paper", "torchddp", "megatron", "goyal17", "llama3"],
  collectives: ["ring", "scaling-gpus", "zero-paper", "torch-distributed"],
  interconnects: ["scaling-gpus", "h100", "cudabest", "t4", "zero-paper"],
  profiling: ["brrr", "nsight", "roofline-paper", "nvidia-smi", "torch-tuning"],
  "torch-compile": ["pytorch2", "brrr", "ampere"],
  triton: ["triton-intro", "triton-paper", "triton-softmax", "triton-matmul", "flash3", "flash4"],
  "flashattention-later": ["flash4", "flash3", "gpu"],
  "flashattention-3": ["flash3", "h100", "flash2"],
  "flashattention-2": ["flash2", "ampere"],
  "flashattention-backward": ["flash", "flash2"],
  flashattention: ["flash", "flash2", "online", "ampere", "torchmha", "sdpa"],
  "softmax-tiling-problem": ["flash", "online"],
  "attention-tiling": ["flash", "flash2", "ampere"],
  "attention-matrix": ["flash", "ampere"],
  "attention-io": ["flash", "roofline-paper", "ampere"],
  accumulation: ["torchamp-examples", "openclip", "clip", "tulu3", "goyal17"],
  "effective-batch": ["gradcache", "openclip", "clip"],
  checkpointing: ["sublinear", "scaling-transformer", "torchcheckpoint", "gruslys-bptt"],
  "loss-scaling": ["mixed", "torchamp"],
  precision: ["mixed", "torchamp", "ampere", "t4"],
  "tensor-cores": ["ampere", "h100", "scaling-gpus", "flash2", "triton-paper", "torch-matmul-precision"],
  "gpu-tiled-matmul": ["cudabest", "ampere", "gpu"],
  coalescing: ["cudabest", "ampere"],
  occupancy: ["cudabest", "volta-latency", "gpu"],
  roofline: ["roofline-paper", "brrr", "scaling-roofline", "ampere"],
  "arithmetic-intensity": [
    "roofline-paper",
    "scaling-roofline",
    "ampere",
    "h100",
  ],
  bandwidth: ["ampere", "t4", "h100", "volta-latency", "cudabest", "rtx4050", "flash", "torchcuda"],
  memory: ["ampere", "volta-latency", "cudabest", "gpu", "cuda-capabilities"],
  tour: ["clip", "tiny", "softloss"],
  shapes: ["broadcast"],
  gradients: ["direction", "calculus"],
  matmul: ["matrix", "torchmm"],
  dot: ["projection", "clip"],
  "online-softmax": ["online", "flash"],
  "clip-kd": ["clipkd", "tiny"],
  affinity: ["tiny", "tiny-supp", "repo", "clip", "kd", "pkt", "albef", "dime-fm", "bishop", "clipkd", "clipkd-code", "mobileclip"],
  inheritance: ["tiny", "tiny-supp", "repo"],
  stages: ["tiny", "tiny-supp", "repo"],
  "t-squared": ["kd"],
  repository: ["repo", "tiny", "tiny-supp", "softloss"],
  experiment: ["tiny", "tiny-supp", "repo", "mixed"],
  results: ["tiny", "clipkd"],
  redundancy: ["transformer", "tiny", "repo"],
  factorisation: ["denton14", "svd-llm", "asvd", "lora", "murphy", "mml"],
  "soft-labels": ["kd", "bucila-compression", "ba-caruana-logits", "dkd", "muller-label-smoothing", "menon-probability-targets", "cho-hariharan", "stanton-fidelity", "phuong-lampert", "tiny"],
  families: ["survey", "fitnets", "rkd"],
  fitnets: ["fitnets"],
  transfer: ["transfer"],
  relational: ["rkd"],
  crd: ["crd", "crd-code", "clipkd"],
  decoupled: ["dkd"],
  deit: ["deit", "vit"],
  patient: ["patient"],
  dino: ["dino", "byol", "simsiam", "barlow", "vicreg"],
  "sequence-kd": ["seqkd"],
  "reverse-kl": ["gkd", "minillm"],
  "on-policy": ["gkd", "minillm"],
  traces: ["traces"],
  magnitude: ["han"],
  structured: ["prunedheads", "tiny", "tiny-supp", "repo", "obd", "han", "li-filters", "lottery", "liu-rethink", "blalock20", "voita19", "concrete", "cofi", "ampere", "murphy"],
  "learned-masks": ["concrete", "tiny", "repo"],
  lottery: ["lottery"],
  mobileclip: ["mobileclip"],
  formats: ["mixed", "quant"],
  ptq: ["ptq", "quant"],
  qat: ["quant", "ptq"],
  lora: ["lora"],
  paper: ["tiny", "tiny-supp", "clipkd", "softloss"],
  a0: ["torchmha", "vit"],
  a1: ["openclip", "vision-cifar"],
  data: ["cocoapi", "vision-flickr", "scan"],
  "frontier-today": ["astra", "fable", "gemini4", "kimik3", "deepseekv4", "glm5", "epochbench", "astracard", "argoncard"],
  interpretability: ["controltasks", "rome", "monosemantic", "linearprobes", "causalmediation", "amnesic", "patchillusion", "toymodels", "saefeatures"],
  contamination: ["gsm1k", "rephrased", "livecodebench", "gpt4"],
  evaluation: ["mmluscores", "errorbars", "judge", "helm"],
  rag: ["rag", "dpr", "bm25", "dpr-replication", "beir", "fid", "alce", "lostmiddle", "popqa", "noise-rag", "conflicts", "ais", "realm"],
  "agents-tools": ["react", "timehorizon", "injection", "toolformer", "hierarchy", "adaptiveattack", "searchr1"],
  "long-context": ["interpolation", "lostmiddle", "ruler", "deepseekv4", "vllm"],
  "speculative-decoding": ["speculative", "specsampling", "blockwise", "medusa"],
  "paged-attention": ["vllm"],
  "continuous-batching": ["orca", "sarathi", "splitwise", "vllm", "graham69"],
  "prefill-decode": ["palminference", "splitwise", "h100"],
  "kv-cache": ["palminference", "vllm", "mistral", "mqa", "orca", "h100"],
  "reasoning-after-r1": ["qwen3", "glm5", "kimik3", "effort"],
  "r1-generation": ["r1", "s1", "deepseekv3", "drgrpo"],
  "o1-generation": ["o1", "arco3", "r1"],
  "test-time-compute": ["testtime", "monkeys", "gsm8k", "selfconsistency", "schaeffer-monkeys"],
  grpo: ["deepseekmath", "drgrpo", "backtobasics", "r1"],
  rlvr: ["tulu3", "r1", "monitoring", "dapo", "yue-rlvr"],
  search: ["tot", "testtime", "r1"],
  "process-rewards": ["verifystep", "shepherd", "r1", "uesato22"],
  verifiers: ["gsm8k", "monkeys", "huang-selfcorrect"],
  "self-consistency": ["selfconsistency", "monkeys"],
  "chain-of-thought": ["cot", "unfaithful", "scratchpad", "gsm8k", "ling17", "kojima22", "pfau24"],
  constitutional: ["cai", "saunders-critique"],
  dpo: ["dpo", "displacement"],
  rlhf: ["instructgpt", "overopt", "dpo", "christiano17", "ziegler19", "stiennon20"],
  ppo: ["ppo", "backtobasics", "deepseekmath"],
  "policy-gradients": ["backtobasics", "ppo"],
  "reward-models": ["instructgpt", "christiano17", "lengthbias"],
  sft: ["instructgpt", "lima", "newfacts"],
  "compute-milestones": [
    "alexnet",
    "gpt3",
    "chinchilla",
    "gpt4",
    "patterson",
    "epochgrowth",
    "algoprogress",
  ],
  "algorithmic-progress": ["efficiency", "algoprogress", "epochtrends"],
  power: [
    "patterson",
    "gpt3",
    "llama3",
    "llamacard",
    "epochpower",
    "epochtrends",
    "trainingcost",
    "dgx",
    "eia",
  ],
  "flops-dollar": [
    "deepseekv3",
    "trainingcost",
    "epochtrends",
    "epochhardware",
    "gpt4",
  ],
  "training-compute": [
    "computetrends",
    "patterson",
    "gpt3",
    "epochgrowth",
    "epochtrends",
    "epochconfidence",
    "llama3",
    "llamacard",
    "h100",
    "alexnet",
  ],
  emergence: ["emergent", "mirage", "gpt3"],
  "scaling-after-chinchilla": ["beyondchinchilla", "dataconstrained", "llama3", "llama"],
  chinchilla: ["chinchilla", "chinchillafit", "kaplan", "llama3", "porian", "pearce"],
  "kaplan-scaling": ["kaplan", "gpt3", "hestness", "henighan"],
  "pretraining-data": ["fineweb", "dedup", "datastock", "broder"],
  representation: ["simclr"],
  triplet: ["facenet"],
  "infonce-bound": ["cpc", "poole", "tschannen", "ash", "mcallester", "song-ermon", "arora-contrastive"],
  "masked-image": ["mae", "simmim", "beit", "contextenc", "dae", "vit", "bert", "simclr", "ibot", "park23-ssl", "zhang22-mask", "dinov2", "bishop"],
  infonce: ["cpc", "nce", "nca", "npair", "jozefowicz", "instdisc", "tschannen", "poole", "moco", "ash", "simclr", "clip", "siglip", "debiased", "supcon", "byol", "simsiam", "barlow", "mcallester", "song-ermon", "arora-contrastive", "wang-isola", "saunshi"],
  temperature: ["simclr", "clip", "wang-liu"],
  simclr: ["simclr"],
  moco: ["moco"],
  clip: ["clip", "uesaka-pmi", "siglip", "vit"],
  "zero-shot": ["clip"],
  metrics: ["scan", "clip"],
  noise: ["clip", "debiased"],
  siglip: ["siglip"],
  vlm: ["llava", "llama"],
  moe: ["mixtral", "switch", "sparsemoe", "deepseekmoe"],
  hybrids: ["jamba", "nemotronh", "mamba"],
  "state-space-models": ["s4", "mamba"],
  "linear-attention": ["linear"],
  "sparse-attention": ["sparse", "longformer", "bigbird", "nsa"],
  "sliding-window": ["mistral", "longformer"],
  mla: ["deepseekv2"],
  gqa: ["gqa", "mistral"],
  mqa: ["mqa"],
  swiglu: ["glu", "llama", "mistral"],
  rmsnorm: ["rmsnorm", "llama"],
  rope: ["rope"],
  "decoder-sampling": ["nucleus", "topk", "minp"],
  decoding: ["gnmt", "nucleus"],
  bpe: ["bpe", "gpt2"],
  tokenisers: ["sentencepiece", "unigram", "gpt2", "clip"],
  gpt: ["gpt1", "gpt2", "gpt3", "gpt2code"],
  bert: ["bert", "vit"],
  vit: ["vit", "clip", "tiny", "bishop", "nonlocal", "bello19", "ramachandran19", "cordonnier-conv", "convstem", "howtotrainvit", "li-patchconv", "deit", "convit", "swin", "convnext", "convnets-scale"],
  block: ["prenorm", "transformer", "dong-rank", "yun-transformers", "gpt2", "vit", "gpt3", "nguyen19", "palm", "vit22b", "takase22", "olsson22", "elhage21", "resnet", "layernorm", "rmsnorm", "glu", "llama", "ffnmemory", "prunedheads", "voita19"],
  "transformer-mlp": ["transformer", "ffnmemory", "gelu"],
  positions: ["transformer", "gpt1", "bert", "vit", "rope"],
  masks: ["transformer", "sdpa", "torchmha"],
  heads: ["transformer", "prunedheads"],
  attention: ["bahdanau", "brown93", "koehn-knowles", "luong", "memn2n", "kvmemnet", "lstmn", "decomposable", "transformer", "convexbook", "velickovic-softmax", "hahn", "chiang-cholak", "ntm", "ssmax", "hopfield-all", "softmax-bottleneck", "bhardwaj", "bhojanapalli", "bishop", "pooling", "tsai-kernel", "sparsemax", "linear", "flash", "seqvec", "brunner", "jain-wallace", "wiegreffe", "dong-rank", "attn-sinks", "lipschitz-attn", "britz"],
  embeddings: ["torchembedding", "tying", "vit", "gpt2", "gpt1"],
  tokens: ["vit", "gpt2"],
  throughput: ["caqa6", "volta-latency", "cudapg", "cudabest"],
  "cpu-gpu": ["lee10", "cudapg", "cudabest", "caqa6"],
  simt: ["cudapg", "lindholm08", "fung07", "caqa6"],
  warps: ["cudapg", "voltawp", "volta-latency", "fung07"],
  "cuda-kernel": ["cudapg"],
  "cuda-blocks": ["cudapg", "volta-latency"],
  "shared-memory": ["cuda-writing", "cuda-capabilities", "cudabest", "volta-latency"],
  synchronisation: ["cuda-extensions", "cuda-advanced", "cudabest"],
  mlp: ["bishop", "murphy", "dlbook"],
  "naive-matmul": ["cudaguide", "cudabest", "ampere", "ampere-tuning"],
  "cache-tiled-matmul": ["smith-lb", "goto"],
  adam: [
    "adam",
    "amsgrad",
    "adam-converge",
    "adamw",
    "adagrad",
    "rmsprop",
    "radam",
    "prenorm",
    "mayarats19",
    "kosson24",
    "kunstner24",
    "wilson17",
    "choi19",
    "murphy",
  ],
  initialisation: ["glorot10", "he15", "poole16", "schoenholz17", "pennington17", "haninnica", "resnet", "deesmith"],
  "random-variables": ["kolmogorov1933", "grinstead-snell", "murphy", "durrett-probability", "ross-probability", "shafer-vovk06", "miller-mathword"],
  expectation: ["durrett-probability", "grinstead-snell", "boyd-convex", "blitzstein-hwang", "ssbd", "vapnik91", "tiny", "clip"],
  variance: ["durrett-probability", "grinstead-snell", "blitzstein-hwang", "esl", "bouthillier21", "charlesworth18", "tiny"],
  mle: ["fisher-mle", "stigler-mle", "bishop", "freedman-mle-sandwich", "kunstner-fisher"],
  backprop: ["baydin-ad", "linnainmaa-ad", "pytorch-autograd-docs", "sublinear"],
  chain: ["baydin-ad"],
  layernorm: ["layernorm", "transformer", "groupnorm", "zhu-nonorm", "dong-rank", "santurkar18"],
  kl: ["polyanskiy-wu", "bishop", "kingma-welling"],
  entropy: ["shannon48", "shannon51", "hartley28", "polyanskiy-wu", "mackay03", "csiszar08", "paninski03", "bishop", "murphy", "tiny", "tiny-supp"],
  sampling: ["grinstead-snell", "ross-probability", "blitzstein-hwang", "bishop", "ssbd", "murphy", "laion400m", "tiny", "tiny-supp", "tinyclip-loader"],
  "monte-carlo": ["owen-mc", "grinstead-snell", "tiny", "tiny-supp", "recht"],
  activations: ["lecun98b", "glorot10", "glorot11", "gelu", "he15", "murphy"],
  residual: ["resnet", "preact", "highway", "veit16", "xiao18"],
};
export const graph: Chapter[] = rows.map(
  ([id, part, tier, route, parent, needs, title, question, idea]) => ({
    id,
    part,
    tier,
    onRoute: !!route,
    parent: parent === "part" + part ? null : parent,
    needs,
    title,
    question,
    idea,
    sameIdeaAs: [],
    leadsTo: [],
    sources:
      specific[id] ??
      (id.startsWith("flashattention") ||
      id.startsWith("attention-") ||
      id === "softmax-tiling-problem"
        ? ["flash"]
        : part === 7 &&
            [
              "sft",
              "reward-models",
              "policy-gradients",
              "ppo",
              "rlhf",
              "dpo",
              "constitutional",
              "grpo",
              "rlvr",
            ].includes(id)
          ? ["rl"]
          : reading[part]),
  }),
);
export const byId = new Map(graph.map((n) => [n.id, n]));
const typedRelations: Relation[] = [];
function relate(
  from: string,
  to: string,
  kind: Exclude<RelationKind, "needs" | "sameIdea">,
  why: string,
  source?: Source,
) {
  typedRelations.push({ from, to, kind, why, ...(source ? { source } : {}) });
}
for (const node of graph)
  for (const id of node.needs)
    byId.get(id)?.leadsTo.push({ id: node.id, why: node.question });
function connect(a: string, b: string, why: string) {
  byId.get(a)!.sameIdeaAs.push({ id: b, why });
  byId.get(b)!.sameIdeaAs.push({ id: a, why });
}
connect(
  "recipe",
  "gpt",
  "The same three slots. A transformer fills the model and next token cross-entropy fills the loss.",
);
connect(
  "recipe",
  "rlhf",
  "Both are only as good as the loss. A learned reward pushed too far stops matching what people want.",
);
connect(
  "linear",
  "projections",
  "The fitted values are the shadow of the targets on the sheet spanned by the features.",
);
connect(
  "linear",
  "interpretability",
  "A linear probe is this model fitted on frozen network features.",
);
connect(
  "ridge",
  "adamw",
  "Both shrink the weights by a fixed factor in every step.",
);
connect(
  "ridge",
  "priors-map",
  "The penalty is the negative log of a Gaussian belief about the weights.",
);
connect(
  "lasso",
  "interpretability",
  "A sparse autoencoder uses the same penalty to keep only a few features active.",
);
connect(
  "lasso",
  "activations",
  "The threshold is a ReLU with a negative offset, applied to both signs.",
);
connect(
  "logistic",
  "siglip",
  "SigLIP asks this yes or no question of every image and caption pair.",
);
connect(
  "logistic",
  "verifiers",
  "A verifier predicts the chance that a solution is right, trained with the same loss.",
);
connect(
  "softmax",
  "infonce",
  "The other examples of the batch are the wrong classes.",
);
connect(
  "softmax",
  "attention",
  "The same shares. Attention uses them to blend values and has no target for them.",
);
connect(
  "softmax",
  "zero-shot",
  "A class row computed from a sentence needs no training of its own.",
);
connect(
  "discriminative-generative",
  "gpt",
  "A generative model of text built from one discriminative question per token.",
);
connect(
  "discriminative-generative",
  "clip",
  "CLIP learns which caption matches and never how an image comes about.",
);
connect(
  "naive-bayes",
  "logistic",
  "Both score with a weighted sum of features. One counts its weights and the other descends to them.",
);
connect(
  "naive-bayes",
  "tokens",
  "A bag of words drops the order that a token sequence keeps.",
);
connect(
  "gda",
  "zero-shot",
  "Both score an input against one stored row per class. Here the row is an average of examples.",
);
connect(
  "gda",
  "logistic",
  "The same sigmoid of a linear score, with weights from averages instead of descent.",
);
connect(
  "svm",
  "triplet",
  "A margin that switches the loss off once a match is good enough.",
);
connect("svm", "ridge", "A wide margin is a small squared weight.");
connect(
  "kernels",
  "attention",
  "Both start from a table of pairwise scores. Attention gives the two sides different features.",
);
connect(
  "kernels",
  "svm",
  "The support vector score uses the examples only inside dot products, so a kernel can replace them.",
);
connect(
  "kernel-approximation",
  "linear-attention",
  "Both replace a kernel by a finite dot product of features so that a sum is computed once.",
);
connect(
  "kernel-approximation",
  "low-rank",
  "The best rank-m approximation of the Gram matrix bounds what m features can achieve.",
);
connect(
  "ntk",
  "mlp",
  "A very wide network under one scaling trains like a kernel method and learns no features.",
);
connect(
  "kernels",
  "mlp",
  "A kernel fixes the features in advance. A network learns them.",
);
connect(
  "kernel-regression",
  "temperature",
  "The squared width divides the scores before the softmax.",
);
connect(
  "kernel-regression",
  "masks",
  "Both hide an example from itself so that training asks an honest question.",
);
connect(
  "kernel-regression",
  "linear-attention",
  "Kernels with a short list of features let the sums be prepared before the query arrives.",
);
connect(
  "nearest-neighbours",
  "kernel-regression",
  "One fixes the number of voters and the other fixes the width of the window.",
);
connect(
  "nearest-neighbours",
  "gpt",
  "A language model can look up similar contexts and mix in what came next.",
);
connect(
  "nearest-neighbours",
  "metrics",
  "Recall at K asks whether the right match is among the K nearest.",
);
connect(
  "metric-learning",
  "triplet",
  "The same loss, one match and one stranger with a margin between them.",
);
connect(
  "metric-learning",
  "clip",
  "CLIP learns one space for two kinds of input and uses the whole batch as strangers.",
);
connect(
  "metric-learning",
  "reward-models",
  "Both learn a scale from comparisons and never see an absolute value.",
);
connect(
  "k-means",
  "tokens",
  "A codebook turns each vector into the id of its closest entry.",
);
connect(
  "k-means",
  "moe",
  "A router sends each token to its best matching experts, as a point picks its centre.",
);
connect(
  "em",
  "vae",
  "Both raise a lower bound on the likelihood of data with a hidden cause.",
);
connect(
  "em",
  "rlvr",
  "Sampling solutions and training on the correct ones guesses a hidden working and refits.",
);
connect(
  "em",
  "kl",
  "The gap between the bound and the likelihood is a KL divergence.",
);
connect(
  "pca",
  "lora",
  "Both pass through a few directions. PCA finds them from a table and LoRA trains them on a task.",
);
connect(
  "pca",
  "mla",
  "A short summary per token from which larger rows are rebuilt.",
);
connect(
  "pca",
  "autoencoders",
  "A linear autoencoder with squared error ends in the sheet that PCA finds.",
);
connect(
  "pca",
  "linear",
  "Both draw a line. Regression measures misses along the target and PCA at a right angle.",
);
connect(
  "trees",
  "moe",
  "A tree sends an input down one path. A router sends a token down a few learned ones.",
);
connect(
  "trees",
  "attention",
  "Both look up stored answers. A tree picks one leaf and attention blends all values.",
);
connect(
  "boosting",
  "residual",
  "Both add corrections to a running sum. A network trains all of them together.",
);
connect(
  "boosting",
  "sgd",
  "Boosting is descent on the predictions, with a tree that carries each step to new inputs.",
);
connect(
  "generalisation",
  "evaluation",
  "A test score is a sample mean and needs an error bar.",
);
connect(
  "generalisation",
  "pretraining-data",
  "Near copies across a split turn a new question into an old one.",
);
connect(
  "bias-variance-tradeoff",
  "self-consistency",
  "A vote removes scatter between samples and keeps a shared mistake.",
);
connect(
  "bias-variance-tradeoff",
  "policy-gradients",
  "Baselines lower the variance of a gradient that is right on average.",
);
connect(
  "double-descent",
  "ridge",
  "A tiny penalty picks the smallest weights among all perfect fits.",
);
connect(
  "double-descent",
  "chinchilla",
  "Both ask about size against data. One fixes the data and the other fixes the compute.",
);
connect(
  "kernel-regression",
  "attention",
  "Normalised similarities weight the values you retrieve.",
);
connect(
  "softmax",
  "clip",
  "Each candidate in the batch takes the place of a class.",
);
connect(
  "memory",
  "attention-tiling",
  "Keep data close until all its uses are done.",
);
connect(
  "bandwidth",
  "interconnects",
  "Bytes divided by a rate also bound the time between GPUs.",
);
connect(
  "arithmetic-intensity",
  "gpu-tiled-matmul",
  "The tile width sets how often each loaded entry is used.",
);
connect(
  "occupancy",
  "roofline",
  "Too few warps in flight put a kernel far below the roof.",
);
connect(
  "gpu-tiled-matmul",
  "attention-tiling",
  "Load a tile of each input and combine them on chip.",
);
connect(
  "tensor-cores",
  "flashattention-2",
  "Work outside the matrix units costs 16 times as much on an A100.",
);
connect(
  "loss-scaling",
  "t-squared",
  "Both multiply gradients by a known constant and have to account for it.",
);
connect(
  "effective-batch",
  "checkpointing",
  "Both run the encoder twice so that activations need not be stored for the whole batch.",
);
connect(
  "attention-io",
  "arithmetic-intensity",
  "A huge intermediate result pins the ratio at half the head width.",
);
connect(
  "attention-matrix",
  "checkpointing",
  "Throw away something large that a small input can rebuild.",
);
connect(
  "attention-matrix",
  "low-rank",
  "The scores factor through strips only d_h wide.",
);
connect(
  "attention-tiling",
  "linear-attention",
  "Without the softmax the square can be avoided by regrouping.",
);
connect(
  "flashattention",
  "gpu-tiled-matmul",
  "Load input tiles once, combine them on chip and keep a running sum.",
);
connect(
  "flashattention-backward",
  "softmax",
  "The gradient of a softmax row subtracts the row's weighted average.",
);
connect(
  "flashattention-3",
  "ptq",
  "A single large entry sets the scale and wastes the levels of all others.",
);
connect(
  "triton",
  "flashattention",
  "The tile program has the same loop as the derivation.",
);
connect(
  "torch-compile",
  "arithmetic-intensity",
  "Fusion keeps the operations and removes bytes.",
);
connect(
  "profiling",
  "occupancy",
  "A kernel far below both limits may have too few warps in flight.",
);
connect(
  "profiling",
  "torch-compile",
  "Gaps between many small kernels point to launch overhead.",
);
connect(
  "interconnects",
  "occupancy",
  "Latency times bandwidth is the number of bytes that must be under way.",
);
connect(
  "data-parallel",
  "arithmetic-intensity",
  "Each weight that crosses a wire must serve enough tokens.",
);
connect(
  "tensor-parallel",
  "online-softmax",
  "A loss over a split vocabulary needs a maximum, a sum and the target's score for each token.",
);
connect(
  "pipeline-parallel",
  "checkpointing",
  "Each stage keeps its input and recomputes the inside for the backward pass.",
);
connect(
  "expert-parallel",
  "tensor-parallel",
  "Both need a wide hidden layer to pay for each token's row on the link.",
);
connect(
  "zero",
  "collectives",
  "The optimiser runs between the reduce-scatter and the all-gather.",
);
connect(
  "fsdp",
  "checkpointing",
  "A recomputed block can use the weights gathered for its backward pass.",
);
connect(
  "temperature",
  "scaling",
  "Both rescale score differences before softmax.",
);
connect(
  "affinity",
  "soft-labels",
  "The target is a distribution of teacher preferences.",
);
connect(
  "svd",
  "lora",
  "A narrow intermediate dimension bounds the rank of a product.",
);
connect(
  "online-softmax",
  "flashattention",
  "Both change the reference maximum without discarding earlier contributions.",
);
connect(
  "tokens",
  "shapes",
  "A wrong cut keeps the shape and changes which numbers share a row.",
);
connect("embeddings", "matmul", "A lookup is a product with a one-hot row.");
connect(
  "embeddings",
  "word2vec",
  "Both learn one row of features per vocabulary entry.",
);
connect(
  "attention",
  "bahdanau-attention",
  "Both return a softmax weighted sum, with a different score.",
);
connect("heads", "low-rank", "Each head writes through a space only d_h wide.");
connect(
  "masks",
  "online-softmax",
  "A hidden key adds zero mass to the running denominator.",
);
connect(
  "positions",
  "kernels",
  "The dot product of two wave rows is a kernel that depends on the offset alone.",
);
connect(
  "transformer-mlp",
  "attention",
  "Both sum values by how well keys match. Here the keys are learned weights.",
);
connect(
  "transformer-mlp",
  "convolution",
  "A kernel of size one mixes channels at each position separately.",
);
connect("block", "boosting", "Each stage adds a correction to a running sum.");
connect(
  "vit",
  "bert",
  "Both read one learned extra token to describe a whole input.",
);
connect("bert", "autoencoders", "Damage the input and learn to restore it.");
connect(
  "gpt",
  "mle",
  "Next token training is maximum likelihood, split by the chain rule.",
);
connect(
  "tokenisers",
  "entropy",
  "The cost of a cut is the sum of negative log probabilities of its pieces.",
);
connect("bpe", "trees", "Both make the best local choice and never go back.");
connect(
  "decoding",
  "search",
  "Both keep several partial answers and extend the promising ones.",
);
connect(
  "decoder-sampling",
  "temperature",
  "Both divide scores before a softmax to control how sharp it is.",
);
connect(
  "rope",
  "dot",
  "Turning both arrows by the same angle keeps their dot product.",
);
connect("rmsnorm", "dot", "Before learned gain, RMS normalization rescales a nonzero vector without changing its direction.");
connect("swiglu", "lstm", "A learned gate multiplies the content it controls.");
connect(
  "mqa",
  "kv-cache",
  "Fewer key and value heads mean fewer numbers stored per token.",
);
connect(
  "gqa",
  "inheritance",
  "Both start a smaller model from a trained larger one and train it a little further.",
);
connect(
  "mla",
  "low-rank",
  "Keys and values pass through one narrow summary, which bounds their rank.",
);
connect(
  "sliding-window",
  "convolution",
  "Both look nearby and stack layers to see further.",
);
connect(
  "sparse-attention",
  "moe",
  "Both spend compute on a chosen subset and skip the rest.",
);
connect(
  "linear-attention",
  "kernels",
  "A kernel that is a finite dot product of features lets you sum the keys first.",
);
connect(
  "linear-attention",
  "rnn",
  "The causal form carries a fixed state from token to token.",
);
connect(
  "state-space-models",
  "linear-attention",
  "Both compress the past into a fixed state that each token updates linearly.",
);
connect(
  "state-space-models",
  "momentum",
  "A leaky running sum with a fixed share kept per step.",
);
connect(
  "state-space-models",
  "online-softmax",
  "Partial results merge in any grouping because the update is associative.",
);
connect(
  "hybrids",
  "long-context",
  "Both ask how much memory a very long prompt needs.",
);
connect(
  "moe",
  "attention",
  "A router scores experts as a query scores keys, then keeps only the best few.",
);
connect(
  "pretraining-data",
  "noise",
  "Both train on scraped web data, where a filter decides what counts as a good example.",
);
connect(
  "kaplan-scaling",
  "least-squares",
  "A power law is a straight line after taking logs of both axes, so least squares fits it.",
);
connect(
  "chinchilla",
  "bias-variance-tradeoff",
  "Two penalties pull in opposite directions and the best size balances them.",
);
connect(
  "scaling-after-chinchilla",
  "mobileclip",
  "Both accept more training work to get a model that is cheap to run.",
);
connect(
  "emergence",
  "metrics",
  "The choice of metric decides whether a steady gain looks steady.",
);
connect(
  "training-compute",
  "kaplan-scaling",
  "The same count of six operations per weight per token is the horizontal axis of a scaling law.",
);
connect(
  "flops-dollar",
  "roofline",
  "The share of peak speed you reach is a factor in every bill.",
);
connect(
  "power",
  "bandwidth",
  "Moving data costs time and energy, so chips that wait still draw power.",
);
connect(
  "algorithmic-progress",
  "patient",
  "A small model trained by a larger one looks efficient because the teacher's compute is not counted.",
);
connect(
  "compute-milestones",
  "alexnet",
  "The first large jump, where data and faster chips arrived together.",
);
connect(
  "sft",
  "sequence-kd",
  "If a larger model wrote the demonstrations, the same loss is sequence distillation.",
);
connect(
  "reward-models",
  "logistic",
  "A comparison is a yes or no label on the difference between two scores.",
);
connect(
  "policy-gradients",
  "sft",
  "A policy gradient step is fine-tuning on your own samples, weighted by how good they were.",
);
connect(
  "policy-gradients",
  "mle",
  "Both follow the gradient of a log probability. Here each term carries a weight that can be negative.",
);
connect(
  "ppo",
  "gradients",
  "A slope is only valid near the point where you measured it, so both limit the step.",
);
connect(
  "rlhf",
  "reverse-kl",
  "The penalty is a KL from the policy to the reference, the direction that allows dropping modes.",
);
connect(
  "rlhf",
  "temperature",
  "The best policy is a softmax of the reward with the penalty as its temperature.",
);
connect(
  "dpo",
  "reward-models",
  "The same comparison loss, with the policy's log ratio as the score.",
);
connect(
  "dpo",
  "logistic",
  "A yes or no label on a difference, where the features are log probabilities.",
);
connect(
  "constitutional",
  "soft-labels",
  "The judge's probability is a target that carries doubt, as in distillation.",
);
connect(
  "chain-of-thought",
  "rnn",
  "Both carry a running state from step to step. Here the state is text you can read.",
);
connect(
  "chain-of-thought",
  "traces",
  "Working written by a large model becomes training text for a smaller one.",
);
connect(
  "self-consistency",
  "monte-carlo",
  "The vote estimates a sum over all solutions by sampling some of them.",
);
connect(
  "verifiers",
  "reward-models",
  "A learned verifier is a reward model trained on right and wrong instead of better and worse.",
);
connect(
  "verifiers",
  "bayes",
  "How far to trust an accepted answer depends on how rare right answers were.",
);
connect(
  "process-rewards",
  "policy-gradients",
  "Step scores say which tokens earned the reward, which one final number cannot.",
);
connect(
  "search",
  "process-rewards",
  "A score for a partial solution decides which branch gets more work.",
);
connect(
  "rlvr",
  "reward-models",
  "A program takes the place of the learned score.",
);
connect(
  "grpo",
  "ppo",
  "The same clipped ratio, with the group's average in place of a critic.",
);
connect(
  "grpo",
  "batchnorm",
  "Both subtract a mean and divide by a spread computed from the current group.",
);
connect(
  "test-time-compute",
  "scaling-after-chinchilla",
  "Both trade work done once in training against work done for every answer.",
);
connect(
  "o1-generation",
  "self-consistency",
  "The vote of 64 samples is the same method on top of a trained reasoner.",
);
connect(
  "r1-generation",
  "traces",
  "Reasoning written by R1 became training data for much smaller models.",
);
connect(
  "reasoning-after-r1",
  "on-policy",
  "Several experts are merged into one model by distillation on the student's own samples.",
);
connect(
  "kv-cache",
  "state-space-models",
  "Both carry the past forward. A cache grows with every token and a state keeps its size.",
);
connect(
  "prefill-decode",
  "roofline",
  "Prefill sits under the flat compute limit and decode under the slanted memory limit.",
);
connect(
  "continuous-batching",
  "warps",
  "A fixed batch waits for its longest member, as a warp waits for its slowest lane.",
);
connect(
  "paged-attention",
  "memory",
  "Virtual memory for a GPU. A table maps places in the text to blocks that lie anywhere.",
);
connect(
  "speculative-decoding",
  "monte-carlo",
  "Rejection sampling. Draw from an easy distribution and correct it so that the hard one comes out.",
);
connect(
  "long-context",
  "rope",
  "Longer texts need new rotation angles. Squeezing the positions keeps the angles in the range seen in training.",
);
connect(
  "agents-tools",
  "kv-cache",
  "An agent reads its whole transcript before every step. The cache of the unchanged prefix makes that affordable.",
);
connect(
  "evaluation",
  "variance",
  "A benchmark score is a sample mean. Its error falls with the square root of the number of questions.",
);
connect(
  "contamination",
  "generalisation",
  "A test measures generalisation only if the model has not seen it. Here the leak comes from the web.",
);
connect(
  "interpretability",
  "autoencoders",
  "A sparse autoencoder has a code that is longer than the input, with only a few entries active.",
);
connect(
  "frontier-today",
  "compute-milestones",
  "The same table of dated claims, continued to December 2026.",
);
// Typed cross-part and intra-part relations (separate from `needs` reading order).
relate("svd", "eigenvectors", "generalises", "SVD extends eigendecomposition from square diagonalisable matrices to every rectangular matrix.");
relate("logistic", "linear", "generalises", "Logistic regression passes the linear score through a sigmoid to model binary probabilities.");
relate("softmax", "logistic", "generalises", "Softmax regression extends binary logistic regression to any finite number of mutually exclusive classes.", "d2lsoftmax");
relate("ridge", "linear", "fixes", "An L2 penalty stabilises least-squares fits when features are collinear or outnumber examples.", "ridgeesl");
relate("lasso", "ridge", "tradesOff", "An L1 penalty produces exact zero weights for feature selection at the cost of a non-smooth objective.", "lasso");
relate("adamw", "adam", "fixes", "Decoupling weight decay from the adaptive second-moment scaling prevents decay from weakening on large-gradient weights.");
relate("residual", "initialisation", "fixes", "Skip connections give gradients an additive identity path so very deep networks remain trainable even with imperfect scale.");
relate("layernorm", "batchnorm", "tradesOff", "Layer norm normalises within each token instead of across the batch, removing batch-size dependence at the cost of ignoring batch statistics.");
relate("rmsnorm", "layernorm", "tradesOff", "RMSNorm omits mean centering and uses one learned gain per feature.", "rmsnorm");
relate("lstm", "rnn", "fixes", "Gated additive cell states mitigate the vanishing gradients that stop vanilla RNNs from carrying long-range memory.");
relate("mqa", "heads", "tradesOff", "Sharing one key-value head reduces cache size by the query-head count at fixed head width.", "mqa");
relate("gqa", "mqa", "fixes", "In the T5-XXL comparison, eight groups approached multi-head quality at inference speed close to MQA.", "gqa");
relate("mla", "gqa", "tradesOff", "Low-rank latent compression shrinks the KV cache further than GQA at the cost of extra projection math during attention.", "deepseekv2");
relate("rope", "positions", "replaced", "Rotary position embeddings encode relative offsets directly in query-key dot products instead of adding fixed vectors once at the input.", "rope");
relate("flashattention", "attention", "makesPractical", "Tiling Q, K, and V in fast SRAM avoids materialising the quadratic attention matrix in HBM so long sequences fit in memory.", "flash");
relate("online-softmax", "flashattention", "makesPractical", "Single-pass running max and normaliser updates let FlashAttention stream attention blocks without reading logits twice.", "triton-softmax");
relate("flashattention-2", "flashattention", "fixes", "Better work partitioning and fewer non-matmul operations give about twice FlashAttention's speed on an A100.", "flash2");
relate("flashattention-3", "flashattention-2", "fixes", "Warp specialisation and overlapped products and softmax raise FP16 utilisation on Hopper; FP8 is a separate numerical mode.", "flash3");
relate("kv-cache", "decoding", "makesPractical", "Caching past keys and values lets each decoding step compute one attention row per head in place of the whole causal triangle.");
relate("paged-attention", "kv-cache", "fixes", "Storing KV caches in non-contiguous fixed-size blocks removes fragmentation and enables prefix sharing across requests.");
relate("speculative-decoding", "decoding", "makesPractical", "Drafting several tokens with a small model and verifying in parallel cuts sequential decode steps without changing the target distribution.", "speculative");
relate("siglip", "clip", "fixes", "A pairwise sigmoid loss drops the global batch softmax so contrastive training decouples loss scaling from batch size.", "siglip");
relate("moco", "simclr", "tradesOff", "A momentum queue supplies many negatives without requiring SimCLR's huge single-step batch size.", "moco");
relate("dino", "simclr", "tradesOff", "Self-distillation with a centring teacher avoids explicit negative pairs entirely while learning strong visual features.", "dino");
relate("paper", "clip", "specialCaseOf", "TinyCLIP compresses CLIP's dual-encoder family using affinity mimicking and weight inheritance while keeping its contrastive objective.", "tiny");
relate("crd", "soft-labels", "generalises", "Contrastive representation distillation aligns intermediate features across modalities and layers, beyond output logits alone.", "crd");
relate("decoupled", "soft-labels", "fixes", "Separating target and non-target KL terms reveals that standard logit distillation entangles them by target confidence.", "dkd");
relate("qat", "ptq", "tradesOff", "Simulating rounding during training recovers accuracy lost under post-training quantisation at the cost of extra training compute.");
relate("lora", "sft", "makesPractical", "Low-rank adapter updates cut trainable parameters and optimizer state so full-model fine-tuning fits on far fewer GPUs.", "lora");
relate("dpo", "rlhf", "tradesOff", "Optimising preference pairs directly removes the separate reward model and PPO loop at the cost of relying on offline preference data.", "dpo");
relate("chinchilla", "kaplan-scaling", "replaced", "Compute-optimal Chinchilla scaling found that tokens should grow roughly proportionally with parameters, revising Kaplan's parameter-heavy rule.", "chinchilla");
relate("double-descent", "bias-variance-tradeoff", "generalises", "Tracking error past the interpolation threshold shows test error can fall again in the overparameterised regime rather than rising forever.");
relate("backprop", "chain", "specialCaseOf", "Backpropagation is reverse-mode automatic differentiation applied to the scalar loss of a neural network.");
relate("vit", "convolution", "replaced", "Patch embeddings with global self-attention replace local spatial convolutions for large-scale visual pretraining.", "vit");
relate("moe", "transformer-mlp", "generalises", "Sparse mixture-of-experts routes each token through a subset of parallel MLP experts to decouple total capacity from per-token FLOPs.", "sparsemoe");
relate("bert", "gpt", "tradesOff", "Bidirectional masked pretraining improves representation encoding at the cost of losing GPT's direct left-to-right generation.", "bert");

connect("rag", "clip", "Two encoders score passages against a question, so passages can be encoded before the question arrives.");
relate("rag", "long-context", "tradesOff", "Selecting a few passages avoids processing the whole collection at the risk of missing the supporting passage.");

connect("factorisation", "lora", "The same two factors can replace a dense layer or train an update while retaining the base.");

connect("masked-image", "bert", "Both use the visible input to predict withheld parts, with different target spaces and masking ratios.");

export const relations: Relation[] = (() => {
  const out: Relation[] = [];
  const seenSame = new Set<string>();
  for (const n of graph) {
    for (const needId of n.needs) {
      out.push({ from: needId, to: n.id, kind: "needs", why: n.question });
    }
    for (const link of n.sameIdeaAs) {
      const key = n.id < link.id ? n.id + "\0" + link.id : link.id + "\0" + n.id;
      if (seenSame.has(key)) continue;
      seenSame.add(key);
      out.push({ from: n.id, to: link.id, kind: "sameIdea", why: link.why });
    }
  }
  out.push(...typedRelations);
  return out;
})();
export function pathTo(id: string, done: ReadonlySet<string> = new Set()) {
  const seen = new Set<string>(),
    path: Chapter[] = [];
  function visit(key: string) {
    if (seen.has(key)) return;
    seen.add(key);
    const n = byId.get(key)!;
    n.needs.forEach(visit);
    if (!done.has(key)) path.push(n);
  }
  visit(id);
  return path;
}
export const route = [
  ...new Set(
    [
      "tour",
      "initialisation",
      "a0",
      "a1",
      "data",
      "monte-carlo",
      "paper",
      "results",
      ...graph.filter((n) => n.onRoute).map((n) => n.id),
    ].flatMap((id) => pathTo(id)),
  ),
];

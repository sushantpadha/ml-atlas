type Review = {
  after: string;
  question: string;
  answer: string;
  recall: [string, string][];
};
export const revision: Record<string, Review> = {
  "infonce-bound": {
    after: "limits",
    question: "Which part of the InfoNCE gap can a better score close?",
    answer:
      "At fixed pair distribution and list length, it can reduce the expected KL from the true position posterior to the predicted posterior.",
    recall: [
      ["gaps", "Recover both terms by substituting the Bayes posterior into the gain."],
      ["monotonicity", "Use the leave-one-out means to prove that the optimal gain cannot decrease with list length."],
    ],
  },
  tour: {
    after: "harbour",
    question:
      "A fourth caption arrives, but no new photograph. Does the ferry image get another caption to choose from, or does the ferry caption get another image?",
    answer:
      "The row gains a caption. The ferry column still compares the same photographs, so its probabilities stay fixed if the old scores stay fixed.",
    recall: [
      [
        "harbour",
        "Draw the image tower and the text tower separately. Join them at the comparison grid.",
      ],
      [
        "square",
        "Cover the other rows to rank captions for one image. Cover the other columns to rank images for one caption.",
      ],
    ],
  },
  shapes: {
    after: "index",
    question:
      "Suppose all the offsets are identical. Would checking an off-diagonal cell still catch the mistake?",
    answer:
      "No. Selecting the wrong row gives the same numbers. Choose distinct offsets as well as unequal axis lengths.",
    recall: [
      [
        "index",
        "Name the example, token and feature of one entry before writing its indices.",
      ],
      [
        "right",
        "A singleton means that moving along this output axis reuses the same input entry.",
      ],
    ],
  },
  dot: {
    after: "shadow",
    question:
      "Stretch B and the query by the same positive factor. Which part of their comparison stays fixed?",
    answer:
      "Their angle stays fixed. Each length picks up the factor, so the raw score picks it up twice. Normalisation cancels both factors.",
    recall: [
      [
        "shadow",
        "With a unit query, the signed projection is the dot product.",
      ],
      [
        "circle",
        "Normalising a table of candidate rows takes one length per row. Keep the feature axis as a singleton when dividing the rows by their lengths.",
      ],
    ],
  },
  matmul: {
    after: "cell",
    question:
      "Change only the second column of the weights. Which output entries could change?",
    answer:
      "Every token could change its second output feature. The first feature uses the untouched first column.",
    recall: [
      [
        "cell",
        "A single cell is the dot product of one input row and one output rule.",
      ],
      [
        "pairs",
        "To compare images with captions, the captions take the place of the output rules. Transpose their table to put one caption in each column.",
      ],
    ],
  },
  memory: {
    after: "reuse",
    question:
      "The computation now makes 16 passes instead of 8. By what factor does the blocked order beat the plain one?",
    answer:
      "By 16. The plain order fetches the array once per pass. The blocked order still fetches it once.",
    recall: [
      [
        "distance",
        "Ask two questions of each access. How long does the thread wait, and how many bytes cross the shared connection?",
      ],
      [
        "reuse",
        "Finish all work on a block while it is close. The traffic falls by the number of reuses.",
      ],
    ],
  },
  bandwidth: {
    after: "pins",
    question:
      "A card has half the interface width of another and twice the data rate per wire. Which one copies a large tensor faster?",
    answer:
      "Neither. The product of width and rate is the same, so the floor is the same.",
    recall: [
      [
        "sweep",
        "Bytes divided by bandwidth is a floor under the run time. Count reads and writes.",
      ],
      [
        "feed",
        "Divide the arithmetic rate by the rate at which numbers arrive. That is how often each number must be used.",
      ],
    ],
  },
  "arithmetic-intensity": {
    after: "ratio",
    question:
      "You double a tensor in place, so input and output share storage. Does the intensity change?",
    answer:
      "No. Every number still crosses twice, once on the way in and once on the way out. Memory footprint and memory traffic are different counts.",
    recall: [
      [
        "traffic",
        "Name the wire, then count what crosses it. The same algorithm has a different ratio for each order of the loops.",
      ],
      [
        "balance",
        "Peak operations divided by peak bytes per second is the reuse a machine needs. Kernels below it wait for data.",
      ],
    ],
  },
  roofline: {
    after: "two",
    question:
      "You double the memory bandwidth and leave the arithmetic alone. Which of the four kernels in the figure can go faster?",
    answer:
      "Doubling, the polynomial and the product with tiles of 32. They sit on the slanted part. The product with tiles of 32 gains only until it reaches the flat roof at 19.5. Tiles of 128 are there already.",
    recall: [
      [
        "two",
        "Speed is at most the smaller of peak arithmetic and bandwidth times intensity.",
      ],
      [
        "use",
        "On the slope, move fewer bytes. On the flat part, use faster arithmetic. Far below both, look for waiting.",
      ],
    ],
  },
  occupancy: {
    after: "flight",
    question:
      "Each thread now loads a double instead of a float. How many warps keep the memory busy?",
    answer:
      "About 12. Each warp has 256 bytes in flight, and the total stays the same.",
    recall: [
      [
        "flight",
        "Bytes in flight equal bandwidth times latency. Divide by the bytes per warp to get the warps you need.",
      ],
      [
        "room",
        "A waiting warp keeps its registers, so registers per thread set how many warps fit.",
      ],
    ],
  },
  coalescing: {
    after: "segment",
    question:
      "Thread k reads float 8k, but this time two threads share each address, so thread k reads float 8 times the integer part of k/2. How many packets does the warp need?",
    answer: "16. There are 16 distinct addresses, each in its own packet.",
    recall: [
      [
        "count",
        "Write the address as a function of the thread number. Count the distinct segments of 32 bytes.",
      ],
      [
        "caches",
        "If the unused part of a packet is needed soon, a cache may rescue it. Otherwise stage a tile in shared memory.",
      ],
    ],
  },
  "gpu-tiled-matmul": {
    after: "share",
    question:
      "You double the tile width. What happens to the traffic and to the shared memory per block?",
    answer:
      "The traffic halves and the shared memory grows by a factor of four. Fewer blocks then fit on an SM.",
    recall: [
      [
        "share",
        "A tile of width b uses each loaded entry b times. It costs two tiles of shared memory.",
      ],
      [
        "barriers",
        "Wait after filling the tiles and wait again before replacing them.",
      ],
    ],
  },
  "tensor-cores": {
    after: "operands",
    question:
      "Suppose the unit computed a 16 by 4 by 16 product instead. How do its multiply-adds and its input numbers grow?",
    answer:
      "Multiply-adds grow by 4, from 256 to 1024. Inputs grow by 2, from 64 to 128. Larger units share each input among more multipliers.",
    recall: [
      [
        "operands",
        "A matrix unit wins by reusing each input. An ordinary core fetches three numbers for every multiply-add.",
      ],
      [
        "rest",
        "Weigh every operation outside the matrix units by 16. One percent of them adds 15 percent to the time.",
      ],
    ],
  },
  precision: {
    after: "vanish",
    question:
      "A weight equals 0.01 instead of 1. Does the same step of 0.0001 survive in float16?",
    answer:
      "Yes. The gap near 0.01 is about 0.0000076, much smaller than the step. What matters is the step relative to the weight.",
    recall: [
      [
        "vanish",
        "A small step added to a large weight can round away. Keep a float32 master copy for the additions.",
      ],
      [
        "saves",
        "The saving comes from activations. Weights, gradients and Adam averages stay in float32.",
      ],
    ],
  },
  "loss-scaling": {
    after: "slide",
    question:
      "You use S = 1024 and the largest true gradient is 100. Does anything overflow?",
    answer:
      "Yes. The scaled value is 102400, above 65504. A scale of 512 gives 51200 and fits.",
    recall: [
      [
        "slide",
        "Multiplying the loss multiplies every gradient behind it. Divide in float32 before the update.",
      ],
      [
        "search",
        "Start with a large scale, halve it on overflow and drop that step.",
      ],
    ],
  },
  checkpointing: {
    after: "segments",
    question:
      "You have 36 equal layers. How many groups give the smallest peak, and how many inputs do you hold?",
    answer:
      "6 groups. You hold 6 group inputs and 5 more inside the replayed group, 11 in total instead of 36.",
    recall: [
      [
        "segments",
        "Keep group inputs and replay one group at a time. With the square root of n groups the peak is about twice that root.",
      ],
      [
        "blocks",
        "Cut between transformer blocks, where one table of width d carries everything.",
      ],
    ],
  },
  "effective-batch": {
    after: "blocks",
    question:
      "You double the number of microbatches and keep their size at 8. What share of the full grid do you compute now?",
    answer:
      "One eighth. There are 8 blocks of 64 cells out of 64 by 64, or 512 of 4096. Each image still sees 7 wrong captions.",
    recall: [
      [
        "blocks",
        "Accumulation averages over more pairs. Negatives come only from the grid of one loss.",
      ],
      [
        "split",
        "The loss needs only embeddings. Cache their gradients, then replay the encoder in slices.",
      ],
    ],
  },
  accumulation: {
    after: "exact",
    question:
      "Three microbatches have 10, 10 and 4 examples. What weights do their mean losses need?",
    answer: "10/24, 10/24 and 4/24. Each example then counts once.",
    recall: [
      [
        "exact",
        "Gradients of a sum over examples add. Weight each microbatch by its share of the examples.",
      ],
      [
        "breaks",
        "A contrastive loss on one pair is zero. Accumulating pieces cannot restore the missing comparisons.",
      ],
    ],
  },
  "attention-io": {
    after: "limit",
    question:
      "You double the head width to 128 and keep the length. What happens to the operations, the traffic and their ratio?",
    answer:
      "The operations double. The traffic hardly moves, because the square matrices do not depend on the width. The ratio nearly doubles to about 62.",
    recall: [
      [
        "ledger",
        "The scores and the weights are each written and read once. Those four crossings are nearly all of the traffic.",
      ],
      [
        "limit",
        "For long sequences the work per byte is half the head width in float16, whatever the length.",
      ],
    ],
  },
  "attention-matrix": {
    after: "grow",
    question:
      "You move from float16 to float32. At what length does the matrix now fill one SM?",
    answer:
      "At about 221 tokens. Half as many numbers fit, and the side of the square shrinks by the square root of two.",
    recall: [
      [
        "fit",
        "The square of a few hundred tokens fills an SM. A few thousand tokens fill the chip.",
      ],
      [
        "need",
        "The scores are dot products of short rows. Rebuild a patch when you need it instead of storing the square.",
      ],
    ],
  },
  "attention-tiling": {
    after: "count",
    question:
      "The head width doubles to 128 and the tiles stay at 128. How does tiling compare with ordinary attention now?",
    answer:
      "The repeated loads double, so the advantage in the square term falls from 4 to 2. Wide heads want larger tiles.",
    recall: [
      [
        "patch",
        "Give each SM a tile of queries. Step through tiles of keys and values, use each patch once and overwrite it.",
      ],
      [
        "count",
        "The patch stays on chip. The price is loading keys and values once per tile of queries.",
      ],
    ],
  },
  "softmax-tiling-problem": {
    after: "missing",
    question:
      "Both tiles happen to have the same total. Are the local results usable?",
    answer:
      "Up to a factor. Each tile then deserves exactly half, so averaging gives the true row. In general you cannot know this before seeing the last tile.",
    recall: [
      [
        "missing",
        "Local ratios are right. Each tile is off by one common factor, its share of the row total.",
      ],
      [
        "escapes",
        "Raw exponentials can be summed in one pass, but they overflow. A safe reference needs the maximum, which may come last.",
      ],
    ],
  },
  flashattention: {
    after: "budget",
    question:
      "The head width doubles to 128 with the same tile of 128 tokens. What happens to the two bars for loading and for arithmetic?",
    answer:
      "Both double. The tile holds twice as many numbers, and each product has twice as many operations. Their ratio is set by the tile width and stays the same.",
    recall: [
      [
        "assemble",
        "Per query, keep a maximum, a mass and an unnormalised output row. Convert the old sums when the maximum rises, and divide at the end.",
      ],
      [
        "measured",
        "Traffic decides the time. The memory becomes linear in the length while the work stays quadratic.",
      ],
    ],
  },
  "flashattention-backward": {
    after: "derive",
    question:
      "Suppose the output were the sum of the values weighted by raw exponentials, with no division. Which term of the score gradient disappears?",
    answer:
      "D. It comes from the division, which makes all weights in a row depend on each score. Without it, each score affects its own weight only.",
    recall: [
      [
        "again",
        "Save the final maximum and mass per query. Any patch of weights can then be rebuilt from two small tiles.",
      ],
      [
        "derive",
        "The row sum in the softmax gradient equals the output row dotted with its gradient, so it needs no pass over the keys.",
      ],
    ],
  },
  "flashattention-2": {
    after: "slow",
    question:
      "Future cores run products 32 times as fast as everything else, with unchanged ordinary cores. What does the estimate give for the same tile?",
    answer:
      "About 62 percent. The products take half the time and the rest takes as long as before. Total time still falls, but the new units are idle more often.",
    recall: [
      [
        "slow",
        "Weigh work outside the products by 16. Two percent of the operations can take a quarter of the time.",
      ],
      [
        "warps",
        "In the forward pass, cut along queries at both levels. Each worker then finishes its own output rows without exchanging partial sums.",
      ],
    ],
  },
  "flashattention-3": {
    after: "pingpong",
    question:
      "You make the products twice as fast and leave the softmax alone, so both take 1 unit. How long do four tiles take with two teams?",
    answer:
      "5 units. The products take 4 in a row and the last softmax adds 1. With one team it would be 8.",
    recall: [
      [
        "pingpong",
        "Run the softmax of one patch during the products of another. The product unit then never waits.",
      ],
      [
        "fp8",
        "A shared rotation cancels in every score and spreads large features before rounding.",
      ],
    ],
  },
  "flashattention-later": {
    after: "tilt",
    question:
      "Use a head width of 64 instead of 128 on the B200. Which unit limits the patch?",
    answer:
      "The exponentials. Products fall to 512 cycles and the 128 by 128 scores still need 1024.",
    recall: [
      [
        "tilt",
        "Count cycles per unit for one patch. The slowest unit moves when a chip improves only some of them.",
      ],
      [
        "compare",
        "Ask about exactness, shapes, chip, limiting unit and workload before you compare speeds.",
      ],
    ],
  },
  triton: {
    after: "fuse",
    question:
      "A framework fuses only the subtraction and the exponential. How many words per entry are left for long rows?",
    answer:
      "6. The exponential no longer reads and the subtraction no longer writes, so 8 falls by 2.",
    recall: [
      [
        "level",
        "Write the program of one tile. You choose the tile and the grid. The compiler places threads, shared memory and barriers.",
      ],
      [
        "fuse",
        "Fusing five operations turns eight trips per entry into two without removing any arithmetic.",
      ],
    ],
  },
  "torch-compile": {
    after: "breaks",
    question:
      "You remove the branch but call y.sum().item() to log the value. Is the graph whole again?",
    answer:
      "No. Asking for a Python number needs the result from the GPU, so the graph ends there. Log the tensor itself and convert it later.",
    recall: [
      [
        "capture",
        "The compiler records one run, fuses the operations and guards the result with checks on shapes and Python values.",
      ],
      [
        "shapes",
        "Compilation is a fixed price. Reuse pays for it, and changing shapes make you pay again.",
      ],
    ],
  },
  profiling: {
    after: "busy",
    question:
      "A step takes 50 ms at batch 16 and 90 ms at batch 32. How much of the first is fixed?",
    answer:
      "10 ms, or a fifth, if fixed and per-example work run one after the other. Each example then costs 2.5 ms. A timeline confirms it.",
    recall: [
      [
        "busy",
        "Time two batch sizes to screen for a fixed cost, then confirm on a timeline, since CPU and GPU can overlap.",
      ],
      [
        "limit",
        "Count operations and bytes of the largest kernel, compare with both limits, then test one change against a written prediction.",
      ],
    ],
  },
  interconnects: {
    after: "message",
    question:
      "A better network card halves the start-up time and keeps the bandwidth. Which messages benefit?",
    answer:
      "Small ones. Below the half-bandwidth size the start-up time dominates. Messages of many megabytes hardly notice.",
    recall: [
      [
        "wall",
        "Divide the chip's peak by a link's rate to get the operations missed per byte. NVLink costs about 2200 and the network about 20000.",
      ],
      [
        "message",
        "Time is latency plus bytes over bandwidth. Pack small tensors into one buffer.",
      ],
    ],
  },
  collectives: {
    after: "ring",
    question:
      "Five GPUs run the ring on a vector of 100 MB. How much does each send in total?",
    answer:
      "160 MB. There are 8 steps with 20 MB each, which is 2 times 4/5 of the vector.",
    recall: [
      [
        "ring",
        "Each GPU finishes one piece. Over the two passes it sends about twice the vector, whatever the number of GPUs.",
      ],
      [
        "family",
        "An all-reduce is a reduce-scatter followed by an all-gather. You can stop halfway or work in between.",
      ],
    ],
  },
  "data-parallel": {
    after: "tokens",
    question:
      "A newer GPU doubles both its peak and its NVLink rate. How many tokens per GPU do you need now?",
    answer: "As many as before. The limit is the ratio of the two rates.",
    recall: [
      [
        "same",
        "Equal weights plus equal updates stay equal. The averaged gradient is that of the combined batch.",
      ],
      [
        "tokens",
        "The model size cancels. Compute covers the all-reduce when each GPU has more tokens than peak over bandwidth, about 2200 on an H100.",
      ],
    ],
  },
  "tensor-parallel": {
    after: "pair",
    question:
      "Eight GPUs share the MLP. How many hidden features does each compute per token, and how many output numbers does each send into the all-reduce?",
    answer:
      "F / 8 hidden features and all d outputs. The output numbers are incomplete sums, so their count does not shrink with more GPUs.",
    recall: [
      [
        "pair",
        "Cut the first matrix by outputs and the second by inputs. The nonlinearity sees finished features and one all-reduce closes the block.",
      ],
      [
        "reach",
        "Tokens cancel. The limit on GPUs grows with the hidden width and the bandwidth, about 13 for a width of 28672 on NVLink.",
      ],
    ],
  },
  "pipeline-parallel": {
    after: "micro",
    question:
      "You keep four stages and want the bubble below 5% of the time. How many microbatches do you need?",
    answer:
      "At least 58. The idle share is 3 / (M + 3), so M + 3 has to exceed 60.",
    recall: [
      [
        "micro",
        "The line takes M + S - 1 steps. The share of idle slots falls as you add microbatches.",
      ],
      [
        "mix",
        "Pipelining sends one row per token between stages. It is the split that crosses between servers.",
      ],
    ],
  },
  "expert-parallel": {
    after: "mail",
    question:
      "Each token now visits 8 experts instead of 4. Does the condition on the hidden width change?",
    answer:
      "No. Arithmetic and traffic both double, so k cancels. The step takes about twice as long.",
    recall: [
      [
        "mail",
        "Experts stay and tokens travel. One all-to-all takes rows out and a second brings answers home.",
      ],
      [
        "uneven",
        "The busiest GPU sets the time. Uneven routing turns into idle hardware.",
      ],
    ],
  },
  zero: {
    after: "middle",
    question:
      "Two GPUs use stage 1 instead of plain copies. How many bytes per weight does each hold?",
    answer:
      "10. The 16-bit weight and gradient take 4, and half of the other 12 takes 6. The saving is small for few GPUs.",
    recall: [
      [
        "middle",
        "Reduce-scatter, update your piece, all-gather. The traffic equals that of an all-reduce.",
      ],
      [
        "table",
        "Stage 1 stops at 4 bytes per weight and stage 2 at 2. Only stage 3 adds up the memory of all GPUs.",
      ],
    ],
  },
  fsdp: {
    after: "early",
    question:
      "A layer takes 0.6 ms to compute and 0.8 ms to gather. Can earlier requests hide the gathers?",
    answer:
      "No. The link needs 0.8 ms per layer, so it sets the pace. The GPU idles for about 0.2 ms per layer. More tokens per GPU would fix it.",
    recall: [
      [
        "borrow",
        "Hold slices of everything, gather one layer before use, free it after. Gradients return as slices through a reduce-scatter.",
      ],
      [
        "early",
        "The gather of the next layer hides behind the current one when each GPU has more than about 2200 tokens.",
      ],
    ],
  },
  scaling: {
    after: "walk",
    question:
      "Give every key the same extra coordinate. Can the extra term alone change the winning key?",
    answer:
      "No. Each score receives the same added product. The gaps stay fixed before scaling. A new common divisor can change the probabilities, but it still preserves the ranking.",
    recall: [
      [
        "walk",
        "Independent steps add variance. Take the square root to predict the spread of a sum.",
      ],
      [
        "gradient",
        "A nearly one-hot row hardly changes when you nudge a score. Its winning value can still receive a strong gradient.",
      ],
    ],
  },
  "online-softmax": {
    after: "mass",
    question:
      "Two tiles have the same maximum. Can you add their shifted sums directly? Can you add their probabilities directly?",
    answer:
      "Their masses already share a reference, so add the sums. Each tile divided by its own total to get probabilities. You still need the combined denominator.",
    recall: [
      [
        "merge",
        "A common shift preserves softmax ratios. When the maximum rises, put the old mass in the new units.",
      ],
      [
        "values",
        "Carry the weighted sum in those same units. Divide only after the last tile.",
      ],
    ],
  },
  recipe: {
    after: "one",
    question:
      "The fog gets worse and the slow crossing takes 60 minutes instead of 15. Which sign changes?",
    answer:
      "Only the squared one. The mean moves from 8 to 23, while the middle value stays at 5.",
    recall: [
      [
        "three",
        "Name the model, the loss and the optimizer before you debug. The model limits the answers, the loss picks one and the optimizer looks for it.",
      ],
      [
        "modern",
        "Before the first step a classifier with K classes should pay about log K.",
      ],
    ],
  },
  linear: {
    after: "right-angle",
    question:
      "The crossing with 2 wagons is measured again and takes 9 minutes instead of 6. Predict the new line before you compute it. Does only the slope change?",
    answer:
      "Both numbers change. The line becomes 0 plus 4 per wagon. Raising the right end tilts the line, and the misses must still add up to zero.",
    recall: [
      [
        "right-angle",
        "At the best fit the misses have zero dot product with every feature column. Derive the normal equations from that.",
      ],
      [
        "meaning",
        "A weight is the change per unit of one feature with the other features in the model held fixed. A missing feature hands its effect to its neighbours.",
      ],
    ],
  },
  ridge: {
    after: "shrink",
    question:
      "Raise the penalty to 4. What happens to the sum of the two weights, and what happens to their difference?",
    answer:
      "The sum keeps half of its value and the difference keeps about 1 percent. The weights become about 0.51 and 0.49.",
    recall: [
      [
        "shrink",
        "Ridge keeps the share s^2 / (s^2 + penalty) of each direction. Half survives where the penalty equals the squared strength.",
      ],
      [
        "decay",
        "One gradient step on the ridge loss multiplies the weights by a factor below one. That is weight decay.",
      ],
    ],
  },
  lasso: {
    after: "corner",
    question:
      "Least squares now wants (2, 1.5) with the same penalty of 1. Which point does the lasso return?",
    answer:
      "(1, 0.5). Both weights are larger than the penalty, so both survive and each loses 1.",
    recall: [
      [
        "corner",
        "The lasso subtracts the penalty from each weight and stops at zero. Ridge divides and never arrives.",
      ],
      [
        "read",
        "A zero weight says the feature added too little beside the others. It does not say the feature is unrelated.",
      ],
    ],
  },
  logistic: {
    after: "over",
    question:
      "Add an evening with force 12 and a cancellation. Which fit changes its opinion about force 3, the line or the logistic curve?",
    answer:
      "The line. Its slope drops to about half, because it tries to come down to 1 at force 12. The logistic curve already gave that evening a chance near 1, so it hardly moves.",
    recall: [
      [
        "odds",
        "The line predicts log odds. One more unit of a feature multiplies the odds by e to its weight.",
      ],
      [
        "loss",
        "With the log loss the push on the score is the predicted chance minus the answer. Derive it and watch p(1 - p) cancel.",
      ],
    ],
  },
  softmax: {
    after: "three",
    question:
      "Double every feature of the photo. The scores become 4, 2 and -2. Does the ranking change, and do the shares?",
    answer:
      "The ranking stays. The shares sharpen to about 0.88, 0.12 and 0.002, because every gap doubled.",
    recall: [
      [
        "step",
        "The push on each score is its share minus its target. The pushes add up to zero across the classes.",
      ],
      [
        "clip",
        "In CLIP the captions of the batch are the classes. A row of the score matrix is one softmax problem with the diagonal as its answer.",
      ],
    ],
  },
  "discriminative-generative": {
    after: "extra",
    question:
      "Fog becomes half as common on late and on punctual evenings alike. Does tonight's answer of two thirds change?",
    answer:
      "No. Both products in the ratio halve and the factor cancels. Only the ratio between the two kinds of evening matters.",
    recall: [
      [
        "fog",
        "A discriminative model learns the target given the input. A generative one learns how each class produces inputs, then applies Bayes' rule.",
      ],
      [
        "race",
        "A strong assumption helps while data are scarce and sets a floor on the error when it is wrong.",
      ],
    ],
  },
  "naive-bayes": {
    after: "zero",
    question:
      "The same message arrives without the word late. Predict the side it lands on. The absence of a word counts too.",
    answer:
      "Question, with a chance of 0.6. The missing word now speaks 3 to 1 against a complaint, so the odds fall from 6 to 1 down to 2 to 3.",
    recall: [
      [
        "zero",
        "Pretend one message with the word and one without it in each class. Then no single missing count can decide.",
      ],
      [
        "twice",
        "Correlated words are counted as separate evidence. The probabilities move towards zero and one, and the decision can change.",
      ],
    ],
  },
  gda: {
    after: "linear",
    question:
      "Both spreads double to 2. Does the border at 4 move, and how sure is the model about a wingspan of 5?",
    answer:
      "The border stays at 4. The slope falls to a quarter, so the chance of a gull at 5 drops from 0.88 to 0.62.",
    recall: [
      [
        "bells",
        "Compare the class curves after scaling each by how common the class is. The border is where they cross.",
      ],
      [
        "linear",
        "Equal spreads cancel the squares and leave a linear score. Unequal spreads bend the border.",
      ],
    ],
  },
  "cross-entropy": {
    after: "likelihood",
    question:
      "The counts (6, 1, 3) become (12, 2, 6). What happens to the fitted theta and to the divergence from the observed frequencies?",
    answer:
      "Neither changes. The frequencies are the same, so theta stays 0.65 and the divergence stays 0.33 nats. Only the summed log likelihood doubles.",
    recall: [
      [
        "decomposition",
        "The expected log loss is the entropy of the truth plus the KL divergence of the forecast. Only the second part can be removed.",
      ],
      [
        "likelihood",
        "Maximum likelihood on discrete data finds the member of the family closest in KL divergence to the observed frequencies.",
      ],
    ],
  },
  svm: {
    after: "channel",
    question:
      "Move the positive point at (3, 3) to (2, 2). What happens to the margin, and which points determine it?",
    answer:
      "The margin halves to about 0.71. The shortest segment between the classes now joins (1, 1) and (2, 2).",
    recall: [
      [
        "margin",
        "The maximum margin is half the distance between the class hulls. At unit minimum signed score it equals the reciprocal weight norm.",
      ],
      [
        "soft",
        "The hinge charges max(0, 1 - y s) and is exactly zero for safe examples. C caps each support coefficient.",
      ],
    ],
  },
  kernels: {
    after: "shortcut",
    question:
      "Double x in the worked example. What happens to the kernel value of 25?",
    answer:
      "It becomes 100. The dot product doubles to 10 and the kernel squares it.",
    recall: [
      [
        "shortcut",
        "A kernel returns the dot product of features you never build. Verify it for the square of a dot product.",
      ],
      [
        "bill",
        "The table has one entry per pair of examples. Kernels trade the number of features for the number of examples.",
      ],
    ],
  },
  "kernel-regression": {
    after: "ask",
    question:
      "You ask for the time to the mooring at 2 kilometres, which was measured at 20 minutes. Does the method return 20 at width 1?",
    answer:
      "Almost, but not exactly. It gives about 19.6. The neighbours at 10 and 60 minutes still have weight, and here their pulls nearly cancel.",
    recall: [
      [
        "why",
        "At each query, minimise a weighted squared miss over one constant. The weighted mean and its normaliser follow.",
      ],
      [
        "attention",
        "Query, keys and values are the question, the stored inputs and the stored targets. Attention learns the space in which distance is measured.",
      ],
    ],
  },
  "nearest-neighbours": {
    after: "vote",
    question:
      "Ask five neighbours in the picture. Does tern or gull win, and by how much?",
    answer:
      "Tern, four to one. Only the closest example is a gull among the first five.",
    recall: [
      [
        "twice",
        "With unlimited data one neighbour errs with probability 2p(1 - p), which is at most twice the best possible error p.",
      ],
      [
        "distance",
        "The method has no training, so the distance makes every decision. Units and embeddings decide who is close.",
      ],
    ],
  },
  "metric-learning": {
    after: "stretch",
    question:
      "Suppose the crane photo sat at (1, 1.2) instead of (1, 2). Its shape is closer to the ferry's. Must brightness be squeezed more or less to rank the ferry first?",
    answer:
      "More. The tie moves from 0.61 down to about 0.23. When the useful feature separates less, the useless one must be silenced more.",
    recall: [
      [
        "stretch",
        "Pull matches together and push strangers beyond a margin. The pull alone collapses everything to one point.",
      ],
      [
        "today",
        "For rows of length one the squared distance is 2 - 2 times the dot product. A softmax over the batch replaces the single stranger.",
      ],
    ],
  },
  "k-means": {
    after: "down",
    question:
      "The last point moves from 14 to 32. Starting from the centres at 1 and 11, where do they end up?",
    answer:
      "At 4.4 and 32. The distant point keeps a centre for itself and the other five share one, because its squared distance dominates the cost.",
    recall: [
      [
        "down",
        "Choosing the closest centre and moving to the mean each lower the same cost. It must stop, though perhaps at a poor place.",
      ],
      [
        "codebook",
        "Read the centres as a codebook. Each vector is stored as one id, and the cost is the decoding error.",
      ],
    ],
  },
  em: {
    after: "shares",
    question:
      "A fifth observation at 3.5 joins, exactly in the middle. What responsibility does it get, and which way do the two means move?",
    answer:
      "One half for each component. It pulls both means towards the middle, to about 2.41 and 4.59.",
    recall: [
      [
        "shares",
        "First compute each point's shares under the current model. Then refit the model with every point weighted by its shares.",
      ],
      [
        "floor",
        "The shares lift a lower bound until it touches the likelihood. The refit climbs the bound, so the likelihood cannot fall.",
      ],
    ],
  },
  pca: {
    after: "shadow",
    question:
      "The second coordinate is recorded in units half as large, so all its numbers double. Does the best direction stay on the diagonal?",
    answer:
      "No. It turns towards the second axis, to about (0.40, 0.92). More variance now sits in that coordinate, although nothing about the data changed.",
    recall: [
      [
        "same",
        "Kept variance plus squared error is constant. The direction with the longest projections has the smallest residuals.",
      ],
      [
        "lora",
        "A product of two thin matrices has low rank. PCA computes it from a table, LoRA trains it.",
      ],
    ],
  },
  trees: {
    after: "question",
    question:
      "The crossing at force 3 turns out to have been 9 minutes late instead of 1. Where is the best first cut now, and what do the two sides predict?",
    answer: "After force 2. The sides predict 2.5 and 9.75 minutes.",
    recall: [
      [
        "question",
        "Try every feature and every cut, and keep the one that removes the most squared error. Each leaf predicts its average.",
      ],
      [
        "shape",
        "A tree is a staircase. It ignores units and never extrapolates a trend.",
      ],
    ],
  },
  boosting: {
    after: "second",
    question:
      "Add only half of the second stump's answer. Does the squared error of 4 fall by half as much as before?",
    answer:
      "No. It falls to 3.1, which is 0.9 of the possible 1.2. The error is a bowl along the step, so the first half of the way brings three quarters of the gain.",
    recall: [
      [
        "slope",
        "The next tree is fitted to the negative slope of the loss at the current predictions. For squared error that is the miss.",
      ],
      [
        "patience",
        "For squared error, training error never rises with a step of at most one. Watch held-out error, take small steps and stop at its lowest point.",
      ],
    ],
  },
  generalisation: {
    after: "choose",
    question:
      "You try only ten guessing models on the same 100 questions. How high do you expect the best score to be?",
    answer:
      "About 58 percent. Trying ten times fewer models saves only four or five points, because the luck of the best grows slowly with the number of tries.",
    recall: [
      [
        "noise",
        "The held-out average is honest only if the model was fixed before the examples were seen. Its error falls with the square root of their number.",
      ],
      [
        "choose",
        "Choosing by a score is a mild form of training on it. Fit, choose and report on three separate piles.",
      ],
    ],
  },
  "bias-variance-tradeoff": {
    after: "split",
    question:
      "Every training set now has 60 observations instead of 15, and you still fit a straight line. Which part of the error shrinks, and does the line become a good choice?",
    answer:
      "The variance falls to about a quarter. The squared bias stays near 0.18, so the line remains a poor choice. The extra data pay off only for a curve that can bend.",
    recall: [
      [
        "split",
        "Error is noise plus squared bias plus variance. Add and subtract the average prediction and the cross terms vanish.",
      ],
      [
        "which",
        "High training error points to bias. A large gap points to variance. Averaging independent models lowers variance alone.",
      ],
    ],
  },
  "double-descent": {
    after: "why",
    question:
      "You collect 80 examples instead of 40 and keep 80 features. Is your model now in the good region or at the wall?",
    answer:
      "At the wall. The peak sits where features and examples are equal in number, so the new data moved it onto your model.",
    recall: [
      [
        "peak",
        "The error peaks where the model can only just fit all examples, and may fall again beyond.",
      ],
      [
        "why",
        "Past the peak many weights fit perfectly. The smallest ones give a calmer curve as features are added.",
      ],
    ],
  },
  tokens: {
    after: "pieces",
    question:
      'Add the word "ferry" itself to the piece list. What happens to the row count of the sentence, and what happens to the word "ferries"?',
    answer:
      'The sentence drops to five rows. A longest match cut of "ferries" still starts with "ferr", because "ferry" does not match its fifth letter. The two words now share no piece.',
    recall: [
      [
        "rows",
        "Attention pays for pairs of rows. Choose the unit with that square in mind.",
      ],
      [
        "patches",
        "A patch gathers pixels that touch in the image. Check its contents, since a plain reshape gives strips of the same shape.",
      ],
    ],
  },
  embeddings: {
    after: "product",
    question:
      'Two sentences in a batch both contain "ferry", and their gradients at that position are [1,0] and [-1,0]. Assume the row receives only lookup gradients. How far does the row for "ferry" move under plain gradient descent?',
    answer:
      "It stays put. The row adds the gradients from every position that used it, and these two cancel. Two sentences can disagree about a token without leaving a trace in its row.",
    recall: [
      [
        "lookup",
        "An id picks a row. The row is the same wherever the token appears.",
      ],
      [
        "product",
        "Only rows that appear in the batch get a gradient from the lookup, summed over their positions.",
      ],
    ],
  },
  attention: {
    after: "row",
    question:
      'Add a fourth token with the same key as "ferry" but the value (0, 0). Does the output keep leaning towards the first coordinate?',
    answer:
      'It still leans that way, but it shrinks. The new key takes the same large share as "ferry" and adds nothing to the blend. The output falls to about (1.65, 0.64).',
    recall: [
      ["row", "The winning weight depends on the sum of all rival exponentials. A first-place key can still receive almost no weight."],
      [
        "kernel",
        "Equal key norms make a unit-bandwidth Gaussian smoother identical to unscaled dot-product attention.",
      ],
    ],
  },
  heads: {
    after: "corner",
    question:
      "The two tokens hold (3, 1) and (5, 1) instead, and you want (3, 1). How many heads do you need?",
    answer:
      "One head can approach (3, 1) arbitrarily closely. Exact recovery requires giving the second token zero weight, for example by masking it.",
    recall: [
      [
        "corner",
        "One head moves every feature with the same weights. Another head adds another row of weights.",
      ],
      [
        "split",
        "At fixed width, splitting into heads preserves the projection weight count. If the attention weights are materialised, storage grows in proportion to the number of heads.",
      ],
    ],
  },
  masks: {
    after: "zero",
    question:
      "Two visible tokens tie at score zero, and the hidden token has score minus five. How much do the visible weights change if you zero the hidden weight afterwards and forget to renormalise?",
    answer:
      "Hardly at all. The hidden token took about 0.3 percent of the vote, so the visible weights are 0.498 each. The bug hides when the hidden score is low and shows when it is high.",
    recall: [
      [
        "zero",
        "Remove a token from the numerator and the denominator together by masking its score.",
      ],
      [
        "opposite",
        "Check which meaning True has. Then change a future token and confirm that earlier outputs stay fixed.",
      ],
    ],
  },
  positions: {
    after: "stamp",
    question:
      'Give every position the same row of numbers. Does "dog" now differ between the two sentences?',
    answer:
      "No. Each token gains the same shift wherever it stands, so the two sentences still offer the same set of rows. The rows must differ between positions.",
    recall: [
      [
        "shuffle",
        "Without positions or a mask, shuffled inputs give the same outputs in shuffled order.",
      ],
      [
        "waves",
        "For wave rows, the dot product depends on the distance between two positions.",
      ],
    ],
  },
  "transformer-mlp": {
    after: "bend",
    question:
      "Shift the second unit so that it subtracts 1.5 in place of 1. What does the network return when both flags are on?",
    answer:
      "It returns 1. The second unit outputs 0.5, and twice that is 1, taken from a first unit of 2. The place where a unit wakes up matters as much as its outgoing weight.",
    recall: [
      [
        "alone",
        "Attention mixes tokens. The MLP mixes features inside one token.",
      ],
      [
        "budget",
        "At four times the model width, the MLP holds two thirds of the projection matrix weights. For dense attention over all token pairs, attention exceeds the MLP's matrix multiplication count when the sequence is longer than twice the model width.",
      ],
    ],
  },
  block: {
    after: "trace",
    question:
      "Attention returns zeros for this token. What does the MLP receive in the pre-LN block?",
    answer:
      "The same normalised copy that attention received, (1, -1, 1, -1). The stream did not change, so its norm did not change either.",
    recall: [
      [
        "wires",
        "Keep the stream free of norms. Normalise the copy that enters each part.",
      ],
      [
        "count",
        "A standard block holds about twelve times the width squared in weights.",
      ],
    ],
  },
  vit: {
    after: "reader",
    question:
      "A picture holds two gulls and one patch of sky. The class token gives each gull a score of 2 and the sky 0. How much weight does one gull get?",
    answer:
      "About 47 percent. The two gulls share the vote, so each gets less than the lone gull did. Together they take about 94 percent.",
    recall: [
      [
        "reader",
        "The class token is a learned query that travels with the patches and carries the answer out.",
      ],
      [
        "resize",
        "A new image size breaks only the position table. Interpolate its grid.",
      ],
    ],
  },
  bert: {
    after: "corrupt",
    question:
      "Suppose you turned all chosen tokens into the mask token and left none unchanged. What could the model conclude about a word it can see?",
    answer:
      "A visible token is unchanged and has no direct prediction loss. Its row can still affect predictions at masked positions through attention.",
    recall: [
      [
        "blank",
        "Reading both sides needs a hidden answer. Hide the word when you cannot hide the future.",
      ],
      ["loss", "Average the loss over the chosen positions only."],
    ],
  },
  gpt: {
    after: "score",
    question:
      "The model gives one word in a thousand probability zero. What does that do to the average loss, however good the other 999 guesses are?",
    answer:
      "The loss becomes infinite, because the logarithm of zero is minus infinity. A softmax never reaches exactly zero, but a confident mistake still costs a lot.",
    recall: [
      [
        "shift",
        "One causal pass grades every prefix. Move the targets by one place.",
      ],
      [
        "size",
        "Compare the initial loss with the logarithm of the vocabulary size when scores are nearly uniform. A much lower value can indicate target leakage.",
      ],
    ],
  },
  tokenisers: {
    after: "stages",
    question:
      'Raise the probability of "ferri" from 0.001 to 0.05. Which cut wins now?',
    answer:
      'The cut "ferri + es" wins, with probability 0.0025 against 0.002. The search compares whole cuts, so one better piece can change all the boundaries.',
    recall: [
      [
        "there",
        "Escaping spaces preserves normalised spacing when the vocabulary can encode the input.",
      ],
      [
        "blame",
        "The model sees pieces and not letters. Print the pieces first when one input goes wrong.",
      ],
    ],
  },
  bpe: {
    after: "merge",
    question:
      'Add ten copies of the word "west" to the corpus. Which pair wins the first merge now?',
    answer:
      'The pair w, e, with 18. It occurs in all ten copies of "west", twice in "lowest" and six times in "newer". The pair e, r still has 9.',
    recall: [
      [
        "merge",
        "Count neighbouring pairs, glue the most frequent and count again.",
      ],
      [
        "replay",
        "Cut new text by replaying the merges in their learned order.",
      ],
    ],
  },
  decoding: {
    after: "tree",
    question:
      "Change the continuations after A to 0.7 and 0.3. Does greedy decoding still miss the best sequence?",
    answer:
      "No. The path through A now reaches 0.42 and beats 0.36.",
    recall: [
      [
        "loop",
        "The model gives a distribution. A separate rule turns it into text.",
      ],
      [
        "tree",
        "Sequence probability is a product, so the best first token need not start the best sequence.",
      ],
    ],
  },
  "decoder-sampling": {
    after: "cut",
    question:
      "Lower top-p from 0.8 to 0.75. How many tokens stay, and which other rule gives the same row?",
    answer:
      "Two. A and B hold exactly 0.75, which is enough. The row matches top 2 here, though the two rules would part ways on another step.",
    recall: [
      [
        "shape",
        "Temperature raises every probability ratio to the power one over T. The order stays.",
      ],
      [
        "cut",
        "Top-k fixes the count. Top-p fixes the share and lets the count follow the model's confidence.",
      ],
    ],
  },
  rope: {
    after: "turn",
    question:
      "The query and key start in the same direction and stand 90 degrees worth of positions apart, which is three steps here. What do they score?",
    answer:
      "Zero. They are at right angles. At six steps the score is minus one, and at twelve steps the pair is back where it started. One pair alone cannot tell twelve from zero, which is why a head uses many speeds.",
    recall: [
      [
        "turn",
        "Position turns the arrow. A shared turn cancels, so the offset is all that remains.",
      ],
      [
        "hold",
        "Rotate queries and keys and leave values alone. Shift every position and the weights must not move.",
      ],
    ],
  },
  rmsnorm: {
    after: "half",
    question: "Flip every sign in the first row. What does each method return?",
    answer:
      "RMSNorm returns the old answer with flipped signs. Layer norm does the same, since both the mean and the differences from it change sign. Neither method can hide a flip.",
    recall: [
      ["half", "Divide by the root mean square without subtracting the mean."],
      ["why", "With the same stabilizer and affine parameters, the norms agree on nonzero mean-zero rows."],
    ],
  },
  swiglu: {
    after: "gate",
    question:
      "Double the token row x. Does a unit with a large positive gate input double its output?",
    answer:
      "It roughly quadruples. The gate and the content both double, and the unit multiplies them. A plain ReLU unit would double.",
    recall: [
      [
        "gate",
        "One matrix proposes content and another opens the gate. Multiply them unit by unit.",
      ],
      [
        "budget",
        "Two thirds of the usual hidden width pays for the third matrix.",
      ],
    ],
  },
  mqa: {
    after: "share",
    question:
      "The context doubles to 16384 tokens. How large are the two caches, and has the ratio between them changed?",
    answer:
      "They double to 8 GiB and 256 MiB. The ratio stays at 32, the number of heads. Sharing divides the cache by a constant and leaves its growth with length alone.",
    recall: [
      [
        "wait",
        "Writing one token needs little arithmetic and a lot of reading.",
      ],
      [
        "share",
        "Heads keep their own questions and read one common table of keys and values.",
      ],
    ],
  },
  gqa: {
    after: "convert",
    question:
      "Two heads in a group have learned nearly identical keys. How much does averaging them hurt?",
    answer:
      "The mean is close to both keys, so the scaled dot-product scores change little for bounded queries. Task quality also depends on the values and downstream layers.",
    recall: [
      [
        "between",
        "The number of key and value heads sets the cache. One is multi-query and all is standard attention.",
      ],
      [
        "use",
        "Repeat each group in place. The order 0, 0, 1, 1 is right and 0, 1, 0, 1 loads without an error.",
      ],
    ],
  },
  mla: {
    after: "latent",
    question:
      "You double the number of heads to 256 and keep their width and the summary size. What happens to each cache?",
    answer:
      "The multi-head cache doubles. The latent, grouped and multi-query caches stay the same, since none of them depends on the number of query heads.",
    recall: [
      [
        "latent",
        "Cache one short summary per token and let each head rebuild what it needs.",
      ],
      [
        "absorb",
        "Move the rebuild onto the query. A rotation per position blocks that, so position gets its own small key.",
      ],
    ],
  },
  "sliding-window": {
    after: "reach",
    question:
      "Keep three layers and widen the window from three to four. How many tokens can influence token 7?",
    answer:
      "All eight. Three layers now cover ten places, and only eight tokens exist. The window grew by one and the reach by three, once per layer.",
    recall: [
      [
        "reach",
        "Each layer extends the reach by the window minus one. Reach is a possibility and not a promise.",
      ],
      [
        "ring",
        "Tokens outside the window can be overwritten, so the cache stops growing.",
      ],
    ],
  },
  "sparse-attention": {
    after: "two",
    question: "Which token passes the message from token 6 to token 15?",
    answer:
      "Token 7. It is eight places before 15, so a long link reaches it, and one place after 6. Look for the first token at or after the source whose distance to the reader is a multiple of four.",
    recall: [
      [
        "two",
        "Local links and strided links together connect every pair in two layers.",
      ],
      [
        "kinds",
        "A skipped pair saves time only if the hardware never computes or gathers it.",
      ],
    ],
  },
  "linear-attention": {
    after: "hand",
    question:
      "A second query with features (2, 1) arrives after the third key. Which numbers do you need, and what is the answer?",
    answer:
      "S and Z are enough. The answer is (2 x 3 + 1 x 12) / (2 x 2 + 1 x 3), which is 18 / 7 or about 2.57. No key is read again.",
    recall: [
      [
        "order",
        "If the weight splits into a query part and a key part, add up the key part once.",
      ],
      [
        "price",
        "The fixed store costs sharpness and capacity. Without a mask the weights have rank at most the feature count, and a causal store separates at most that many keys.",
      ],
    ],
  },
  "state-space-models": {
    after: "select",
    question:
      "Three tokens with inputs 4, 9 and 2 set their gates to 1, 0 and 0.5. What is the final state?",
    answer:
      "Three. The first token sets the state to 4. The second is ignored, however large its input. The third moves the state halfway from 4 to 2.",
    recall: [
      [
        "tank",
        "The share kept per step sets how long an input lasts. A fixed share gives a convolution.",
      ],
      [
        "select",
        "Two linear steps merge into one, so a scan can run them in parallel even when each token sets its own share.",
      ],
    ],
  },
  hybrids: {
    after: "mix",
    question:
      "You double the context and also halve the number of attention layers. What happens to the cache?",
    answer:
      "It stays the same. The cache is proportional to the product of attention layers and tokens.",
    recall: [
      [
        "mix",
        "The cache scales with the number of attention layers, so one in eight layers keeps an eighth of it.",
      ],
      [
        "why",
        "Attention layers fetch exact earlier tokens. State space layers carry order and a running summary.",
      ],
    ],
  },
  moe: {
    after: "route",
    question:
      "Raise the fourth score from -1 to 0.5. Does the output change? What if you raise it to 1.5?",
    answer:
      "At 0.5 nothing changes, because the top two are still 2 and 1. At 1.5 the fourth expert replaces the second, and the output jumps. Routing has steps that a softmax over all experts would not have.",
    recall: [
      [
        "route",
        "Score the experts, keep the best few and blend their answers.",
      ],
      [
        "bill",
        "Memory follows the stored weights. Arithmetic follows the used weights.",
      ],
    ],
  },
  "pretraining-data": {
    after: "copies",
    question:
      "Two pages have an overlap of 0.6. You hash them with one random function and get the same minimum. Does that prove they are copies?",
    answer:
      "No. One hash agrees with probability 0.6 for this pair, and unrelated pages agree sometimes too. That is why the rule asks for eight agreements in one group.",
    recall: [
      [
        "copies",
        "The smallest hash agrees with probability equal to the overlap. Groups of hashes turn that line into a step.",
      ],
      [
        "taste",
        "Removing copies and judging quality are separate jobs. Global removal kept fewer tokens and worse ones.",
      ],
    ],
  },
  "kaplan-scaling": {
    after: "ten",
    question:
      "You double the parameters four times in a row. The first doubling lowers the loss by about 5 percent. What does the fourth do under the power law?",
    answer:
      "About 5 percent again, of whatever loss is left. Equal factors in size give equal factors in loss.",
    recall: [
      [
        "line",
        "A line on two log axes means equal factors in give equal factors out.",
      ],
      [
        "split",
        "The law holds for the measured range and one recipe. It says nothing about when a skill appears.",
      ],
    ],
  },
  chinchilla: {
    after: "valley",
    question:
      "At the best point of the valley someone gives you a corpus that is twice as informative per token. Which way should the size move for the same compute?",
    answer:
      "Up. The data penalty shrinks, so the size penalty now dominates and budget should move from tokens to weights.",
    recall: [
      [
        "valley",
        "At fixed compute the loss is a valley. At its bottom both weighted penalties are equal.",
      ],
      [
        "why",
        "Short runs read from a longer schedule look too weak. Later work also blames parameter counting, warmup and tuning.",
      ],
    ],
  },
  "scaling-after-chinchilla": {
    after: "bill",
    question:
      "You expect to serve 1 trillion tokens. Which of the two models in the figure uses less compute in total?",
    answer:
      "The 30B model. The lines cross near 2.5 trillion tokens, so the cheaper training still wins before that point.",
    recall: [
      [
        "bill",
        "Training is paid once and serving is paid per token, so heavy use favours a smaller model trained for longer.",
      ],
      [
        "wall",
        "Four passes over a corpus are worth nearly four corpora. Later passes fade.",
      ],
    ],
  },
  emergence: {
    after: "grade",
    question:
      "You keep the model fixed and halve the length of every answer. What happens to the exact-match score?",
    answer:
      "It rises. With p per token, the score goes from p to the power L to p to the power L over 2, which is its square root.",
    recall: [
      [
        "grade",
        "An all-or-nothing score multiplies relative gains by the answer length.",
      ],
      [
        "fair",
        "Ask for a softer grade and more questions before you call a jump a new ability.",
      ],
    ],
  },
  "training-compute": {
    after: "two",
    question:
      "A lab says it used 1000 GPU days and your count from weights and tokens needs 1.4 times the peak of those chips. What do you conclude?",
    answer:
      "One of the inputs is wrong. No run exceeds the peak, so look for more chips, a longer run, fewer tokens or a mixture of experts.",
    recall: [
      [
        "two",
        "Count from the model and count from the hardware. Their ratio is the share of peak speed that was achieved.",
      ],
      [
        "time",
        "A dot on the timeline needs a method and an error beside it, and it covers the final run only.",
      ],
    ],
  },
  "flops-dollar": {
    after: "race",
    question:
      "Compute grows 4 times a year and work per dollar doubles every year. How fast does spending grow?",
    answer:
      "Two times a year. Divide the growth of compute by the growth of work per dollar.",
    recall: [
      [
        "race",
        "Spending growth is compute growth divided by the growth of work per dollar.",
      ],
      [
        "which",
        "Ask whether a cost means rental, amortised hardware and energy, or development.",
      ],
    ],
  },
  power: {
    after: "factors",
    question:
      "A run takes twice as long on the same chips because the data loader is slow. The chips draw 60 percent of their usual power while waiting. Does the energy go up or down?",
    answer:
      "Up. The same work needs the same busy time, and the waiting time now adds energy without adding work.",
    recall: [
      [
        "factors",
        "Energy is chips times hours times watts times building overhead. It is also operations times joules per operation.",
      ],
      [
        "limits",
        "Energy decides the bill. Power decides whether the site can run at all.",
      ],
    ],
  },
  "algorithmic-progress": {
    after: "shift",
    question:
      "Two recipes give parallel lines on log axes, three months of progress apart at an 8 month halving time. What is the ratio of compute at equal loss?",
    answer: "About 1.3, which is 2 to the power 3/8.",
    recall: [
      [
        "shift",
        "A better recipe acts like more compute and moves the whole curve to the left.",
      ],
      [
        "doubt",
        "The rate depends on the score you hold fixed, and its interval runs from 5 to 14 months.",
      ],
    ],
  },
  "compute-milestones": {
    after: "clean",
    question:
      "Two models from different labs differ by 10 times in compute and by 8 points on a test. What does this say about the value of 10 times more compute?",
    answer:
      "Little. Data, recipe and testing conditions may differ too. Compare sizes within one family first.",
    recall: [
      [
        "parts",
        "A compute ratio is a product of chips, time and achieved speed. Logs give each its share.",
      ],
      [
        "clean",
        "Credit compute only where the data, the recipe and the test stayed the same.",
      ],
    ],
  },
  sft: {
    after: "mask",
    question:
      "You remove the stop token from the graded positions. Training loss goes down. What do users notice?",
    answer:
      "Replies that do not end. The model was never graded on when to stop, so it keeps writing.",
    recall: [
      [
        "mask",
        "SFT is the next token loss with a mask that is one on the assistant's tokens and on the stop token.",
      ],
      [
        "little",
        "SFT copies the mix of answers in the data. It cannot say that one answer is worse than another.",
      ],
    ],
  },
  "reward-models": {
    after: "gap",
    question:
      "The model gives A a score of 3 and B a score of 2 on one prompt, and C a score of 5 on another prompt. Is C the best answer?",
    answer:
      "You cannot tell. Judges only compared answers to the same prompt, so scores across prompts share no fixed zero.",
    recall: [
      [
        "gap",
        "The probability of a win is the sigmoid of the score gap. Only gaps have meaning.",
      ],
      [
        "trust",
        "A reward model learns what separated winners from losers, and length is often part of it.",
      ],
    ],
  },
  "policy-gradients": {
    after: "baseline",
    question:
      "All four samples in a batch get reward 1 and the baseline is the batch average. What does this batch teach the model?",
    answer:
      "Nothing. Every advantage is zero. The prompt was too easy, or the reward cannot tell the answers apart.",
    recall: [
      [
        "three",
        "The push on each score is reward times what happened minus what was expected.",
      ],
      [
        "baseline",
        "A baseline that ignores the sampled answer keeps the average push and shrinks its spread.",
      ],
    ],
  },
  ppo: {
    after: "ratio",
    question:
      "A good response had probability 0.5 when it was drawn and has 0.7 now. Does another pass over the batch raise it further?",
    answer:
      "No. The ratio is 1.4, past the edge at 1.2, so its gradient is zero until new samples arrive.",
    recall: [
      [
        "ratio",
        "The ratio compares now with when the sample was drawn. Outside the band a good move earns no more credit.",
      ],
      [
        "use",
        "The clip matters when you take several steps per batch. With one step PPO is a plain policy gradient.",
      ],
    ],
  },
  rlhf: {
    after: "leash",
    question:
      "The reference gives an answer probability zero and the reward model scores it 100. How often does the best policy give it?",
    answer:
      "Never. The best policy multiplies the reference by a finite factor, so zero stays zero.",
    recall: [
      [
        "hack",
        "The learned score keeps rising after the true quality has peaked.",
      ],
      [
        "leash",
        "The best policy is the reference times the exponential of the score over the price, normalised.",
      ],
    ],
  },
  dpo: {
    after: "backwards",
    question:
      "Two policies raise the same winner by the same factor over the same reference. One also raises the loser by that factor. Which has the lower DPO loss?",
    answer:
      "The one that left the loser alone. If both rise equally the gap is zero and the loss stays at log 2.",
    recall: [
      [
        "backwards",
        "The price times the log ratio of policy to reference is a reward, up to a shift that cancels within a prompt.",
      ],
      [
        "down",
        "The loss fixes only a difference, so the preferred answer can become less likely while the loss falls.",
      ],
    ],
  },
  constitutional: {
    after: "soft",
    question:
      "The judge says 0.95 for A after reasoning. The clamp turns it into 0.6. Which gap does the preference model learn for this pair?",
    answer:
      "About 0.41, the log of 0.6 over 0.4. Without the clamp it would be 2.94.",
    recall: [
      [
        "soft",
        "A label q asks for a score gap of log q over 1 minus q, so a certain judge asks for an unlimited gap.",
      ],
      [
        "whose",
        "Written rules make the intent readable. The judge still decides what each rule means.",
      ],
    ],
  },
  "chain-of-thought": {
    after: "tape",
    question:
      "You allow the model to write 50 tokens, but they must all be dots. How many layers can act in a row, and does the score rise?",
    answer:
      "Still 32. A dot fixed in advance carries nothing from the top layer back to the bottom, and attention only passes information from one layer to the next. In the original test the score did not rise either.",
    recall: [
      [
        "tape",
        "Written tokens are memory. Each one gives the calculation another pass through all layers.",
      ],
      [
        "trust",
        "Working makes good answers likely and can be checked. It is no record of what decided the answer.",
      ],
    ],
  },
  "self-consistency": {
    after: "vote",
    question:
      "A question has a right answer at 35 percent and wrong answers at 33 and 32 percent. Will ten votes settle it?",
    answer:
      "Hardly. The right answer leads by two points, so you need on the order of 1 over 0.02 squared, about 2500 samples.",
    recall: [
      [
        "vote",
        "A vote converges to the model's most common answer, which is right only if mistakes scatter.",
      ],
      [
        "share",
        "The share of votes tells you how far to trust the winner. A rare right answer still loses.",
      ],
    ],
  },
  verifiers: {
    after: "trap",
    question:
      "You halve the rate at which wrong solutions fool the judge. Should you now draw more or fewer samples?",
    answer:
      "More. Traps appear later, so the best number of samples moves to the right.",
    recall: [
      [
        "spot",
        "A verifier needs the right answer to appear once. A vote needs it to be the most common.",
      ],
      [
        "trap",
        "Taking the highest score among many samples also searches for solutions that fool the judge.",
      ],
    ],
  },
  "process-rewards": {
    after: "lines",
    question:
      "Two solutions have the same product of step scores. One has 4 steps and the other 12. Which has better single steps?",
    answer:
      "The one with 12. To reach the same product over more steps, each step must score higher on average.",
    recall: [
      [
        "lines",
        "A process reward scores each step. The product estimates the chance that all of them are right.",
      ],
      [
        "labels",
        "Automatic step labels count how often a model still reaches the answer, which is close to correctness and depends on the model.",
      ],
    ],
  },
  search: {
    after: "tree",
    question:
      "You double the tries per step from 10 to 20 and keep the perfect judge. Good steps still come one time in five. What limits the success now?",
    answer:
      "Almost nothing. Each level finds a good step with probability 0.99, so three levels succeed 97 percent of the time. With a real judge its errors are the limit.",
    recall: [
      [
        "tree",
        "Judging partial solutions turns several hard things at once into one hard thing at a time.",
      ],
      [
        "limits",
        "The gain comes from the judge. With a weak one, sampling full solutions is the better use of compute.",
      ],
    ],
  },
  rlvr: {
    after: "mixed",
    question:
      "A model solves a problem 99 percent of the time. How useful is this problem compared with one it solves 1 percent of the time?",
    answer:
      "Equally useful by this measure. The chance of a mixed group is the same for a success rate and its mirror image.",
    recall: [
      [
        "mixed",
        "Only groups with both right and wrong answers teach. That needs a success rate away from zero and one.",
      ],
      [
        "holes",
        "A checker is exact about what it checks. Parse answers with care and look for ways around the tests.",
      ],
    ],
  },
  grpo: {
    after: "group",
    question:
      "A group of four has rewards 1, 1, 1 and 0. The wrong answer has 200 tokens and the right ones 50. Which single tokens get the strongest push?",
    answer:
      "The tokens of the right answers. Theirs is 0.58 over 50, about 0.012, against 1.73 over 200, about 0.009, for the wrong one.",
    recall: [
      [
        "group",
        "The advantage is the reward minus the group mean, over the group spread. Equal rewards teach nothing.",
      ],
      [
        "honest",
        "Using the own sample in the mean only shortens the step by (G - 1) / G. Dividing by the spread changes how problems are weighted.",
      ],
    ],
  },
  "test-time-compute": {
    after: "where",
    question:
      "On a new test the average jumps from 0.30 to 0.60 between 1 and 4 samples and then stays flat to 256. What does the test contain?",
    answer:
      "Two groups. Some questions have a high success rate and are solved quickly. The rest have a success rate near zero.",
    recall: [
      [
        "where",
        "Coverage saturates fast for each question. The slow average reflects a wide mix of difficulties.",
      ],
      [
        "trade",
        "Extra thinking makes a skill reliable. It cannot supply a skill the model lacks, and you pay for it on every request.",
      ],
    ],
  },
  "o1-generation": {
    after: "known",
    question:
      "A new closed model reports 90 percent on a maths exam. The post does not say how many samples it used. Which row of the table could you compare it with?",
    answer:
      "None safely. The same o1 model spans 74 to 93 percent depending on samples and selection.",
    recall: [
      [
        "known",
        "The table's first step compares two models with undisclosed differences. Voting and a learned scorer then added accuracy to o1.",
      ],
      [
        "price",
        "A score needs its sample count, thinking budget, date and source. In the o3 preview, halving the error took about 170 times the tokens.",
      ],
    ],
  },
  "r1-generation": {
    after: "grow",
    question:
      "You train like R1-Zero but reward only the format and not the answer. What will the model learn?",
    answer:
      "To put any text between the tags. Accuracy has no reason to change, because the reward cannot see it.",
    recall: [
      [
        "grow",
        "R1-Zero's answers grew long and reflective under outcome rewards, though the length limit also doubled during training.",
      ],
      [
        "spread",
        "Open weights let others distil and test the claims. The training data and training code were not released.",
      ],
    ],
  },
  "reasoning-after-r1": {
    after: "compare",
    question:
      "Model A reports 70 percent with one attempt. Model B reports 78 percent as the best of eight attempts. What do you ask for before you choose?",
    answer:
      "B's score with one attempt, or A's with eight chosen in the same way. Without that the numbers answer different questions.",
    recall: [
      [
        "dial",
        "Later models make thinking length a setting, by modes, budgets used in training or truncation of the reasoning.",
      ],
      [
        "compare",
        "A score needs a date, an effort setting, the attempts, the tools and the tester.",
      ],
    ],
  },
  "kv-cache": {
    after: "past",
    question:
      "You move the system prompt from the start of the text to the end. Which cached tokens can two users with different questions now share?",
    answer:
      "None. Their texts differ from the first token, so no beginning is shared.",
    recall: [
      [
        "past",
        "A causal token never changes when text is added after it, so its keys and values can be kept.",
      ],
      [
        "bill",
        "The cache is exact and tied to the text before it. An edit spoils everything after the edited token.",
      ],
    ],
  },
  "prefill-decode": {
    after: "limits",
    question:
      "You keep the chip and switch to a model twice as large. At which number of tokens per pass do compute and memory now take equal time?",
    answer:
      "Still about 295. Both times double, so the size of the model cancels.",
    recall: [
      [
        "limits",
        "A pass takes the longer of compute and reading. Decode has one token per user, so reading wins.",
      ],
      [
        "share",
        "Batching users shares one read of the weights. Speed claims need a load, a first-token time and a time per token.",
      ],
    ],
  },
  "continuous-batching": {
    after: "step",
    question:
      "Eight requests wait and four seats are free. All answers need exactly 20 tokens. How much faster is continuous batching than fixed batches?",
    answer:
      "Not at all. Each group finishes together after 20 steps, so there are no idle seats to fill. Both need 40 steps.",
    recall: [
      [
        "step",
        "Between two decoding steps a request is only a cache and a last token, so the group can change.",
      ],
      [
        "stall",
        "A long prefill blocks everyone. Chunks spread it over many steps.",
      ],
    ],
  },
  "paged-attention": {
    after: "pages",
    question:
      "You cut the block size from 16 to 8. What happens to the average waste per sequence and to the length of the block table?",
    answer:
      "The waste falls from 7.5 to 3.5 tokens and the table doubles. Reads become shorter and less efficient.",
    recall: [
      [
        "pages",
        "A block table lets the cache grow by one small block at a time, so only the last block has empty places.",
      ],
      [
        "share",
        "Tables may point to the same block. A writer copies it first if others still use it.",
      ],
    ],
  },
  "speculative-decoding": {
    after: "rule",
    question:
      "The draft gives a token probability 0.1 and the target 0.4. The draft proposes it. How often is it accepted?",
    answer:
      "Always. The target wants it more often than the draft proposes it. The missing 0.3 comes from replacements after other tokens are rejected.",
    recall: [
      [
        "rule",
        "Accept with the ratio of target to draft, capped at one. Fill rejections from what is missing. The result is exactly the target.",
      ],
      [
        "speed",
        "The gain comes from idle arithmetic in decode. It needs a cheap draft that agrees often.",
      ],
    ],
  },
  "long-context": {
    after: "cost",
    question:
      "Prompt A has 200 thousand tokens and prompt B 100 thousand. Is prefill twice as expensive for A?",
    answer:
      "More than twice. Attention is already 62 percent of the work at 100 thousand and it grows with the square, so the factor is about 3.2.",
    recall: [
      [
        "cost",
        "The cache grows with the length and the work of attention with its square. Attention overtakes the weights at tens of thousands of tokens.",
      ],
      [
        "recall",
        "The window says what the model accepts. Test your own task at several lengths and with the key fact at several depths.",
      ],
    ],
  },
  "agents-tools": {
    after: "steps",
    question:
      "Per step success rises from 0.95 to 0.99. What happens to a task of 20 steps?",
    answer:
      "It goes from 0.36 to 0.82. Errors per step compound, so removing most of them more than doubles the success rate.",
    recall: [
      [
        "loop",
        "The model only writes text. A program runs the action and adds the result to the text that the model reads next.",
      ],
      [
        "trust",
        "Text from outside can carry orders. Limits on tools and approvals belong in the program.",
      ],
    ],
  },
  evaluation: {
    after: "noise",
    question:
      "Two models score 81 and 79 percent on the same 1000 questions. They disagree on 400 questions, 210 to 190. Is the lead solid?",
    answer:
      "No. The spread of the differences is now about 0.63 per question, so the error is 2 points and the lead is one standard error.",
    recall: [
      [
        "same",
        "A score belongs to a model, a prompt, a scoring rule and a setting together. Change one and the score moves.",
      ],
      [
        "noise",
        "Report the error. Compare two models question by question, because shared difficulty then cancels.",
      ],
    ],
  },
  contamination: {
    after: "mix",
    question:
      "A model scores 80 percent. You remove the 20 percent of questions that you found in its data and the rest scores 76. What did it score on the found ones?",
    answer:
      "96 percent, since 0.2 times 96 plus 0.8 times 76 is 80. Paraphrases may remain in the clean part.",
    recall: [
      [
        "mix",
        "The reported score mixes memory and skill. One number cannot tell you how much of each.",
      ],
      [
        "fresh",
        "New questions of matched difficulty, or questions dated after the training data, show the gap.",
      ],
    ],
  },
  interpretability: {
    after: "cause",
    question:
      "A probe finds the author's age in a layer with 95 percent accuracy. You erase that direction and no output changes. What have you learned?",
    answer:
      "The layer contains the age, and on these inputs the model does not depend on that direction. A second copy elsewhere could still carry it.",
    recall: [
      [
        "cause",
        "A probe shows that information is present. Only an intervention shows that the model uses it.",
      ],
      [
        "features",
        "A network can pack more sparse features than it has dimensions. Sparse autoencoders look for a long dictionary with few active entries.",
      ],
    ],
  },
  "frontier-today": {
    after: "snapshot",
    question:
      "A post says that a closed model has exactly 3.2 trillion weights. The developer published nothing. How do you write that down?",
    answer:
      "As an outside claim, with the author, the date and the method. If there is no method, write unknown.",
    recall: [
      [
        "snapshot",
        "The leading closed models publish no size, tokens or compute. For open ones you can estimate the work from active weights and tokens.",
      ],
      [
        "ranking",
        "A ranking needs version, date, setting and who measured. Small gaps change with any of these.",
      ],
    ],
  },
  sgd: {
    after: "batch-size",
    question:
      "You multiply the step and the batch size by four on the noisy quadratic. Does the limiting error stay the same?",
    answer:
      "No. It rises from about 0.026 to 0.031. Only the upper bound stays fixed, and at a large enough factor the iteration has no finite limit.",
    recall: [
      [
        "one-step",
        "The gain from a step is linear in the step size and the noise penalty is quadratic.",
      ],
      [
        "convergence",
        "With a constant step the bound falls geometrically to a floor proportional to the step over the batch size.",
      ],
      [
        "momentum",
        "Momentum speeds up noiseless quadratics. At a small step it also raises the noise floor.",
      ],
    ],
  },
  throughput: {
    after: "ceiling",
    question:
      "A link has the same bandwidth as before and twice the latency. What must change for it to stay full?",
    answer:
      "Twice as many bytes must be in flight, since the amount needed is bandwidth times latency.",
    recall: [
      [
        "little",
        "Count the total task-time in a window in two ways and divide by its length.",
      ],
      [
        "ceiling",
        "Throughput is at most the smaller of the number in flight over the unloaded latency and the capacity.",
      ],
    ],
  },
  "cpu-gpu": {
    after: "bound",
    question:
      "One chip has 3 times the arithmetic peak and 4 times the bandwidth of another. How large can the ratio of their roofline bounds be?",
    answer:
      "At every common positive intensity, the ratio lies between 3 and 4. Measured speedups can fall outside that interval.",
    recall: [
      [
        "designs",
        "One design shortens a thread's wait. The other fills the wait with other threads.",
      ],
      [
        "offload",
        "Count the bytes that cross the link, and ask how often each is reused on the device.",
      ],
    ],
  },
  simt: {
    after: "divergence",
    question:
      "One lane of a warp takes one side of a branch and 31 take the other. Both sides have the same length. What is the lane efficiency?",
    answer:
      "One half when each path body is issued once. Each lane is active in just one body.",
    recall: [
      [
        "mapping",
        "In a one-dimensional block, divide the thread number by 32 for the warp and take the remainder for the lane.",
      ],
      [
        "divergence",
        "Divide active lane-instructions by 32 times the instructions issued.",
      ],
    ],
  },
  warps: {
    after: "hide",
    question:
      "A scheduler's warps issue 15 instructions between waits of 375 cycles. How many warps keep it busy?",
    answer:
      "26, from 1 + 375/15. Four schedulers would then need 104, more than the 64 an SM of a V100 holds.",
    recall: [
      [
        "hide",
        "Each warp issues at most m instructions in every m + L cycles, so full use needs n of at least 1 + L/m.",
      ],
      [
        "branch",
        "Lanes of one warp that take different paths share the issue slots. Different warps do not.",
      ],
    ],
  },
  "cuda-kernel": {
    after: "index",
    question:
      "You have 5000 elements and blocks of 128 threads. How many blocks, and how many threads stay idle?",
    answer: "40 blocks, which is 5120 threads, so 120 are idle.",
    recall: [
      [
        "index",
        "Element i = block times block size plus thread. Round the grid up and guard the tail.",
      ],
      [
        "order",
        "Blocks run in any order, so no block may rely on another having run.",
      ],
    ],
  },
  "cuda-blocks": {
    after: "why",
    question:
      "Could a barrier across a whole grid be safe if every block were resident at once?",
    answer:
      "Yes, with a supported cooperative launch and a grid that fits the device's residency limits. An ordinary launch gives no guarantee that every block can reach a grid-wide barrier.",
    recall: [
      [
        "why",
        "A block is resident on one SM, so it can wait for itself. A grid need not be resident at once.",
      ],
      [
        "cooperate",
        "Every thread of the block must reach the same barrier.",
      ],
    ],
  },
  "shared-memory": {
    after: "stage",
    question:
      "A block of g threads computes g moving sums of radius r. You halve g. What happens to the reuse per loaded word?",
    answer:
      "It falls. The reuse is (2r+1)g/(g+2r), and the border of 2r words becomes a larger share of each load.",
    recall: [
      [
        "stage",
        "Staging reduces global load requests when a block reads a staged word more than once.",
      ],
      [
        "banks",
        "A warp reading with stride s words needs gcd(s, 32) passes over the banks.",
      ],
    ],
  },
  synchronisation: {
    after: "barrier",
    question:
      "A tiled loop keeps the barrier after the writes and drops the one after the reads. What can go wrong?",
    answer:
      "A fast thread can overwrite the tile for the next step while a slow thread is still reading the current one.",
    recall: [
      [
        "barrier",
        "One barrier separates writes from reads, the other separates reads from the next writes.",
      ],
      [
        "everyone",
        "All non-exited threads in the block must reach the same block barrier.",
      ],
    ],
  },
  mlp: {
    after: "hidden",
    question:
      "Change the second readout weight from -2 to -1. Which of the four outputs change?",
    answer:
      "Only the output at (1,1), from 0 to 1, because the second hidden feature is zero elsewhere. The network then computes OR.",
    recall: [
      [
        "affine",
        "Stacked affine layers are one affine map. No affine map has the nonzero mixed difference that XOR needs.",
      ],
      [
        "hidden",
        "A nonlinearity between the layers moves the two class 1 inputs to one point, where an affine readout can separate them.",
      ],
    ],
  },
  "naive-matmul": {
    after: "warps",
    question:
      "Thread x now picks the row instead of the column. What happens to the bytes each warp fetches?",
    answer:
      "With aligned arrays and n divisible by 32, a warp step requests 33 segments instead of 5.",
    recall: [
      [
        "requests",
        "One thread per output requests 2n^3 words from inputs of 2n^2 words.",
      ],
      [
        "warps",
        "On the A100, a warp load requests one transaction per distinct aligned 32-byte segment touched.",
      ],
    ],
  },
  "cache-tiled-matmul": {
    after: "tiles",
    question:
      "You double the tile side and the tiles still stay cached. What happens to the traffic?",
    answer:
      "The leading term 2n^3/b halves, while the space the tiles need grows four times.",
    recall: [
      [
        "lines",
        "Loop interchange uses whole lines but still fetches B once per row of A.",
      ],
      [
        "limits",
        "Rows with strides that map to the same sets can cause conflict misses. Packing can reduce these conflicts.",
      ],
    ],
  },
  adam: {
    after: "step-size",
    question:
      "A rare token's embedding gets no gradient for 100,000 steps and then a steady one. Can one Adam step exceed the learning rate at the default constants?",
    answer:
      "Yes. It reaches about 6.57 times the learning rate at the twelfth active step, because the bias correction is long over. No step can exceed 7.27 times.",
    recall: [
      [
        "step-size",
        "Rescaling a coordinate's gradients leaves its update unchanged, and every update is bounded by a constant times the learning rate.",
      ],
      [
        "convergence",
        "The normalised step is a biased direction, so convergence needs a second-moment average that is slow enough or never decreases.",
      ],
      [
        "decoupled-decay",
        "A penalty inside Adam is normalised with the gradient. AdamW shrinks the weights outside the ratio.",
      ],
    ],
  },
  initialisation: {
    after: "mean-field",
    question:
      "A tanh network has a stable activation variance at every layer. Does that show its gradients survive the depth?",
    answer:
      "No. The variance settles at a fixed point for many weight scales, while the gradient changes by chi to the power of the depth. Chi has to be checked separately.",
    recall: [
      [
        "linear",
        "Derive the forward and backward factors of one linear layer and say which independence each needs.",
      ],
      [
        "activations",
        "Show why ReLU halves the mean square and give the variance that compensates.",
      ],
      [
        "residual",
        "State when a residual stack grows like the product of one plus alpha squared, and pick alpha.",
      ],
    ],
  },
  entropy: {
    after: "teacher",
    question: "Can observing that both pairs share a concept raise the entropy of the teacher's caption label?",
    answer: "Yes. In that condition the teacher row is uniform and its entropy exceeds the marginal label entropy. Conditional entropy averages over both conditions, and that average is lower than the marginal entropy.",
    recall: [
      ["extremes", "Prove the finite-alphabet entropy bound and identify the equality case."],
      ["chain-rule", "Derive conditional entropy from the factorisation of a joint law."],
      ["conditioning", "Give a case where one observation raises entropy although the average falls."],
    ],
  },
  sampling: {
    after: "replacement",
    question: "Every position of a batch is uniform over the records. What event distinguishes a batch drawn with replacement from a batch drawn without replacement?",
    answer: "There is a repeated index. Its probability is zero without replacement and equals one minus the product of the successive probabilities of drawing a fresh index with replacement. This difference is the total variation distance.",
    recall: [
      ["inverse", "Derive the CDF of the quantile transform applied to a uniform draw."],
      ["replacement", "Explain why the two replacement rules have uniform marginals."],
      ["construction", "Write the law of a record after source weighting and filtering."],
    ],
  },
  "monte-carlo": {
    after: "dependence",
    question: "Every loss is stored twice. What changes when you use all rows to compute a mean and its standard error?",
    answer: "The mean is the same. Counting copies as independent underestimates the standard error by a factor approaching the square root of two.",
    recall: [
      ["standard-error", "Derive the variance of the mean of independent draws and state the assumptions of the normal interval."],
      ["dependence", "Identify the independent units in the toy contrastive loss."],
      ["tails", "Explain how a finite-variance loss can give a zero estimated standard error."],
    ],
  },
  kl: {
    after: "processing",
    question: "Two classes of a teacher and a student are merged into one. When does the divergence between them stay the same?",
    answer: "When the two have the same conditional distribution within the merged pair, among cases where the teacher reaches it. Otherwise it falls, given that it was finite.",
    recall: [
      ["chain", "State the chain rule and say which law averages the conditional term."],
      ["processing", "Derive data processing by factoring one joint law in two orders."],
      ["pinsker", "Reduce Pinsker's inequality to two outcomes and say why the converse fails."],
    ],
  },
  chain: {
    after: "example",
    question: "A unit is inactive at the current weights. Can a perturbation of its input still change the loss?",
    answer: "Not to first order, since the derivative there is zero. A finite step that switches the unit on can, and the first-order prediction misses it.",
    recall: [
      ["chain-rule", "Derivatives compose when each map is differentiable where it is evaluated. Partial derivatives alone are not enough."],
      ["jvp", "Carry a tangent beside each value. No Jacobian is ever formed."],
    ],
  },
  layernorm: {
    after: "invariance",
    question: "Multiply only the last column of the example matrix by ten. Does layer norm change only the last output?",
    answer: "No. The mean and spread are shared by all three neurons, so all the normalised values can change.",
    recall: [
      ["axis", "Say which entries share one mean and variance in a batch of sequences."],
      ["backward", "Name the two projections and the directions of the input that receive no gradient."],
      ["stream", "List the writers that must be scaled together for the logits to stay the same."],
    ],
  },
  activations: {
    "after": "choice",
    "question": "A ReLU unit is inactive on every training example today. Is it inactive forever?",
    "answer": "Not necessarily. Its own weights get no data gradient, but in a deeper layer its inputs can still change.",
    "recall": [
      [
        "derivative",
        "Write the derivative along a chain and bound it for sigmoid units with unit weight."
      ],
      [
        "dead",
        "Separate saturation, inactivity and death."
      ]
    ]
  },
  residual: {
    "after": "paths",
    "question": "Does an identity shortcut guarantee a nonzero gradient?",
    "answer": "No. A branch Jacobian of minus the identity cancels it.",
    "recall": [
      [
        "paths",
        "Derive the two-sided gradient bound and its condition."
      ],
      [
        "shortcut",
        "Say what scaling the shortcut does to the direct term."
      ]
    ]
  },
  mle: {
    "after": "misspecification",
    "question": "The genotype counts become (60, 10, 30). What happens to the fitted theta and its two standard errors?",
    "answer": "Theta stays 0.65. Both errors shrink by the square root of 10, to 0.034 (model) and 0.045 (sandwich).",
    "recall": [
      [
        "asymptotics",
        "The error behaves like a sample mean, with covariance H^-1 J H^-1 / n."
      ],
      [
        "misspecification",
        "H = J when the model is correct; otherwise use the sandwich."
      ]
    ]
  },
};

type Review = {
  after: string;
  question: string;
  answer: string;
  recall: [string, string][];
};
export const revision: Record<string, Review> = {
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
        "The harbour grid uses captions as the output rules. Transpose their rows to put one caption in each column.",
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
        "Cut along queries at every level. Each worker then finishes its own output rows without exchanging partial sums.",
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
      "10 ms, or a fifth. Each example costs 2.5 ms. The GPU work dominates, so look at the kernels next.",
    recall: [
      [
        "busy",
        "Time two batch sizes. Twice the first minus the second is the fixed cost.",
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
};

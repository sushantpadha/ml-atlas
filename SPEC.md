> `docs/briefs/` and `docs/STYLE.md` replace the task order, chapter ingredients, figure rules and writing style below.

# Build me an interactive book that maps all of modern ML

You are the lead author and lead engineer. Build a web app that is a book, organised around a map. It covers machine learning from the math and the classical methods, through AlexNet, to the frontier LLMs and reasoning models of today, with the GPU and compute story alongside. One route through the map is highlighted: the parts I need for TinyCLIP.

## Who I am and what I want

I am a third-year CS student at IIT Bombay. I am strong in systems and C++ and comfortable with math. My classical ML is rusty, and I keep losing the high-level picture of attention. I am reimplementing TinyCLIP as a winter project, on an RTX 4050 laptop (6 GB of GPU memory) and Kaggle T4s.

I want to end up knowing this field as if I had always known it. Someone who knows a field that way can do five things, and every chapter should train them:

1. Say what problem forced each idea to exist, and what people did before it.
2. Rebuild the math from a small picture instead of recalling it.
3. See that two ideas with different names are the same idea. Attention is kernel regression with a learned kernel. CLIP's loss is softmax classification where the classes are the other items in the batch.
4. Estimate shapes, parameters, memory and FLOPs before running anything.
5. Predict what breaks when one piece is removed.

So the order is always: motivation, then intuition, then math, then pseudocode, then code. Build the frame in my head first and hang the details on it.

## How this runs

You are GPT-6.3 Astra at medium effort in Codex, with a shell, web search and subagents. This file is `SPEC.md`. The build will outlast one context window and probably one session, so the repo has to hold everything you know. Work in small units, finish each one, and write the state down.

### 1. Grill me, once

Read this whole file and check that the tools you need work: Node, Python, PyTorch, `gh auth status`, web search, a browser for screenshots, and the two writing skills. Then interview me before you write any code.

- Send one numbered list of up to ten questions. Give each your recommended answer and what changes if I choose otherwise, so I can reply "1 yes, 2 b, rest yours".
- Ask about what would be expensive to change later: how deep the Intuition level should go, what I already know well enough to skip, how the map should look and move, how I will really use the notes, and anything here that is unclear or contradictory. Include any tool or login that is missing.
- Do not ask about things already decided in this file.
- If my answers open something new, you get one follow-up round of up to five questions.
- Then repeat the plan back in under 15 lines and start.

These defaults hold unless I change them in the interview:

- It is a static site with no backend, no accounts and no API keys. It runs offline after the install.
- Notes and progress live in the browser, with export and import.
- The TinyCLIP route is written first and at full depth. The rest follows in the build order below.
- Code is PyTorch. GPU code is CUDA C++ or Triton.

### 2. After that, do not ask me anything

Decide, record the decision and its reason in `docs/DECISIONS.md`, and keep going. Do not end a turn to ask for permission, feedback or a choice between options.

- If an approach fails, try another within this spec. After three real attempts, record the item in `docs/BLOCKED.md` with what you tried, then move to the next unit.
- If something needs me, such as a login, `sudo` or a payment, put it in `docs/BLOCKED.md` and continue with everything that does not depend on it.
- Never swap a requirement for an easier one without saying so. A chapter you could not finish stays marked unfinished.
- I may leave comments in `docs/FEEDBACK.md`. Read it before each unit, apply what is new and mark it handled.

When a turn ends because of limits, stop at a clean commit. When I say "continue", recover from the repo as described below and take the next unit. Do not summarise the project back to me first.

### 3. Make the repo

After the interview, turn this folder into a git repo on `main` and commit this file first. Create a private GitHub repo named `ml-atlas` with `gh repo create ml-atlas --private --source=. --push`, unless I gave another name. If `gh` is not logged in, note it in `docs/BLOCKED.md` and work locally.

Work on `main`. Make one commit per finished unit with a message that names the chapter or feature, and push after each. Never commit with failing checks. Never force-push, publish the site or make the repo public.

### 4. Track the work in the repo

| File | Holds | Updated |
|---|---|---|
| `AGENTS.md` | The rules that apply to every unit, copied from this spec in under 120 lines, and the recovery steps | When a rule changes |
| `docs/PROGRESS.md` | Current phase, the next three units, and one row per node: planned, drafted, reviewed or done, with its commit | Every unit |
| `docs/DECISIONS.md` | The interview answers, then each choice with its reason | When you decide something |
| `docs/STYLE.md` | Voice, notation, figure style, and corrections learned from reviews | After reviews |
| `docs/BLOCKED.md` | What is stuck, what you tried and what you need from me | When stuck |
| `docs/FEEDBACK.md` | My comments and what you did about them | Before each unit |

Generate the node table in `PROGRESS.md` from the graph file with a script, so that the two cannot disagree. Update the files in the same commit as the work they describe.

**Recovery.** At the start of a session, or after your context is compacted, read `AGENTS.md`, `docs/PROGRESS.md`, `docs/FEEDBACK.md` and `git log -10`. Check `git status` for unfinished work. Then open only the parts of this spec that the next unit needs.

### 5. The loop for each chapter

One chapter is one unit. Do not draft several at once.

1. Write its entry in the plan: the question, the one idea to remember, the tiny example, the figure, and the misconception it fixes.
2. Open its sources and note the exact claims, equations and numbers you will use.
3. Write and run the script behind every number and code sample.
4. Write the chapter, then load the page and look at it at both widths.
5. Spawn one fresh subagent as the reviewer. Give it the rendered text, the sources, `docs/STYLE.md` and the tier's checklist, and not your reasoning. It checks the math line by line, the numbers against the sources, and whether a student could explain the idea at a whiteboard afterwards.
6. Fix what it finds, run `npm run check`, update the tracking files, commit and push.

Derivations need extra care: online softmax, backprop, the T-squared factor, InfoNCE, policy gradients and GRPO. For these, also check the result numerically in `checks/` against autograd or a direct computation.

Keep progress messages to a line or two: what finished and what is next.

## The map

The map is the front page and the main way to move around. It is a prerequisite graph drawn as a tree. Each node has one primary parent, which gives the tree. Extra prerequisite and "same idea" links are drawn as thin cross-links that appear when I hover over or select a node.

Keep the graph in one typed data file. Everything else (navigation, reading order, breadcrumbs, search, progress) is generated from it.

```ts
type Node = {
  id: string; title: string; part: PartId;
  question: string;        // the problem it answers, one line
  idea: string;            // the answer, one line a professor would say
  parent: string | null;
  needs: string[];         // hard prerequisites
  sameIdeaAs: { id: string; why: string }[];
  leadsTo: { id: string; why: string }[];
  year?: number;           // for the timeline view
  onRoute: boolean;        // TinyCLIP route
  tier: "full" | "standard" | "short";
  sources: string[];       // ids in sources.json
}
```

The map has these behaviours:

- **Two views of the same graph.** The concept view is the tree. The timeline view places the same nodes by year from 2012 to today, above a log-scale chart of training compute and a row of the GPUs of each period. Older ideas sit in a compressed strip on the left.
- **TinyCLIP route.** It is highlighted by default. One toggle dims everything else. The route has its own numbered reading order and a "continue" button.
- **How do I get there?** I pick any node, such as FlashAttention, and the map lights up the shortest set of unread prerequisites in order.
- **Zoom levels.** Zoomed out I see the parts. Closer I see chapters. Closer still I see each node's question and idea.
- **State.** Unread, reading, done, and "has my notes" are visible on the map without relying on colour alone.
- **Collapsing.** Any branch collapses and shows how many nodes it holds and how many are done.

### What the map covers

A star marks the TinyCLIP route. Treat this as a seed. Merge, split or add nodes where the teaching needs it, and list your changes in `docs/DECISIONS.md`. Every prerequisite of a starred node must also be starred, so fix the seed where it breaks that rule.

**Part 0. The math, taught through what ML uses it for**
- Linear algebra: vectors and dot products as similarity*, matrices as maps and matmul as many dot products*, shapes, batching and broadcasting*, projections and least squares, eigenvectors, SVD and low rank
- Calculus: gradients*, chain rule and Jacobian-vector products*, curvature and conditioning
- Probability: random variables, expectation and variance*, Gaussians, Bayes' rule, sampling and Monte Carlo estimates*
- Information: entropy, cross-entropy and KL*
- Statistics: maximum likelihood*, priors and MAP, bias and variance
- Optimisation: gradient descent and SGD*, momentum to Adam and AdamW*, learning rate warmup and decay*

**Part 1. Classical ML**
- One recipe: model, loss, optimiser*. Linear regression*, ridge and lasso, logistic regression*, softmax regression*
- Discriminative and generative models, naive Bayes and GDA, SVMs and margins, kernels, kernel regression (Nadaraya-Watson)*
- Nearest neighbours and metric learning, k-means and EM, PCA, trees and boosting
- Generalisation: train and test error*, bias-variance, double descent

**Part 2. Deep networks, starting from AlexNet**
- MLPs as learned features*, backprop and autodiff*, activations and saturation*, initialisation and variance*
- Convolution, LeNet, AlexNet and why 2012 happened (data, GPUs, ReLU, dropout), VGG and Inception
- Residual connections*, batch norm, layer norm*, regularisation and augmentation
- Sequence models: word2vec, RNNs and LSTMs, seq2seq, Bahdanau attention
- Generative models in brief: autoencoders and VAEs, GANs, diffusion

**Part 3. Attention and transformers**
- Tokens and embeddings*, attention as a soft lookup*, why we divide by the square root of d_h*, multi-head attention*, causal and padding masks*, position information*
- The MLP and the full pre-LN block*, ViT*
- BERT and GPT, tokenisers and BPE, decoding and sampling
- Changes since 2017: RoPE, RMSNorm, SwiGLU, MQA, GQA, MLA, sliding-window and sparse attention, linear attention, state space models and hybrids, mixture of experts

**Part 4. Contrastive and multimodal learning**
- Representation learning, triplet loss, InfoNCE*, temperature*, SimCLR and MoCo
- CLIP's two towers and its symmetric loss*, zero-shot classification and prompt templates*, evaluation by top-1 and recall@K*, noisy web pairs and false negatives*
- SigLIP, vision-language models

**Part 5. Making models smaller**
- Where the redundancy is*, Hinton's soft labels*, temperature and the T-squared factor*, a map of distillation families*
- FitNets and feature matching*, attention transfer, relational KD, contrastive representation distillation, decoupled KD, DeiT's distillation token, patient and consistent teachers, self-distillation and DINO
- LLM distillation: sequence-level KD, forward and reverse KL, on-policy distillation, distilling reasoning traces
- Pruning: magnitude, structured*, learnable masks*, lottery tickets
- Affinity mimicking*, weight inheritance*, progressive multi-stage distillation*, comparing KD methods fairly and CLIP-KD*, MobileCLIP
- Quantisation (number formats, post-training, quantisation-aware), low rank and LoRA

**Part 6. GPUs from first principles**
- Why throughput and not latency, CPU against GPU, SIMT, warps and SMs*, the memory hierarchy with real bandwidths*, memory bandwidth against compute and the roofline*
- The CUDA model: kernels, blocks, shared memory, synchronisation, occupancy, coalesced access
- Matmul: naive, tiled for caches, tiled for GPUs, tensor cores
- Mixed precision*, activation checkpointing*, gradient accumulation and why it does not add contrastive negatives*
- The road to FlashAttention, one step per chapter: count attention's reads and writes, find the N by N matrix that never fits in fast memory, tile it, hit the softmax problem, derive online softmax, assemble FlashAttention, then see what versions 2, 3 and later changed. Each step must make the next one feel necessary.
- Triton and torch.compile, profiling
- Many GPUs: interconnects, collectives, data, tensor, pipeline and expert parallelism, ZeRO and FSDP

**Part 7. Scale and frontier LLMs**
- Pretraining data, scaling laws from Kaplan to Chinchilla and after, emergent abilities and the argument about them
- Compute growth: training compute by year, FLOPs per dollar, power, algorithmic progress, and what each jump made possible
- Post-training: SFT, reward models, policy gradients to PPO, RLHF, DPO, constitutional methods
- Reasoning: chain of thought, self-consistency, verifiers and process rewards, search, RL on verifiable rewards and GRPO, test-time compute, the o1 and R1 generation, and what came after
- Inference: KV cache, prefill and decode, continuous batching, paged attention, speculative decoding, long context
- Agents and tool use, evaluation and benchmark contamination, interpretability
- The frontier today: look up the current models. Separate what labs published from what outsiders inferred, and date every claim.

**Part 8. TinyCLIP, end to end**
- Read the paper with me*, a tour of the official repo*, my starter tasks*, an experiment plan that fits a 6 GB card*, reading the results*

## TinyCLIP facts to teach correctly

These were checked on 28 Dec 2026 against `github.com/wkcn/TinyCLIP` and the ICCV 2023 paper (arXiv 2309.12314). Recheck each at the source and cite the file or section.

- Affinity mimicking is a cross-entropy between the student's and the teacher's image-text softmax distributions over the batch. It is computed in both directions and averaged. See `src/open_clip/clip_soft_loss.py`.
- The paper's default temperature is 1/50. The repo's scripts pass `--logit-scale 50`, which sets both student and teacher.
- `--distillation-alpha` defaults to 1.0 and the scripts do not change it, so the ordinary hard-label CLIP loss is off by default. There is no T-squared factor in the code. Explain why Hinton needs it and why this setup does not carry it.
- Manual inheritance keeps evenly spaced layers of the text encoder and the first k channels of the image encoder. Automatic inheritance learns masks over heads, FFN neurons and embedding dimensions.
- Compression runs in stages of about 25% because one large jump trains badly.
- Teach the tension with CLIP-KD (arXiv 2307.12732). Training ViT-T/16 students, it found plain feature MSE (34.2% ImageNet zero-shot) ahead of its contrastive-distribution loss CRD (31.9%), over a 30.6% baseline. FD, ICL and CRD together reached 34.9%. CRD looks close to affinity mimicking, so discuss why the papers could disagree: inherited weights, data and student size.

My starter tasks are A0 (multi-head attention and a pre-LN ViT block, checked against `torch.nn.MultiheadAttention`), A1 (zero-shot CIFAR-10 and CIFAR-100 with OpenCLIP ViT-B/32) and Data (a COCO and Flickr30k `Dataset`). I want to write these myself. Give me the spec, the shapes, the tests and graded hints. Keep any solution behind a reveal that asks me to confirm.

## What a chapter contains

Write like a professor at a whiteboard who likes the subject and respects the student. Talk to me directly. Ask me to predict something before you show it.

These are the ingredients of a full chapter. Vary the order when the idea calls for it, so that 40 chapters do not read like one filled-in form.

1. **The problem.** What people had, where it failed, and one number or picture that shows the failure.
2. **The picture.** One mental model and one diagram that I could redraw on paper.
3. **A tiny example.** Three tokens, two dimensions, real numbers, worked by hand.
4. **The math.** Every step with its reason beside it. Annotate shapes. Never write "it can be shown".
5. **Pseudocode.** Under 20 lines, with a shape comment on each line that changes a shape.
6. **Code.** Runnable, short and collapsed by default.
7. **How an expert holds it.** The one-line compression, the invariants, the quick estimate, and what they check first when it breaks.
8. **Connections.** Links back and forward, each with the reason. Classical ML, GPU cost and the timeline should appear here often.
9. **What goes wrong.** The usual misconception and why it is tempting.
10. **Check yourself.** Three to five questions with hidden answers. At least one asks what happens if we remove a piece.
11. **Sources.** What each is best for, and which section to read.

A standard chapter needs items 1, 2, 4, 5, 7, 8, 10 and 11. A short one is a page: problem, picture, idea, key equation, links and sources.

Each part opens with a two-page overview that gives the whole story of the part before any detail.

A reading-depth switch (Intuition, + Math, + Code) applies to the whole book. The Intuition level must read as a complete book by itself.

Use one notation everywhere and keep it on a reference page: B batch, N tokens, d model width, h heads, d_h head size, tau for CLIP's temperature with logit scale = 1/tau, T for distillation temperature.

## Diagrams and interactive figures

- Draw figures as SVG or components in one shared style. Label parts on the figure and keep each to one idea.
- Plot computed data for every chart. Never sketch a curve and present it as a result.
- Make a figure interactive only when moving something teaches the idea. Good candidates are softmax against temperature, attention weights for editable 2D queries and keys, the CLIP B by B similarity grid, bias-variance against model size, tiling a matmul against a small cache, online softmax one block at a time, a roofline with movable workloads, and a memory calculator for training on 6 GB.
- Do not copy figures from papers or blogs. Redraw the idea and credit the source.

## Sources and accuracy

Open a source before you cite it. Keep `sources.json` with title, authors, year, URL, what it is best for, and the date you opened it. Prefer original papers and explainers with a strong reputation. Start from these:

- Math and classical ML: Mathematics for Machine Learning, Stanford CS229 notes, Bishop, Murphy, Dive into Deep Learning
- Intuition: 3Blue1Brown, colah's blog, Distill, Karpathy's Zero to Hero, Stanford CS231n
- Transformers: The Illustrated Transformer, The Annotated Transformer, Transformer Explainer, bbycroft's LLM visualisation, Lilian Weng, Sebastian Raschka's architecture comparison
- GPUs: Making Deep Learning Go Brrrr (horace.io), How to Scale Your Model (jax-ml.github.io/scaling-book), kipply's inference arithmetic, NVIDIA's CUDA guide, the FlashAttention papers, The Evolution of FlashAttention (ICLR Blogposts 2026)
- Distillation: Hinton 2015, the Gou survey (arXiv 2006.05525), CLIP-KD, MobileCLIP
- Frontier: Stanford CS336, the RLHF Book, Raschka on reasoning model training, Epoch AI for compute data, and the labs' own technical reports

These rules apply to every chapter:

- Every number, date and benchmark has a citation or a script in the repo that produces it.
- Worked examples are computed by a script in `checks/`, and the text uses its output.
- Code runs. Test it on a CPU with tiny inputs. If GPU code was not run, say so on the page.
- Where experts disagree, or you are unsure, say so in the text.
- Paraphrase. Do not paste passages from sources.

## Writing style

Use my installed skills `$unslop` and `$big-human-docs` (in `~/.agents/skills`) before you write prose, and apply them to every chapter and every UI string. If either is missing, raise it in the interview. Copy their rules into `docs/STYLE.md` so that they survive compaction. This book needs three exceptions:

- Analogies are allowed and wanted. Map each piece of the analogy to a piece of the math, and say where it stops working.
- Math symbols are allowed in equations and figures. The plain-ASCII rule covers prose only.
- Technical words those skills discourage, such as "vector", are fine in their technical sense.

Do not use puns, hype or cute asides. The wonder should come from the ideas connecting.

## The app

Use Vite, React, TypeScript and MDX, with KaTeX and build-time syntax highlighting. If you want something else, raise it in the interview. Load fonts locally.

- **Reading.** A comfortable text column, margin notes, collapsible sections, a chapter outline, keyboard navigation, and hover previews on links to other nodes that show their question and idea.
- **Ticking.** I can tick sections and chapters. Progress rolls up to the map.
- **Notes.** I can highlight any passage and attach a note, or write a chapter note in Markdown with LaTeX. A notes page collects and searches them. Notes export to one Markdown file per chapter for my vault, and to JSON for backup and import. Notes must survive edits to the chapter text, so anchor them to block ids plus the quoted text, and list any that lose their place.
- **Search.** Full text over titles, prose and my notes, offline.
- **Resume.** The book reopens where I stopped.
- **Links.** Every section has a stable URL.

### Look and feel

It should feel like a beautiful atlas: the map is the chart and the chapters are the plates. Take cues from well-made printed science books, with strong typography, generous margins, precise figures and a restrained palette in which the route colour has one meaning everywhere. Design light and dark themes separately. Avoid the default AI look of purple gradients, rows of identical cards, emoji icons and glowing glass panels.

It must work at 390 px and 1440 px wide. On a phone the map becomes a collapsible outline with the same states. Respect reduced motion, keep text contrast at WCAG AA, and make the map usable by keyboard.

## Build order

1. **Plan.** Write the full graph, the notation page, the source ledger and a short design note. Validate the graph.
2. **One finished slice.** Build the working map with every node, the reading UI, notes and progress, plus two finished chapters: "Why we divide by the square root of d_h" and "Online softmax". They test the teaching on an ML idea and a GPU idea. Review this slice harder than anything after it, because every later chapter copies it. Give screenshots and both chapters to two fresh subagents, one judging the design and one judging the teaching. Fix what they find, record the lessons in `docs/STYLE.md`, tag the commit `slice-1`, and continue without waiting for me.
3. **The TinyCLIP route**, in reading order.
4. **The spine from AlexNet to today**: the rest of parts 2, 3 and 7, with the timeline and compute chart.
5. **GPUs**: the rest of part 6.
6. **Everything else**: the remaining math, classical ML, contrastive and compression branches.
7. **Whole-book pass.** Read it start to finish as a student. Fix repetition, gaps and links that promise something the target does not deliver.

You own the consistency of the whole book. If limits run short, finish fewer chapters properly. An unwritten node shows its question, idea and sources and is marked "not written yet". Never fill one with placeholder prose.

## Done means

Add `npm run check` and make it pass. It fails when:

- the graph has a cycle, a missing id, or a starred node with an unstarred prerequisite
- a chapter lacks an ingredient its tier requires, or a claim cites a source missing from the ledger
- an internal link, equation or code sample is broken
- a node is marked done in `docs/PROGRESS.md` without a chapter and a reviewer pass

Also test in a real browser at both widths and in both themes: tick a section, write a note, reload, export, clear, import, and confirm everything returns. Look at the screenshots yourself and fix what looks wrong.

The reviewer's last question for every chapter is this: could I explain this idea to a friend at a whiteboard after one reading, starting from why anyone needed it? If not, rewrite it.

At the end of each phase, add a short report to `docs/PROGRESS.md`: what is finished, what you checked, what you could not check, and what is next. Then start the next phase. The work is finished when phase 7 is done, every node is done or listed in `docs/BLOCKED.md`, and `npm run check` passes on a fresh clone.

## Not in this version

Leave out accounts, sync, a server, an AI chat box, spaced-repetition scheduling, badges and streaks.

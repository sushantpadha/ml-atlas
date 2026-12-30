# Source pack: TinyCLIP facts for Part 8

The chapters of Part 8 share this pack. `affinity.md` beside it has the paper's method, tables and code in detail.

I am reimplementing TinyCLIP as a winter project, on an RTX 4050 laptop (6 GB of GPU memory) and Kaggle T4s.

## Facts to teach correctly

These were checked on 28 Dec 2026 against `github.com/wkcn/TinyCLIP` and the ICCV 2023 paper (arXiv 2309.12314). Recheck each at the source and cite the file or section.

- Affinity mimicking is a cross-entropy between the student's and the teacher's image-text softmax distributions over the batch. It is computed in both directions and averaged. See `src/open_clip/clip_soft_loss.py`.
- The paper's default temperature is 1/50. The repo's scripts pass `--logit-scale 50`, which sets both student and teacher.
- `--distillation-alpha` defaults to 1.0 and the scripts do not change it, so the ordinary hard-label CLIP loss is off by default. There is no T-squared factor in the code. Explain why Hinton needs it and why this setup does not carry it.
- Manual inheritance keeps evenly spaced layers of the text encoder and the first k channels of the image encoder. Automatic inheritance learns masks over heads, FFN neurons and embedding dimensions.
- Compression runs in stages of about 25% because one large jump trains badly.
- Teach the tension with CLIP-KD (arXiv 2307.12732). Training ViT-T/16 students, it found plain feature MSE (34.2% ImageNet zero-shot) ahead of its contrastive-distribution loss CRD (31.9%), over a 30.6% baseline. FD, ICL and CRD together reached 34.9%. CRD looks close to affinity mimicking, so discuss why the papers could disagree: inherited weights, data and student size.

## Starter tasks

My starter tasks are A0 (multi-head attention and a pre-LN ViT block, checked against `torch.nn.MultiheadAttention`), A1 (zero-shot CIFAR-10 and CIFAR-100 with OpenCLIP ViT-B/32) and Data (a COCO and Flickr30k `Dataset`). I want to write these myself. Give me the spec, the shapes, the tests and graded hints. Keep any solution behind a reveal that asks me to confirm.

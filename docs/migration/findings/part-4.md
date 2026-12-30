# Part 4 findings

The owner decides on the first two lists.

## Topics the text lacks

- `noise`: captions that do not describe their image. The text gives them one sentence, and `clip` sends the reader to `noise` for them.

## Proposed text changes

- `metric-learning.mdx:90-102`: cut FaceNet's LFW result in line 90 and its mining in lines 94-102, and link `triplet`, which owns them. Keep the unit-length sentences in line 90, all of line 92 and Hermans in line 102.
- `clip.mdx`, section `evidence`: call it "Transfer accuracy", since it holds no scaling results.
- `zero-shot.mdx`, appendix: call it "Transfer, scaling, written words and the modality gap".
- `noise.mdx:62`: link `#/infonce/length`, which derives the chance that a negative collides.
- `representation.mdx:1`: say "so training needs a further mechanism, such as comparing different images or a slowly moving teacher." BYOL and SimSiam do not separate images explicitly. Lines 20, 22 and 47 need the same limit to contrastive methods.

## Plans outside this part

- `soft-labels`: add `sameIdea` to `dino`.
- `t-squared`: add `sameIdea` to `temperature`.

## Open doubts

- `moco`: the reason for its trade-off with `simclr` states only the gain.

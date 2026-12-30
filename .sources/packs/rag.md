# Retrieval-augmented generation

Research pack for `rag`, Part 7. Scope comes from the [Part 7 proposal](https://github.com/sushantpadha/ml-atlas/issues/10#issuecomment-8198020651): one question over a tiny corpus, a lexical ranking against a dual encoder, one fixed generator under three evidence conditions, Lewis et al.'s latent-document model against text placed in a prompt, and the prefill cost of more passages. Multi-step decisions stay with `agents-tools`. This is a new page. Page numbers are PDF pages of the linked files. "Ours" marks a derivation or constructed example, and [rag-check.py](rag-check.py) recomputes its numbers.

## Graph entry

Insert the row between `long-context` and `agents-tools` in [the graph](../../src/graph.ts).

~~~ts
["rag", 7, "standard", 0, "part7", ["long-context", "gpt", "metrics"], "Retrieval-augmented generation", "How can a model answer from a text it was not trained on, and how do we tell that it did?", "Rank passages against the question, give the best few to the generator, and test retrieval, correctness and support separately."],
rag: ["rag", "dpr", "bm25", "dpr-replication", "beir", "fid", "alce", "lostmiddle", "popqa", "noise-rag", "conflicts", "ais", "realm"],
connect("rag", "clip", "Two towers embed the two sides separately, so one side can be encoded before any query arrives.");
connect("rag", "em", "With a fixed shortlist, a passage score receives its posterior minus its prior in the log-likelihood gradient.");
relate("rag", "long-context", "tradesOff", "Selecting a few passages avoids reading the whole library but can miss the one that matters.");
~~~

`long-context` supplies prefill cost and `gpt` supplies the autoregressive product. `metrics` brings in `clip` and `infonce` through `zero-shot` and `temperature`. Leave the needs of `agents-tools` alone. In the Modern LLMs route in [views](../../src/views.ts#L63-L67) insert `"rag",` between `"long-context",` and `"agents-tools",` when the page exists. The Part 3 and 7 prerequisites already occur earlier. The TinyCLIP route stays unchanged.

## Old plan lines

Add to the Part 7 list, between `long-context` and `agents-tools`:

~~~md
- `rag` Rank passages lexically and by a dual encoder, then hold the generator fixed and vary the evidence. Agents-tools owns repeated search.
~~~

Add as an entry. It is a chapter without satellites, so it needs no row in the anchor table unless the coordinator wants its status tracked there.

~~~md
### rag

**Essence.** A retriever chooses a few passages from a collection and a generator conditions on them. An answer can then be correct, be present in the retrieved text and be supported by the cited text in different combinations, so the three have to be measured separately.

**Question.** The student can rank a gallery and can price a long prompt, but cannot choose what goes into the prompt or say which component caused a wrong answer.

**Main result.** With hit rate R at K, accuracy is R a_hit + (1-R) a_miss. Replacing passages can change both conditional accuracies, even at fixed hit rate. For a passage treated as a latent variable, on a fixed shortlist with positive marginal likelihood, the partial derivative of log p(y|x) with respect to its retriever logit is its posterior probability minus its prior probability. Lewis et al. sum over a single latent passage for a sequence or over a fresh latent choice for each token, with one retrieval in both cases.

**Sections.** Introduction and history. Lexical scoring. Dual-encoder scoring. Three evidence conditions. The latent-document model. Passages in a prompt. Evidence. Cost. Limits.

**Appendix.** Derivation of the latent gradient, decoding for the sequence model, index arithmetic.

**Neighbours.** `infonce` and `clip` own the contrastive loss. `metrics` owns recall at K. `long-context` owns position effects and prefill. `agents-tools` owns search inside a loop and injected instructions.

**Sources.** `bm25`, pp. 17-30. `dpr`, pp. 3-8. `rag`, pp. 2-8 and 17-19. `dpr-replication`, pp. 1-6. `beir`, pp. 7-9. `alce`, pp. 3-8. `popqa`, pp. 5-7.

**Open points.** DPR scores string hits. The worked experiment scores annotated evidence. Results on Wikipedia questions of 2018 to 2024 do not transfer automatically to private collections or current models.
~~~

## Writing order and preservation

Aim for 2,500 to 3,500 words in the body. Suggested section ids: `library`, `lexical`, `dense`, `conditions`, `latent`, `prompt`, `evidence`, `cost`, `limits`, `questions`, and appendices `latent-gradient`, `decoding`. There is no old text, interactive figure, revision prompt or browser assertion to port. Two neighbours touch this page. The section `use` of [long-context](../../book/chapters/long-context.mdx) recommends a retriever for a large collection, so link it here. Close the main argument with the incremental prefill calculation. Fold the limits into the evidence discussion before that calculation. The section `recall` there already plots GPT-3.5-Turbo accuracy by passage position with the numbers 75.8, 53.8, 63.2 and 56.1. Link to it and do not repeat the plot.

Notation. $q$ is a question and $z$ a passage, following Lewis's $z$. $x$ is the input to the generator and $y=(y_1,\ldots,y_n)$ the answer. $s(q,z)$ is a score, $K$ the number of passages kept and $M$ the size of the collection. Avoid $N$ for the answer length, since $N$ is the prompt length in the cost section. BM25's $N$ becomes $M$.

**Core statement for the page.**

> **Retrieval-augmented generation.** Retrieve $K$ high-scoring passages for the input and generate from the input together with those passages. The generator may ignore the text. Correctness alone cannot tell us whether it used the evidence.

## 1. Introduction and history

Start from the cost result of `long-context`. At 100 words per passage, [DPR's collection, p. 4](https://arxiv.org/pdf/2004.04906#page=4) would require room for roughly 2.1 billion words in one prompt. The student already has two tools that suggest an answer. A dual encoder ranks a gallery against a query, and a decoder conditions on whatever is in its context. The new questions are which passages to send, and how to tell that they were used.

- **1970s to 1994, term weighting.** Robertson and Zaragoza's survey traces BM25 to a binary independence model, Harter's idea of a hidden "elite" property of a term in a document, and a two-Poisson model of counts. They say the development was completed, "up to and including BM25", in their reference [46] ([2009, p. 23](https://www.staff.city.ac.uk/~sbrp622/papers/foundations_bm25_review.pdf#page=23)).
- **Late 1990s, retrieve then read.** Ma et al. note that the pipeline for open-domain question answering "has a long history that predates neural networks", and cite Voorhees and Tice (1999). They credit the modern retriever and reader design to Chen et al. (2017) ([2021, p. 2](https://arxiv.org/pdf/2104.05740#page=2)).
- **February 2020, REALM.** [Guu et al., pp. 1-2](https://arxiv.org/pdf/2002.08909#page=1) train a retriever and a masked language model together by treating the passage as a latent variable.
- **April 2020, DPR.** [Karpukhin et al., pp. 2-4](https://arxiv.org/pdf/2004.04906#page=2) show that two BERT encoders trained only on question and passage pairs can beat BM25 on four of five question sets. They cite earlier uses of in-batch negatives (Yih et al., 2011; Henderson et al., 2017; Gillick et al., 2019).
- **May 2020, RAG.** [Lewis et al., pp. 1-4](https://arxiv.org/pdf/2005.11401#page=2) join DPR to the generator BART and coin the name for a "general-purpose fine-tuning approach". Memory networks and earlier retrieve-and-read systems are their cited antecedents. They did not invent retrieval for generation.
- **July 2020, Fusion-in-Decoder.** [Izacard and Grave, pp. 2-3](https://arxiv.org/pdf/2007.01282#page=2) encode each passage separately and let the decoder attend to all of them.
- **Later usage.** A common variant places retrieved text in the prompt of a frozen model. Mallen et al. describe exactly that as "a simple retrieval-augmented LM approach" ([2023, p. 6](https://arxiv.org/pdf/2212.10511#page=6)). State the difference early, because the 2020 model is trained and sums over passages.

End the introduction with the questions. Which passages should be kept? What happens to the answer when they are right, wrong or absent? What did the original model compute that a prompt does not? What does each extra passage cost?

## 2. A tiny corpus

Use these exact strings throughout. The sentences are test inputs written for the chapter. Source the answer from [Network Rail's Tay Bridge timeline, 1879](https://www.networkrail.co.uk/who-we-are/our-history/iconic-infrastructure/the-history-of-the-tay-bridge-dundee/). The other date and the film are documented by the [University of Washington](https://www.washington.edu/news/2013/03/04/lost-and-found-films-the-tacoma-narrows-bridge-and-more-1940/) and [Washington State DOT](https://www.wsdot.wa.gov/tnbhistory/art-continues.htm). For the location see [Dundee City Council, map on PDF p. 10](https://dundeecity.gov.uk/sites/default/files/publications/publication_174.pdf#page=10). Grade only the year. Predeclare A as the sole supporting passage for the complete claim that the Tay Bridge fell in 1879.

**Question.** When did the Tay Bridge collapse?

| | Passage | Role |
| --- | --- | --- |
| A | The first Tay Bridge fell in a storm on 28 December 1879 while a train was crossing. | Contains the answer |
| B | The Tacoma Narrows bridge collapse of 7 November 1940 was filmed, and the film of the bridge collapse is shown to engineers. | Plausible distractor |
| C | Dundee is a city on the north bank of the Firth of Tay. | Irrelevant to the date |

A says "fell" where the question says "collapse". B repeats two of the question's words and gives a date, for another bridge.

## 3. Lexical scoring

[Murphy, PDF p. 55, sec. 1.5.4.2](https://probml.github.io/pml-book/book1.html) motivates inverse document frequency and explains why term weights alone miss semantic similarity. BM25 adds a saturating dependence on within-document counts. Give each query term a weight that grows with its rarity and a factor that grows with its count in the passage, but with a ceiling. Robertson and Zaragoza (pp. 25-30, Eqs. 3.10-3.15) arrive at

$$
s(q,z)=\sum_{t\in q}\operatorname{idf}(t)\,\frac{f_{t,z}}{k_1\big((1-b)+b\,|z|/\bar\ell\big)+f_{t,z}},
$$

where $f_{t,z}$ counts term $t$ in $z$, $|z|$ is the passage length and $\bar\ell$ the mean length.

- **Saturation.** For $k_1=1.2$ and average length the factor is 0.455, 0.625, 0.769 and 0.870 at counts 1, 2, 4 and 8. Under their model a term's count matters only as evidence that the passage is about the term, so its contribution has a limit (p. 26).
- **Length.** A long passage may be verbose, which argues for dividing by length, or may cover more, which argues against. The parameter $b\in[0,1]$ interpolates (p. 29).
- **Rarity.** Without relevance judgements the weight reduces to $\log\frac{M-n_t+0.5}{n_t+0.5}$, with $n_t$ the number of passages containing $t$ (p. 19, Eq. 3.3). It is negative for a term in more than half of the passages. In our corpus "tay" and "bridge" would get $-0.511$. The example uses the positive variant $\log\!\big(1+\frac{M-n_t+0.5}{n_t+0.5}\big)$, as specified in [Lucene 9.12.3, BM25Similarity.idf](https://lucene.apache.org/core/9_12_3/core/org/apache/lucene/search/similarities/BM25Similarity.html#idf(long,long)). The calculation uses exact lengths. Do not promise bitwise agreement with a search engine's stored length norms.
- **Parameters.** The model gives no guidance on $b$ and $k_1$. The survey reports $0.5<b<0.8$ and $1.2<k_1<2$ as reasonable in many settings (p. 30). DPR's baseline used $b=0.4,k_1=0.9$, tuned on development sets (p. 5, footnote 9).

**Worked numbers (ours).** Use exactly these hand-selected lower-case tokens for the lexical baseline, without stemming. This list resolves what counts as a word in the dated passages.

~~~text
A  first tay bridge fell storm 28 december 1879 train crossing
B  tacoma narrows bridge collapse 7 november 1940 film bridge collapse shown engineers
C  dundee city north bank firth tay
~~~

The query is {tay, bridge, collapse}. The passage lengths are 10, 12 and 6, with mean 9.33. The idf values are 0.470, 0.470 and 0.981. With $k_1=1.2,b=0.75$ the scores are A 0.415, B 0.839 and C 0.250. The ranking is B, A, C. At $K=1$ the retriever misses, and at $K=2$ it hits.

The miss has an exact cause. A never contains the rarest query term, and no exact-match score can credit "fell" for "collapse". The same property is a strength when the question contains a rare name, a part number or an error code. An inverted index evaluates only passages that share a term with the query.

## 4. Dual-encoder scoring

Embed the question and each passage separately and score by a dot product, $s(q,z)=E_Q(q)^\top E_P(z)$. This is [the two-tower model of CLIP](../../book/chapters/clip.mdx) with passages in place of images. DPR uses two BERT-base networks and the class-token output of width 768 ([p. 3, Eq. 1](https://arxiv.org/pdf/2004.04906#page=3)). Because the score separates, all passage vectors can be computed before any question arrives. A network that reads question and passage together can score them more accurately, but would have to run on every pair (p. 3).

**Training.** The loss is [InfoNCE](../../book/chapters/infonce.mdx) for one positive passage and a set of negatives (p. 3, Eq. 2). With $B$ pairs in a batch the other $B-1$ passages act as negatives. DPR adds a passage that BM25 ranks high and that lacks the answer. On the Natural Questions development set, top-20 accuracy is 69.1 with 7 in-batch negatives, 73.0 with 127, and 78.0 with 127 plus 128 shared BM25 negatives, one contributed by each question ([p. 6, Table 3](https://arxiv.org/pdf/2004.04906#page=6)). Passage B is such a hard negative for our question. The two-tower argument about false negatives in `noise` applies here as well, since an unlabelled passage may also answer.

**Worked score and real ranking.** With invented vectors $q=(0.9,0.4)$, $A=(0.8,0.5)$, $B=(0.2,0.9)$ and $C=(0.6,0.1)$, the scores are $0.72+0.20=0.92$, $0.18+0.36=0.54$ and $0.54+0.04=0.58$. Apply the same operation to the real 768-coordinate vectors in [the check](rag-check.py). The single-Natural-Questions DPR checkpoints in section 5 give 72.2929 for A, 57.4562 for B and 58.3531 for C. The inputs are the unabridged strings in section 2, without titles. Use the unnormalised class-token dot product. The scale differs from a CLIP cosine and from BM25, so compare ranks.

For the one question, the [gallery hit rate](../../book/chapters/metrics.mdx#L23-L30) is $\mathbf1[A\in\mathrm{top}\text{-}K]$. BM25 gives 0 then 1 at $K=1,2$. DPR gives 1 then 1. Set recall also takes these values because there is one gold passage. With two interchangeable supports and one retrieved, the hit would be 1 and set recall $1/2$. Fix document id as the tie break. This small test establishes the scores for these strings. It cannot identify which training examples or which words made the towers succeed.

**Measured comparison.** Top-20 accuracy on test questions, the percentage of questions with an answer string among the first 20 passages:

| Questions | BM25, DPR paper | BM25, replication | DPR (multi) | Hybrid, replication |
| --- | ---: | ---: | ---: | ---: |
| Natural Questions | 59.1 | 62.9 | 79.4 | 82.6 |
| TriviaQA | 66.9 | 76.4 | 78.8 | 82.6 |
| WebQuestions | 55.0 | 62.4 | 75.0 | 77.1 |
| CuratedTREC | 70.9 | 80.7 | 89.1 | 90.1 |
| SQuAD | 68.8 | 71.1 | 51.6 | 75.1 |

Sources: [Karpukhin et al., p. 5, Table 2](https://arxiv.org/pdf/2004.04906#page=5) and [Ma et al., p. 5, Table 1](https://arxiv.org/pdf/2104.05740#page=5), with the normalised hybrid. Three lessons follow.

1. The dense model wins on four sets, and lexical matching wins on SQuAD. DPR's authors point out that SQuAD annotators wrote questions while looking at the passage, which creates word overlap, and that its passages come from only about 500 articles (p. 5).
2. The replication found a stronger lexical baseline. An independent implementation raised BM25's top-20 accuracy by nearly seven points on average, and could not find out why, because the baseline code was not released (Ma et al., p. 5).
3. The two methods find different passages. The Jaccard overlap of their top 20 is only 6.1% on Natural Questions (Ma et al., p. 6, Table 2). A weighted sum of the scores beats either alone there. In [the original Table 2](https://arxiv.org/pdf/2004.04906#page=5), the hybrid with multi-dataset DPR fell from 79.4 to 78.0 on Natural Questions but rose from 51.6 to 66.2 on SQuAD.

**Outside the training domain.** BEIR tests retrievers on 18 datasets without retraining. Averaged against BM25's nDCG@10, DPR scores 47.7% lower, the dense model TAS-B 2.8% lower, and BM25 followed by a cross-encoder that rereads the top 100 scores 11% higher ([Thakur et al., pp. 7-8, Table 2](https://arxiv.org/pdf/2104.08663#page=7)). On a one-million-document DBPedia sample, BM25 plus cross-encoder took an estimated 450 ms per query on one Tesla V100, against 19 ms for DPR and 14 ms for TAS-B ([p. 8, Table 3](https://arxiv.org/pdf/2104.08663#page=8)). The benchmark has its own bias. On TREC-COVID 31.8% of TAS-B's top ten had never been judged, against 6.4% for BM25, and unjudged counts as irrelevant. After the missing judgements were added, ANCE rose from 0.654 to 0.735 and passed BM25 at 0.668 (p. 9, Table 4). These are models of 2021.

**When to use which (synthesis).** Start with BM25 when there are no training pairs, when queries contain exact identifiers, or as a baseline in every case. Use a dense model when questions and passages use different words and the domain resembles its training data. Combine them when both are available. Add a reranker when the right passage is often in the top 100 but not in the top 5 and the latency is acceptable.

## 5. Three evidence conditions

Hold the generator, the instructions and the decoding fixed. Change only the evidence.

1. **No passage.** What does the model answer from its weights?
2. **Retrieved passages.** The real system.
3. **The supporting passage.** Supply A alone by hand. This measures the generator given this support with no distractors. To isolate a change of rank, hold the set and its size fixed and permute its order.

Record three separate outcomes for each question. *Evidence recall* asks whether a supporting passage is among the $K$. *Correctness* asks whether the answer is right. *Support* asks whether the cited text implies the answer.

**Measured with one fixed generator.** Local CPU run on 2026-12-30, PyTorch 2.15.0+cu132, Transformers 4.57.3, FP32 evaluation, three threads. Run `python3 .sources/packs/rag-check.py --models DIR` in that environment. The ordinary check needs only the standard library. Place the following files from the pinned releases in the three local subdirectories of `DIR`. No training, title prefix, examples, sampling or query rewrite.

- [question](https://huggingface.co/facebook/dpr-question_encoder-single-nq-base/tree/d04a52f6d2f96c60117a925e8c24c4043a75f265) and [ctx](https://huggingface.co/facebook/dpr-ctx_encoder-single-nq-base/tree/bb21a3c2b1656d60c6a8e920283bc40dabddadb8) each use `config.json`, `vocab.txt` and `pytorch_model.bin`. The loaders ignore unused BERT dense pooler weights. There were no missing or mismatched encoder parameters.
- [flan](https://huggingface.co/google/flan-t5-small/tree/0fc9ddf78a1e988dac52e2dac162b0ede4fd74ab) uses `model.safetensors`, `config.json`, `generation_config.json`, `tokenizer.json`, `tokenizer_config.json` and `special_tokens_map.json`. Use greedy decoding, one beam, at most 24 new tokens. This is a prompted encoder-decoder. Section 9 separately prices a causal decoder.

Insert one line per passage, `[A] ` followed by A's full text and likewise for B and C. Keep the blank line for no evidence. Here is the template.

~~~text
Give the year and cite the passage in brackets.
{evidence}
Question: When did the Tay Bridge collapse?
Answer:
~~~

Use the unique four-digit year for correctness, retain the raw answer and require an explicit id whose text entails the claim for citation support. A missing citation earns zero on that requirement. No citation precision can be computed when no citation was emitted. These rows are one question under different inputs, not independent test questions.

| Condition | Ordered ids | Raw output | Evidence hit | Year correct | Supported citation |
| --- | --- | --- | ---: | ---: | ---: |
| No text | empty | 1898 | 0 | 0 | 0 |
| BM25, one | B | 7 November 1940 | 0 | 0 | 0 |
| BM25, two | B A | 7 November 1940 | 1 | 0 | 0 |
| Gold alone, also DPR at one | A | 28 December 1879 | 1 | 1 | 0 |
| DPR, two | A C | 28 December 1879 | 1 | 1 | 0 |
| Order control | A B | 7 November 1940 | 1 | 0 | 0 |
| Irrelevant alone | C | 2001 | 0 | 0 | 0 |

Replacing B by A fixes the year at one passage. Adding A after B fixes recall alone. Moving A first still fails, while replacing B by C at the same rank succeeds. Thus a different selection can help even when A is already present. The generator never cites anything. Giving it A cannot by itself fix citation compliance here. The reader should not silently insert a reference into its output.

Use two explicitly hypothetical answers to practise the judgement the run never elicited. With only B, `1879 [B]` scores (0,1,0) because B dates a different bridge. With A, `1879 [A]` scores (1,1,1). A closed-book answer of `1879` is also possible. These are logical cases. The measured closed-book answer was wrong.

Support is a relation between text and claim and says nothing about truth. If the collection contains a false statement, a supported answer can be wrong. Rashkin et al. define attribution by asking whether a generic hearer would affirm "According to P, s" for the interpreted sentence s ([p. 10, Definition 8](https://arxiv.org/pdf/2112.12870#page=10)). Support also does not prove cause. To test whether the passage was used, change it and see whether the answer changes. Longpre et al. do this by replacing the answer entity in the passage, as in section 8.

**The accounting identity (ours, elementary).** Let $R$ be the fraction of questions with a supporting passage among the $K$. Let $a_{\text{hit}}$ and $a_{\text{miss}}$ be the accuracies on the questions with and without one. Conditioning gives

$$
\text{accuracy}=R\,a_{\text{hit}}+(1-R)\,a_{\text{miss}} .
$$

If a perfect retriever turned every miss into a hit, and the generator did as well on those questions as on the present hits, accuracy would rise by $(1-R)(a_{\text{hit}}-a_{\text{miss}})$ to $a_{\text{hit}}$. That assumes the existing hits are unaffected as well. Even then the remaining error can reflect generation, ambiguous evidence, other passages or grading. The assumption can fail, since missed questions may be harder. The third condition measures an alternative input. To test the assumption on a dataset, compare gold-only accuracy on the original hits and misses separately. For empty groups use joint counts, since the corresponding conditional mean is undefined.

**Worked on published data.** Mallen et al. gave GPT-3 davinci-003 the top passage from the retriever Contriever for each question of PopQA ([p. 7, Table 1](https://arxiv.org/pdf/2212.10511#page=7)). The cells give the share of questions and, in brackets, the fraction whose passage contains the answer.

| | Right without passage | Wrong without passage |
| --- | --- | --- |
| Right with passage | 24% (0.83) | 17% (0.88) |
| Wrong with passage | 10% (0.14) | 49% (0.11) |

Accuracy rises from 34% to 41%, the net of 17 points gained and 10 lost. Overall recall is $0.24(0.83)+0.17(0.88)+0.10(0.14)+0.49(0.11)=0.417$, which matches the 0.42 they report. Accuracy is $0.349/0.417=84\%$ on hits and $0.061/0.583=10\%$ on misses. Holding those conditional rates fixed gives a hypothetical 84% at full string recall. This extrapolation is neither a measured oracle score nor a bound. About 6 points of the 41 are correct answers with a string miss. The percentages are rounded in the source, so the derived values are good to about a point. The hit is a string match, which can count a passage that mentions the answer without supporting it.

## 6. The latent-document model

Lewis et al. do not place the $K$ passages in one prompt. They treat the passage as an unobserved variable and sum over it ([p. 3](https://arxiv.org/pdf/2005.11401#page=3)). The retriever supplies a distribution

$$
p(z\mid x)=\frac{\exp s(x,z)}{\sum_{z'\in\text{top-}K}\exp s(x,z')} ,
$$

and the generator reads $x$ with one passage at a time. The two models are

$$
p_{\text{seq}}(y\mid x)=\sum_z p(z\mid x)\prod_i p(y_i\mid x,z,y_{<i}),
\qquad
p_{\text{tok}}(y\mid x)=\prod_i\sum_z p(z\mid x)\,p(y_i\mid x,z,y_{<i}).
$$

[Lewis, p. 3](https://arxiv.org/pdf/2005.11401#page=3) writes a truncated sum over the collection. The formulas here define a proper mixture by renormalising on the same shortlist for both models. They agree for a single scored token, or for any length at $K=1$. A scored end token counts as another token.

**How they differ (ours).** By the chain rule, the sequence model's own next-token probability is

$$
p_{\text{seq}}(y_i\mid x,y_{<i})=\sum_z p(z\mid x,y_{<i})\,p(y_i\mid x,z,y_{<i}),
$$

where $p(z\mid x,y_{<i})$ is the posterior weight after the tokens so far. The token model uses the prior weight $p(z\mid x)$ at every step. So the sequence model favours passages that explain the beginning of the answer, and the token model can change passage at each token.

**Example (ours).** Two passages have prior weights 0.6 and 0.4. A two-token answer has first-token probabilities 0.9 and 0.1 under the two passages, and second-token probabilities 0.1 and 0.9. The sequence model gives $0.6(0.09)+0.4(0.09)=0.09$. The token model gives $0.58\times0.42=0.2436$. Check through the posterior: after the first token the first passage has weight $0.54/0.58=0.931$, the second token has probability $0.931(0.1)+0.069(0.9)=0.155$, and $0.58\times0.155=0.09$. Mixing helps when an answer needs two facts from two passages. It also gives weight to a combination that no passage states, such as the bridge of one passage with the date of another.

**The learning signal.** For a fixed target $y$ write $\ell_z=p(y\mid x,z)$ and $\pi_z=p(z\mid x)$. Hold the top-$K$ set and the generator likelihoods fixed and assume positive total likelihood. Differentiating across a tie that changes the set needs a separate argument. [Guu et al., REALM, p. 5, "What does the retriever learn?"](https://arxiv.org/pdf/2002.08909#page=5) give the same coefficient on the gradient of each retrieval score. In the sequence model

$$
\frac{\partial}{\partial s_z}\log\sum_{z'}\pi_{z'}\ell_{z'}=\frac{\pi_z\ell_z}{\sum_{z'}\pi_{z'}\ell_{z'}}-\pi_z=p(z\mid x,y)-p(z\mid x).
$$

Passages that made the correct answer more likely than average are pulled up, with no label saying which passage was right. With prior $(0.6,0.4)$ and likelihoods $(0.02,0.5)$ the evidence is 0.212, the posterior is $(0.057,0.943)$ and the gradient is $(-0.543,0.543)$. The proof is the quotient rule with $\partial\pi_{z'}/\partial s_z=\pi_{z'}(\mathbb 1[z=z']-\pi_z)$. Put it in the appendix. The form is the same as responsibility minus mixing weight in `em`.

A positive gradient raises the score in log-likelihood ascent on the logits. For a negative log-likelihood reverse both signs. Within a fixed shortlist the gradients sum to zero, and at $K=1$ the retrieval gradient always vanishes. A passage outside the shortlist receives no direct score gradient through this truncated sum. For the token model apply the same derivative to each per-token log mixture and sum. Each term uses the original prior and that token's conditional likelihood given its observed prefix.

If the generator ignores the passage, all $\ell_z$ are equal, the posterior equals the prior and the retriever receives no gradient. This is consistent with a failure the authors report. On story generation the retriever came to return the same documents for every input, and the generator learned to ignore them (p. 19, Appendix H). Their explanation is less need for facts or weaker gradients from long targets. The derivation here is our reading and not theirs.

Training updates the question encoder and BART. The passage encoder and index stay fixed, since changing them would require re-embedding the collection (p. 4). The retriever starts from DPR, which had already been trained on labelled question and passage pairs. So "no supervision on what to retrieve" holds for the fine-tuning step only (pp. 3 and 5).

**Decoding, for the appendix.** The token model has an ordinary next-token distribution and works with beam search. The sequence model's next-token mixture depends on the prefix posterior derived above. Reusing the prior would change the model. Lewis et al. run a beam per passage and then either score every candidate under every passage, "Thorough Decoding", or treat missing scores as zero, "Fast Decoding" (p. 4).

## 7. Passages in a prompt

The common system today concatenates the $K$ passages with the question and generates once from $p(y\mid x,z_1,\ldots,z_K)$. There is no sum over passages and no weight $p(z\mid x)$. Attention decides how the passages combine. Here the prompt omits scores, so the retrieval system influences the answer through passage choice and order.

| | Latent-document model | Fusion-in-Decoder | Prompt |
| --- | --- | --- | --- |
| Generator reads | one passage per pass | each passage in the encoder, all in the decoder | all together |
| Combining rule | weighted sum of probabilities | cross-attention | self-attention |
| Retriever learns from the answer | yes, question side | no | no |
| Attention growth with $K$ | linear | linear in the encoder | quadratic term |
| Order of passages | no effect | within-passage positions restart | can change the answer |

Sources: Lewis pp. 3-4 and [Izacard and Grave, pp. 2-3](https://arxiv.org/pdf/2007.01282#page=2). The entries for the prompt follow from its definition. The last row for Fusion-in-Decoder follows from encoding each passage separately. Its decoder still sees a concatenation, so exact invariance depends on the position scheme, which was not checked. Omit that cell if space is short.

Pseudocode for the page:

~~~text
index  = [E_P(z) for z in collection]          # [M, d], once
top    = K largest of E_Q(q) . index           # or BM25, or both
prompt = instructions + numbered top passages + question
answer = generate(prompt)                      # asks for [i] after each claim
log(question, top ids and scores, answer, citations)
~~~

The log is what makes the three outcomes measurable later. Passages are untrusted text. Refer to the section `trust` of `agents-tools` for instructions hidden in retrieved text.

## 8. Evidence

**What the 2020 model gained.** [Lewis et al., p. 6, Table 1](https://arxiv.org/pdf/2005.11401#page=6) report exact match of 44.5 on open Natural Questions for RAG-Sequence and 44.1 for RAG-Token, against 41.5 for DPR with an extractive reader and 36.6 for the closed-book T5-11B with extra pre-training (p. 6, Table 1). RAG gave a correct answer for 11.8% of the questions whose retrieved documents did not contain it (p. 6). This counts answer-string misses. A paraphrase or deduction can still supply support. Replacing the learned retriever by BM25 lowered development accuracy from 44.0 to 31.8 for the sequence model. On three-way FEVER fact checking BM25 was better, 75.1 against 74.5 ([p. 8, Table 6](https://arxiv.org/pdf/2005.11401#page=8)). Report both.

**Changing the collection changes the answer.** With questions about 82 world leaders who had changed between 2016 and 2018, a 2016 index gave 70% correct for 2016 leaders and a 2018 index 68% for 2018 leaders. Mismatched indices gave 12% and 4% (pp. 7-8). Holding the weights fixed shows that the index affected the distribution of answers. It does not attribute every individual answer to a particular passage. It is the strongest reason to use retrieval for facts that change.

**Rare facts.** On PopQA the 4,000 least popular questions were answered correctly 15%, 16% and 19% of the time by GPT-Neo 6B, GPT-NeoX 20B and GPT-3 davinci-003 without retrieval, so scale helped little there ([Mallen et al., p. 5](https://arxiv.org/pdf/2212.10511#page=5)). Retrieval helped most for unpopular entities. For popular ones it was no better or worse (p. 7). The authors therefore retrieve only when popularity is low.

**More passages.** Fusion-in-Decoder improved up to 100 passages, by 3.5% on Natural Questions and 6% on TriviaQA from 10 to 100, after training for that input (p. 5). Prompted models behaved differently. Liu et al. found that going from 20 to 50 passages gained about 1.5% for GPT-3.5-Turbo and 1% for Claude 1.3, while recall kept rising ([p. 10, Figure 11](https://arxiv.org/pdf/2307.03172#page=10)). Lewis's token model peaked at 10 (p. 8). Whether more passages help depends on how the generator was trained to use them.

**Distractors.** Cuconasu et al. place the gold passage next to the question and add high-scoring passages without the answer. For Llama 2 7B accuracy falls from 0.564 with the gold passage alone to 0.428 with one distractor and 0.378 with 18 ([p. 6, Table 1, "Near"](https://arxiv.org/pdf/2401.14887#page=6)). The same number of *random* passages does less harm to that model at the same position: 0.486 with one, and 0.559 with 18, which is close to the gold passage alone (Table 2). So similarity to the question can make a wrong passage more harmful. The authors report that adding random passages can raise accuracy. Effects differ by model. Falcon does not gain in the gold setting (p. 8). Do not recommend padding a prompt with noise on this evidence, which covers four small models of 2023 and string-match grading.

**Conflicts with the weights.** Longpre et al. replace the answer in the passage by another entity of the same type and keep only questions the model had answered correctly. A T5 reader trained on Natural Questions still gave the old, memorised answer up to 20% of the time, and the new answer rarely more than half of the time (p. 5, [Figure 3](https://arxiv.org/pdf/2109.05052#page=5)). The share $p_o/(p_o+p_s)$ of old answers grew with model size, from under 15% to at least 50% on familiar questions (p. 6, Figure 5). Better retrieval during training lowered it (p. 6, Figure 6). A supporting passage therefore does not guarantee a supported answer.

**Citations.** ALCE measures whether citations support the statement. *Citation recall* of a statement is 1 if its cited passages together entail it. *Citation precision* penalises a citation that neither supports the statement alone nor is needed by the others ([Gao et al., p. 4](https://arxiv.org/pdf/2305.14627#page=4)). Entailment is judged by a trained model, so the metric inherits its errors. On ASQA, ChatGPT with 5 passages had exact-match recall 40.4, citation recall 73.6 and precision 72.5. The same model without passages, with citations attached afterwards, had exact-match recall 38.3 but citation recall 26.7 (p. 6, Table 4). On ELI5 the closed-book model had higher claim recall, 18.6 against 12.0, and had citation recall 15.5 against 51.1 (p. 7, Table 6). Correctness and support are different measurements, as section 5 argued.

**Retrieval quality and answer quality.** Karpukhin et al. found that higher retrieval accuracy usually gave better answers (p. 8, Table 4). In the replication, adding BM25 to DPR raised top-20 recall on Natural Questions by three points and left the answer score at 41.2 (Ma et al., p. 6, Table 3). Gains in $R$ pass through only if the reader uses the new hits.

## 9. Cost of sending more passages

Use the two-term prefill count from [long-context](../../book/chapters/long-context.mdx), with $2PN$ operations for the weights and $2dLN^2$ for causal attention, on its model with $P=8\cdot10^9$, $d=4096$, $L=32$ and 128 KiB of cache per token. Take 150 tokens for a 100-word passage with its title. That is our round figure.

| Passages | Tokens | Weights | Attention | Cache |
| ---: | ---: | ---: | ---: | ---: |
| 5 | 750 | $1.2\cdot10^{13}$ | $1.5\cdot10^{11}$ | 94 MiB |
| 20 | 3,000 | $4.8\cdot10^{13}$ | $2.4\cdot10^{12}$ | 375 MiB |
| 100 | 15,000 | $2.4\cdot10^{14}$ | $5.9\cdot10^{13}$ | 1,875 MiB |

Up to a few dozen passages the cost is close to linear. At 100 passages attention is a fifth of the work. Different questions bring different passages, so a prefix cache helps only with the fixed instructions, unless popular passages recur in the same order. Every decoding step also reads the longer cache.

The table ignores fixed text. For an existing prompt of $N_0$ tokens and $m$ extra tokens, subtract the two prefill estimates to obtain $2Pm+2dL(2N_0m+m^2)$. The cross term charges each new query for reading earlier keys. Adding a single 150-token passage after 3,000 tokens gives $2.4\cdot10^{12}$ weight FLOPs, about $2.42\cdot10^{11}$ attention FLOPs and 18.75 MiB more cache. This is a prefill estimate for full causal attention with the given head layout. It excludes retrieval, reranking and decoding.

The other side of the account is the search. [DPR, pp. 4 and 7](https://arxiv.org/pdf/2004.04906#page=4) describes 21,015,324 passages and reports search timings. At 768 four-byte numbers each the vectors take 64.6 GB, and an exact search takes $1.6\cdot10^{10}$ multiply-accumulates per question. That is about 32.3 billion FLOPs at two FLOPs per multiply-accumulate, or the weight arithmetic of two prompt tokens. An exhaustive scan also has to read the vectors. Lewis et al. report about 100 GB of CPU memory for the index and 36 GB after compression ([p. 17](https://arxiv.org/pdf/2005.11401#page=17)). DPR reports 995 questions per second for approximate search on one server, 8.8 hours on 8 GPUs to embed the passages and 8.5 hours to build the index, against about 30 minutes for a Lucene index (p. 7). An approximate index can itself miss a passage that exact search would find, so measure its recall against exact search.

Choose $K$ on held-out questions by plotting evidence recall, correctness, support and latency together. Recall cannot fall as $K$ grows for a fixed ranking. The others can.

## 10. Limits

- Hit rate by string match overstates support when the string occurs in another context, and understates it when the wording differs. DPR's Table 2 caption describes the measure as a percentage of passages. The measure is the percentage of *questions* with at least one hit, as Ma et al. define it (p. 4).
- Splitting text into 100-word blocks can separate a fact from what it refers to. DPR prepends the article title (p. 4) and found no gain from overlapping blocks (footnote 5). No controlled study of splitting was collected here.
- An answer that needs a chain of facts may need a second search whose query depends on the first result. This is where `agents-tools` begins.
- A question that has no answer in the collection still retrieves $K$ passages. The system needs a way to abstain. Lewis et al. tried a null document and saw no improvement on their tasks (p. 18), which does not settle the question for others.
- Most results here use English Wikipedia and short factual answers.
- The comparison with very long prompts keeps changing with models. Date any claim.

## 11. Check yourself

1. **The answer is right and the retrieved passages do not contain it. Is the system working?** A string miss leaves open paraphrase, inference, memorisation and guessing. Check entailment, compare a closed-book run and test a controlled change of the supporting fact.
2. **Recall at 5 is 0.9 and accuracy is 0.55, with accuracy 0.6 on hits. What can a perfect retriever add?** Under stable conditional rates the gain is $0.6-0.55=0.05$. If the current hits stay unchanged and all misses become correct, the gain is $0.10-0.01=0.09$. (Accuracy on misses is $(0.55-0.54)/0.1=0.1$.)
3. **Why does BM25 rank passage B first?** It contains the rarest query term twice, and A uses a different word for the same event.
4. **Can recall at $K$ rise while accuracy falls as $K$ grows?** Yes. New hits may be fewer than the answers lost to distractors.
5. **All passages give the correct answer the same likelihood. What does the retriever learn in the latent model?** Nothing from this example. The posterior equals the prior.
6. **New setting. A company replaces its handbook. Which part of the system changes, and which test shows that it worked?** Re-embed and re-index the new text. Keep the model weights fixed. Ask questions whose answers changed, and check that the new answers appear and cite the new text, as in Lewis's index swap.

## 12. Figures

All are in `public/figures/rag/`, under 100 KB and checked at 390 px.

| File | Caption to use | Source |
| --- | --- | --- |
| `karpukhin20-fig1-topk-by-train-size.webp` | Fraction of development questions with an answer among the first $k$ passages. The dense retriever passes this paper's BM25 baseline with 1,000 training questions. A later replication found a stronger baseline. | [Karpukhin et al., Figure 1, p. 5](https://arxiv.org/pdf/2004.04906#page=5) |
| `lewis20-fig3-left-nq-em-by-k.webp` | Exact match on Natural Questions as more documents are used at test time. The sequence model levels off and the token model peaks near ten. The axis covers about five points. | [Lewis et al., Figure 3, left, p. 8](https://arxiv.org/pdf/2005.11401#page=8) |
| `gao23-fig3-citation-recall-precision.webp` | Scoring citations. A statement counts as supported if its cited passages together entail it, and a citation counts as irrelevant if it neither supports the statement alone nor is missed when removed. | [Gao et al., Figure 3, p. 4](https://arxiv.org/pdf/2305.14627#page=4) |
| `liu23-fig5-20-docs-position.webp` | Accuracy for six models as the one useful passage moves through 20. | [Liu et al., Figure 5, middle, p. 5](https://arxiv.org/pdf/2307.03172#page=5) |

Use the first three. The fourth repeats what `long-context` already plots, so keep it only for a comparison across models. Draw two ourselves: the three passages ranked by the two scorers, and the 2 by 2 table from Mallen et al. as an area diagram with hits shaded.

## 13. New source keys

`lostmiddle` exists. Register the rest in `src/sources.json` with an `opened` date.

| Key | Title, authors, year | URL |
| --- | --- | --- |
| `rag` | Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks, Lewis et al., 2020 | https://arxiv.org/pdf/2005.11401 |
| `dpr` | Dense Passage Retrieval for Open-Domain Question Answering, Karpukhin et al., 2020 | https://arxiv.org/pdf/2004.04906 |
| `bm25` | The Probabilistic Relevance Framework: BM25 and Beyond, Robertson and Zaragoza, 2009 | https://www.staff.city.ac.uk/~sbrp622/papers/foundations_bm25_review.pdf |
| `dpr-replication` | A Replication Study of Dense Passage Retriever, Ma et al., 2021 | https://arxiv.org/pdf/2104.05740 |
| `beir` | BEIR: A Heterogeneous Benchmark for Zero-shot Evaluation of Information Retrieval Models, Thakur et al., 2021 | https://arxiv.org/pdf/2104.08663 |
| `fid` | Leveraging Passage Retrieval with Generative Models for Open Domain Question Answering, Izacard and Grave, 2020 | https://arxiv.org/pdf/2007.01282 |
| `alce` | Enabling Large Language Models to Generate Text with Citations, Gao et al., 2023 | https://arxiv.org/pdf/2305.14627 |
| `popqa` | When Not to Trust Language Models, Mallen et al., 2023 | https://arxiv.org/pdf/2212.10511 |
| `noise-rag` | The Power of Noise: Redefining Retrieval for RAG Systems, Cuconasu et al., 2024 | https://arxiv.org/pdf/2401.14887 |
| `conflicts` | Entity-Based Knowledge Conflicts in Question Answering, Longpre et al., 2021 | https://arxiv.org/pdf/2109.05052 |
| `ais` | Measuring Attribution in Natural Language Generation Models, Rashkin et al., 2021 | https://arxiv.org/pdf/2112.12870 |
| `realm` | REALM: Retrieval-Augmented Language Model Pre-Training, Guu et al., 2020 | https://arxiv.org/pdf/2002.08909 |

## 14. Not opened or not verified

- Manning, Raghavan and Schuetze, *Introduction to Information Retrieval*: the Stanford server refused connections on 2026-12-30. Robertson and Zaragoza cover BM25, and Murphy covers lexical weighting.
- Chen et al. (2017), Voorhees and Tice (1999), Yih et al. (2011) and Contriever were not opened. Credit to them is through the papers above.
- The two-dimensional vectors and hypothetical citation judgements are illustrations. The single-question model run has no statistical power to compare systems.
- Values read from figures: none are quoted. Longpre's percentages come from the text of pp. 5-6.
- Lewis et al. print 728 as the vector width on p. 19, where DPR has 768. Use 768.
- The log-likelihood gradient agrees with REALM p. 5. The prefix posterior follows by conditioning.
- No source later than 2024 was read. The behaviour of current models with many passages is open.

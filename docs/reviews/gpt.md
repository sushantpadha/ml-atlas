PASS - the remaining historical and benchmark claims are supported. Figure reuse terms are listed below.

Checked the equations and causal composition with the earlier review and reran the CPU check. Compared the history with Shannon, Bengio, Mikolov, Vaswani, Liu and the GPT reports. Checked the benchmark values against the GPT-2 report (sections 3-4), GPT-3 (tables 3.2, 3.3 and H.1, section 4), scheduled sampling (table 1), exposure bias (section 6.2), NMT exact search (tables 1-2), and neural text degeneration (table 1). The CPU check passed with a CUDA initialization warning.

Fixed the historical attribution, contamination metric, scope of the masked-model sampling row, and the distinction between empty and short NMT outputs. Removed the unsupported teacher-forcing history and replaced the shuffled-prefix numerical range with the comparison supported by He et al. Added source pointers and the Natural Questions metric label. See the history, size, masked-lm, mode, prompting, limits and appendix sections.

Matched the six retained crops to the source figures. BERT fig. 3, Stahlberg and Byrne fig. 3, and Du et al. fig. 1 have CC BY 4.0 proceedings editions linked in the captions. Reuse permission remains unverified for Bengio et al. fig. 1, Holtzman et al. fig. 2 and Brown et al. fig. 2.1. The Bengio paper carries an author copyright notice, and the two arXiv records list a nonexclusive distribution licence to arXiv.

Metadata for integration. Keep the GPT graph entry unchanged. In book/exercises/gpt.yaml, replace the size recall text with "Compare the first loss with the logarithm of the vocabulary size. A much lower value can suggest a leak." Add these source records to sources.json if absent.

```json
{
  "mikolov10": {
    "title": "Recurrent neural network based language model",
    "authors": "Mikolov et al.",
    "year": 2010,
    "url": "https://www.isca-archive.org/interspeech_2010/mikolov10_interspeech.pdf",
    "bestFor": "Section 2 for the recurrent state in place of a fixed input window",
    "opened": "2026-12-30"
  },
  "liu-wikipedia": {
    "title": "Generating Wikipedia by Summarizing Long Sequences",
    "authors": "Liu et al.",
    "year": 2018,
    "url": "https://arxiv.org/abs/1801.10198",
    "bestFor": "The abstract for the decoder-only architecture",
    "opened": "2026-12-30"
  }
}
```

Strict review for issue #9: read against STYLE.md, no changes needed.

PASS - the case, space and number examples were reproduced with the released encoders.

The earlier review checked Viterbi, vocabulary arithmetic, UTF-8 and the attention ratio. The Python chapter check passed again. Kudo and Richardson and the SentencePiece normalisation guide support the normalised round trip and whitespace rule.

Ran OpenAI CLIP's SimpleTokenizer with its released vocabulary. "May" and "may" both returned [1270]. Ran the OpenAI GPT-2 encoder with the released 124M encoder.json and vocab.bpe. The outputs were [79, 959] for "pier", [17748] for " pier", [33706, 25] for "Answer:", [33706, 25, 220] for "Answer: ", and [33706, 25, 3763] for "Answer: yes". The two number examples gave [10163, 2231, 3134, 4531] and [10163, 2231, 30924]. OpenAI tiktoken 0.14.0 reproduced the GPT-2 results independently.

Fixed the attribution of lowercasing to the tokeniser. Added exact pieces and removed the claim about the frequency of standalone trailing spaces in training. The numbers illustrate place-value alignment across pieces. See the stages and blame sections.

Metadata for integration. Keep the tokenisers graph entry unchanged. In book/exercises/tokenisers.yaml, replace the there recall text with "Treat the space as a symbol and the pieces join back into the normalised text." Add these source records to sources.json.

```json
{
  "clip-tokenizer": {
    "title": "OpenAI CLIP simple tokenizer",
    "authors": "OpenAI",
    "year": 2021,
    "url": "https://github.com/openai/CLIP/blob/d05afc436d78f1c48dc0dbf8e5980a9d471f35f6/clip/simple_tokenizer.py#L121-L129",
    "bestFor": "SimpleTokenizer.encode lowercases text before segmentation",
    "opened": "2026-12-30"
  },
  "gpt2-encoder": {
    "title": "OpenAI GPT-2 encoder",
    "authors": "OpenAI",
    "year": 2019,
    "url": "https://github.com/openai/gpt-2/blob/9b63575ef42771a015060c964af2c3da4cf7c8ab/src/encoder.py",
    "bestFor": "Byte-pair segmentation of spaces and digits with the released vocabulary",
    "opened": "2026-12-30"
  }
}
```

Strict review for issue #9: Rewritten and given an abstract.

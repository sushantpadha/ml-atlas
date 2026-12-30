# MDX

`book/chapters/<id>.mdx` starts with its imports, if any, then the abstract, then only `<Section>` blocks.

```mdx
<Section id="loss" title="The symmetric contrastive loss">

...

</Section>
```

The blocks look like this, with blank lines inside them:

```mdx
<CodeOnly>

~~~text
w = w - eta * g        # [d]
~~~

</CodeOnly>

<details>
<summary>The question?</summary>

The answer.

</details>

<figure><img src="figures/<id>/<name>.webp" alt="..." /><figcaption>...</figcaption></figure>
```

## Links

| Write | To link to |
| --- | --- |
| `<Link id="softmax" />` | A chapter, showing its title and a preview. `<Link id="softmax">the softmax</Link>` shows your words. |
| `<Ref id="loss" />` | A section of this chapter. It prints "Section 4". |
| `[the binary optimum](#/siglip/bias)` | A section of another chapter |

## Citations

- Paraphrase, and cite authors, year and link at the claim, with a section or page where possible. Every number, date, benchmark and recommended threshold has a citation or comes from `checks/<id>.py`.

A citation is a Markdown link, as in `[Frome et al. (2013), section 3](https://...)`. The bibliography finds these links by their address, so each needs a record in `book/sources.json`. "Propose a source" in `docs/style/sources.md` says how to add one. The check accepts `<Cite id="...">`, but the app has no such component, so do not use it.

## Rules

`npm run check` tests links, math, code samples and the number of hidden answers. A pseudocode block has at most 19 lines. A `full` chapter needs at least three `<details>` blocks and a `standard` one needs at least one. The check misses these:

- Keep existing section ids, because the reader's notes depend on them. The app numbers the sections.
- Follow the symbols in [notation](../../book/notation.md). Use ASCII prose, straight quotes and sentence case.
- Write code in PyTorch, and GPU code in CUDA C++ or Triton. Say on the page when GPU code has not been run.
- Fence pseudocode with `~~~text`, and samples with `~~~python`, copied verbatim from `checks/<id>.py`. The check skips other fences. Wrap both in `<CodeOnly>`.
- Keep existing prediction prompts. Leave the A0, A1 and Data exercises unsolved.

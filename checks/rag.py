"""Recompute the numbers of the rag chapter with the standard library.

The optional model run needs PyTorch and Transformers. Its snapshots are pinned in .sources/packs/rag.md, section 5.
"""
import math

docs = {
    "A": "first tay bridge fell storm 28 december 1879 train crossing",
    "B": "tacoma narrows bridge collapse 7 november 1940 film bridge collapse shown engineers",
    "C": "dundee city north bank firth tay",
}
query = "tay bridge collapse".split()
toks = {k: v.split() for k, v in docs.items()}
N, avg = len(toks), sum(map(len, toks.values())) / len(toks)


def idf(t):
    n = sum(t in d for d in toks.values())
    return math.log(1 + (N - n + .5) / (n + .5))


def bm25(d, k1=1.2, b=.75):
    norm = k1 * (1 - b + b * len(d) / avg)
    return sum(idf(t) * d.count(t) / (norm + d.count(t)) for t in query)


print("lengths", {k: len(v) for k, v in toks.items()}, "mean", avg)
print("idf", {t: round(idf(t), 4) for t in query})
print("rsj idf", {t: round(math.log((N - n + .5) / (n + .5)), 4) for t in query for n in [sum(t in d for d in toks.values())]})
print("bm25", {k: round(bm25(v), 4) for k, v in toks.items()})
print("saturation tf/(1.2+tf)", [round(f / (1.2 + f), 3) for f in (1, 2, 4, 8)])

prior = (.6, .4)
p1, p2 = (.9, .1), (.1, .9)
seq = sum(p * a * b for p, a, b in zip(prior, p1, p2))
tok = sum(p * a for p, a in zip(prior, p1)) * sum(p * b for p, b in zip(prior, p2))
print("sequence", round(seq, 4), "token", round(tok, 4))
like = (.02, .5)
z = sum(p * l for p, l in zip(prior, like))
post = [p * l / z for p, l in zip(prior, like)]
print("evidence", round(z, 4), "posterior", [round(x, 4) for x in post], "gradient", [round(x - p, 4) for x, p in zip(post, prior)])

cells = {"both": (.24, .83), "gain": (.17, .88), "loss": (.10, .14), "neither": (.49, .11)}
recall = sum(w * r for w, r in cells.values())
hit = sum(cells[c][0] * cells[c][1] for c in ("both", "gain"))
right = cells["both"][0] + cells["gain"][0]
print("Mallen: closed", .24 + .10, "with", right, "recall", round(recall, 4))
print("correct given hit", round(hit / recall, 4), "given miss", round((right - hit) / (1 - recall), 4), "correct with miss", round(right - hit, 4))

d, L, P = 4096, 32, 8e9
for k in (5, 20, 100):
    n = 150 * k
    print(k, "passages", n, "tokens", f"linear {2*P*n:.3g} quadratic {2*d*L*n*n:.3g}", "cache MiB", n * 128 / 1024)
v = 21_015_324
print("index GB", round(v * 768 * 4 / 1e9, 2), "exact MACs", f"{v*768:.3g}")
assert [round(bm25(toks[k]), 4) for k in "ABC"] == [.4151, .8393, .2502]
assert math.isclose(seq, .09) and math.isclose(tok, .2436)
assert math.isclose(sum(post), 1)
assert [round(x - p, 3) for x, p in zip(post, prior)] == [-.543, .543]
n0, extra = 3000, 150
assert 2 * P * extra == 2.4e12
assert 2 * d * L * ((n0 + extra)**2 - n0**2) == 241827840000
assert extra * 128 / 1024 == 18.75


# Further numbers printed in the chapter.
assert [round(f / (1.2 + f), 3) for f in (1, 2, 4, 8)] == [.455, .625, .769, .87]
assert [round(idf(t), 3) for t in query] == [.47, .47, .981]
assert round(math.log(1.5 / 2.5), 3) == -.511
toy_q, toy = (.9, .4), {"A": (.8, .5), "B": (.2, .9), "C": (.6, .1)}
assert [round(toy_q[0] * a + toy_q[1] * b, 2) for a, b in toy.values()] == [.92, .54, .58]
replication = (62.9, 76.4, 62.4, 80.7, 71.1)
original = (59.1, 66.9, 55.0, 70.9, 68.8)
assert 6.5 < sum(a - b for a, b in zip(replication, original)) / 5 < 7
assert round(recall, 3) == .417 and round(hit, 3) == .349
assert round(hit / recall, 2) == .84 and round((right - hit) / (1 - recall), 2) == .10
assert math.isclose((.55 - .9 * .6) / .1, .1) and math.isclose(.1 - .1 * .1, .09)
assert [round(2 * P * 150 * k / 10 ** e, 1) for k, e in ((5, 13), (20, 13), (100, 14))] == [1.2, 4.8, 2.4]
assert [round(2 * d * L * (150 * k) ** 2 / 10 ** e, 1) for k, e in ((5, 11), (20, 12), (100, 13))] == [1.5, 2.4, 5.9]
assert [round(150 * k * 128 / 1024) for k in (5, 20, 100)] == [94, 375, 1875]
assert round(v * 768 * 4 / 1e9, 1) == 64.6 and round(v * 768 / 1e10, 1) == 1.6

def run_models(root):
    """Use the three local snapshots listed in section 5 of the pack."""
    import torch
    from transformers import (
        AutoModelForSeq2SeqLM, AutoTokenizer, DPRContextEncoder,
        DPRContextEncoderTokenizer, DPRQuestionEncoder, DPRQuestionEncoderTokenizer,
    )

    torch.set_num_threads(3)
    question = "When did the Tay Bridge collapse?"
    passages = {
        "A": "The first Tay Bridge fell in a storm on 28 December 1879 while a train was crossing.",
        "B": "The Tacoma Narrows bridge collapse of 7 November 1940 was filmed, and the film of the bridge collapse is shown to engineers.",
        "C": "Dundee is a city on the north bank of the Firth of Tay.",
    }

    @torch.inference_mode()
    def encode(folder, model_class, tokenizer_class, strings):
        tokenizer = tokenizer_class.from_pretrained(root / folder, local_files_only=True)
        model, info = model_class.from_pretrained(
            root / folder, local_files_only=True, weights_only=True, output_loading_info=True
        )
        assert not info["missing_keys"] and not info["mismatched_keys"]
        inputs = tokenizer(strings, padding=True, return_tensors="pt")
        return model.eval()(**inputs).pooler_output

    q = encode("question", DPRQuestionEncoder, DPRQuestionEncoderTokenizer, [question])
    c = encode("ctx", DPRContextEncoder, DPRContextEncoderTokenizer, list(passages.values()))
    assert q.shape == (1, 768) and c.shape == (3, 768)
    scores = dict(zip(passages, (q @ c.T)[0].tolist()))
    print("DPR", scores)
    dense = "".join(sorted(scores, key=scores.get, reverse=True))
    lexical = "".join(sorted(toks, key=lambda key: bm25(toks[key]), reverse=True))
    assert (dense, lexical) == ("ACB", "BAC")

    tokenizer = AutoTokenizer.from_pretrained(root / "flan", local_files_only=True)
    model = AutoModelForSeq2SeqLM.from_pretrained(root / "flan", local_files_only=True).eval()
    for ids in ("", lexical[:1], lexical[:2], "A", dense[:2], "AB", "C"):
        evidence = "\n".join(f"[{k}] {passages[k]}" for k in ids)
        prompt = f"Give the year and cite the passage in brackets.\n{evidence}\nQuestion: {question}\nAnswer:"
        inputs = tokenizer(prompt, return_tensors="pt")
        output = model.generate(**inputs, max_new_tokens=24, do_sample=False, num_beams=1)
        print(ids or "none", repr(tokenizer.decode(output[0], skip_special_tokens=True)))


if __name__ == "__main__":
    from argparse import ArgumentParser
    from pathlib import Path

    parser = ArgumentParser()
    parser.add_argument("--models", type=Path, help="Folder with question, ctx and flan snapshots")
    args = parser.parse_args()
    if args.models:
        run_models(args.models)

# Graph-edges

Edges live under `graph-edges` in the front matter of `book/chapter-plans/<id>.md`. Below, "this chapter" is the one whose plan stores the edge.

## Kinds

| Kind | Read it as | Stored in the plan of |
| --- | --- | --- |
| `needs` | This chapter requires the listed one first. | The chapter that comes later |
| `coveredBy` | The listed survey holds this chapter's shared argument and proof. | The satellite |
| `sameIdea` | Both chapters use one idea under two names. It has no direction. | The chapter that is later in `book/order.yaml` |
| `fixes` | This chapter fixes a problem in `to`. | The fix |
| `generalises` | This chapter contains `to` as a case. | The general one |
| `specialCaseOf` | This chapter is a case of `to`. | The special one |
| `tradesOff` | This chapter gains one thing and gives up another, against `to`. | The chapter whose gain and cost `why` describes |
| `replaced` | This chapter took the place of `to`. | The newer one |
| `makesPractical` | This chapter makes `to` affordable to run. | The method that does it |

```yaml
graph-edges:
  needs: [temperature, vit, block]
  coveredBy: [infonce]
  sameIdea:
    - { to: softmax, why: "Each candidate in the batch takes the place of a class." }
  fixes:
    - { to: mqa, why: "Eight groups approached multi-head quality at speed close to MQA.", source: gqa }
```

- `needs` is required and may be empty. `needs` and `coveredBy` are lists of ids. Every other kind takes `to`, `why` and an optional `source`, an id in `book/sources.json`.
- `why` is shown to the reader. It says what carries over and what differs. A `sameIdea` appears in the Connections of both chapters, and the other kinds with a `why` appear on the mega map.
- `needs` alone sets reading order, and it may not form a cycle. Everything a tour chapter needs is also on the tour.
- `coveredBy` is for planning, and the reader does not see it. A chapter may have two.
- Store each edge once.

## Which chapter owns a shared fact

Each fact has one home. The survey named by `coveredBy` proves the shared result, and its satellites link to it. When two surveys need the same result, the one that comes first in `book/order.yaml` proves it, and the other states it and links. A plan may choose otherwise under Left to other chapters.

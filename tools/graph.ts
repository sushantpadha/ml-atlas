import { strict as assert } from "node:assert";
import { existsSync, readdirSync, readFileSync } from "node:fs";
import {
  graph,
  byId,
  parts,
  route,
  pathTo,
  relations,
  relationKinds,
} from "../src/core/graph";
import { book, edgeKey } from "../src/core/book";
import { paths } from "../src/core/paths";
import {
  isChapterStatus,
  requiredReviewVerdict,
  reviewMatchesStatus,
  statusHasText,
} from "../src/core/workflow";
assert.equal(graph.length, byId.size, "duplicate id");
const completed = new Set<string>();
function visit(id: string, stack: string[] = []) {
  assert(!stack.includes(id), "cycle: " + [...stack, id].join(" -> "));
  if (completed.has(id)) return;
  const n = byId.get(id);
  assert(n, "missing " + id);
  assert(
    /^[a-z0-9-]+$/.test(id) && n.question.endsWith("?") && n.title && n.idea,
    id,
  );
  assert(
    n.sources.length && n.sources.every((s) => Object.hasOwn(book.sources, s)),
    id,
  );
  if (n.parent) assert.equal(byId.get(n.parent)?.part, n.part, id);
  for (const link of [...n.sameIdeaAs, ...n.leadsTo])
    assert(byId.has(link.id) && link.why, id);
  for (const key of [...n.needs, ...(n.parent ? [n.parent] : [])])
    visit(key, [...stack, id]);
  if (n.onRoute)
    assert(n.tier === "full" && n.needs.every((k) => byId.get(k)?.onRoute), id);
  completed.add(id);
}
graph.forEach((n) => visit(n.id));
assert.deepEqual(new Set(route), new Set(graph.filter((n) => n.onRoute)));
route.forEach((n, i) =>
  assert(
    n.needs.every((id) => route.slice(0, i).includes(byId.get(id)!)),
    n.id,
  ),
);
assert.equal(route[0].id, "tour");
assert.equal(route.at(-1)?.id, "results");
assert.deepEqual(
  pathTo(
    "scaling",
    new Set(
      pathTo("scaling")
        .slice(0, -1)
        .map((n) => n.id),
    ),
  ).map((n) => n.id),
  ["scaling"],
);
const stops = paths.llm.stops;
assert.equal(new Set(stops).size, stops.length);
stops.forEach((n, i) => {
  assert(n, "Unknown LLM stop " + i);
  assert(existsSync("book/chapters/" + n.id + ".mdx"), "LLM stop " + n.id);
  for (const need of n.needs.map((id) => byId.get(id)!))
    assert(
      ![3, 7].includes(need.part) || stops.slice(0, i).includes(need),
      n.id + " needs " + need.id + " first",
    );
});
for (const { id, part, tier, status, coveredBy, pack } of book.chapters) {
  assert(parts[part] && ["full", "standard", "short"].includes(tier), id);
  assert(isChapterStatus(status), `${id}: unknown status ${status}`);
  assert.equal(
    existsSync("book/chapters/" + id + ".mdx"),
    statusHasText(status),
    `${id} is ${status}, which disagrees with book/chapters/`,
  );
  if (status === "researched") assert(pack || coveredBy.length, id + " needs a research pack");
  const verdict = requiredReviewVerdict(status);
  if (verdict) {
    const reviewPath = "book/reviews/" + id + ".md";
    assert(
      existsSync(reviewPath) &&
        reviewMatchesStatus(status, readFileSync(reviewPath, "utf8")),
      `${id} is ${status}, so ${reviewPath} must start with ${verdict}`,
    );
  }
  assert.equal(pack, existsSync("book/packs/" + id + ".md"), id + " pack");
  assert.equal(new Set(coveredBy).size, coveredBy.length, id + " coveredBy");
  for (const survey of coveredBy)
    assert(byId.has(survey) && survey !== id, `${id} coveredBy ${survey}`);
}
for (const file of readdirSync("book/chapters"))
  if (file.endsWith(".mdx"))
    assert(byId.has(file.slice(0, -4)), file + " has no chapter-plan");
const position = new Map(graph.map((n, i) => [n.id, i]));
const edgeKeys = new Set<string>();
for (const edge of book.edges) {
  const key = edgeKey(edge);
  assert(!edgeKeys.has(key), "repeated edge: " + key);
  edgeKeys.add(key);
  assert(byId.has(edge.to) && edge.to !== edge.from, "unknown chapter: " + key);
  assert(
    (relationKinds as readonly string[]).includes(edge.kind),
    "unknown kind: " + key,
  );
  assert(
    typeof edge.why === "string" && edge.why.trim(),
    "missing reason: " + key,
  );
  assert(
    edge.source === undefined || Object.hasOwn(book.sources, edge.source),
    "unknown source: " + key,
  );
  if (edge.kind === "sameIdea")
    assert(
      position.get(edge.from)! > position.get(edge.to)!,
      "sameIdea belongs in the later chapter's plan: " + key,
    );
}
console.log(
  graph.length,
  "chapters,",
  route.length,
  "tour stops,",
  relations.length,
  "relations",
);

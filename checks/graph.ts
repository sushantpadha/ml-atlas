import { strict as assert } from "node:assert";
import { existsSync, readdirSync, readFileSync, writeFileSync } from "node:fs";
import {
  graph,
  byId,
  parts,
  route,
  pathTo,
  relations,
  relationKinds,
} from "../src/graph";
import { book, edgeKey, readOrder } from "../src/book";
import { paths } from "../src/views";
import sources from "../src/sources.json";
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
    n.sources.length && n.sources.every((s) => Object.hasOwn(sources, s)),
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
  assert(existsSync("src/chapters/" + n.id + ".mdx"), "LLM stop " + n.id);
  for (const need of n.needs.map((id) => byId.get(id)!))
    assert(
      ![3, 7].includes(need.part) || stops.slice(0, i).includes(need),
      n.id + " needs " + need.id + " first",
    );
});
const path = "docs/PROGRESS.md",
  previous = readFileSync(path, "utf8"),
  marker = "<!-- generated -->";
for (const { id, part, tier, status, coveredBy, pack } of book.chapters) {
  assert(parts[part] && ["full", "standard", "short"].includes(tier), id);
  assert(["planned", "drafted", "reviewed", "done"].includes(status), id);
  assert.equal(
    existsSync("src/chapters/" + id + ".mdx"),
    status !== "planned",
    `${id} is ${status}, which disagrees with src/chapters/`,
  );
  if (status === "reviewed" || status === "done")
    assert(
      /^PASS\b/.test(readFileSync("docs/reviews/" + id + ".md", "utf8")),
      id,
    );
  assert.equal(pack, existsSync(".sources/packs/" + id + ".md"), id + " pack");
  assert.equal(new Set(coveredBy).size, coveredBy.length, id + " coveredBy");
  for (const survey of coveredBy)
    assert(byId.has(survey) && survey !== id, `${id} coveredBy ${survey}`);
}
for (const file of readdirSync("src/chapters"))
  if (file.endsWith(".mdx"))
    assert(byId.has(file.slice(0, -4)), file + " has no chapter-plan");
const statuses = new Map(book.chapters.map((c) => [c.id, c.status]));
const table = parts
  .map(
    (p, i) =>
      "\n## " +
      i +
      ". " +
      p +
      "\n\nChapter | Tour | Status\n---|---|---\n" +
      graph
        .filter((n) => n.part === i)
        .map((n) =>
          [n.title, route.indexOf(n) + 1 || "", statuses.get(n.id)].join(" | "),
        )
        .join("\n"),
  )
  .join("\n");
const next = previous.split(marker)[0] + marker + "\n" + table + "\n";
if (process.argv.includes("--write")) writeFileSync(path, next);
else assert(previous === next, "Run npm run progress");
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
    edge.source === undefined || Object.hasOwn(sources, edge.source),
    "unknown source: " + key,
  );
  if (edge.kind === "sameIdea")
    assert(
      position.get(edge.from)! > position.get(edge.to)!,
      "sameIdea belongs in the later chapter's plan: " + key,
    );
}
for (const key of readOrder().edges)
  assert(edgeKeys.has(key), "book/order.yaml lists a missing edge: " + key);
console.log(
  graph.length,
  "chapters,",
  route.length,
  "tour stops,",
  relations.length,
  "relations",
);

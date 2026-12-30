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
  assert(n.id === "rag" || existsSync("src/chapters/" + n.id + ".mdx"), "LLM stop " + n.id);
  for (const need of n.needs.map((id) => byId.get(id)!))
    assert(
      ![3, 7].includes(need.part) || stops.slice(0, i).includes(need),
      n.id + " needs " + need.id + " first",
    );
});
const path = "docs/PROGRESS.md",
  previous = readFileSync(path, "utf8"),
  marker = "<!-- generated -->";
const state: Record<
  string,
  { status: "drafted" | "reviewed" | "done"; commit: string }
> = JSON.parse(readFileSync("docs/status.json", "utf8"));
for (const [id, entry] of Object.entries(state)) {
  assert(
    byId.has(id) &&
      ["drafted", "reviewed", "done"].includes(entry.status) &&
      existsSync("src/chapters/" + id + ".mdx"),
    id,
  );
  if (entry.status !== "drafted")
    assert(
      /^PASS\b/.test(readFileSync("docs/reviews/" + id + ".md", "utf8")),
      id,
    );
}
for (const file of readdirSync("src/chapters")) {
  if (!file.endsWith(".mdx")) continue;
  const id = file.slice(0, -4);
  assert(
    Object.hasOwn(state, id),
    `chapter file src/chapters/${file} is missing from docs/status.json`,
  );
}
const table = parts
  .map(
    (p, i) =>
      "\n## " +
      i +
      ". " +
      p +
      "\n\nChapter | Tour | Status | Commit\n---|---|---|---\n" +
      graph
        .filter((n) => n.part === i)
        .map((n) =>
          [
            n.title,
            route.indexOf(n) + 1 || "",
            state[n.id]?.status ?? "planned",
            state[n.id]?.commit ?? "-",
          ].join(" | "),
        )
        .join("\n"),
  )
  .join("\n");
const next = previous.split(marker)[0] + marker + "\n" + table + "\n";
if (process.argv.includes("--write")) writeFileSync(path, next);
else assert(previous === next, "Run npm run progress");
const kindSet = new Set<string>(relationKinds);
for (const rel of relations) {
  assert(byId.has(rel.from), "relation missing from: " + rel.from);
  assert(byId.has(rel.to), "relation missing to: " + rel.to);
  assert(kindSet.has(rel.kind), "unknown relation kind: " + rel.kind);
  assert(
    typeof rel.why === "string" && rel.why.trim().length > 0,
    `relation missing reason: ${rel.from} -> ${rel.to} (${rel.kind})`,
  );
  if (rel.source !== undefined)
    assert(
      Object.hasOwn(sources, rel.source),
      `relation unknown source: ${rel.source} (${rel.from} -> ${rel.to})`,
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

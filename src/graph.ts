import { book } from "./book";
export const parts = [
  "Mathematics",
  "Classical ML",
  "Deep networks",
  "Attention and transformers",
  "Contrastive and multimodal learning",
  "Model compression",
  "GPUs and memory",
  "Scale and frontier models",
  "TinyCLIP",
] as const;
type Part = 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8;
type Link = { id: string; why: string };
export const relationKinds = [
  "needs",
  "sameIdea",
  "fixes",
  "generalises",
  "specialCaseOf",
  "tradesOff",
  "replaced",
  "makesPractical",
] as const;
export type RelationKind = (typeof relationKinds)[number];
export const relationLabels: Record<RelationKind, string> = {
  needs: "Needs",
  sameIdea: "Same idea",
  fixes: "Fixes a problem in",
  generalises: "Generalises",
  specialCaseOf: "Special case of",
  tradesOff: "Trades off against",
  replaced: "Replaced",
  makesPractical: "Makes practical",
};
export type Relation = {
  from: string;
  to: string;
  kind: RelationKind;
  why: string;
  source?: string;
};
export type Chapter = {
  id: string;
  part: Part;
  tier: "full" | "standard" | "short";
  onRoute: boolean;
  parent: string | null;
  needs: string[];
  title: string;
  question: string;
  idea: string;
  sameIdeaAs: Link[];
  leadsTo: Link[];
  sources: string[];
  year?: number;
};
export const graph: Chapter[] = book.chapters.map((c) => ({
  id: c.id,
  part: c.part as Part,
  tier: c.tier,
  onRoute: c.tour,
  parent: c.parent,
  needs: c.needs,
  title: c.title,
  question: c.question,
  idea: c.essence,
  sameIdeaAs: [],
  leadsTo: [],
  sources: c.sources,
}));
export const byId = new Map(graph.map((n) => [n.id, n]));
for (const node of graph)
  for (const id of node.needs)
    byId.get(id)?.leadsTo.push({ id: node.id, why: node.question });
// A shared idea is written once, in the later chapter's plan, and shown on both pages.
for (const { from, to, kind, why } of book.edges)
  if (kind === "sameIdea") {
    byId.get(from)?.sameIdeaAs.push({ id: to, why });
    byId.get(to)?.sameIdeaAs.push({ id: from, why });
  }
export const relations: Relation[] = (() => {
  const out: Relation[] = [];
  const seenSame = new Set<string>();
  for (const n of graph) {
    for (const needId of n.needs) {
      out.push({ from: needId, to: n.id, kind: "needs", why: n.question });
    }
    for (const link of n.sameIdeaAs) {
      const key =
        n.id < link.id ? n.id + "\0" + link.id : link.id + "\0" + n.id;
      if (seenSame.has(key)) continue;
      seenSame.add(key);
      out.push({ from: n.id, to: link.id, kind: "sameIdea", why: link.why });
    }
  }
  for (const edge of book.edges as Relation[])
    if (edge.kind !== "sameIdea") out.push(edge);
  return out;
})();
export function pathTo(id: string, done: ReadonlySet<string> = new Set()) {
  const seen = new Set<string>(),
    path: Chapter[] = [];
  function visit(key: string) {
    if (seen.has(key)) return;
    seen.add(key);
    const n = byId.get(key)!;
    n.needs.forEach(visit);
    if (!done.has(key)) path.push(n);
  }
  visit(id);
  return path;
}
export const route = [
  ...new Set(
    [
      "tour",
      "shapes",
      "initialisation",
      "embeddings",
      "softmax",
      "kernels",
      "kernel-regression",
      "a0",
      "a1",
      "data",
      "monte-carlo",
      "learned-masks",
      "families",
      "stages",
      "fitnets",
      "clip-kd",
      "paper",
      "repository",
      "warmup",
      "decay",
      "memory",
      "results",
      ...graph.filter((n) => n.onRoute).map((n) => n.id),
    ].flatMap((id) => pathTo(id)),
  ),
];

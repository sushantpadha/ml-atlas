// The data in book/: one plan and at most one exercise file per chapter.
// Checks run this file as it is. The Vite build replaces it with the finished
// `book` object, so neither Node, the YAML parser nor plan text reaches the browser.
import { existsSync, readdirSync, readFileSync } from "node:fs";
import { parse } from "yaml";

export type PlannedChapter = {
  id: string;
  title: string;
  part: number;
  tier: "full" | "standard" | "short";
  status: "planned" | "drafted" | "reviewed" | "done";
  tour: boolean;
  parent: string | null;
  question: string;
  essence: string;
  needs: string[];
  coveredBy: string[];
  pack: boolean;
  sources: string[];
};
// `kind` and the ids are plain strings here. checks/graph.ts validates them.
export type Edge = {
  from: string;
  to: string;
  kind: string;
  why: string;
  source?: string;
};
export type Exercises = {
  prediction: { after: string; question: string; answer: string }[];
  recall: { section: string; text: string }[];
};
export type Book = {
  chapters: PlannedChapter[];
  // Every link that needs a reason, so not `needs` or `coveredBy`.
  edges: Edge[];
  exercises: Record<string, Exercises>;
};

export const plansDir = "book/chapter-plans";
export const exercisesDir = "book/exercises";
export const orderFile = "book/order.yaml";
export const edgeKey = (e: Edge) => `${e.from} ${e.kind} ${e.to}`;
export const readOrder = (): { chapters: string[]; edges: string[] } =>
  parse(readFileSync(orderFile, "utf8"));

const idsIn = (dir: string, extension: string) =>
  readdirSync(dir)
    .filter((file) => file.endsWith(extension))
    .map((file) => file.slice(0, -extension.length));

function readPlan(id: string): { chapter: PlannedChapter; edges: Edge[] } {
  const path = `${plansDir}/${id}.md`;
  if (!existsSync(path))
    throw Error(`${orderFile} lists ${id}, but ${path} is missing`);
  const frontMatter = /^---\n([\s\S]*?)\n---\n/.exec(
    readFileSync(path, "utf8"),
  );
  if (!frontMatter) throw Error(path + " has no front matter");
  const {
    title,
    part,
    tier,
    status,
    tour = false,
    "map-parent": parent,
    question,
    essence,
    "graph-edges": { needs, coveredBy = [], ...reasoned },
    research: { pack, sources },
    ...unknown
  } = parse(frontMatter[1]);
  if (Object.keys(unknown).length)
    throw Error(`${path} has unknown keys: ${Object.keys(unknown)}`);
  const edges = Object.entries(
    reasoned as Record<string, { to: string; why: string; source?: string }[]>,
  ).flatMap(([kind, links]) =>
    links.map(({ to, ...reason }) => ({ from: id, to, kind, ...reason })),
  );
  // prettier-ignore
  const chapter = {
    id, title, part, tier, status, tour, parent, question, essence,
    needs, coveredBy, pack, sources,
  };
  return { chapter, edges };
}

export function readBook(): Book {
  const order = readOrder();
  const unlisted = idsIn(plansDir, ".md").filter(
    (id) => !order.chapters.includes(id),
  );
  if (unlisted.length) throw Error(`Add ${unlisted} to ${orderFile}`);
  const plans = order.chapters.map(readPlan);
  const rank = new Map(order.edges.map((key, i) => [key, i]));
  const place = (e: Edge) => rank.get(edgeKey(e)) ?? rank.size;
  return {
    chapters: plans.map((plan) => plan.chapter),
    edges: plans
      .flatMap((plan) => plan.edges)
      .sort((a, b) => place(a) - place(b)),
    exercises: Object.fromEntries(
      idsIn(exercisesDir, ".yaml").map((id) => [
        id,
        parse(readFileSync(`${exercisesDir}/${id}.yaml`, "utf8")),
      ]),
    ),
  };
}

export const book = readBook();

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

// Reads YAML and names the file in every error, so a typo is easy to find.
function parseFile(path: string, text = readFileSync(path, "utf8")): unknown {
  try {
    return parse(text);
  } catch (error) {
    throw Error(`${path}: ${(error as Error).message}`);
  }
}

type Kind = "text" | "number" | "boolean" | "list" | "map";
const kindOf = (value: unknown) =>
  typeof value === "string"
    ? value.trim()
      ? "text"
      : "empty text"
    : Array.isArray(value)
      ? "list"
      : value !== null && typeof value === "object"
        ? "map"
        : typeof value;

// Checks that `value` has exactly these keys. A key that ends in "?" may be missing.
function record<T>(where: string, value: unknown, keys: Record<string, Kind>) {
  if (kindOf(value) !== "map") throw Error(`${where} must be a map`);
  const found = value as Record<string, unknown>;
  const names = Object.keys(keys).map((key) => key.replace("?", ""));
  const unknown = Object.keys(found).filter((key) => !names.includes(key));
  if (unknown.length) throw Error(`${where} has unknown keys: ${unknown}`);
  for (const [key, kind] of Object.entries(keys)) {
    const name = key.replace("?", "");
    if (found[name] === undefined && key.endsWith("?")) continue;
    if (kindOf(found[name]) !== kind)
      throw Error(`${where}: ${name} must be ${kind}`);
  }
  return value as T;
}

const readOrder = () => parseFile(orderFile) as string[];

function idsIn(dir: string, extension: string) {
  const files = readdirSync(dir);
  const odd = files.filter((file) => !file.endsWith(extension));
  if (odd.length) throw Error(`${dir} may hold only ${extension}: ${odd}`);
  return files.map((file) => file.slice(0, -extension.length));
}

function readPlan(id: string): { chapter: PlannedChapter; edges: Edge[] } {
  const path = `${plansDir}/${id}.md`;
  if (!existsSync(path))
    throw Error(`${orderFile} lists ${id}, but ${path} is missing`);
  const frontMatter = /^---\n([\s\S]*?)\n---\n/.exec(
    readFileSync(path, "utf8"),
  );
  if (!frontMatter) throw Error(path + " has no front matter");
  const fields = parseFile(path, frontMatter[1]) as Record<string, unknown>;
  // A chapter at the top of its part has `map-parent: null`.
  const top = fields?.["map-parent"] === null;
  if (top) fields["map-parent"] = "null";
  const plan = record<{
    title: string;
    part: number;
    tier: PlannedChapter["tier"];
    status: PlannedChapter["status"];
    tour?: boolean;
    "map-parent": string;
    question: string;
    essence: string;
    "graph-edges": { needs: string[]; coveredBy?: string[] };
    research: { pack: boolean; sources: string[] };
  }>(path, fields, {
    title: "text",
    part: "number",
    tier: "text",
    status: "text",
    "tour?": "boolean",
    "map-parent": "text",
    question: "text",
    essence: "text",
    "graph-edges": "map",
    research: "map",
  });
  record(path + " research", plan.research, {
    pack: "boolean",
    sources: "list",
  });
  const { needs, coveredBy = [], ...reasoned } = plan["graph-edges"];
  if (!Array.isArray(needs) || !Array.isArray(coveredBy))
    throw Error(path + ": needs and coveredBy must be lists");
  const edges = Object.entries(reasoned).flatMap(([kind, links]) => {
    if (!Array.isArray(links)) throw Error(`${path}: ${kind} must be a list`);
    return links.map((link) => {
      const { to, ...reason } = record<{
        to: string;
        why: string;
        source?: string;
      }>(`${path} ${kind}`, link, {
        to: "text",
        why: "text",
        "source?": "text",
      });
      return { from: id, to, kind, ...reason };
    });
  });
  const chapter = {
    id,
    title: plan.title,
    part: plan.part,
    tier: plan.tier,
    status: plan.status,
    tour: plan.tour ?? false,
    parent: top ? null : plan["map-parent"],
    question: plan.question,
    essence: plan.essence,
    needs,
    coveredBy,
    ...plan.research,
  };
  return { chapter, edges };
}

function readExercises(id: string): Exercises {
  const path = `${exercisesDir}/${id}.yaml`;
  const { prediction = [], recall = [] } = record<Partial<Exercises>>(
    path,
    parseFile(path),
    { "prediction?": "list", "recall?": "list" },
  );
  if (!prediction.length && !recall.length) throw Error(path + " is empty");
  for (const item of prediction)
    record(path + " prediction", item, {
      after: "text",
      question: "text",
      answer: "text",
    });
  for (const item of recall)
    record(path + " recall", item, { section: "text", text: "text" });
  return { prediction, recall };
}

export function readBook(): Book {
  const order = readOrder();
  const unlisted = idsIn(plansDir, ".md").filter((id) => !order.includes(id));
  if (unlisted.length) throw Error(`Add ${unlisted} to ${orderFile}`);
  const plans = order.map(readPlan);
  return {
    chapters: plans.map((plan) => plan.chapter),
    edges: plans.flatMap((plan) => plan.edges),
    exercises: Object.fromEntries(
      idsIn(exercisesDir, ".yaml").map((id) => [id, readExercises(id)]),
    ),
  };
}

export const book = readBook();

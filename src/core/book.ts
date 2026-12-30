// The data in book/: one plan and at most one exercise file per chapter, and the
// one list of sources.
// Checks run this file as it is. The Vite build replaces it with the finished
// `book` object, so neither Node, the YAML parser nor plan text reaches the browser.
import { existsSync, readdirSync, readFileSync } from "node:fs";
import { parse, parseDocument } from "yaml";
import type { ChapterStatus } from "./workflow";

export type PlannedChapter = {
  id: string;
  title: string;
  part: number;
  tier: "full" | "standard" | "short";
  status: ChapterStatus;
  tour: boolean;
  parent: string | null;
  question: string;
  essence: string;
  needs: string[];
  coveredBy: string[];
  pack: boolean;
  sources: string[];
};
// `kind` and the ids are plain strings here. tools/graph.ts validates them.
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
export const tags = [
  "paper",
  "book",
  "notes",
  "docs",
  "code",
  "blog",
  "data",
  "web",
] as const;
// One record per source. Its key in book/sources.json is the id used everywhere.
export type Source = {
  title: string;
  authors?: string;
  year?: number;
  url: string;
  // Other addresses of the same work. A link to any of them cites this source.
  also?: string[];
  tag: (typeof tags)[number];
  opened: string;
  bestFor?: string;
  // A path under library/, when the copy is not in library/papers/<id>/.
  file?: string;
};
export type Book = {
  sources: Record<string, Source>;
  chapters: PlannedChapter[];
  // Every link that needs a reason, so not `needs` or `coveredBy`.
  edges: Edge[];
  exercises: Record<string, Exercises>;
};

export const plansDir = "book/chapter-plans";
export const exercisesDir = "book/exercises";
export const orderFile = "book/order.yaml";
export const sourcesFile = "book/sources.json";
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

// A link without its fragment or trailing punctuation, and arXiv links in one form.
export function canonicalUrl(url: string) {
  let u = url.split("#")[0].replace(/[.,;:]+$/, "");
  while (u.endsWith(")") && u.split(")").length > u.split("(").length)
    u = u.slice(0, -1).replace(/[.,;:]+$/, "");
  return u.replace(
    /^https?:\/\/(?:www\.)?arxiv\.org\/(?:abs|pdf|html)\/(\d{4}\.\d{4,5})(?:v\d+)?(?:\.pdf)?\/?$/,
    "https://arxiv.org/abs/$1",
  );
}
// What two links to one document share: no scheme, "www.", "%7E" or final slash.
export const linkBase = (url: string) =>
  canonicalUrl(url)
    .replace(/^https?:\/\/(www\.)?/, "")
    .replace(/%7E/gi, "~")
    .replace(/\/$/, "");
// The part after "#", which names a section of the document.
export const linkFragment = (url: string) => url.split("#")[1] ?? "";

function readSources(): Record<string, Source> {
  const text = readFileSync(sourcesFile, "utf8");
  let sources: unknown;
  try {
    sources = JSON.parse(text);
  } catch (error) {
    throw Error(`${sourcesFile}: ${(error as Error).message}`);
  }
  if (kindOf(sources) !== "map") throw Error(`${sourcesFile} must be a map`);
  // JSON.parse keeps the last of two equal keys without a word, so the keys are
  // read a second time by a parser that keeps both.
  type Pairs = { items: { key: { value: string }; value: Pairs }[] };
  const written = parseDocument(text, { uniqueKeys: false })
    .contents as unknown as Pairs;
  const once = (where: string, what: string, { items }: Pairs) => {
    const seen = new Set<string>();
    for (const { key } of items) {
      if (seen.has(key.value))
        throw Error(`${where} has the ${what} ${key.value} twice`);
      seen.add(key.value);
    }
  };
  once(sourcesFile, "id", written);
  for (const { key, value } of written.items)
    if (value.items) once(`${sourcesFile}: ${key.value}`, "field", value);
  const today = new Date().toLocaleDateString("en-CA");
  const links = new Map<string, string>();
  for (const [id, value] of Object.entries(sources as object)) {
    const where = `${sourcesFile}: ${id}`;
    if (!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(id))
      throw Error(`${where}: an id is lower case letters, digits and hyphens`);
    const source = record<Source>(where, value, {
      title: "text",
      "authors?": "text",
      "year?": "number",
      url: "text",
      "also?": "list",
      tag: "text",
      opened: "text",
      "bestFor?": "text",
      "file?": "text",
    });
    const { title, year, url, also = [], tag, opened, file } = source;
    const fail = (problem: string) => {
      throw Error(`${where}: ${problem}`);
    };
    const urls = [url, ...also];
    for (const address of urls)
      if (!/^https?:\/\/[\w-]+(\.[\w-]+)+\S*$/.test(address))
        fail("bad url " + address);
    if (
      /file:\/\/|\/home\/dietcoke|\/mnt\/(data|linuxdata)\//.test(urls + title)
    )
      fail("local path in the title or a url");
    if (!tags.includes(tag)) fail(`tag must be one of ${tags.join(", ")}`);
    if (!/^\d{4}-\d{2}-\d{2}$/.test(opened) || opened > today)
      fail("opened must be a past date as YYYY-MM-DD");
    const last = new Date().getFullYear() + 1;
    if (
      year !== undefined &&
      !(Number.isInteger(year) && year >= 1600 && year <= last)
    )
      fail("bad year " + year);
    if (file && /^\/|^library\/|(^|\/)\.\.(\/|$)/.test(file))
      fail("file is a path under library/, such as books/name.pdf");
    for (const address of urls) {
      const link = linkBase(address) + "#" + linkFragment(address);
      const other = links.get(link);
      if (other) fail(`same link as ${other}: ${address}`);
      links.set(link, id);
    }
  }
  return sources as Record<string, Source>;
}

export function readBook(): Book {
  const order = readOrder();
  const unlisted = idsIn(plansDir, ".md").filter((id) => !order.includes(id));
  if (unlisted.length) throw Error(`Add ${unlisted} to ${orderFile}`);
  const plans = order.map(readPlan);
  return {
    sources: readSources(),
    chapters: plans.map((plan) => plan.chapter),
    edges: plans.flatMap((plan) => plan.edges),
    exercises: Object.fromEntries(
      idsIn(exercisesDir, ".yaml").map((id) => [id, readExercises(id)]),
    ),
  };
}

export const book = readBook();

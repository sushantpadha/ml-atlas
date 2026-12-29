// Keeps src/bibliography.json in step with every link the book's files mention.
// `--write` adds new links and recomputes topics and tiers. Without it, the run
// fails if the file is stale or malformed. Entries are never dropped, so a
// source that stops being cited stays listed as supporting.
import { strict as assert } from "node:assert";
import { execFileSync } from "node:child_process";
import { existsSync, readFileSync, writeFileSync } from "node:fs";
import { graph, byId } from "../src/graph";
import ledger from "../src/sources.json";

export type Entry = {
  url: string;
  title: string;
  fetched: string;
  topics: string[];
  tier: "core" | "supporting";
  cited: boolean;
  pin?: "core" | "supporting"; // set by hand to override the tier
};

const path = "src/bibliography.json";
const git = (...args: string[]) =>
  execFileSync("git", args, { encoding: "utf8", maxBuffer: 1 << 26 });

export function canonical(url: string) {
  let u = url.split("#")[0].replace(/[.,;:]+$/, "");
  while (u.endsWith(")") && u.split(")").length > u.split("(").length)
    u = u.slice(0, -1).replace(/[.,;:]+$/, "");
  return u.replace(
    /^https?:\/\/(?:www\.)?arxiv\.org\/(?:abs|pdf|html)\/(\d{4}\.\d{4,5})(?:v\d+)?(?:\.pdf)?\/?$/,
    "https://arxiv.org/abs/$1",
  );
}
const links = (text: string) =>
  (text.match(/https?:\/\/[^\s"'<>`\\|\]\[{}*]+/g) ?? [])
    .map(canonical)
    .filter(
      (u) =>
        !/\/\/(localhost|127\.|www\.w3\.org)|\.\.\.|…|\$|arxiv\.org\/(abs|pdf)\/?$|arxiv\.org\/licenses/.test(u),
    );

const previous: Entry[] = existsSync(path)
  ? JSON.parse(readFileSync(path, "utf8"))
  : [];
const entries = new Map(previous.map((e) => [e.url, e]));
const today = new Date().toLocaleDateString("en-CA");
// url -> chapter ids, read from the files that mention it. An unmentioned link
// keeps the topics it already has.
const topics = new Map<string, Set<string>>();
const inChapters = new Map<string, Map<string, number>>(); // url -> chapter -> count
const starting = new Set<string>(); // listed starting sources of written chapters

function see(url: string, title?: string, opened?: string) {
  if (!entries.has(url))
    entries.set(url, {
      url,
      title: title ?? fallback(url),
      fetched: opened ?? today,
      topics: [],
      tier: "supporting",
      cited: false,
    });
  const entry = entries.get(url)!;
  if (title) entry.title = title;
  if (opened && opened < entry.fetched) entry.fetched = opened;
  if (!topics.has(url)) topics.set(url, new Set());
  return topics.get(url)!;
}
function fallback(url: string) {
  const { hostname, pathname } = new URL(url);
  const last = pathname.split("/").filter(Boolean).at(-1);
  return last ? `${last} (${hostname})` : hostname;
}

// Tracked and staged files only, so another session's unfinished draft
// does not block a commit.
const files = git(
  "ls-files",
  "src/chapters",
  ".sources/packs",
  ".sources/frames",
  "docs/reviews",
  "checks",
)
  .split("\n")
  .filter((f) => /\.(mdx|md|py)$/.test(f) && existsSync(f));
for (const file of files) {
  const id = file.replace(/^.*\//, "").replace(/\.\w+$/, "");
  for (const url of links(readFileSync(file, "utf8"))) {
    const set = see(url);
    if (byId.has(id)) set.add(id);
    if (file.startsWith("src/chapters/")) {
      const counts = inChapters.get(url) ?? new Map<string, number>();
      inChapters.set(url, counts.set(id, (counts.get(id) ?? 0) + 1));
    }
  }
}
for (const source of Object.values(
  ledger as Record<string, { title: string; url: string; opened?: string }>,
))
  see(canonical(source.url), source.title, source.opened);
const written = new Set(
  files.filter((f) => f.startsWith("src/chapters/")),
);
for (const node of graph)
  for (const key of node.sources) {
    const url = canonical(ledger[key].url);
    const set = see(url);
    if (written.has(`src/chapters/${node.id}.mdx`)) {
      set.add(node.id);
      starting.add(url);
    }
  }

const next = [...entries.values()]
  .map((e) => {
    const counts = inChapters.get(e.url);
    const cited = !!counts || starting.has(e.url);
    // Core: a chapter leans on it (three or more citations in that chapter),
    // or three or more chapters cite it.
    const core =
      !!counts && (counts.size > 2 || Math.max(...counts.values()) > 2);
    return {
      ...e,
      topics: topics.get(e.url)?.size
        ? [...topics.get(e.url)!].sort()
        : e.topics,
      tier: e.pin ?? (core ? ("core" as const) : ("supporting" as const)),
      cited,
    };
  })
  .sort((a, b) => (a.url < b.url ? -1 : 1));
const text = JSON.stringify(next, null, 1) + "\n";

if (process.argv.includes("--write")) writeFileSync(path, text);
else {
  const known = new Set(previous.map((e) => e.url));
  const missing = next.filter((e) => !known.has(e.url)).map((e) => e.url);
  assert(!missing.length, "Run npm run bib. Not listed:\n" + missing.join("\n"));
  assert.equal(readFileSync(path, "utf8"), text, "Run npm run bib");
}
assert.equal(known(previous).size, previous.length, "duplicate url");
function known(list: Entry[]) {
  return new Set(list.map((e) => e.url));
}
for (const e of next) {
  assert(/^https?:\/\/[\w-]+(\.[\w-]+)+/.test(e.url), "bad url: " + e.url);
  assert.equal(canonical(e.url), e.url, "url not in canonical form: " + e.url);
  assert(e.title.trim(), "no title: " + e.url);
  assert(
    /^\d{4}-\d{2}-\d{2}$/.test(e.fetched) && e.fetched <= today,
    "bad date: " + e.url,
  );
  assert(e.topics.every((t) => byId.has(t)), "unknown topic: " + e.url);
  assert(!/file:\/\/|\/home\/dietcoke|\/mnt\/(data|linuxdata)\//.test(e.url + e.title), "local path: " + e.url);
}
// A source already committed may not vanish. BIB_ALLOW_REMOVE=1 drops a dead or wrong link.
if (!process.env.BIB_ALLOW_REMOVE && git("ls-files", path).trim()) {
  let committed: Entry[] = [];
  try {
    committed = JSON.parse(git("show", "HEAD:" + path));
  } catch {
    // First commit of the file.
  }
  const now = known(next);
  const lost = committed.filter((e) => !now.has(e.url)).map((e) => e.url);
  assert(!lost.length, "sources removed:\n" + lost.join("\n"));
}
console.log(
  next.length,
  "sources,",
  next.filter((e) => e.cited).length,
  "cited,",
  next.filter((e) => e.tier === "core").length,
  "core",
);

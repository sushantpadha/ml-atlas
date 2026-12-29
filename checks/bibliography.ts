// Keeps src/bibliography.json in step with every link the book's files mention.
// `--write` adds new links and recomputes topics, tiers, section citations,
// tags (only when missing), and hierarchical numbers. Without it, the run fails
// if the file is stale or malformed. Entries are never dropped, so a source
// that stops being cited stays listed as supporting.
import { strict as assert } from "node:assert";
import { execFileSync } from "node:child_process";
import { existsSync, readFileSync, writeFileSync } from "node:fs";
import { graph, byId } from "../src/graph";
import ledger from "../src/sources.json";

export const TAGS = [
  "paper",
  "book",
  "notes",
  "docs",
  "code",
  "blog",
  "data",
  "web",
] as const;

export type Tag = (typeof TAGS)[number];

export type Citation = {
  chapter: string;
  section: string;
  title: string;
};

export type Entry = {
  id: string; // month.tier.entry, e.g. "1.2.14"
  url: string;
  title: string;
  authors?: string;
  year?: number;
  tag: Tag;
  fetched: string;
  topics: string[];
  tier: "core" | "supporting";
  cited: boolean;
  cites: Citation[];
  pin?: "core" | "supporting"; // set by hand to override the tier
  retired?: string[]; // previous ids held by this entry when its tier changed
};

type LedgerSource = {
  title: string;
  authors?: string;
  year?: number;
  url: string;
  opened?: string;
};

const path = "src/bibliography.json";
const bibPath = "src/bibliography.bib";
const TAG_SET = new Set<string>(TAGS);
const ID_RE = /^(\d+)\.([12])\.(\d+)$/;

const STOP_WORDS = new Set([
  "a",
  "an",
  "the",
  "on",
  "of",
  "in",
  "for",
  "to",
  "at",
  "by",
  "from",
  "with",
]);

const ORG_AUTHOR_RE =
  /\/|\b(contributors|authors|foundation|foundations|commons|institute|university|labs?|research|group|team|project|nvidia|openai|anthropic|deepmind|google|meta|microsoft|pytorch|jax|hugging\s*face|triton|epoch\s*ai|royal\s*holloway|common\s*crawl|creative\s*commons)\b/i;

function escapeLatex(text: string): string {
  return text
    .replace(/\\/g, "\\textbackslash{}")
    .replace(/&/g, "\\&")
    .replace(/%/g, "\\%")
    .replace(/\$/g, "\\$")
    .replace(/#/g, "\\#")
    .replace(/_/g, "\\_")
    .replace(/\{/g, "\\{")
    .replace(/\}/g, "\\}")
    .replace(/~/g, "\\textasciitilde{}")
    .replace(/\^/g, "\\textasciicircum{}");
}

function slugPart(text: string): string {
  return text
    .normalize("NFKD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, "");
}

function isPublisherAuthor(entry: Entry): boolean {
  if (!entry.authors) return false;
  if (entry.tag === "docs" || entry.tag === "code" || entry.tag === "data" || entry.tag === "web") {
    return true;
  }
  return ORG_AUTHOR_RE.test(entry.authors);
}

function formatBibtexAuthor(entry: Entry): string | undefined {
  const raw = entry.authors?.trim();
  if (!raw) return undefined;
  if (isPublisherAuthor(entry)) {
    return `{${escapeLatex(raw)}}`;
  }
  if (/\bafter\b/i.test(raw)) {
    return `{${escapeLatex(raw)}}`;
  }
  const hasEtAl = /\bet al\.?$/i.test(raw);
  const body = raw.replace(/\s*\bet al\.?$/i, "").trim();
  const names = body
    .split(/\s+&\s+|\s+and\s+/i)
    .map((n) => n.trim())
    .filter(Boolean)
    .map(escapeLatex);
  if (hasEtAl) names.push("others");
  return names.join(" and ");
}

function firstTitleWord(title: string): string {
  const words = title
    .normalize("NFKD")
    .replace(/[\u0300-\u036f]/g, "")
    .split(/[^a-zA-Z0-9]+/)
    .map((w) => w.toLowerCase())
    .filter(Boolean);
  const meaningful = words.find((w) => !STOP_WORDS.has(w) && w.length > 1);
  return meaningful ?? words[0] ?? "ref";
}

function baseCitationKey(entry: Entry): string {
  let prefix = "";
  if (entry.authors) {
    const first = entry.authors
      .replace(/\s*\bet al\.?$/i, "")
      .split(/\s+&\s+|\s+and\s+|,/i)[0]
      .trim();
    prefix = slugPart(first);
  }
  if (!prefix) {
    try {
      prefix = slugPart(new URL(entry.url).hostname.replace(/^www\./, "").split(".")[0]);
    } catch {
      prefix = "ref";
    }
  }
  const year = entry.year !== undefined ? String(entry.year) : "";
  const word = firstTitleWord(entry.title);
  return `${prefix}${year}${word}` || "ref";
}

function compareEntryId(a: Entry, b: Entry): number {
  const pa = a.id.split(".").map(Number);
  const pb = b.id.split(".").map(Number);
  for (let i = 0; i < 3; i++) {
    const diff = (pa[i] ?? 0) - (pb[i] ?? 0);
    if (diff !== 0) return diff;
  }
  return 0;
}

function generateBibtex(list: Entry[]): string {
  const ordered = [...list].sort(compareEntryId);
  const usedKeys = new Set<string>();
  const blocks: string[] = [];

  for (const e of ordered) {
    const base = baseCitationKey(e);
    let key = base;
    if (usedKeys.has(key)) {
      let n = 1;
      while (usedKeys.has(key)) {
        const suffix =
          n < 26 ? String.fromCharCode(97 + n) : String(n + 1);
        key = `${base}${suffix}`;
        n++;
      }
    }
    usedKeys.add(key);

    const type = e.tag === "book" ? "book" : "misc";
    const fields: [string, string][] = [];
    fields.push(["title", `{${escapeLatex(e.title)}}`]);
    const author = formatBibtexAuthor(e);
    if (author) fields.push(["author", author]);
    if (e.year !== undefined) fields.push(["year", String(e.year)]);
    if (type === "misc") {
      fields.push(["howpublished", `\\url{${e.url}}`]);
    }
    fields.push(["url", e.url]);
    fields.push(["urldate", e.fetched]);
    fields.push(["note", `Reference ${e.id}`]);

    const body = fields.map(([k, v]) => `  ${k} = {${v}}`).join(",\n");
    blocks.push(`@${type}{${key},\n${body}\n}`);
  }

  return blocks.join("\n\n") + "\n";
}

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
        !/\/\/(localhost|127\.|www\.w3\.org)|\.\.\.|…|\$|arxiv\.org\/(abs|pdf)\/?$|arxiv\.org\/licenses/.test(
          u,
        ),
    );

function fallback(url: string) {
  const { hostname, pathname } = new URL(url);
  const last = pathname.split("/").filter(Boolean).at(-1);
  return last ? `${last} (${hostname})` : hostname;
}

function formatAuthors(raw: string): string {
  const s = raw.trim();
  if (!s) return "";
  if (/\bcontributors$/i.test(s)) return s.replace(/\s+contributors$/i, "");
  if (/\bet al\.?$/i.test(s)) return s.replace(/\bet al\.?$/i, "et al.");
  if (/\bafter\b|\bauthors$/i.test(s)) return s;
  // "A, B and C" or "A, B, and C" -> "A et al."
  if (s.includes(",")) {
    const first = s.split(",")[0].trim();
    const parts = s.split(/,\s*|\s+and\s+|\s*&\s*/).filter(Boolean);
    if (parts.length >= 3) return `${first} et al.`;
    if (parts.length === 2) return `${parts[0]} & ${parts[1]}`;
  }
  // "A and B" -> "A & B"
  const andParts = s.split(/\s+and\s+/);
  if (andParts.length === 2) return `${andParts[0].trim()} & ${andParts[1].trim()}`;
  if (andParts.length >= 3) return `${andParts[0].trim()} et al.`;
  return s;
}

export function guessTag(url: string): Tag {
  const u = url.toLowerCase();
  let host = "";
  let pathname = "";
  try {
    const parsed = new URL(url);
    host = parsed.hostname.toLowerCase().replace(/^www\./, "");
    pathname = parsed.pathname.toLowerCase();
  } catch {
    return "web";
  }

  // Official docs
  if (
    host === "docs.pytorch.org" ||
    (host === "pytorch.org" && pathname.startsWith("/docs")) ||
    host === "docs.nvidia.com" ||
    host === "jax.readthedocs.io" ||
    host === "docs.jax.dev" ||
    host.startsWith("docs.") ||
    host === "triton-lang.org" ||
    host === "numpy.org" ||
    host === "scikit-learn.org" ||
    host === "docs.scipy.org" ||
    (host === "huggingface.co" && pathname.startsWith("/docs")) ||
    (host === "jax-ml.github.io" && pathname.startsWith("/jax")) ||
    /\/(docs|documentation|api-ref|reference\/api)\b/.test(pathname)
  )
    return "docs";

  // Datasets and benchmarks
  if (
    (host === "huggingface.co" && pathname.startsWith("/datasets")) ||
    host === "laion.ai" ||
    host === "cocodataset.org" ||
    host === "image-net.org" ||
    host === "commoncrawl.org" ||
    host === "kaggle.com" ||
    host === "arcprize.org" ||
    host === "paperswithcode.com" ||
    /\/(datasets?|benchmarks?)\//.test(pathname)
  )
    return "data";

  // Books
  if (
    host === "mml-book.github.io" ||
    host === "d2l.ai" ||
    host === "statlearning.com" ||
    host === "deeplearningbook.org" ||
    host === "probabilitybook.net" ||
    host === "openstax.org" ||
    host === "rlhfbook.com" ||
    host === "neuralnetworksanddeeplearning.com" ||
    host === "artint.info" ||
    host === "inference.org.uk" ||
    host === "incompleteideas.net" ||
    host === "hastie.su.domains" ||
    (host === "jax-ml.github.io" && pathname.startsWith("/scaling-book")) ||
    (host === "web.stanford.edu" && pathname.includes("cvxbook")) ||
    (host === "web.stanford.edu" && pathname.includes("elemstatlearn")) ||
    /bishop-pattern-recognition|rlbook|eslii|mcbook|cambridge\.org\/.*book|mitpress/.test(
      u,
    )
  )
    return "book";

  // Code repositories and packages
  if (
    host === "github.com" ||
    host === "gitlab.com" ||
    host === "pypi.org" ||
    host === "bitbucket.org" ||
    (host === "huggingface.co" && !pathname.startsWith("/blog") && !pathname.startsWith("/papers"))
  )
    return "code";

  // Lecture notes, courses, tutorials, interactive explainers
  if (
    host === "distill.pub" ||
    host === "transformer-circuits.pub" ||
    host === "colah.github.io" ||
    host === "jalammar.github.io" ||
    host === "lilianweng.github.io" ||
    host === "cs229.stanford.edu" ||
    host === "cs231n.github.io" ||
    host === "cs231n.stanford.edu" ||
    host === "cs224n.stanford.edu" ||
    host === "maitbayev.github.io" ||
    /\/(courses?|lectures?|notes?|tutorials?|handouts?|slides?|readings?)\//.test(
      pathname,
    ) ||
    /lecture|main_notes|stats311/.test(pathname)
  )
    return "notes";

  // Blog posts, essays, write-ups
  if (
    host === "openai.com" ||
    host === "anthropic.com" ||
    host === "deepmind.google" ||
    host === "substack.com" ||
    host.endsWith(".substack.com") ||
    host === "medium.com" ||
    host === "lesswrong.com" ||
    host === "alignmentforum.org" ||
    host === "karpathy.github.io" ||
    host === "sebastianraschka.com" ||
    host === "magazine.sebastianraschka.com" ||
    host === "ruder.io" ||
    host === "sander.ai" ||
    host === "horace.io" ||
    host === "kexue.fm" ||
    host === "epoch.ai" ||
    host === "ai.meta.com" ||
    host === "research.google" ||
    host.startsWith("blog.") ||
    /\/(blog|posts?|essays?|articles?)\//.test(pathname)
  )
    return "blog";

  // Papers
  if (
    host === "arxiv.org" ||
    host === "export.arxiv.org" ||
    host === "proceedings.neurips.cc" ||
    host === "papers.nips.cc" ||
    host === "proceedings.mlr.press" ||
    host === "aclanthology.org" ||
    host === "jmlr.org" ||
    host === "openreview.net" ||
    host === "nature.com" ||
    host === "science.org" ||
    host === "dl.acm.org" ||
    host === "ieeexplore.ieee.org" ||
    host === "link.springer.com" ||
    host === "doi.org" ||
    host === "dx.doi.org" ||
    host === "semanticscholar.org" ||
    host === "hal.science" ||
    host === "europepmc.org" ||
    host === "pubmed.ncbi.nlm.nih.gov" ||
    host === "pnas.org" ||
    host === "jstor.org" ||
    host === "projecteuclid.org" ||
    host === "cdn.openai.com" ||
    pathname.endsWith(".pdf")
  )
    return "paper";

  return "web";
}

function parseChapterSections(text: string): { id: string; title: string; body: string }[] {
  const re = /<Section\s+id="([^"]+)"\s+title="([^"]+)"[^>]*>/g;
  const headers: { id: string; title: string; start: number }[] = [];
  let match: RegExpExecArray | null;
  while ((match = re.exec(text)) !== null) {
    headers.push({ id: match[1], title: match[2], start: match.index });
  }
  return headers.map((h, i) => ({
    id: h.id,
    title: h.title,
    body: text.slice(h.start, i + 1 < headers.length ? headers[i + 1].start : text.length),
  }));
}

type RawEntry = Partial<Entry> & { url: string; title: string; fetched: string };

const previous: RawEntry[] = existsSync(path)
  ? JSON.parse(readFileSync(path, "utf8"))
  : [];
const entries = new Map(previous.map((e) => [e.url, { ...e }]));
const today = new Date().toLocaleDateString("en-CA");
const currentYear = new Date().getFullYear();

// url -> chapter ids, read from the files that mention it. An unmentioned link
// keeps the topics it already has.
const topics = new Map<string, Set<string>>();
const inChapters = new Map<string, Map<string, number>>(); // url -> chapter -> count
const citesByUrl = new Map<string, Map<string, Citation>>(); // url -> "chapter#section" -> Citation
const starting = new Set<string>(); // listed starting sources of written chapters

function see(
  url: string,
  title?: string,
  opened?: string,
  authors?: string,
  year?: number,
) {
  if (!entries.has(url))
    entries.set(url, {
      url,
      title: title ?? fallback(url),
      fetched: opened ?? today,
      topics: [],
      tier: "supporting",
      cited: false,
      cites: [],
      tag: guessTag(url),
    });
  const entry = entries.get(url)!;
  if (title) entry.title = title;
  if (opened && opened < entry.fetched) entry.fetched = opened;
  if (!entry.authors && authors) {
    const formatted = formatAuthors(authors);
    if (formatted) entry.authors = formatted;
  }
  if (entry.year === undefined && typeof year === "number") entry.year = year;
  if (!topics.has(url)) topics.set(url, new Set());
  return topics.get(url)!;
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
  const text = readFileSync(file, "utf8");
  for (const url of links(text)) {
    const set = see(url);
    if (byId.has(id)) set.add(id);
    if (file.startsWith("src/chapters/")) {
      const counts = inChapters.get(url) ?? new Map<string, number>();
      inChapters.set(url, counts.set(id, (counts.get(id) ?? 0) + 1));
    }
  }
  if (file.startsWith("src/chapters/") && byId.has(id)) {
    for (const sec of parseChapterSections(text)) {
      for (const url of links(sec.body)) {
        let map = citesByUrl.get(url);
        if (!map) {
          map = new Map();
          citesByUrl.set(url, map);
        }
        const key = `${id}#${sec.id}`;
        if (!map.has(key)) {
          map.set(key, { chapter: id, section: sec.id, title: sec.title });
        }
      }
    }
  }
}

for (const source of Object.values(ledger as Record<string, LedgerSource>)) {
  see(canonical(source.url), source.title, source.opened, source.authors, source.year);
}

const written = new Set(files.filter((f) => f.startsWith("src/chapters/")));
for (const node of graph) {
  for (const key of node.sources) {
    const src = (ledger as Record<string, LedgerSource>)[key];
    const url = canonical(src.url);
    const set = see(url);
    if (written.has(`src/chapters/${node.id}.mdx`)) {
      set.add(node.id);
      starting.add(url);
      // A starting source may appear only in the chapter's Sources list.
      const map = citesByUrl.get(url) ?? new Map<string, Citation>();
      citesByUrl.set(url, map);
      if (![...map.values()].some((c) => c.chapter === node.id))
        map.set(node.id + "#", { chapter: node.id, section: "", title: "Sources" });
    }
  }
}

// Build working entries before assigning stable hierarchical numbers.
const working = [...entries.values()].map((e) => {
  const counts = inChapters.get(e.url);
  const cited = !!counts || starting.has(e.url);
  // Core: a chapter leans on it (three or more citations in that chapter),
  // or three or more chapters cite it.
  const core = !!counts && (counts.size > 2 || Math.max(...counts.values()) > 2);
  const tier: "core" | "supporting" = e.pin ?? (core ? "core" : "supporting");
  const cites = citesByUrl.has(e.url)
    ? [...citesByUrl.get(e.url)!.values()].sort((a, b) => {
        const chA = byId.get(a.chapter)?.title ?? a.chapter;
        const chB = byId.get(b.chapter)?.title ?? b.chapter;
        return chA.localeCompare(chB) || a.section.localeCompare(b.section);
      })
    : [];
  const tag: Tag = e.tag && TAG_SET.has(e.tag) ? e.tag : guessTag(e.url);
  const out: Entry = {
    id: e.id ?? "",
    url: e.url,
    title: e.title,
    ...(e.authors ? { authors: e.authors } : {}),
    ...(e.year !== undefined ? { year: e.year } : {}),
    tag,
    fetched: e.fetched,
    topics: topics.get(e.url)?.size
      ? [...topics.get(e.url)!].sort()
      : (e.topics ?? []),
    tier,
    cited,
    cites,
    ...(e.pin ? { pin: e.pin } : {}),
    ...(e.retired?.length ? { retired: [...new Set(e.retired)].sort() } : {}),
  };
  return out;
});

// Determine month -> monthNum mapping stably from existing IDs first,
// then assign new months chronologically.
const monthNumByYM = new Map<string, number>();
let maxMonthNum = 0;
for (const e of working) {
  const m = e.id.match(ID_RE);
  if (m) {
    const num = Number(m[1]);
    const ym = e.fetched.slice(0, 7);
    if (!monthNumByYM.has(ym)) monthNumByYM.set(ym, num);
    if (num > maxMonthNum) maxMonthNum = num;
  }
}
const newMonths = [
  ...new Set(working.map((e) => e.fetched.slice(0, 7)).filter((ym) => !monthNumByYM.has(ym))),
].sort();
for (const ym of newMonths) {
  monthNumByYM.set(ym, ++maxMonthNum);
}

// Track highest used entry number per (monthNum, tierNum), including retired IDs
// so retired numbers are never reused.
const maxSeq = new Map<string, number>();
const recordUsed = (id: string) => {
  const m = id.match(ID_RE);
  if (!m) return;
  const key = `${m[1]}.${m[2]}`;
  const seq = Number(m[3]);
  if (seq > (maxSeq.get(key) ?? 0)) maxSeq.set(key, seq);
};
for (const e of working) {
  if (e.id) recordUsed(e.id);
  for (const r of e.retired ?? []) recordUsed(r);
}

// Keep existing valid IDs when tier is unchanged; retire old ID if tier changed.
const needsId: Entry[] = [];
for (const e of working) {
  const tierNum = e.tier === "core" ? 1 : 2;
  const m = e.id.match(ID_RE);
  if (m && Number(m[2]) === tierNum) continue;
  if (m) {
    const retired = new Set(e.retired ?? []);
    retired.add(e.id);
    e.retired = [...retired].sort();
    recordUsed(e.id);
  }
  e.id = "";
  needsId.push(e);
}

// Initial order (and order for newly assigned IDs): fetch date, then title, then url.
needsId.sort(
  (a, b) =>
    a.fetched.localeCompare(b.fetched) ||
    a.title.localeCompare(b.title) ||
    (a.url < b.url ? -1 : a.url > b.url ? 1 : 0),
);
for (const e of needsId) {
  const monthNum = monthNumByYM.get(e.fetched.slice(0, 7))!;
  const tierNum = e.tier === "core" ? 1 : 2;
  const key = `${monthNum}.${tierNum}`;
  const seq = (maxSeq.get(key) ?? 0) + 1;
  maxSeq.set(key, seq);
  e.id = `${monthNum}.${tierNum}.${seq}`;
}

const next = working.sort((a, b) => (a.url < b.url ? -1 : 1));
const text = JSON.stringify(next, null, 1) + "\n";
const bibText = generateBibtex(next);

if (process.argv.includes("--write")) {
  writeFileSync(path, text);
  writeFileSync(bibPath, bibText);
} else {
  const known = new Set(previous.map((e) => e.url));
  const missing = next.filter((e) => !known.has(e.url)).map((e) => e.url);
  assert(!missing.length, "Run npm run bib. Not listed:\n" + missing.join("\n"));
  assert.equal(readFileSync(path, "utf8"), text, "Run npm run bib");
  assert(existsSync(bibPath), "Run npm run bib (missing " + bibPath + ")");
  assert.equal(readFileSync(bibPath, "utf8"), bibText, "Run npm run bib (stale " + bibPath + ")");
}

function knownUrls(list: RawEntry[]) {
  return new Set(list.map((e) => e.url));
}
assert.equal(knownUrls(previous).size, previous.length, "duplicate url");

const seenIds = new Set<string>();
const retiredIds = new Set<string>();
for (const e of next) {
  for (const r of e.retired ?? []) {
    assert(ID_RE.test(r), "bad retired id: " + r + " on " + e.url);
    retiredIds.add(r);
  }
}
for (const e of next) {
  assert(ID_RE.test(e.id), "bad id: " + e.id + " on " + e.url);
  const [, , tierDigit] = e.id.match(ID_RE)!;
  const expectedTierDigit = e.tier === "core" ? "1" : "2";
  assert.equal(tierDigit, expectedTierDigit, "id tier mismatch: " + e.id + " on " + e.url);
  assert(!seenIds.has(e.id), "duplicate id: " + e.id);
  seenIds.add(e.id);
  assert(!retiredIds.has(e.id), "reused retired id: " + e.id + " on " + e.url);

  assert(/^https?:\/\/[\w-]+(\.[\w-]+)+/.test(e.url), "bad url: " + e.url);
  assert.equal(canonical(e.url), e.url, "url not in canonical form: " + e.url);
  assert(e.title.trim(), "no title: " + e.url);
  assert(TAG_SET.has(e.tag), "bad tag: " + e.tag + " on " + e.url);
  assert(
    e.year === undefined ||
      (Number.isInteger(e.year) && e.year >= 1600 && e.year <= currentYear + 1),
    "bad year: " + e.year + " on " + e.url,
  );
  assert(
    /^\d{4}-\d{2}-\d{2}$/.test(e.fetched) && e.fetched <= today,
    "bad date: " + e.url,
  );
  assert(e.topics.every((t) => byId.has(t)), "unknown topic: " + e.url);
  for (const c of e.cites) {
    assert(byId.has(c.chapter), "unknown cite chapter: " + c.chapter + " on " + e.url);
    assert(c.title.trim(), "bad cite on " + e.url);
  }
  assert(
    !/file:\/\/|\/home\/dietcoke|\/mnt\/(data|linuxdata)\//.test(e.url + e.title),
    "local path: " + e.url,
  );
}

// A source already committed may not vanish. BIB_ALLOW_REMOVE=1 drops a dead or wrong link.
if (!process.env.BIB_ALLOW_REMOVE && git("ls-files", path).trim()) {
  let committed: RawEntry[] = [];
  try {
    committed = JSON.parse(git("show", "HEAD:" + path));
  } catch {
    // First commit of the file.
  }
  const now = knownUrls(next);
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

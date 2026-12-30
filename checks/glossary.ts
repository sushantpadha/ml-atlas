// Validates src/glossary.json and lists candidate terms. See docs/briefs/glossary.md.
//   npm run glossary                 validate, then candidates from unswept chapters
//   npm run glossary -- ID...        validate, then candidates from these chapters
//   npm run glossary -- --swept ID... record these chapters as swept
//   npm run glossary -- --hits TERM... one excerpt per chapter a term occurs in
//   npm run glossary -- --in ID...     one excerpt per term found in a chapter
//   --check                          validate only, as `npm run check` does
import { existsSync, readFileSync, readdirSync, writeFileSync } from "node:fs";
import {
  collectOccurrences,
  proseOf,
  sectionsOf,
  termMatcher,
  type GlossaryEntry,
} from "../glossary-hits.ts";
import { byId } from "../src/graph.ts";

const sweptPath = "docs/glossary-swept.txt";
const args = process.argv.slice(2);
const named = args.filter((a) => !a.startsWith("--"));

const excerpts = args.includes("--hits") || args.includes("--in");
const chapters = readdirSync("src/chapters")
  .filter((file) => file.endsWith(".mdx"))
  .map((file): [string, string] => [
    file.slice(0, -4),
    readFileSync("src/chapters/" + file, "utf8"),
  ]);
const textOf = new Map(chapters);
if (!args.includes("--hits"))
  for (const id of named)
    if (!textOf.has(id)) throw new Error("No written chapter " + id);

const swept = new Set(
  existsSync(sweptPath)
    ? readFileSync(sweptPath, "utf8").split("\n").filter(Boolean)
    : [],
);
if (args.includes("--swept")) {
  if (!named.length) throw new Error("--swept needs chapter ids");
  for (const id of named) swept.add(id);
  writeFileSync(sweptPath, [...swept].sort().join("\n") + "\n");
}

const entries: GlossaryEntry[] = JSON.parse(
  readFileSync("src/glossary.json", "utf8"),
);
const errors: string[] = [];
const fields = [
  "id",
  "term",
  "symbol",
  "aliases",
  "definition",
  "keyChapters",
  "skipChapters",
];
const ids = new Set<string>();
const names = new Map<string, string>();
const hits = collectOccurrences(entries, chapters);

for (const e of entries) {
  const fail = (why: string) => errors.push(`${e.id}: ${why}`);
  for (const key of Object.keys(e))
    if (!fields.includes(key)) fail("unknown field " + key);
  if (!/^[a-z0-9-]+$/.test(e.id)) fail("id must be kebab-case");
  if (ids.has(e.id)) fail("duplicate id");
  ids.add(e.id);
  if (!e.term) fail("empty term");
  for (const name of [e.term, ...e.aliases]) {
    const key = name.toLowerCase();
    if (!key.trim()) fail("empty term or alias");
    else if (names.has(key))
      fail(`"${name}" is already a term or alias of ${names.get(key)}`);
    names.set(key, e.id);
  }

  const d = e.definition ?? "";
  const bare = d.replace(/\b(e\.g|i\.e|vs)\./g, "$1");
  if (!/[^.]\.$/.test(d)) fail("definition must end with one full stop");
  if (/[.!?]["')\]]?\s+["'(]?\p{Lu}/u.test(bare))
    fail("definition must be one sentence");
  if (/placeholder|\bTODO\b|\bTBD\b|\bFIXME\b|lorem ipsum/i.test(d))
    fail("definition holds a placeholder");
  if (/[$\\]/.test(d + (e.symbol ?? "")))
    fail("write math in plain Unicode, not LaTeX");

  if (!e.keyChapters.length) fail("no key chapter");
  if (new Set(e.keyChapters).size !== e.keyChapters.length)
    fail("repeated key chapter");
  for (const id of e.keyChapters)
    if (!byId.has(id) || !textOf.has(id))
      fail(id + " is not a written chapter");

  for (const id of e.skipChapters ?? [])
    if (!textOf.has(id) || e.keyChapters.includes(id))
      fail(id + " in skipChapters must be written and not a key chapter");

  const first = e.keyChapters[0];
  const defining = textOf.get(first);
  if (defining) {
    const text = byId.get(first)!.title + ". " + proseOf(defining);
    if (!termMatcher([e])(text).size)
      fail(`defining chapter ${first} never names the term`);
  }
  if (!hits[e.id].length) fail("occurs in no chapter section");
}

if (errors.length) {
  console.error(errors.join("\n"));
  process.exit(1);
}
const unswept = chapters.map(([id]) => id).filter((id) => !swept.has(id));
console.log(
  `glossary: ${entries.length} terms valid, ${unswept.length} chapters not swept`,
);

// Shows the sense in which a chapter uses each matched name.
if (excerpts) {
  const match = termMatcher(entries);
  const byTerm = args.includes("--hits");
  for (const id of named)
    if (byTerm && !ids.has(id)) throw new Error("No glossary entry " + id);
  for (const id of named)
    for (const chapter of byTerm
      ? new Set(hits[id].map((h) => h.chapter))
      : [id]) {
      const shown = new Set<string>();
      for (const { body } of sectionsOf(textOf.get(chapter)!)) {
        const prose = proseOf(body);
        match(prose, (term, at) => {
          if (byTerm ? term !== id : !hits[term].some((h) => h.chapter === id))
            return;
          if (shown.has(term)) return;
          shown.add(term);
          const around = prose.slice(Math.max(0, at - 50), at + 60);
          console.log(`${byTerm ? chapter : term}: ${around}`);
        });
      }
    }
} else if (!args.includes("--check") && !args.includes("--swept")) {
  for (const id of named.length ? named : unswept) {
    const text = textOf.get(id)!;
    // Terms a chapter introduces are set in bold, core statements included.
    const found = new Set(
      Array.from(
        text.matchAll(/(?<!\*)\*\*([^*\n]+?)\*\*(?!\*)/g),
        ([, bold]) => bold.replace(/\.$/, "").replace(/^(The|A|An) /, ""),
      ).filter(
        (name) =>
          !/^(Theorem|Proof|Proposition|Corollary|Claim|Lemma|Definition|A\d)\b/.test(
            name,
          ) &&
          !/[$?[\]]|:$|^Check yourself$/.test(name) &&
          name.split(" ").length <= 6 &&
          ![name, name.replace(/e?s$/, "")].some((n) =>
            names.has(n.toLowerCase()),
          ),
      ),
    );
    console.log(`${id}: ${[...found].join("; ") || "(no candidates)"}`);
  }
}

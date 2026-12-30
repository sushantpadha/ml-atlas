// Fails when a chapter link cites no record in book/sources.json, and prints
// the record to add or the records to choose from. It writes no file.
import { book, canonicalUrl } from "../src/core/book";
import { bookFiles, citeSources } from "./citations";

// A first guess at the tag, for the record that the failure prints.
function guessTag(link: string) {
  const { hostname, pathname } = new URL(link);
  const host = hostname.replace(/^www\./, "");
  if (host === "github.com" || host === "pypi.org") return "code";
  if (host.startsWith("docs.") || /\/docs\//.test(pathname)) return "docs";
  if (/^(arxiv\.org|aclanthology\.org|openreview\.net|doi\.org)$/.test(host))
    return "paper";
  return pathname.endsWith(".pdf") ? "paper" : "web";
}

const { list, unrecorded } = citeSources(book, bookFiles(true));
const today = new Date().toLocaleDateString("en-CA");
const missing = new Map<string, string>();
const uncovered = new Set<string>();
for (const { file, url, sections } of unrecorded) {
  if (!sections.length) {
    missing.set(canonicalUrl(url), file);
    continue;
  }
  const choices = sections.map((id) => `  ${id}: ${book.sources[id].url}`);
  uncovered.add(
    `${file} links to ${url}, but the records of that document are for other sections:\n` +
      choices.join("\n") +
      `\nLink to one of these, or add a record for this section or for the whole document.`,
  );
}
for (const message of uncovered) console.error(message);
for (const [url, file] of missing) {
  const record = { title: "", url, tag: guessTag(url), opened: today };
  console.error(
    `${file} links to a source with no record. Add to book/sources.json, with a new id:\n` +
      `  "new-id": ${JSON.stringify(record)}\n` +
      `Fill in the title first. An empty title fails the check.`,
  );
}
if (missing.size || uncovered.size) process.exit(1);
console.log(
  list.length,
  "sources,",
  list.filter((s) => s.cited).length,
  "cited,",
  list.filter((s) => s.tier === "core").length,
  "core",
);

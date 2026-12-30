// Fails when a chapter links to a source that book/sources.json lacks, and
// prints the record to add. It writes no file.
import { book, canonicalUrl } from "../src/book";
import { citeSources } from "./citations";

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

const { list, unrecorded } = citeSources(book);
const today = new Date().toLocaleDateString("en-CA");
const missing = new Map(
  unrecorded.map(({ file, url }) => [canonicalUrl(url), file]),
);
for (const [url, file] of missing) {
  const record = { title: "", url, tag: guessTag(url), opened: today };
  console.error(
    `${file} links to a source with no record. Add to book/sources.json, with a new id:\n` +
      `  "new-id": ${JSON.stringify(record)}`,
  );
}
if (missing.size) process.exit(1);
console.log(
  list.length,
  "sources,",
  list.filter((s) => s.cited).length,
  "cited,",
  list.filter((s) => s.tier === "core").length,
  "core",
);

// Works out from the book's files which chapters cite each source. The app's
// Bibliography page and tools/bibliography.ts both use it, so the two agree.
import { execFileSync } from "node:child_process";
import { existsSync, readdirSync, readFileSync } from "node:fs";
import {
  canonicalUrl,
  linkBase,
  linkFragment,
  type Book,
  type Source,
} from "../src/core/book.ts";

export type Citation = { chapter: string; section: string; title: string };
export type Listed = Source & {
  id: string;
  topics: string[];
  tier: "core" | "supporting";
  cited: boolean;
  cites: Citation[];
};
// A chapter link that cites no record. `sections` lists the records of the same
// document when each of them is for another section of it.
export type Unrecorded = { file: string; url: string; sections: string[] };

// Every file that may cite a source.
export const citingFolders = [
  ["book/chapters", ".mdx"],
  ["book/packs", ".md"],
  ["book/reviews", ".md"],
  ["checks", ".py"],
];
// With `tracked`, only the files git knows, so a draft left in the folder is not
// checked before someone adds it.
export function bookFiles(tracked = false) {
  const known = tracked
    ? new Set(
        execFileSync("git", [
          "ls-files",
          "-z",
          ...citingFolders.map(([f]) => f),
        ])
          .toString()
          .split("\0"),
      )
    : undefined;
  return citingFolders.flatMap(([folder, extension]) =>
    (existsSync(folder) ? readdirSync(folder) : [])
      .filter((file) => file.endsWith(extension))
      .map((file) => `${folder}/${file}`)
      .filter((path) => !known || known.has(path)),
  );
}

// Where a link ends. As in Markdown, a ")" without a "(" before it closes the
// link and is not part of it. Punctuation at the end belongs to the sentence.
function destination(found: string) {
  let open = 0;
  let end = 0;
  for (; end < found.length; end++) {
    if (found[end] === "(") open++;
    else if (found[end] === ")" && !open--) break;
  }
  return found.slice(0, end).replace(/[.,;:]+$/, "");
}

const linksIn = (text: string) =>
  (text.match(/https?:\/\/[^\s"'<>`\\|\]\[{}*]+/g) ?? [])
    .map(destination)
    .filter(
      (url) =>
        !/\/\/(localhost|127\.|www\.w3\.org)|\.\.\.|…|\$|arxiv\.org\/(abs|pdf)\/?$|arxiv\.org\/licenses/.test(
          canonicalUrl(url),
        ),
    );

function sectionsOf(text: string) {
  const found = [
    ...text.matchAll(/<Section\s+id="([^"]+)"\s+title="([^"]+)"[^>]*>/g),
  ];
  return found.map((match, i) => ({
    id: match[1],
    title: match[2],
    body: text.slice(match.index, found[i + 1]?.index),
  }));
}

export function citeSources(book: Book, files = bookFiles()) {
  const chapters = new Map(book.chapters.map((c) => [c.id, c]));
  // The addresses of each document, with the section each one names.
  const byLink = new Map<string, { id: string; fragment: string }[]>();
  for (const [id, { url, also = [] }] of Object.entries(book.sources))
    for (const address of [url, ...also]) {
      const base = linkBase(address);
      const entry = { id, fragment: linkFragment(address) };
      byLink.set(base, [...(byLink.get(base) ?? []), entry]);
    }

  // The record of the link's own section, or else the record of the whole
  // document. A record of another section is not cited.
  function recordsFor(url: string) {
    const all = byLink.get(linkBase(url)) ?? [];
    const at = (fragment: string) =>
      all.filter((entry) => entry.fragment === fragment).map((e) => e.id);
    const own = at(linkFragment(url));
    return {
      ids: own.length ? own : at(""),
      sections: [...new Set(all.map((e) => e.id))],
    };
  }

  // The records that a piece of a file cites by link or by <Cite id>, once per mention.
  function mentions(text: string) {
    const unrecorded: Omit<Unrecorded, "file">[] = [];
    const ids = linksIn(text).flatMap((url) => {
      const found = recordsFor(url);
      if (!found.ids.length) unrecorded.push({ url, sections: found.sections });
      return found.ids;
    });
    for (const [, id] of text.matchAll(/<Cite id="([^"]+)"/g))
      if (book.sources[id]) ids.push(id);
    return { ids, unrecorded };
  }

  const found = new Map(
    Object.keys(book.sources).map((id) => [
      id,
      {
        topics: new Set<string>(),
        perChapter: new Map<string, number>(),
        cites: new Map<string, Citation>(),
        starting: false,
      },
    ]),
  );
  const unrecorded: Unrecorded[] = [];
  const written = new Set<string>();

  for (const file of files) {
    const name = file.replace(/^.*\//, "").replace(/\.\w+$/, "");
    const text = readFileSync(file, "utf8");
    const isChapter = file.startsWith("book/chapters/");
    const all = mentions(text);
    if (isChapter)
      unrecorded.push(...all.unrecorded.map((link) => ({ file, ...link })));
    for (const id of all.ids) {
      const source = found.get(id)!;
      if (chapters.has(name)) source.topics.add(name);
      if (isChapter)
        source.perChapter.set(name, (source.perChapter.get(name) ?? 0) + 1);
    }
    if (!isChapter || !chapters.has(name)) continue;
    written.add(name);
    for (const section of sectionsOf(text))
      for (const id of mentions(section.body).ids)
        found.get(id)!.cites.set(`${name}#${section.id}`, {
          chapter: name,
          section: section.id,
          title: section.title,
        });
  }

  // A starting source of a written chapter may appear only in its Sources list.
  for (const chapter of book.chapters) {
    if (!written.has(chapter.id)) continue;
    for (const id of chapter.sources) {
      const source = found.get(id);
      if (!source) continue; // tools/graph.ts reports an unknown id.
      source.topics.add(chapter.id);
      source.starting = true;
      if (![...source.cites.values()].some((c) => c.chapter === chapter.id))
        source.cites.set(chapter.id + "#", {
          chapter: chapter.id,
          section: "",
          title: "Sources",
        });
    }
  }

  const title = (id: string) => chapters.get(id)?.title ?? id;
  const list: Listed[] = Object.keys(book.sources)
    .sort()
    .map((id) => {
      const { topics, perChapter, cites, starting } = found.get(id)!;
      // Core: three or more chapters cite it, or one cites it three or more times.
      const core =
        perChapter.size > 2 || Math.max(0, ...perChapter.values()) > 2;
      return {
        id,
        ...book.sources[id],
        topics: [...topics].sort(),
        tier: core ? "core" : "supporting",
        cited: perChapter.size > 0 || starting,
        cites: [...cites.values()].sort(
          (a, b) =>
            title(a.chapter).localeCompare(title(b.chapter)) ||
            a.section.localeCompare(b.section),
        ),
      };
    });
  return { list, unrecorded };
}

const LATEX: Record<string, string> = {
  "\\": "\\textbackslash{}",
  "~": "\\textasciitilde{}",
  "^": "\\textasciicircum{}",
};
// One pass, so the braces that one replacement adds are not escaped again.
const escapeLatex = (text: string) =>
  text.replace(/[\\&%$#_{}~^]/g, (c) => LATEX[c] ?? "\\" + c);

const ORGANISATION =
  /\/|\b(contributors|authors|foundation|foundations|commons|institute|university|labs?|research|group|team|project|nvidia|openai|anthropic|deepmind|google|meta|microsoft|pytorch|jax|hugging\s*face|triton|epoch\s*ai|royal\s*holloway|common\s*crawl|creative\s*commons)\b/i;

function bibtexAuthors({ authors, tag }: Source) {
  const raw = authors?.trim();
  if (!raw) return undefined;
  // A publisher, or a form that is not a list of surnames, goes in whole.
  if (
    ["docs", "code", "data", "web"].includes(tag) ||
    ORGANISATION.test(raw) ||
    /\bafter\b|\bet al\.?,/i.test(raw)
  )
    return `{${escapeLatex(raw)}}`;
  const etAl = /\s*\bet al\.?$/i;
  const list = raw
    .replace(etAl, "")
    .split(/,\s*|\s+and\s+|\s*&\s*/)
    .filter(Boolean)
    .map(escapeLatex);
  if (etAl.test(raw)) list.push("others");
  return list.join(" and ");
}

// The BibTeX entry of one source. Its key is the source id.
export function bibtex(id: string, source: Source) {
  const { title, year, url, tag, opened } = source;
  const type = tag === "book" ? "book" : "misc";
  const author = bibtexAuthors(source);
  const fields = [
    ["title", `{${escapeLatex(title)}}`],
    ...(author ? [["author", author]] : []),
    ...(year !== undefined ? [["year", String(year)]] : []),
    ...(type === "misc" ? [["howpublished", `\\url{${url}}`]] : []),
    ["url", url],
    ["urldate", opened],
  ];
  const body = fields.map(([k, v]) => `  ${k} = {${v}}`).join(",\n");
  return `@${type}{${id},\n${body}\n}`;
}

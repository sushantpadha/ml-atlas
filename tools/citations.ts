// Works out from the book's files which chapters cite each source. The app's
// Bibliography page and tools/bibliography.ts both use it, so the two agree.
import { readdirSync, readFileSync } from "node:fs";
import {
  canonicalUrl,
  linkBase,
  linkFragment,
  type Book,
  type Source,
} from "../src/book.ts";

export type Citation = { chapter: string; section: string; title: string };
export type Listed = Source & {
  id: string;
  topics: string[];
  tier: "core" | "supporting";
  cited: boolean;
  cites: Citation[];
};
export type Unrecorded = { file: string; url: string };

const folders = [
  ["book/chapters", ".mdx"],
  ["book/packs", ".md"],
  ["book/reviews", ".md"],
  ["checks", ".py"],
];
export const bookFiles = () =>
  folders.flatMap(([folder, extension]) =>
    readdirSync(folder)
      .filter((file) => file.endsWith(extension))
      .map((file) => `${folder}/${file}`),
  );

const linksIn = (text: string) =>
  (text.match(/https?:\/\/[^\s"'<>`\\|\]\[{}*]+/g) ?? []).filter(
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

export function citeSources(book: Book) {
  const chapters = new Map(book.chapters.map((c) => [c.id, c]));
  const byLink = new Map<string, string[]>();
  for (const [id, { url }] of Object.entries(book.sources)) {
    const base = linkBase(url);
    byLink.set(base, [...(byLink.get(base) ?? []), id]);
  }

  // The records a link in one file means. Two records may share a document and
  // name different sections of it. Then the link's own section decides, or else
  // the sources the chapter lists.
  function recordsFor(url: string, chapter: string) {
    const all = byLink.get(linkBase(url)) ?? [];
    if (all.length < 2) return all;
    const fragment = linkFragment(url);
    const section = all.filter(
      (id) => fragment && linkFragment(book.sources[id].url) === fragment,
    );
    if (section.length) return section;
    const listed = chapters.get(chapter)?.sources ?? [];
    const own = all.filter((id) => listed.includes(id));
    return own.length ? own : all;
  }

  // The records that a piece of a file cites by link or by <Cite id>, once per mention.
  function mentions(text: string, chapter: string) {
    const unrecorded: string[] = [];
    const ids = linksIn(text).flatMap((url) => {
      const found = recordsFor(url, chapter);
      if (!found.length) unrecorded.push(url);
      return found;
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

  for (const file of bookFiles()) {
    const name = file.replace(/^.*\//, "").replace(/\.\w+$/, "");
    const text = readFileSync(file, "utf8");
    const isChapter = file.startsWith("book/chapters/");
    const all = mentions(text, name);
    if (isChapter)
      unrecorded.push(...all.unrecorded.map((url) => ({ file, url })));
    for (const id of all.ids) {
      const source = found.get(id)!;
      if (chapters.has(name)) source.topics.add(name);
      if (isChapter)
        source.perChapter.set(name, (source.perChapter.get(name) ?? 0) + 1);
    }
    if (!isChapter || !chapters.has(name)) continue;
    written.add(name);
    for (const section of sectionsOf(text))
      for (const id of mentions(section.body, name).ids)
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

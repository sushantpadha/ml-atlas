// Where glossary terms occur. The Vite build and checks/glossary.ts both use this.

export type GlossaryEntry = {
  id: string;
  term: string;
  symbol?: string;
  aliases: string[];
  definition: string;
  keyChapters: string[];
  // Chapters where the name means something else.
  skipChapters?: string[];
  // Longer phrases where it means something else, in a chapter that also uses
  // the right sense.
  skipPhrases?: string[];
};

export type GlossaryHit = {
  chapter: string;
  section: string;
  title: string;
  count: number;
};

// Chapter text as a reader sees it, without code, drawings, tags or link addresses.
export function proseOf(text: string) {
  return (
    text
      .replace(/^[ \t]*(```|~~~)[\s\S]*?^[ \t]*\1/gm, " ")
      .replace(/<svg\b[\s\S]*?<\/svg>/g, " ")
      .replace(/`([^`\n]*)`/g, (_, code) => code.replace(/[$<>{}]/g, ""))
      .replace(/\{\/\*[\s\S]*?\*\/\}/g, " ")
      .replace(/<\/?[A-Za-z](?:"[^"]*"|'[^']*'|\{[^{}]*\}|[^<>"'{}])*>/g, " ")
      .replace(/\]\((?:[^()\s]|\([^()\s]*\))*\)/g, "]")
      .replace(/https?:\/\/\S+/g, " ")
      // "Recall at $K$" is the term "Recall at K".
      .replace(/\$([A-Za-z])\$/g, "$1")
      .replace(/\s+/g, " ")
  );
}

// The abstract before the first section has an empty id.
export function sectionsOf(text: string) {
  const start = text.indexOf("<Section ");
  const abstract = text.slice(0, start).replace(/^import .*$/gm, "");
  return [
    { id: "", title: "Abstract", body: abstract },
    ...Array.from(
      text.matchAll(
        /<Section id="([^"]+)" title="([^"]+)"[^>]*>([\s\S]*?)<\/Section>/g,
      ),
      ([, id, title, body]) => ({ id, title, body }),
    ),
  ];
}

// Returns a counter of term and alias matches per entry id. Longer names are
// matched first and then blanked, so "cross-entropy" does not also count as
// "entropy". A name with a capital inside a word (ZeRO, RAG, CLIP) must match
// case, so that it does not catch an ordinary word.
export function termMatcher(entries: GlossaryEntry[]) {
  const patterns = entries
    .flatMap((e) => [
      ...[e.term, ...e.aliases].map((name) => ({ id: e.id, name })),
      // A null id blanks the phrase without counting it.
      ...(e.skipPhrases ?? []).map((name) => ({ id: null, name })),
    ])
    .sort((a, b) => b.name.length - a.name.length)
    .map(({ id, name }) => {
      const escape = (t: string) => t.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
      // "similarity" also matches "similarities", "loss" matches "losses".
      const [stem, plural] = /[^aeiou]y$/i.test(name)
        ? [name.slice(0, -1), "(?:y|ies)"]
        : [name, /(?:s|x|ch|sh)$/i.test(name) ? "(?:es)?" : "s?"];
      let pattern = escape(stem);
      let flags = "giu";
      if (/\p{L}\p{Lu}/u.test(name)) {
        // Match case, except that a sentence may capitalise the first letter.
        const [lo, up] = [name[0].toLowerCase(), name[0].toUpperCase()];
        if (lo !== up) pattern = `[${lo}${up}]` + escape(stem.slice(1));
        flags = "gu";
      }
      return {
        id,
        lower: stem.toLowerCase(),
        re: new RegExp(
          `(?<![\\p{L}\\p{N}_])${pattern}${plural}(?![\\p{L}\\p{N}_])`,
          flags,
        ),
      };
    });
  return (prose: string, onMatch?: (id: string, at: number) => void) => {
    const counts = new Map<string, number>();
    const lower = prose.toLowerCase();
    let rest = prose;
    for (const p of patterns) {
      if (!lower.includes(p.lower)) continue;
      rest = rest.replace(p.re, (match: string, at: number) => {
        if (p.id) {
          onMatch?.(p.id, at);
          counts.set(p.id, (counts.get(p.id) ?? 0) + 1);
        }
        return "\0".repeat(match.length);
      });
    }
    return counts;
  };
}

export function collectOccurrences(
  entries: GlossaryEntry[],
  chapters: [id: string, text: string][],
) {
  const match = termMatcher(entries);
  const result: Record<string, GlossaryHit[]> = Object.fromEntries(
    entries.map((e) => [e.id, []]),
  );
  const skipped = new Set(
    entries.flatMap((e) => (e.skipChapters ?? []).map((c) => e.id + "/" + c)),
  );
  for (const [chapter, text] of chapters)
    for (const { id, title, body } of sectionsOf(text))
      for (const [entry, count] of match(proseOf(body)))
        if (!skipped.has(entry + "/" + chapter))
          result[entry].push({ chapter, section: id, title, count });
  return result;
}

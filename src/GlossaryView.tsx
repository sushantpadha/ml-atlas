import { useMemo, useState } from "react";
import rawEntries from "./glossary.json";
import occurrences from "virtual:glossary";
import { byId, parts } from "./graph";
import { IconSearch } from "./icons";

type Entry = {
  id: string;
  term: string;
  symbol?: string;
  aliases: string[];
  definition: string;
  keyChapters: string[];
};

function cleanDefinition(text: string): string {
  const stripped = text.replace(/^Draft placeholder\s*\([^)]*\):\s*/i, "");
  return stripped ? stripped[0].toUpperCase() + stripped.slice(1) : text;
}

const entries = rawEntries as Entry[];

export default function GlossaryView() {
  const [query, setQuery] = useState("");
  const [letter, setLetter] = useState("All");

  const letters = useMemo(() => {
    const set = new Set(entries.map((e) => e.term[0].toUpperCase()));
    return ["All", ...Array.from(set).sort()];
  }, []);

  const filtered = useMemo(() => {
    const q = query.trim().toLowerCase();
    return entries
      .filter((e) => letter === "All" || e.term[0].toUpperCase() === letter)
      .filter((e) => {
        if (!q) return true;
        return [e.term, e.symbol ?? "", e.definition, ...e.aliases]
          .join(" ")
          .toLowerCase()
          .includes(q);
      })
      .sort((a, b) => a.term.localeCompare(b.term));
  }, [query, letter]);

  return (
    <section className="glossary" aria-label="Glossary">
      <h1>Glossary</h1>
      <p className="glossary-note">
        Definitions are drafts until after the chapter rewrite (#4). Section
        occurrences are collected across written chapters at build time.
      </p>

      <div className="glossary-controls">
        <label className="glossary-search">
          <IconSearch width={14} height={14} />
          <input
            type="search"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Filter terms, aliases, or symbols"
            aria-label="Filter glossary"
          />
        </label>
        <div className="glossary-letters" role="group" aria-label="Filter by letter">
          {letters.map((l) => (
            <button
              key={l}
              type="button"
              aria-pressed={letter === l}
              onClick={() => setLetter(l)}
            >
              {l}
            </button>
          ))}
        </div>
      </div>

      <p className="glossary-count">
        {filtered.length} {filtered.length === 1 ? "term" : "terms"}
      </p>

      {filtered.length === 0 ? (
        <p>No glossary entries match that filter.</p>
      ) : (
        <ul className="glossary-list">
          {filtered.map((entry) => {
            const hits = occurrences[entry.id] ?? [];
            const keySet = new Set(entry.keyChapters);
            const otherHits = hits.filter((h) => !keySet.has(h.chapter));
            return (
              <li key={entry.id} id={"term-" + entry.id} className="glossary-card">
                <div className="glossary-head">
                  <h2>{entry.term}</h2>
                  {entry.symbol && (
                    <span className="glossary-symbol">{entry.symbol}</span>
                  )}
                </div>
                {entry.aliases.length > 0 && (
                  <p className="glossary-aliases">
                    Also: {entry.aliases.join(", ")}
                  </p>
                )}
                <p className="glossary-def">{cleanDefinition(entry.definition)}</p>
                <div className="glossary-keys">
                  <span className="glossary-label">Key chapters</span>
                  {entry.keyChapters
                    .filter((cid) => byId.has(cid))
                    .map((cid, idx) => {
                      const ch = byId.get(cid)!;
                      return (
                        <a
                          key={cid}
                          href={"#/" + cid}
                          className={idx === 0 ? "is-defining" : ""}
                          title={idx === 0 ? "Defining chapter" : parts[ch.part]}
                        >
                          {ch.title}
                        </a>
                      );
                    })}
                </div>
                <details className="glossary-occurrences">
                  <summary>
                    Occurrences ({hits.length}{" "}
                    {hits.length === 1 ? "section" : "sections"}
                    {otherHits.length > 0
                      ? ` · ${otherHits.length} outside key chapters`
                      : ""}
                    )
                  </summary>
                  {hits.length === 0 ? (
                    <p className="glossary-empty">No written-chapter hits yet.</p>
                  ) : (
                    <ul>
                      {hits.map((h) => {
                        const ch = byId.get(h.chapter);
                        return (
                          <li key={h.chapter + "/" + h.section}>
                            <a href={`#/${h.chapter}/${h.section}`}>
                              {ch?.title ?? h.chapter} — {h.title}
                            </a>{" "}
                            <span className="glossary-hit-count">
                              ×{h.count}
                            </span>
                          </li>
                        );
                      })}
                    </ul>
                  )}
                </details>
              </li>
            );
          })}
        </ul>
      )}
    </section>
  );
}

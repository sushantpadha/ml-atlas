import { useMemo, useState } from "react";
import rawEntries from "./bibliography.json";
import { byId, parts } from "./graph";
import { IconSearch } from "./icons";

type Entry = {
  url: string;
  title: string;
  fetched: string;
  topics: string[];
  tier: "core" | "supporting";
  cited: boolean;
};

const entries = rawEntries as Entry[];

const monthFormatter = new Intl.DateTimeFormat("en-US", {
  month: "long",
  year: "numeric",
  timeZone: "UTC",
});

function formatMonth(ym: string): string {
  const [year, month] = ym.split("-").map(Number);
  if (!year || !month) return ym;
  return monthFormatter.format(new Date(Date.UTC(year, month - 1, 1)));
}

function getHostname(url: string): string {
  try {
    return new URL(url).hostname;
  } catch {
    return "";
  }
}

type IndexedEntry = Entry & {
  month: string;
  hostname: string;
  searchText: string;
};

const indexed: IndexedEntry[] = entries.map((e) => {
  const topicText = e.topics
    .map((tid) => {
      const ch = byId.get(tid);
      return ch ? `${tid} ${ch.title}` : tid;
    })
    .join(" ");
  return {
    ...e,
    month: e.fetched.slice(0, 7),
    hostname: getHostname(e.url),
    searchText: `${e.title} ${e.url} ${topicText}`.toLowerCase(),
  };
});

const summaryCounts = {
  total: entries.length,
  core: entries.filter((e) => e.tier === "core").length,
  supporting: entries.filter((e) => e.tier === "supporting").length,
  cited: entries.filter((e) => e.cited).length,
  consulted: entries.filter((e) => !e.cited).length,
};

function EntryRow({ entry }: { entry: IndexedEntry }) {
  return (
    <li className="bib-entry">
      <div className="bib-title-line">
        <a href={entry.url} target="_blank" rel="noopener noreferrer">
          {entry.title}
        </a>
        {!entry.cited && (
          <span className="bib-mark">consulted, not cited</span>
        )}
      </div>
      <div className="bib-meta">
        {entry.hostname && <span className="bib-host">{entry.hostname}</span>}
        <time dateTime={entry.fetched}>{entry.fetched}</time>
      </div>
      {entry.topics.length > 0 && (
        <div className="bib-topics">
          {entry.topics.map((tid) => {
            const ch = byId.get(tid);
            return (
              <a
                key={tid}
                href={`#/${tid}`}
                title={ch ? parts[ch.part] : undefined}
              >
                {ch?.title ?? tid}
              </a>
            );
          })}
        </div>
      )}
    </li>
  );
}

export default function BibliographyView() {
  const [query, setQuery] = useState("");
  const [openSupporting, setOpenSupporting] = useState<Record<string, boolean>>(
    {},
  );

  const needle = query.trim().toLowerCase();

  const { groups, matchCount } = useMemo(() => {
    const byMonth = new Map<
      string,
      { core: IndexedEntry[]; supporting: IndexedEntry[] }
    >();
    let count = 0;

    for (const entry of indexed) {
      if (needle && !entry.searchText.includes(needle)) continue;
      count += 1;
      let group = byMonth.get(entry.month);
      if (!group) {
        group = { core: [], supporting: [] };
        byMonth.set(entry.month, group);
      }
      if (entry.tier === "core") group.core.push(entry);
      else group.supporting.push(entry);
    }

    const sorted = Array.from(byMonth.entries())
      .sort(([a], [b]) => b.localeCompare(a))
      .map(([month, group]) => ({
        month,
        label: formatMonth(month),
        core: group.core.sort((a, b) => a.title.localeCompare(b.title)),
        supporting: group.supporting.sort((a, b) =>
          a.title.localeCompare(b.title),
        ),
      }));

    return { groups: sorted, matchCount: count };
  }, [needle]);

  return (
    <section className="bib" aria-label="Bibliography">
      <h1>Bibliography</h1>
      <p className="bib-intro">
        This book tracks {summaryCounts.total} sources:{" "}
        {summaryCounts.core} core and {summaryCounts.supporting} supporting (
        {summaryCounts.cited} cited in chapters, {summaryCounts.consulted}{" "}
        consulted but not cited). A source is listed as core when a chapter
        cites it three or more times or three or more chapters cite it. Being
        listed here does not mean a source supports every claim near it.
      </p>

      <div className="bib-controls">
        <label className="bib-search">
          <IconSearch width={14} height={14} />
          <input
            type="search"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Filter by title, URL, or topic"
            aria-label="Filter bibliography"
          />
        </label>
      </div>

      <p className="bib-count">
        {needle
          ? `${matchCount} of ${summaryCounts.total} ${summaryCounts.total === 1 ? "source" : "sources"}`
          : `${summaryCounts.total} ${summaryCounts.total === 1 ? "source" : "sources"}`}
      </p>

      {groups.length === 0 ? (
        <p>No bibliography entries match that filter.</p>
      ) : (
        groups.map(({ month, label, core, supporting }) => {
          const isOpen = !!openSupporting[month];
          return (
            <section
              key={month}
              className="bib-month"
              aria-labelledby={`bib-month-${month}`}
            >
              <h2 id={`bib-month-${month}`}>{label}</h2>

              {core.length > 0 && (
                <div className="bib-tier">
                  <h3>
                    Core sources{" "}
                    <span className="bib-tier-count">({core.length})</span>
                  </h3>
                  <p className="bib-tier-note">The chapters rest on these.</p>
                  <ul className="bib-list">
                    {core.map((entry) => (
                      <EntryRow key={entry.url} entry={entry} />
                    ))}
                  </ul>
                </div>
              )}

              {supporting.length > 0 && (
                <details
                  className="bib-tier bib-supporting"
                  open={isOpen}
                  onToggle={(e) => {
                    const nextOpen = (e.currentTarget as HTMLDetailsElement)
                      .open;
                    setOpenSupporting((prev) =>
                      prev[month] === nextOpen
                        ? prev
                        : { ...prev, [month]: nextOpen },
                    );
                  }}
                >
                  <summary>
                    Supporting sources{" "}
                    <span className="bib-tier-count">
                      ({supporting.length})
                    </span>
                  </summary>
                  {isOpen && (
                    <ul className="bib-list">
                      {supporting.map((entry) => (
                        <EntryRow key={entry.url} entry={entry} />
                      ))}
                    </ul>
                  )}
                </details>
              )}
            </section>
          );
        })
      )}
    </section>
  );
}

import { useCallback, useMemo, useRef, useState } from "react";
import rawEntries from "../book/bibliography.json";
import { byId, parts } from "./graph";
import { IconCheck, IconCopy, IconSearch } from "./icons";

type Tag =
  "paper" | "book" | "notes" | "docs" | "code" | "blog" | "data" | "web";

type Citation = {
  chapter: string;
  section: string;
  title: string;
};

type Entry = {
  id: string;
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
};

const entries = rawEntries as Entry[];

let bibCache: { raw: string; byId: Map<string, string> } | null = null;
let bibPromise: Promise<{ raw: string; byId: Map<string, string> }> | null =
  null;

function loadBibtex(): Promise<{ raw: string; byId: Map<string, string> }> {
  if (bibCache) return Promise.resolve(bibCache);
  if (!bibPromise) {
    bibPromise = import("../book/bibliography.bib?raw").then((mod) => {
      const raw = mod.default;
      const byIdMap = new Map<string, string>();
      for (const block of raw.trim().split(/\n\n+/)) {
        const match = block.match(/note = \{Reference ([^}]+)\}/);
        if (match) byIdMap.set(match[1], block);
      }
      bibCache = { raw, byId: byIdMap };
      return bibCache;
    });
  }
  return bibPromise;
}

async function copyText(text: string): Promise<boolean> {
  try {
    if (navigator.clipboard?.writeText) {
      await navigator.clipboard.writeText(text);
      return true;
    }
  } catch {
    // Fall through to legacy textarea copy attempt.
  }
  try {
    const area = document.createElement("textarea");
    area.value = text;
    area.setAttribute("readonly", "");
    area.style.position = "fixed";
    area.style.opacity = "0";
    document.body.appendChild(area);
    area.select();
    const ok = document.execCommand("copy");
    document.body.removeChild(area);
    return ok;
  } catch {
    return false;
  }
}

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

function compareId(a: string, b: string): number {
  const pa = a.split(".").map(Number);
  const pb = b.split(".").map(Number);
  for (let i = 0; i < 3; i++) {
    const diff = (pa[i] ?? 0) - (pb[i] ?? 0);
    if (diff !== 0) return diff;
  }
  return 0;
}

/** Trim long titles at their subtitle separator for compact citation lines. */
function displayTitle(title: string): string {
  const clean = title.trim();
  if (clean.length <= 68) return clean;
  const colonIdx = clean.indexOf(":");
  if (colonIdx >= 16 && colonIdx < clean.length - 4) {
    return clean.slice(0, colonIdx).trim();
  }
  const dashMatch = clean.match(/\s[—–]\s/);
  if (dashMatch && dashMatch.index !== undefined && dashMatch.index >= 16) {
    return clean.slice(0, dashMatch.index).trim();
  }
  return clean;
}

function formatAttribution(entry: Entry): string {
  const partsOut: string[] = [];
  if (entry.authors) partsOut.push(entry.authors);
  if (entry.year !== undefined) partsOut.push(String(entry.year));
  return partsOut.join(", ");
}

type IndexedEntry = Entry & {
  month: string;
  shortTitle: string;
  attribution: string;
  searchText: string;
};

const indexed: IndexedEntry[] = entries.map((e) => {
  const topicText = e.topics
    .map((tid) => {
      const ch = byId.get(tid);
      return ch ? `${tid} ${ch.title}` : tid;
    })
    .join(" ");
  const citeText = e.cites
    .map((c) => `${byId.get(c.chapter)?.title ?? c.chapter} ${c.title}`)
    .join(" ");
  return {
    ...e,
    month: e.fetched.slice(0, 7),
    shortTitle: displayTitle(e.title),
    attribution: formatAttribution(e),
    searchText:
      `${e.id} ${e.tag} ${e.title} ${e.authors ?? ""} ${e.year ?? ""} ${e.url} ${topicText} ${citeText}`.toLowerCase(),
  };
});

const summaryCounts = {
  total: entries.length,
  core: entries.filter((e) => e.tier === "core").length,
  supporting: entries.filter((e) => e.tier === "supporting").length,
  cited: entries.filter((e) => e.cited).length,
};

type CopyState = "copied" | "failed";

function EntryRow({
  entry,
  copyState,
  onCopy,
}: {
  entry: IndexedEntry;
  copyState?: CopyState;
  onCopy: (id: string) => void;
}) {
  const [showAllCites, setShowAllCites] = useState(false);
  const trimmed = entry.shortTitle !== entry.title;
  const shownCites = showAllCites ? entry.cites : entry.cites.slice(0, 3);
  const extraCount = Math.max(0, entry.cites.length - 3);
  const copyLabel =
    copyState === "copied"
      ? "Copied"
      : copyState === "failed"
        ? "Copy failed"
        : "Copy BibTeX";
  return (
    <li className="bib-entry" id={`ref-${entry.id}`}>
      <div className="bib-num">{entry.id}</div>
      <div className="bib-body">
        <div className="bib-line">
          <span className={`bib-tag bib-tag-${entry.tag}`}>{entry.tag}</span>
          <span className="bib-citation">
            <a
              href={entry.url}
              target="_blank"
              rel="noopener noreferrer"
              title={trimmed ? entry.title : undefined}
            >
              {entry.shortTitle}
            </a>
            {entry.attribution && (
              <span className="bib-attr"> · {entry.attribution}</span>
            )}
            <button
              type="button"
              className="bib-copy-entry"
              data-state={copyState}
              aria-label={copyLabel}
              onClick={() => onCopy(entry.id)}
            >
              {copyState === "copied" ? (
                <IconCheck width={13} height={13} />
              ) : (
                <IconCopy width={13} height={13} />
              )}
              <span className="bib-copy-tip" aria-hidden="true">
                {copyLabel}
              </span>
            </button>
          </span>
        </div>
        {entry.cited && entry.cites.length > 0 && (
          <ul className="bib-cites" aria-label="Cited in">
            {shownCites.map((c) => {
              const ch = byId.get(c.chapter);
              const chTitle = ch?.title ?? c.chapter;
              return (
                <li key={`${c.chapter}#${c.section}`}>
                  <a
                    href={`#/${c.chapter}${c.section && "/" + c.section}`}
                    title={ch ? parts[ch.part] : undefined}
                  >
                    <span className="bib-arrow" aria-hidden="true">
                      ↪
                    </span>{" "}
                    {chTitle} · {c.title}
                  </a>
                </li>
              );
            })}
            {extraCount > 0 && (
              <li>
                <button
                  type="button"
                  className="bib-cites-toggle"
                  aria-expanded={showAllCites}
                  onClick={() => setShowAllCites((v) => !v)}
                >
                  {showAllCites ? "Show fewer" : `+${extraCount} more`}
                </button>
              </li>
            )}
          </ul>
        )}
      </div>
    </li>
  );
}

export default function BibliographyView() {
  const [query, setQuery] = useState("");
  const [openSupporting, setOpenSupporting] = useState<Record<string, boolean>>(
    {},
  );
  const [allCopyState, setAllCopyState] = useState<CopyState | undefined>();
  const [entryCopyStates, setEntryCopyStates] = useState<
    Record<string, CopyState>
  >({});
  const timersRef = useRef<Map<string, number>>(new Map());

  const flashState = useCallback((key: string, state: CopyState) => {
    const prevTimer = timersRef.current.get(key);
    if (prevTimer) window.clearTimeout(prevTimer);

    if (key === "__all__") {
      setAllCopyState(state);
    } else {
      setEntryCopyStates((prev) => ({ ...prev, [key]: state }));
    }

    const timer = window.setTimeout(() => {
      timersRef.current.delete(key);
      if (key === "__all__") {
        setAllCopyState(undefined);
      } else {
        setEntryCopyStates((prev) => {
          const next = { ...prev };
          delete next[key];
          return next;
        });
      }
    }, 1800);
    timersRef.current.set(key, timer);
  }, []);

  const handleCopyAll = useCallback(async () => {
    try {
      const { raw } = await loadBibtex();
      const ok = await copyText(raw);
      flashState("__all__", ok ? "copied" : "failed");
    } catch {
      flashState("__all__", "failed");
    }
  }, [flashState]);

  const handleDownloadAll = useCallback(async () => {
    try {
      const { raw } = await loadBibtex();
      const blob = new Blob([raw], {
        type: "application/x-bibtex;charset=utf-8",
      });
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = "bibliography.bib";
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      window.setTimeout(() => URL.revokeObjectURL(url), 1000);
    } catch {
      flashState("__all__", "failed");
    }
  }, [flashState]);

  const handleCopyEntry = useCallback(
    async (id: string) => {
      try {
        const { byId: map } = await loadBibtex();
        const block = map.get(id);
        if (!block) {
          flashState(id, "failed");
          return;
        }
        const ok = await copyText(block);
        flashState(id, ok ? "copied" : "failed");
      } catch {
        flashState(id, "failed");
      }
    },
    [flashState],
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
        core: group.core.sort((a, b) => compareId(a.id, b.id)),
        supporting: group.supporting.sort((a, b) => compareId(a.id, b.id)),
      }));

    return { groups: sorted, matchCount: count };
  }, [needle]);

  return (
    <section className="bib" aria-label="Bibliography">
      <header className="bib-head">
        <h1>Bibliography</h1>
        <div className="bib-subrow">
          <p className="bib-counts">
            {summaryCounts.total} sources · {summaryCounts.core} core ·{" "}
            {summaryCounts.supporting} supporting · {summaryCounts.cited} cited
          </p>
          <div className="bib-export">
            <button
              type="button"
              className="bib-btn"
              data-state={allCopyState}
              onClick={handleCopyAll}
            >
              {allCopyState === "copied"
                ? "Copied"
                : allCopyState === "failed"
                  ? "Copy failed"
                  : "Copy .bib"}
            </button>
            <button
              type="button"
              className="bib-btn"
              onClick={handleDownloadAll}
            >
              Download .bib
            </button>
          </div>
        </div>
      </header>

      <div className="bib-controls">
        <label className="bib-search">
          <IconSearch width={14} height={14} />
          <input
            type="search"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Filter by number, tag, title, author, or chapter"
            aria-label="Filter bibliography"
          />
        </label>
        {needle && (
          <p className="bib-match">
            {matchCount} of {summaryCounts.total}{" "}
            {summaryCounts.total === 1 ? "source" : "sources"}
          </p>
        )}
      </div>

      {groups.length === 0 ? (
        <p className="bib-empty">No matching entries.</p>
      ) : (
        groups.map(({ month, label, core, supporting }) => {
          const isOpen = !!openSupporting[month] || !!needle;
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
                    Core <span className="bib-tier-count">{core.length}</span>
                  </h3>
                  <ul className="bib-list">
                    {core.map((entry) => (
                      <EntryRow
                        key={entry.url}
                        entry={entry}
                        copyState={entryCopyStates[entry.id]}
                        onCopy={handleCopyEntry}
                      />
                    ))}
                  </ul>
                </div>
              )}

              {supporting.length > 0 && (
                <details
                  className="bib-tier bib-supporting"
                  open={isOpen}
                  onToggle={(e) => {
                    if (needle) return;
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
                    Supporting{" "}
                    <span className="bib-tier-count">{supporting.length}</span>
                  </summary>
                  {isOpen && (
                    <ul className="bib-list">
                      {supporting.map((entry) => (
                        <EntryRow
                          key={entry.url}
                          entry={entry}
                          copyState={entryCopyStates[entry.id]}
                          onCopy={handleCopyEntry}
                        />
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

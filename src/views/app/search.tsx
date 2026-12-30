// The search box, the list under it, and the palette that Cmd/Ctrl+K opens.
import {
  useEffect,
  useMemo,
  useRef,
  useState,
  type KeyboardEvent,
} from "react";
import { graph, parts } from "../../core/graph";
import { paths } from "../../core/paths";
import { chapterStatus } from "../../core/status";
import type { Note, Progress } from "../../core/storage";
import { symbols } from "../../core/symbols";
import { Link, StatusBadge } from "../shared/components";
import { IconSearch } from "../shared/icons";

// `box` and `panel` sit in different places on the page, so this is a hook. Its
// functions may be called from a listener that was added on the first render.
export function useSearch(notes: Note[], progress: Progress) {
  const [query, find] = useState("");
  const [paletteOpen, setPaletteOpen] = useState(false);
  const [limit, setLimit] = useState(25);
  const searchInput = useRef<HTMLInputElement>(null);
  const matchesBox = useRef<HTMLDivElement>(null);
  const pendingFocusIdx = useRef<number | null>(null);
  const paletteReturnFocus = useRef<HTMLElement | null>(null);
  const paletteOpenRef = useRef(paletteOpen);
  const queryRef = useRef(query);
  paletteOpenRef.current = paletteOpen;
  queryRef.current = query;
  const closePalette = (restore = true) => {
    find("");
    setPaletteOpen(false);
    const target = paletteReturnFocus.current;
    paletteReturnFocus.current = null;
    if (
      restore &&
      target &&
      target !== searchInput.current &&
      document.contains(target) &&
      !/INPUT|TEXTAREA|SELECT/.test(target.tagName)
    ) {
      target.focus();
    } else if (document.activeElement === searchInput.current) {
      searchInput.current?.blur();
    }
  };
  const [prose, setProse] = useState<Record<string, string>>();
  const [proseFailed, failProse] = useState(false);
  const loadProse = () => {
    if (!prose)
      import("virtual:prose").then(
        (m) => setProse(m.default),
        () => failProse(true),
      );
  };
  useEffect(() => {
    setLimit(25);
    pendingFocusIdx.current = null;
  }, [query]);
  useEffect(() => {
    const idx = pendingFocusIdx.current;
    if (idx === null) return;
    const links =
      matchesBox.current?.querySelectorAll<HTMLAnchorElement>("p > .xref > a");
    const target = links?.[idx];
    if (target) {
      pendingFocusIdx.current = null;
      target.focus();
    }
  }, [limit]);
  useEffect(() => {
    if (!query && !paletteOpen) return;
    const outside = (e: PointerEvent) => {
      const target = e.target as Node;
      if (
        !searchInput.current?.contains(target) &&
        !matchesBox.current?.contains(target)
      ) {
        find("");
        setPaletteOpen(false);
      }
    };
    document.addEventListener("pointerdown", outside);
    return () => document.removeEventListener("pointerdown", outside);
  }, [query, paletteOpen]);
  const metaIndex = useMemo(
    () =>
      new Map(
        graph.map((c) => [
          c.id,
          [c.title, c.idea, c.question].join(" ").toLowerCase(),
        ]),
      ),
    [],
  );
  const proseIndex = useMemo(() => {
    if (!prose) return null;
    const map = new Map<string, string>();
    for (const [k, v] of Object.entries(prose)) map.set(k, v.toLowerCase());
    return map;
  }, [prose]);
  const notesIndex = useMemo(() => {
    const map = new Map<string, string>();
    for (const k of notes) {
      const chunk = (k.quote + " " + k.text).toLowerCase();
      map.set(k.chapter, (map.get(k.chapter) ?? "") + " " + chunk);
    }
    return map;
  }, [notes]);
  const needle = query.trim().toLowerCase();
  const symbolHits = useMemo(() => {
    if (!needle) return [];
    return symbols.filter(
      (s) =>
        s.symbol.toLowerCase().includes(needle) ||
        s.meaning.toLowerCase().includes(needle) ||
        s.aliases.some((a) => a.toLowerCase().includes(needle)),
    );
  }, [needle]);
  const symbolChapterIds = useMemo(
    () =>
      new Set(symbolHits.map((s) => s.chapterId).filter(Boolean) as string[]),
    [symbolHits],
  );
  const matches = useMemo(() => {
    if (!needle) return [];
    return graph.filter(
      (c) =>
        metaIndex.get(c.id)?.includes(needle) ||
        proseIndex?.get(c.id)?.includes(needle) ||
        notesIndex.get(c.id)?.includes(needle) ||
        symbolChapterIds.has(c.id),
    );
  }, [needle, metaIndex, proseIndex, notesIndex, symbolChapterIds]);
  const nextTourStop = useMemo(
    () =>
      paths.tour.stops.find((c) => !(progress[c.id] ?? []).includes("done")) ??
      paths.tour.stops[0],
    [progress],
  );
  const shownMatches = matches.slice(0, limit);
  const onSearchKey = (e: KeyboardEvent<HTMLInputElement>) => {
    if (e.key === "Escape") {
      e.preventDefault();
      closePalette(true);
    } else if (e.key === "Tab" && paletteOpen && !e.shiftKey) {
      const first = matchesBox.current?.querySelector<HTMLElement>(
        "a[href], button:not(:disabled)",
      );
      if (first) {
        e.preventDefault();
        first.focus();
      }
    } else if (e.key === "Tab" && paletteOpen && e.shiftKey) {
      const focusable = Array.from(
        matchesBox.current?.querySelectorAll<HTMLElement>(
          "a[href], button:not(:disabled)",
        ) ?? [],
      );
      const last = focusable.at(-1);
      if (last) {
        e.preventDefault();
        last.focus();
      }
    } else if (e.key === "ArrowDown") {
      const first = matchesBox.current?.querySelector<HTMLAnchorElement>("a");
      if (first) {
        e.preventDefault();
        first.focus();
      }
    } else if (e.key === "Enter" && shownMatches.length > 0) {
      e.preventDefault();
      const target = shownMatches[0];
      closePalette(false);
      location.hash = "/" + target.id;
    }
  };
  const onMatchesKey = (e: KeyboardEvent<HTMLDivElement>) => {
    if (e.key === "Escape") {
      e.preventDefault();
      closePalette(true);
      return;
    }
    if (e.key === "Tab" && paletteOpen) {
      const focusable = Array.from(
        matchesBox.current?.querySelectorAll<HTMLElement>(
          "a[href], button:not(:disabled)",
        ) ?? [],
      );
      const active = document.activeElement as HTMLElement | null;
      const idx = active ? focusable.indexOf(active) : -1;
      if (!e.shiftKey && idx === focusable.length - 1) {
        e.preventDefault();
        searchInput.current?.focus();
        return;
      }
      if (e.shiftKey && idx === 0) {
        e.preventDefault();
        searchInput.current?.focus();
        return;
      }
    }
    if (e.key !== "ArrowDown" && e.key !== "ArrowUp") return;
    const links = Array.from(
      matchesBox.current?.querySelectorAll<HTMLAnchorElement>(
        "p > .xref > a",
      ) ?? [],
    );
    const active = document.activeElement as HTMLAnchorElement | null;
    const idx = active ? links.indexOf(active) : -1;
    if (idx === -1) return;
    e.preventDefault();
    if (e.key === "ArrowUp" && idx === 0) {
      searchInput.current?.focus();
      return;
    }
    const next = links[idx + (e.key === "ArrowDown" ? 1 : -1)];
    next?.focus();
  };
  const openPalette = () => {
    paletteReturnFocus.current = document.activeElement as HTMLElement | null;
    setPaletteOpen(true);
    loadProse();
    requestAnimationFrame(() => searchInput.current?.focus());
  };
  const escape = () => {
    if (
      paletteOpenRef.current ||
      queryRef.current ||
      document.activeElement === searchInput.current
    ) {
      closePalette(true);
    }
  };
  const focus = () => searchInput.current?.focus();
  const reset = () => {
    find("");
    setPaletteOpen(false);
  };
  const box = (
    <div className="search-wrap">
      <IconSearch width={14} height={14} className="search-ico" />
      <input
        ref={searchInput}
        type="search"
        aria-label="Search"
        placeholder="Search the atlas"
        value={query}
        onFocus={loadProse}
        onKeyDown={onSearchKey}
        onChange={(e) => find(e.target.value)}
      />
      {!query && (
        <kbd className="search-kbd" aria-hidden="true">
          /
        </kbd>
      )}
    </div>
  );
  const panel = (query || paletteOpen) && (
    <div
      className={"matches" + (paletteOpen ? " is-palette" : "")}
      ref={matchesBox}
      onKeyDown={onMatchesKey}
      onClick={(e) => {
        if ((e.target as Element).closest("a")) {
          find("");
          setPaletteOpen(false);
        }
      }}
    >
      {!needle ? (
        <>
          <div className="matches-group-title">Resume TinyCLIP</div>
          <a className="matches-resume" href={"#/" + nextTourStop.id}>
            <div>
              <strong>{nextTourStop.title}</strong>
              <small>
                Stop {paths.tour.stops.indexOf(nextTourStop) + 1} of{" "}
                {paths.tour.stops.length} · {parts[nextTourStop.part]}
              </small>
            </div>
            <span className="tour-badge start">Continue</span>
          </a>
          <p className="matches-meta">
            Type to search chapters, notes, or symbols (e.g. <code>tau</code>,{" "}
            <code>τ</code>, <code>dh</code>). Press <kbd>⌘K</kbd> or{" "}
            <kbd>/</kbd> anytime.
          </p>
        </>
      ) : matches.length || symbolHits.length ? (
        <>
          {symbolHits.length > 0 && (
            <>
              <div className="matches-group-title">Notation & Symbols</div>
              {symbolHits.slice(0, 5).map((s) => (
                <div className="matches-symbol" key={s.symbol}>
                  <strong>{s.symbol}</strong> — {s.meaning}
                </div>
              ))}
            </>
          )}
          {matches.length > 0 && (
            <>
              <div className="matches-group-title">Chapters</div>
              <p className="matches-meta">
                Showing {shownMatches.length} of {matches.length}{" "}
                {matches.length === 1 ? "match" : "matches"}
              </p>
              {shownMatches.map((c) => (
                <p key={c.id}>
                  <Link id={c.id} /> · {parts[c.part]}{" "}
                  <StatusBadge status={chapterStatus(c.id)} compact />
                  <br />
                  {c.question}
                </p>
              ))}
              {matches.length > shownMatches.length && (
                <button
                  type="button"
                  className="matches-more"
                  onClick={() => {
                    pendingFocusIdx.current = shownMatches.length;
                    setLimit((n) => n + 25);
                  }}
                >
                  Show more ({matches.length - shownMatches.length} remaining)
                </button>
              )}
            </>
          )}
        </>
      ) : prose ? (
        "No matches"
      ) : (
        !proseFailed && "Loading the chapter text"
      )}
      {proseFailed && (
        <p>The chapter text did not load. Reload the page to search it.</p>
      )}
    </div>
  );
  return { box, panel, openPalette, escape, focus, reset };
}

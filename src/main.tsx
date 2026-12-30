import { revision } from "./revision";
import { createRoot } from "react-dom/client";
import {
  Component,
  createContext,
  lazy,
  memo,
  Suspense,
  useContext,
  useEffect,
  useId,
  useLayoutEffect,
  useMemo,
  useRef,
  useState,
  type ComponentType,
  type ReactNode,
} from "react";
import words from "virtual:words";
import { Atlas } from "./Map";
import { graph, parts, byId, type Chapter } from "./graph";
import {
  Link,
  Readings,
  StatusBadge,
  chapterStatus,
  written,
  useStored,
  type Progress,
  type SetProgress,
} from "./shared";
import { firstView, paths, type View } from "./views";
import { symbols } from "./symbols";
import { InlineNotes, Notebook, type Note } from "./Notes";
import {
  IconArrowLeft,
  IconArrowRight,
  IconChevronDown,
  IconDone,
  IconHash,
  IconKeyboard,
  IconMoon,
  IconNote,
  IconSearch,
  IconSun,
  IconTick,
} from "./icons";
import { ShortcutsModal } from "./ShortcutsModal";
import "@fontsource/source-serif-4/latin-400.css";
import "@fontsource/source-serif-4/latin-600.css";
import "@fontsource/ibm-plex-sans/latin-400.css";
import "@fontsource/ibm-plex-sans/latin-600.css";
import "katex/dist/katex.min.css";
import "./style.css";

const NotationView = lazy(() => import("./NotationView"));
const GlossaryView = lazy(() => import("./GlossaryView"));
const BibliographyView = lazy(() => import("./BibliographyView"));
const WelcomeView = lazy(() => import("./WelcomeView"));

class NotationBoundary extends Component<
  { children: ReactNode },
  { failed: boolean }
> {
  state = { failed: false };
  static getDerivedStateFromError() {
    return { failed: true };
  }
  render() {
    return this.state.failed ? (
      <p role="alert">The notation guide did not load. Reload to try again.</p>
    ) : (
      this.props.children
    );
  }
}
type Content = ComponentType<{ components: Record<string, unknown> }>;
const files = import.meta.glob<Content>("./chapters/*.mdx", {
  import: "default",
});
const loaded = new Map<string, Content>();
// A page appears only after its chapter has loaded, so scrolling, section links
// and note anchors always run against the full text.
function load(url: string) {
  const id = url.split("?")[0].split("/")[0];
  const file = files["./chapters/" + id + ".mdx"];
  if (!file || loaded.has(id)) return Promise.resolve();
  return (async () => {
    try {
      loaded.set(id, await file());
      sessionStorage.removeItem("reloaded");
    } catch {
      // An update replaces the cached files of a page that is still open.
      // One reload moves that page to the new files.
      if (!sessionStorage.getItem("reloaded")) {
        sessionStorage.setItem("reloaded", id);
        location.reload();
        await new Promise(() => {});
      }
    }
  })();
}
// Silent background prefetch — never reloads the page if a future chunk fails.
function prefetch(id: string) {
  const file = files["./chapters/" + id + ".mdx"];
  if (!file || loaded.has(id)) return;
  file().then(
    (mod) => loaded.set(id, mod),
    () => {},
  );
}
type ReaderWidth = "normal" | "wide" | "focus";
const isValidView = (v: string | null): v is View =>
  v === "llm" || v === "tour" || v === "all";
const address = () => {
  const raw = location.hash.slice(2);
  return raw || "welcome";
};
const parseAddress = (raw: string) => {
  const qIdx = raw.indexOf("?");
  const path = qIdx >= 0 ? raw.slice(0, qIdx) : raw;
  const search = qIdx >= 0 ? raw.slice(qIdx + 1) : "";
  const [id, anchor] = (path || "welcome").split("/");
  return { raw, path: path || "welcome", id, anchor, params: new URLSearchParams(search) };
};
if (!location.hash || location.hash === "#" || location.hash === "#/")
  history.replaceState(null, "", "#/welcome");
// The app restores scroll positions itself, after the chapter is on the page.
history.scrollRestoration = "manual";
function App() {
  const [url, navigate] = useState(address);
  const { path: pagePath, id, anchor, params } = useMemo(
    () => parseAddress(url),
    [url],
  );
  const n = byId.get(id);
  const [lastChapter, setLastChapter] = useStored<string>(
    "lastChapter",
    "scaling",
  );
  const [query, find] = useState("");
  const [paletteOpen, setPaletteOpen] = useState(false);
  const [shortcutsOpen, setShortcutsOpen] = useState(false);
  const [limit, setLimit] = useState(25);
  const searchInput = useRef<HTMLInputElement>(null);
  const matchesBox = useRef<HTMLDivElement>(null);
  const pendingFocusIdx = useRef<number | null>(null);
  const paletteReturnFocus = useRef<HTMLElement | null>(null);
  const closePalette = (restore = true) => {
    find("");
    setPaletteOpen(false);
    if (restore) {
      const target = paletteReturnFocus.current;
      paletteReturnFocus.current = null;
      if (target && document.contains(target)) target.focus();
    } else {
      paletteReturnFocus.current = null;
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
  const [notes, setNotes] = useStored<Note[]>("notes", []);
  const [progress, setProgress] = useStored<Progress>("progress", {});
  const [storedView, setStoredView] = useStored<View>("view", firstView);
  const urlView = params.get("view");
  const view: View = isValidView(urlView) ? urlView : storedView;
  const setView = (next: View) => {
    setStoredView(next);
  };
  const [readerWidth, setReaderWidth] = useStored<ReaderWidth>(
    "reader-width",
    "normal",
  );
  const [dark, theme] = useStored(
    "dark",
    matchMedia("(prefers-color-scheme: dark)").matches,
  );
  const props = { chapter: id, notes, setNotes, progress, setProgress };
  useEffect(() => {
    const change = async () => {
      find("");
      setPaletteOpen(false);
      const target = address();
      await load(target);
      if (target === address()) navigate(target);
    };
    const keys = (e: KeyboardEvent) => {
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") {
        e.preventDefault();
        paletteReturnFocus.current = document.activeElement as HTMLElement | null;
        setPaletteOpen(true);
        loadProse();
        requestAnimationFrame(() => searchInput.current?.focus());
        return;
      }
      if (e.key === "Escape") {
        if (paletteOpen || query) closePalette(true);
        setShortcutsOpen(false);
      }
      const target = e.target as HTMLElement | null;
      const typing =
        !!target &&
        (/INPUT|TEXTAREA|SELECT/.test(target.tagName) ||
          target.isContentEditable);
      if (e.key === "?" && !typing) {
        e.preventDefault();
        setShortcutsOpen((v) => !v);
        return;
      }
      if (e.key === "/" && !typing) {
        e.preventDefault();
        searchInput.current?.focus();
      }
    };
    window.addEventListener("hashchange", change);
    window.addEventListener("keydown", keys);
    return () => {
      window.removeEventListener("hashchange", change);
      window.removeEventListener("keydown", keys);
    };
  }, []);
  // A layout effect drops the old scroll listener before the shorter or longer
  // new page can move the scroll position and save it for the wrong chapter.
  useLayoutEffect(() => {
    localStorage.setItem("last", location.hash);
    if (n) {
      localStorage.setItem("focus", JSON.stringify(id));
      setLastChapter(id);
    }
    if (id === "map" && isValidView(urlView) && urlView !== storedView) {
      setStoredView(urlView);
    }
    document.title = (n?.title ?? "ML Atlas") + " • " + parts.length + " parts";
    if (n && written(id))
      setProgress((now) => (now[id] ? now : { ...now, [id]: ["reading"] }));
    window.scrollTo(0, Number(sessionStorage.getItem("scroll:" + pagePath) ?? 0));
    let cancelled = false;
    if (anchor) {
      document.getElementById(anchor)?.scrollIntoView();
      document.fonts?.ready.then(() => {
        if (!cancelled) document.getElementById(anchor)?.scrollIntoView();
      });
    }
    let raf = 0;
    let timer: number | undefined;
    let pending: number | null = null;
    const flush = () => {
      if (raf) {
        cancelAnimationFrame(raf);
        raf = 0;
      }
      if (timer !== undefined) {
        clearTimeout(timer);
        timer = undefined;
      }
      if (pending !== null) {
        sessionStorage.setItem("scroll:" + pagePath, String(pending));
        pending = null;
      }
    };
    const save = () => {
      pending = scrollY;
      if (!raf && timer === undefined) {
        raf = requestAnimationFrame(() => {
          raf = 0;
          timer = window.setTimeout(() => {
            timer = undefined;
            if (pending !== null) {
              sessionStorage.setItem("scroll:" + pagePath, String(pending));
              pending = null;
            }
          }, 150);
        });
      }
    };
    window.addEventListener("scroll", save, { passive: true });
    window.addEventListener("pagehide", flush);
    return () => {
      cancelled = true;
      window.removeEventListener("scroll", save);
      window.removeEventListener("pagehide", flush);
      flush();
    };
  }, [pagePath]);
  useEffect(() => {
    document.documentElement.dataset.theme = dark ? "dark" : "light";
  }, [dark]);
  useEffect(() => {
    setLimit(25);
    pendingFocusIdx.current = null;
  }, [query]);
  useEffect(() => {
    const idx = pendingFocusIdx.current;
    if (idx === null) return;
    const links = matchesBox.current?.querySelectorAll<HTMLAnchorElement>(
      "p > .xref > a",
    );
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
    () => new Set(symbolHits.map((s) => s.chapterId).filter(Boolean) as string[]),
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
  const onSearchKey = (e: React.KeyboardEvent<HTMLInputElement>) => {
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
  const onMatchesKey = (e: React.KeyboardEvent<HTMLDivElement>) => {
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
      matchesBox.current?.querySelectorAll<HTMLAnchorElement>("p > .xref > a") ??
        [],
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
  return (
    <>
      <header>
        <a className="brand" href="#/welcome">
          ML Atlas
        </a>
        <nav aria-label="Primary">
          <a
            href="#/map"
            aria-current={
              !n &&
              id !== "welcome" &&
              id !== "notation" &&
              id !== "glossary" &&
              id !== "bibliography" &&
              id !== "notes"
                ? "page"
                : undefined
            }
          >
            Map
          </a>
          <a
            href={"#/" + (byId.has(lastChapter) ? lastChapter : "scaling")}
            aria-current={n ? "page" : undefined}
          >
            Reading
          </a>
          <a href="#/glossary" aria-current={id === "glossary" ? "page" : undefined}>
            Glossary
          </a>
          <a href="#/notation" aria-current={id === "notation" ? "page" : undefined}>
            Notation
          </a>
          <a
            href="#/bibliography"
            aria-current={id === "bibliography" ? "page" : undefined}
          >
            Bibliography
          </a>
          <a href="#/notes" aria-current={id === "notes" ? "page" : undefined}>
            Notes
          </a>
        </nav>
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
          {!query && <kbd className="search-kbd" aria-hidden="true">/</kbd>}
        </div>
        <div className="header-actions">
          <button
            type="button"
            className="theme-btn"
            aria-label="Keyboard shortcuts"
            title="Keyboard shortcuts (?)"
            aria-expanded={shortcutsOpen}
            onClick={() => setShortcutsOpen((v) => !v)}
          >
            <IconKeyboard width={15} height={15} />
          </button>
          <button
            type="button"
            className="theme-btn"
            aria-label={dark ? "Switch to light theme" : "Switch to dark theme"}
            onClick={() => theme(!dark)}
          >
            {dark ? <IconSun width={15} height={15} /> : <IconMoon width={15} height={15} />}
          </button>
        </div>
      </header>
      {(query || paletteOpen) && (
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
                Type to search chapters, notes, or symbols (e.g.{" "}
                <code>tau</code>, <code>τ</code>, <code>dh</code>). Press{" "}
                <kbd>⌘K</kbd> or <kbd>/</kbd> anytime.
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
                      Show more ({matches.length - shownMatches.length}{" "}
                      remaining)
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
      )}
      {id === "welcome" ? (
        <NotationBoundary>
          <Suspense fallback={<p className="page">Loading…</p>}>
            <WelcomeView />
          </Suspense>
        </NotationBoundary>
      ) : id === "notes" ? (
        <div className="page">
          <Notebook {...props} />
        </div>
      ) : id === "notation" ? (
        <article className="page">
          <NotationBoundary>
            <Suspense fallback={<p>Loading notation guide…</p>}>
              <NotationView />
            </Suspense>
          </NotationBoundary>
        </article>
      ) : id === "glossary" ? (
        <article className="page">
          <NotationBoundary>
            <Suspense fallback={<p>Loading glossary…</p>}>
              <GlossaryView />
            </Suspense>
          </NotationBoundary>
        </article>
      ) : id === "bibliography" ? (
        <article className="page page-bib">
          <NotationBoundary>
            <Suspense fallback={<p>Loading bibliography…</p>}>
              <BibliographyView />
            </Suspense>
          </NotationBoundary>
        </article>
      ) : n ? (
        <main className="reader" data-width={readerWidth}>
          <aside>
            <a className="back-link" href="#/map">
              <IconArrowLeft width={13} height={13} /> Map
            </a>
            <p>{parts[n.part]}</p>
          </aside>
          <Reader
            key={id}
            n={n}
            view={view}
            progress={progress}
            setProgress={setProgress}
            readerWidth={readerWidth}
            setReaderWidth={setReaderWidth}
          />
          <div className="reader-rail">
            {written(id) && (
              <ChapterMinimap
                key={"map-" + id}
                id={id}
                ticks={progress[id] ?? []}
                notes={notes}
              />
            )}
            <InlineNotes key={"notes-" + id} {...props} />
          </div>
        </main>
      ) : (
        <Atlas
          view={view}
          setView={setView}
          params={params}
          progress={progress}
          noted={new Set(notes.map((k) => k.chapter))}
        />
      )}
      <ShortcutsModal
        open={shortcutsOpen}
        onClose={() => setShortcutsOpen(false)}
      />
    </>
  );
}
function ChapterMinimap({
  id,
  ticks,
  notes,
}: {
  id: string;
  ticks: string[];
  notes: Note[];
}) {
  const sections = written(id);
  const [active, setActive] = useState(sections[0]?.[0] ?? "");
  const [open, setOpen] = useState(false);
  const listId = useId();
  const barRef = useRef<HTMLButtonElement>(null);

  const noted = useMemo(
    () => new Set(notes.filter((k) => k.chapter === id && k.block).map((k) => k.block)),
    [id, notes],
  );
  const doneCount = useMemo(
    () => sections.filter(([sec]) => ticks.includes(sec)).length,
    [sections, ticks],
  );

  useEffect(() => {
    setActive(sections[0]?.[0] ?? "");
    setOpen(false);
    let raf = 0;
    const compute = () => {
      raf = 0;
      const els = sections
        .map(([sec]) => ({ sec, el: document.getElementById(sec) }))
        .filter((item): item is { sec: string; el: HTMLElement } => !!item.el);
      if (!els.length) return;
      const atBottom =
        window.scrollY > 0 &&
        window.innerHeight + window.scrollY >=
          document.documentElement.scrollHeight - 24;
      if (atBottom) {
        setActive(els[els.length - 1].sec);
        return;
      }
      const line = Math.min(160, window.innerHeight * 0.25);
      let current = els[0].sec;
      for (const item of els) {
        if (item.el.getBoundingClientRect().top <= line) current = item.sec;
        else break;
      }
      setActive(current);
    };
    const schedule = () => {
      if (!raf) raf = requestAnimationFrame(compute);
    };
    compute();
    window.addEventListener("scroll", schedule, { passive: true });
    window.addEventListener("resize", schedule, { passive: true });
    const article = document.querySelector(".reader > article");
    const onToggle = () => schedule();
    article?.addEventListener("toggle", onToggle, true);
    return () => {
      if (raf) cancelAnimationFrame(raf);
      window.removeEventListener("scroll", schedule);
      window.removeEventListener("resize", schedule);
      article?.removeEventListener("toggle", onToggle, true);
    };
  }, [id, sections]);

  useEffect(() => {
    if (!open) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === "Escape") {
        e.preventDefault();
        setOpen(false);
        barRef.current?.focus();
      }
    };
    const onPointerDown = (e: PointerEvent) => {
      const target = e.target as Node | null;
      if (target && !barRef.current?.closest("nav")?.contains(target)) {
        setOpen(false);
      }
    };
    window.addEventListener("keydown", onKey);
    window.addEventListener("pointerdown", onPointerDown);
    return () => {
      window.removeEventListener("keydown", onKey);
      window.removeEventListener("pointerdown", onPointerDown);
    };
  }, [open]);

  const activeIdx = Math.max(
    0,
    sections.findIndex(([sec]) => sec === active),
  );
  const activeEntry = sections[activeIdx];
  const pad = (i: number) => String(i + 1).padStart(2, "0");

  const jumpTo = (e: React.MouseEvent<HTMLAnchorElement>, section: string) => {
    e.preventDefault();
    const target = document.getElementById(section);
    history.replaceState(null, "", "#/" + id + "/" + section);
    if (target) {
      const details = target.querySelector("details");
      if (details) details.open = true;
      const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;
      target.scrollIntoView({
        behavior: reduced ? "auto" : "smooth",
        block: "start",
      });
    }
    setActive(section);
    setOpen(false);
  };

  if (!sections.length) return null;

  return (
    <nav
      className={open ? "chapter-minimap is-open" : "chapter-minimap"}
      aria-label="Chapter sections"
      onKeyDown={(e) => {
        if (e.key === "Escape" && open) {
          e.preventDefault();
          setOpen(false);
          barRef.current?.focus();
        }
      }}
    >
      <div className="minimap-head">
        <span>Sections</span>
        <span className="minimap-count">
          {doneCount}/{sections.length}
        </span>
      </div>
      <button
        ref={barRef}
        type="button"
        className="minimap-bar"
        aria-expanded={open}
        aria-controls={listId}
        onClick={() => setOpen((v) => !v)}
      >
        <span className="minimap-num">{pad(activeIdx)}</span>
        <span className="minimap-bar-title">{activeEntry?.[1] ?? ""}</span>
        <span className="minimap-marks">
          {activeEntry && noted.has(activeEntry[0]) && (
            <IconNote width={12} height={12} />
          )}
          {activeEntry && ticks.includes(activeEntry[0]) && (
            <IconDone width={13} height={13} />
          )}
        </span>
        <IconChevronDown width={14} height={14} className="minimap-chevron" />
      </button>
      <ol id={listId} className="minimap-list">
        {sections.map(([section, title], idx) => {
          const isCurrent = active === section;
          const isDone = ticks.includes(section);
          const hasNote = noted.has(section);
          return (
            <li key={section}>
              <a
                className="minimap-link"
                href={"#/" + id + "/" + section}
                aria-current={isCurrent ? "location" : undefined}
                onClick={(e) => jumpTo(e, section)}
              >
                <span className="minimap-num">{pad(idx)}</span>
                <span className="minimap-title">{title}</span>
                {(hasNote || isDone) && (
                  <span className="minimap-marks">
                    {hasNote && (
                      <span className="minimap-mark" title="Has notes">
                        <IconNote width={12} height={12} />
                        <span className="sr">Has notes</span>
                      </span>
                    )}
                    {isDone && (
                      <span className="minimap-mark" title="Completed">
                        <IconDone width={13} height={13} />
                        <span className="sr">Completed</span>
                      </span>
                    )}
                  </span>
                )}
              </a>
            </li>
          );
        })}
      </ol>
    </nav>
  );
}
const Reading = createContext({
  id: "",
  ticks: [] as string[],
  toggle: (_: string) => {},
});
function Tick({ id, label }: { id: string; label: string }) {
  const { ticks, toggle } = useContext(Reading);
  const checked = ticks.includes(id);
  return (
    <label className={checked ? "tick-toggle is-checked" : "tick-toggle"}>
      <input
        className="sr"
        type="checkbox"
        checked={checked}
        onChange={() => toggle(id)}
      />
      <IconTick done={checked} width={15} height={15} />
      <span>{label}</span>
    </label>
  );
}
function Section({
  id,
  title,
  children,
}: {
  id: string;
  title: string;
  children: ReactNode;
}) {
  const chapter = useContext(Reading).id;
  const review = revision[chapter];
  return (
    <section id={id}>
      <details open>
        <summary className="section-title">
          <h2>{title}</h2>
        </summary>
        <a
          className="permalink"
          href={"#/" + chapter + "/" + id}
          aria-label={"Link to " + title}
        >
          <IconHash width={13} height={13} />
        </a>
        {children}
        {review?.after === id && (
          <div className="prediction">
            <div className="kicker">Predict what comes next</div>
            <p>{review.question}</p>
            <details>
              <summary>Check your prediction</summary>
              <p>{review.answer}</p>
              {(byId.get(chapter)?.needs.length ?? 0) > 0 && (
                <div className="pred-prereqs">
                  <span className="wip-badge">WIP</span>
                  Need a refresher?{" "}
                  {byId
                    .get(chapter)!
                    .needs.slice(0, 2)
                    .map((needId) => (
                      <a
                        key={needId}
                        href={"#/" + needId}
                        onClick={() => {
                          try {
                            const raw = sessionStorage.getItem("atlas-detour");
                            const parsed = raw ? JSON.parse(raw) : [];
                            const stack = Array.isArray(parsed)
                              ? parsed
                              : parsed
                                ? [parsed]
                                : [];
                            stack.push({
                              chapter,
                              section: id,
                              title: byId.get(chapter)?.title ?? chapter,
                            });
                            sessionStorage.setItem(
                              "atlas-detour",
                              JSON.stringify(stack),
                            );
                          } catch {
                            sessionStorage.setItem(
                              "atlas-detour",
                              JSON.stringify([
                                {
                                  chapter,
                                  section: id,
                                  title: byId.get(chapter)?.title ?? chapter,
                                },
                              ]),
                            );
                          }
                        }}
                      >
                        Review {byId.get(needId)?.title ?? needId}{" "}
                        <IconArrowRight />
                      </a>
                    ))}
                </div>
              )}
            </details>
          </div>
        )}
      </details>
      <Tick id={id} label="Section complete" />
    </section>
  );
}
// Prints "Section 2" for a section of the same chapter. The numbers beside the
// headings come from CSS counters, which follow the same order.
function Ref({ id }: { id: string }) {
  const chapter = useContext(Reading).id;
  const at = written(chapter).findIndex(([section]) => section === id);
  return <a href={"#/" + chapter + "/" + id}>Section {at + 1}</a>;
}
// Keep these at module level. A component created inside Reader is a new type on
// every render, so each tick would rebuild the chapter and reset its figures.
const components = {
  Section,
  Link,
  Ref,
  CodeOnly: ({ children }: { children: ReactNode }) => (
    <details open>
      <summary>Code</summary>
      {children}
    </details>
  ),
};
const Reader = memo(function Reader({
  n,
  view,
  progress,
  setProgress,
  readerWidth,
  setReaderWidth,
}: {
  n: Chapter;
  view: View;
  progress: Progress;
  setProgress: SetProgress;
  readerWidth: ReaderWidth;
  setReaderWidth: (w: ReaderWidth) => void;
}) {
  const Content = loaded.get(n.id);
  const review = revision[n.id];
  const ticks = progress[n.id] ?? [];
  const toggle = (key: string) =>
    setProgress((now) => {
      const kept = now[n.id] ?? [];
      return {
        ...now,
        [n.id]: kept.includes(key)
          ? kept.filter((k) => k !== key)
          : [...kept, key],
      };
    });
  // In the Modern LLMs view, a chapter off that path still shows its tour stop.
  const path = paths[view].stops.includes(n) ? paths[view] : paths.tour;
  const onTour = path === paths.tour && path.stops.includes(n);
  const stop = path.stops.indexOf(n);
  const prev = stop > 0 ? path.stops[stop - 1] : undefined;
  const next = stop >= 0 && path.stops[stop + 1];
  const nextId = next ? next.id : "";
  useEffect(() => {
    if (!nextId) return;
    const conn = (navigator as { connection?: { saveData?: boolean } })
      .connection;
    if (conn?.saveData) return;
    const w = window as Window & {
      requestIdleCallback?: (cb: () => void) => number;
      cancelIdleCallback?: (id: number) => void;
    };
    const run = () => {
      prefetch(nextId);
    };
    if (w.requestIdleCallback) {
      const handle = w.requestIdleCallback(run);
      return () => w.cancelIdleCallback?.(handle);
    }
    const handle = window.setTimeout(run, 300);
    return () => clearTimeout(handle);
  }, [nextId]);
  const isTourStart = onTour && stop === 0;
  const isTourEnd = onTour && stop === path.stops.length - 1;
  const tourDone = onTour
    ? path.stops.filter((c) => (progress[c.id] ?? []).includes("done")).length
    : 0;
  const tourPct = onTour
    ? Math.round((tourDone / path.stops.length) * 100)
    : 0;
  const [detourStack, setDetourStack] = useState<
    { chapter: string; section: string; title: string }[]
  >(() => {
    try {
      const raw = sessionStorage.getItem("atlas-detour");
      const parsed = raw ? JSON.parse(raw) : [];
      const arr = Array.isArray(parsed) ? parsed : parsed ? [parsed] : [];
      return arr.filter((d) => d && d.chapter !== n.id);
    } catch {
      return [];
    }
  });
  const detour = detourStack.at(-1) ?? null;
  const popDetour = () => {
    const nextStack = detourStack.slice(0, -1);
    if (nextStack.length)
      sessionStorage.setItem("atlas-detour", JSON.stringify(nextStack));
    else sessionStorage.removeItem("atlas-detour");
    setDetourStack(nextStack);
  };
  return (
    <Reading value={{ id: n.id, ticks, toggle }}>
      {onTour && (
        <div className="tour-rail-top" aria-hidden="true">
          <div style={{ width: tourPct + "%" }} />
        </div>
      )}
      <article className={onTour ? "on-tour" : ""}>
        {detour && (
          <div
            className="detour-return-bar"
            role="region"
            aria-label="Return to previous chapter"
          >
            <a
              href={"#/" + detour.chapter + "/" + detour.section}
              onClick={popDetour}
            >
              <IconArrowLeft /> Return to {detour.title}
              {detourStack.length > 1 ? ` (${detourStack.length} deep)` : ""}
            </a>
            <button
              type="button"
              onClick={() => {
                sessionStorage.removeItem("atlas-detour");
                setDetourStack([]);
              }}
            >
              Dismiss
            </button>
          </div>
        )}
        {onTour && (
          <nav className="tour-strip" aria-label="TinyCLIP tour progress">
            <div className="tour-strip-head">
              <span className="tour-strip-label">
                {isTourStart && (
                  <span className="tour-badge start">Start</span>
                )}
                {isTourEnd && <span className="tour-badge end">Finish</span>}
                TinyCLIP tour · Stop {stop + 1} of {path.stops.length} ·{" "}
                {tourDone} / {path.stops.length} done
              </span>
              <span className="tour-strip-nav">
                {prev && (
                  <a href={"#/" + prev.id} aria-label={"Previous: " + prev.title}>
                    <IconArrowLeft width={12} height={12} /> Prev
                  </a>
                )}
                {next && (
                  <a href={"#/" + next.id} aria-label={"Next: " + next.title}>
                    Next <IconArrowRight width={12} height={12} />
                  </a>
                )}
              </span>
            </div>
            <div
              className="tour-progress-track"
              role="progressbar"
              aria-valuenow={tourDone}
              aria-valuemin={0}
              aria-valuemax={path.stops.length}
              aria-label="TinyCLIP tour completion"
            >
              <div
                className="tour-progress-fill"
                style={{ width: tourPct + "%" }}
              />
            </div>
          </nav>
        )}
        <div className="chapter-meta-row">
          <div className="kicker">
            Part 0{n.part}
            {stop >= 0 ? "　/　" + path.short + " " + (stop + 1) : ""}
          </div>
          <div className="chapter-meta-controls">
            <StatusBadge status={chapterStatus(n.id)} />
            <div
              className="reader-width-control"
              role="group"
              aria-label="Reading width"
            >
              {(["normal", "wide", "focus"] as const).map((mode) => (
                <button
                  key={mode}
                  type="button"
                  aria-pressed={readerWidth === mode}
                  onClick={() => setReaderWidth(mode)}
                  title={
                    mode === "normal"
                      ? "Standard reading width with sidebars"
                      : mode === "wide"
                        ? "35% wider column with sidebars"
                        : "55% wider column without sidebars"
                  }
                >
                  {mode === "normal"
                    ? "Normal"
                    : mode === "wide"
                      ? "Wide"
                      : "Focus"}
                </button>
              ))}
            </div>
          </div>
        </div>
        <h1>
          {n.id === "scaling" ? (
            <>
              Why we divide by the square root of{" "}
              <i>
                d<sub>h</sub>
              </i>
            </>
          ) : (
            n.title
          )}
        </h1>
        {written(n.id) && (
          <>
            <p className="reading-time">
              {words[n.id].toLocaleString("en-US")} words ·{" "}
              {Math.ceil(words[n.id] / 200)} min read
            </p>
            <p className="chapter-opener">{n.question}</p>
          </>
        )}
        {Content ? (
          <Content components={components} />
        ) : written(n.id) ? (
          <p role="alert">This chapter did not load. Reload the page.</p>
        ) : (
          <div className="planned-callout">
            <StatusBadge status="planned" />
            <p>
              <strong>Not written yet.</strong> {n.question}
            </p>
            <p>{n.idea}</p>
          </div>
        )}
        {review && (
          <div className="recall">
            <h2>Quick revision</h2>
            <ul>
              {review.recall.map(([anchor, bullet]) => (
                <li key={anchor}>
                  {bullet}{" "}
                  <a
                    aria-label={"Revisit " + anchor}
                    href={"#/" + n.id + "/" + anchor}
                  >
                    Revisit
                  </a>
                </li>
              ))}
            </ul>
          </div>
        )}
        <h2>Connections</h2>
        {n.needs.map((k) => (
          <p key={k}>
            Before this · <Link id={k} /> · {byId.get(k)!.idea}
          </p>
        ))}
        {[...n.sameIdeaAs, ...n.leadsTo].map((l) => (
          <p key={l.id + l.why}>
            <Link id={l.id} /> · {l.why}
          </p>
        ))}
        <Readings node={n} />
        {written(n.id) && <Tick id="done" label="Chapter complete" />}
        {onTour ? (
          <nav className="tour-stepper" aria-label="Tour navigation">
            {isTourEnd && (
              <div className="tour-finish-banner">
                <span className="tour-badge end">Finish</span>
                <strong>End of the TinyCLIP tour.</strong>{" "}
                <a href="#/map">Return to the map</a>
              </div>
            )}
            <div className="tour-stepper-grid">
              {prev ? (
                <a className="tour-step-card prev" href={"#/" + prev.id}>
                  <small>
                    <span className="arrow"><IconArrowLeft width={12} height={12} /></span> Previous · Stop {stop}
                  </small>
                  <strong>{prev.title}</strong>
                </a>
              ) : (
                <div className="tour-step-card edge">
                  <span className="tour-badge start">Start</span>
                  <small>Beginning of the tour</small>
                </div>
              )}
              {next ? (
                <a className="tour-step-card next" href={"#/" + next.id}>
                  <small>
                    Next on the tour · Stop {stop + 2}{" "}
                    <span className="arrow"><IconArrowRight width={12} height={12} /></span>
                  </small>
                  <strong>{next.title}</strong>
                </a>
              ) : (
                <a className="tour-step-card next" href="#/map">
                  <small>
                    Tour complete <span className="arrow"><IconArrowRight width={12} height={12} /></span>
                  </small>
                  <strong>Back to the atlas map</strong>
                </a>
              )}
            </div>
          </nav>
        ) : (
          next && (
            <p>
              {path === paths.llm ? "Next in this view" : "Next on the tour"} ·{" "}
              <Link id={next.id} />
            </p>
          )
        )}
      </article>
    </Reading>
  );
});
const first = address();
load(first).then(async () => {
  // The address can change while the first chapter is loading.
  if (address() !== first) await load(address());
  createRoot(document.getElementById("root")!).render(<App />);
});

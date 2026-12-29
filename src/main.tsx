import { revision } from "./revision";
import gfm from "remark-gfm";
import { createRoot } from "react-dom/client";
import {
  createContext,
  memo,
  useContext,
  useEffect,
  useLayoutEffect,
  useState,
  type ComponentType,
  type ReactNode,
} from "react";
import Markdown from "react-markdown";
import math from "remark-math";
import katex from "rehype-katex";
import notation from "./notation.md?raw";
import words from "virtual:words";
import { Atlas } from "./Map";
import { graph, parts, byId, type Chapter } from "./graph";
import {
  Link,
  Readings,
  written,
  useStored,
  type Progress,
  type SetProgress,
} from "./shared";
import { firstView, paths, type View } from "./views";
import { InlineNotes, Notebook, type Note } from "./Notes";
import "@fontsource/source-serif-4/latin-400.css";
import "@fontsource/source-serif-4/latin-600.css";
import "@fontsource/ibm-plex-sans/latin-400.css";
import "@fontsource/ibm-plex-sans/latin-600.css";
import "katex/dist/katex.min.css";
import "./style.css";
type Content = ComponentType<{ components: Record<string, unknown> }>;
const files = import.meta.glob<Content>("./chapters/*.mdx", {
  import: "default",
});
const loaded = new Map<string, Content>();
// A page appears only after its chapter has loaded, so scrolling, section links
// and note anchors always run against the full text.
async function load(url: string) {
  const id = url.split("/")[0];
  const file = files["./chapters/" + id + ".mdx"];
  if (!file || loaded.has(id)) return;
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
}
const address = () => location.hash.slice(2) || "map";
if (!location.hash)
  history.replaceState(null, "", localStorage.getItem("last") || "#/map");
// The app restores scroll positions itself, after the chapter is on the page.
history.scrollRestoration = "manual";
function App() {
  const [url, navigate] = useState(address);
  const [id, anchor] = url.split("/");
  const n = byId.get(id);
  const [query, find] = useState("");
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
  const [view, setView] = useStored<View>("view", firstView);
  const [dark, theme] = useStored(
    "dark",
    matchMedia("(prefers-color-scheme: dark)").matches,
  );
  const props = { chapter: id, notes, setNotes, progress, setProgress };
  useEffect(() => {
    const change = async () => {
      find("");
      const target = address();
      await load(target);
      if (target === address()) navigate(target);
    };
    const keys = (e: KeyboardEvent) => {
      if (e.key === "Escape") find("");
      if (
        e.key === "/" &&
        !/INPUT|TEXTAREA|SELECT/.test((e.target as HTMLElement).tagName)
      ) {
        e.preventDefault();
        document.querySelector("input")?.focus();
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
    if (n) localStorage.setItem("focus", JSON.stringify(id));
    document.title = (n?.title ?? "ML Atlas") + " • " + parts.length + " parts";
    if (n && written(id))
      setProgress((now) => (now[id] ? now : { ...now, [id]: ["reading"] }));
    window.scrollTo(0, Number(sessionStorage.getItem("scroll:" + url) ?? 0));
    if (anchor) document.getElementById(anchor)?.scrollIntoView();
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
        sessionStorage.setItem("scroll:" + url, String(pending));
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
              sessionStorage.setItem("scroll:" + url, String(pending));
              pending = null;
            }
          }, 150);
        });
      }
    };
    window.addEventListener("scroll", save, { passive: true });
    window.addEventListener("pagehide", flush);
    return () => {
      window.removeEventListener("scroll", save);
      window.removeEventListener("pagehide", flush);
      flush();
    };
  }, [url]);
  useEffect(() => {
    document.documentElement.dataset.theme = dark ? "dark" : "light";
  }, [dark]);
  const matches = graph.filter((c) =>
    [
      c.title,
      c.idea,
      c.question,
      prose?.[c.id],
      ...notes
        .filter((k) => k.chapter === c.id)
        .map((k) => k.quote + " " + k.text),
    ]
      .join(" ")
      .toLowerCase()
      .includes(query.trim().toLowerCase()),
  );
  return (
    <>
      <header>
        <a className="brand" href="#/map">
          ML Atlas
        </a>
        <nav>
          <a href="#/map">Map</a>
          <a href="#/notation">Notation</a>
          <a href="#/notes">Notes</a>
        </nav>
        <input
          type="search"
          aria-label="Search"
          placeholder="Search the atlas     /"
          value={query}
          onFocus={loadProse}
          onChange={(e) => find(e.target.value)}
        />
        <button aria-label="Change theme" onClick={() => theme(!dark)}>
          {dark ? "Light" : "Dark"}
        </button>
      </header>
      {query && (
        <div className="matches" onClick={() => find("")}>
          {matches.length
            ? matches.map((c) => (
                <p key={c.id}>
                  <Link id={c.id} /> · {parts[c.part]}
                  <br />
                  {c.question}
                </p>
              ))
            : prose
              ? "No matches"
              : !proseFailed && "Loading the chapter text"}
          {proseFailed && (
            <p>The chapter text did not load. Reload the page to search it.</p>
          )}
        </div>
      )}
      {id === "notes" ? (
        <div className="page">
          <Notebook {...props} />
        </div>
      ) : id === "notation" ? (
        <article className="page">
          <Markdown remarkPlugins={[math, gfm]} rehypePlugins={[katex]}>
            {notation}
          </Markdown>
        </article>
      ) : n ? (
        <main className="reader">
          <aside>
            <a href="#/map">← Map</a>
            <p>{parts[n.part]}</p>
            {written(id) && <ChapterOutline key={id} id={id} />}
          </aside>
          <Reader
            key={id}
            n={n}
            view={view}
            progress={progress}
            setProgress={setProgress}
          />
          <InlineNotes key={"notes-" + id} {...props} />
        </main>
      ) : (
        <Atlas
          view={view}
          setView={setView}
          progress={progress}
          noted={new Set(notes.map((k) => k.chapter))}
        />
      )}
    </>
  );
}
function ChapterOutline({ id }: { id: string }) {
  const sections = written(id);
  const [active, setActive] = useState(sections[0]?.[0] ?? "");
  useEffect(() => {
    const els = Array.from(
      document.querySelectorAll<HTMLElement>("article section[id]"),
    );
    if (!els.length || typeof IntersectionObserver === "undefined") return;
    const visible = new Set<string>();
    const observer = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) {
          if (entry.isIntersecting) visible.add(entry.target.id);
          else visible.delete(entry.target.id);
        }
        const first = sections.find(([sec]) => visible.has(sec));
        if (first) setActive(first[0]);
      },
      { rootMargin: "-10% 0px -65% 0px" },
    );
    for (const el of els) observer.observe(el);
    return () => observer.disconnect();
  }, [id]);
  return (
    <details
      className="chapter-outline"
      open={!matchMedia("(max-width:760px)").matches}
    >
      <summary>In this chapter</summary>
      {sections.map(([section, title]) => (
        <a
          className="toc"
          key={section}
          href={"#/" + id + "/" + section}
          aria-current={active === section ? "location" : undefined}
        >
          {title}
        </a>
      ))}
    </details>
  );
}
const Reading = createContext({
  id: "",
  ticks: [] as string[],
  toggle: (_: string) => {},
});
function Tick({ id, label }: { id: string; label: string }) {
  const { ticks, toggle } = useContext(Reading);
  return (
    <label>
      <input
        type="checkbox"
        checked={ticks.includes(id)}
        onChange={() => toggle(id)}
      />{" "}
      {label}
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
          #
        </a>
        {children}
        {review?.after === id && (
          <div className="prediction">
            <div className="kicker">Predict what comes next</div>
            <p>{review.question}</p>
            <details>
              <summary>Check your prediction</summary>
              <p>{review.answer}</p>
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
}: {
  n: Chapter;
  view: View;
  progress: Progress;
  setProgress: SetProgress;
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
      void load(nextId);
    };
    if (w.requestIdleCallback) {
      const handle = w.requestIdleCallback(run);
      return () => w.cancelIdleCallback?.(handle);
    }
    const handle = window.setTimeout(run, 300);
    return () => clearTimeout(handle);
  }, [nextId]);
  const tourPct = onTour
    ? Math.round(((stop + 1) / path.stops.length) * 100)
    : 0;
  const isTourStart = onTour && stop === 0;
  const isTourEnd = onTour && stop === path.stops.length - 1;
  return (
    <Reading value={{ id: n.id, ticks, toggle }}>
      {onTour && (
        <div className="tour-rail-top" aria-hidden="true">
          <div style={{ width: tourPct + "%" }} />
        </div>
      )}
      <article className={onTour ? "on-tour" : ""}>
        {onTour && (
          <nav className="tour-strip" aria-label="TinyCLIP tour progress">
            <div className="tour-strip-head">
              <span className="tour-strip-label">
                {isTourStart && (
                  <span className="tour-badge start">Start</span>
                )}
                {isTourEnd && <span className="tour-badge end">Finish</span>}
                TinyCLIP tour · Stop {stop + 1} of {path.stops.length}
              </span>
              <span className="tour-strip-nav">
                {prev && (
                  <a href={"#/" + prev.id} aria-label={"Previous: " + prev.title}>
                    ← Prev
                  </a>
                )}
                {next && (
                  <a href={"#/" + next.id} aria-label={"Next: " + next.title}>
                    Next →
                  </a>
                )}
              </span>
            </div>
            <div
              className="tour-progress-track"
              role="progressbar"
              aria-valuenow={stop + 1}
              aria-valuemin={1}
              aria-valuemax={path.stops.length}
              aria-label="Tour stop progress"
            >
              <div
                className="tour-progress-fill"
                style={{ width: tourPct + "%" }}
              />
            </div>
          </nav>
        )}
        <div className="kicker">
          Part 0{n.part}
          {stop >= 0 ? "　/　" + path.short + " " + (stop + 1) : ""}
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
          <p className="reading-time">
            {words[n.id].toLocaleString("en-US")} words ·{" "}
            {Math.ceil(words[n.id] / 200)} min read
          </p>
        )}
        {Content ? (
          <Content components={components} />
        ) : written(n.id) ? (
          <p role="alert">This chapter did not load. Reload the page.</p>
        ) : (
          <>
            <strong>Not written yet</strong>
            <p>{n.question}</p>
            <p>{n.idea}</p>
          </>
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
                    <span className="arrow">←</span> Previous · Stop {stop}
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
                    <span className="arrow">→</span>
                  </small>
                  <strong>{next.title}</strong>
                </a>
              ) : (
                <a className="tour-step-card next" href="#/map">
                  <small>
                    Tour complete <span className="arrow">→</span>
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

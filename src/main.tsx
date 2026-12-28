import { revision } from "./revision";
import gfm from "remark-gfm";
import { createRoot } from "react-dom/client";
import {
  memo,
  useEffect,
  useState,
  type ComponentType,
  type ReactNode,
} from "react";
import Markdown from "react-markdown";
import math from "remark-math";
import katex from "rehype-katex";
import notation from "./notation.md?raw";
import { Atlas } from "./Map";
import { graph, parts, route, byId, type Chapter } from "./graph";
import { Link, Readings, written, useStored, type Progress } from "./shared";
import { InlineNotes, Notebook, type Note } from "./Notes";
import "@fontsource/source-serif-4/latin-400.css";
import "@fontsource/source-serif-4/latin-600.css";
import "@fontsource/ibm-plex-sans/latin-400.css";
import "@fontsource/ibm-plex-sans/latin-600.css";
import "katex/dist/katex.min.css";
import "./style.css";
const chapters = import.meta.glob("./chapters/*.mdx", {
  import: "default",
  eager: true,
}) as Record<string, ComponentType<{ components: Record<string, unknown> }>>;
const depths = ["Intuition", "+ Math", "+ Code"];
const address = () => location.hash.slice(2) || "map";
if (!location.hash)
  history.replaceState(null, "", localStorage.getItem("last") || "#/map");
function App() {
  const [url, navigate] = useState(address);
  const [id, anchor] = url.split("/");
  const n = byId.get(id);
  const [query, find] = useState("");
  const [notes, setNotes] = useStored<Note[]>("notes", []);
  const [progress, setProgress] = useStored<Progress>("progress", {});
  const [depth, setDepth] = useStored("depth", 0);
  const [dark, theme] = useStored(
    "dark",
    matchMedia("(prefers-color-scheme: dark)").matches,
  );
  const props = { chapter: id, notes, setNotes, progress, setProgress, depth };
  useEffect(() => {
    const change = () => {
      navigate(address());
      find("");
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
  useEffect(() => {
    localStorage.setItem("last", location.hash);
    if (n) localStorage.setItem("focus", JSON.stringify(id));
    document.title = (n?.title ?? "ML Atlas") + " • " + parts.length + " parts";
    if (n && written(id) && !progress[id])
      setProgress({ ...progress, [id]: ["reading"] });
    window.scrollTo(0, Number(sessionStorage.getItem("scroll:" + url) ?? 0));
    if (anchor) document.getElementById(anchor)?.scrollIntoView();
    const save = () => sessionStorage.setItem("scroll:" + url, String(scrollY));
    window.addEventListener("scroll", save);
    return () => window.removeEventListener("scroll", save);
  }, [url]);
  useEffect(() => {
    document.documentElement.dataset.theme = dark ? "dark" : "light";
  }, [dark]);
  const matches = graph.filter((c) =>
    [
      c.title,
      c.idea,
      c.question,
      written(c.id),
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
            : "No matches"}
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
            {written(id) && (
              <>
                <div className="depth">
                  {depths.map((d, i) => (
                    <button
                      key={d}
                      aria-pressed={i === depth}
                      onClick={() => setDepth(i)}
                    >
                      {d}
                    </button>
                  ))}
                </div>
                <details
                  className="chapter-outline"
                  open={!matchMedia("(max-width:760px)").matches}
                >
                  <summary>In this chapter</summary>
                  {Array.from(
                    written(id).matchAll(
                      /<Section id="([^"]+)" title="([^"]+)"/g,
                    ),
                    (m) => (
                      <a
                        className="toc"
                        key={m[1]}
                        href={"#/" + id + "/" + m[1]}
                      >
                        {m[2]}
                      </a>
                    ),
                  )}
                </details>
              </>
            )}
          </aside>
          <Reader
            key={id}
            n={n}
            depth={depth}
            progress={progress}
            setProgress={setProgress}
          />
          <InlineNotes key={"notes-" + id} {...props} />
        </main>
      ) : (
        <Atlas
          progress={progress}
          noted={new Set(notes.map((k) => k.chapter))}
        />
      )}
    </>
  );
}
const Reader = memo(function Reader({
  n,
  depth,
  progress,
  setProgress,
}: {
  n: Chapter;
  depth: number;
  progress: Progress;
  setProgress: (p: Progress) => void;
}) {
  const Content = chapters["./chapters/" + n.id + ".mdx"];
  const checked = progress[n.id] ?? [];
  const review = revision[n.id];
  const toggle = (key: string) =>
    setProgress({
      ...progress,
      [n.id]: checked.includes(key)
        ? checked.filter((k) => k !== key)
        : [...checked, key],
    });
  function tick(key: string, label: string) {
    return (
      <label>
        <input
          type="checkbox"
          checked={checked.includes(key)}
          onChange={() => toggle(key)}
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
    return (
      <section id={id}>
        <details open>
          <summary className="section-title">
            <h2>{title}</h2>
          </summary>
          <a
            className="permalink"
            href={"#/" + n.id + "/" + id}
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
        {tick(id, "Section complete")}
      </section>
    );
  }
  const next = route[route.indexOf(n) + 1];
  return (
    <article>
      <div className="kicker">
        Part 0{n.part}
        {n.onRoute ? "　/　Tour " + (route.indexOf(n) + 1) : ""}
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
      {Content ? (
        <Content
          components={{
            Section,
            Link,
            MathOnly: ({ children }: { children: ReactNode }) =>
              depth > 0 ? children : null,
            CodeOnly: ({ children }: { children: ReactNode }) =>
              depth > 1 ? (
                <details>
                  <summary>Run the code</summary>
                  {children}
                </details>
              ) : null,
          }}
        />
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
      {written(n.id) && tick("done", "Chapter complete")}
      {n.onRoute && next && (
        <p>
          Next on the tour · <Link id={next.id} />
        </p>
      )}
    </article>
  );
});
createRoot(document.getElementById("root")!).render(<App />);

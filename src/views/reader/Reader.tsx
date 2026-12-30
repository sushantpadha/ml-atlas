import { memo, useEffect } from "react";
import words from "virtual:words";
import { book } from "../../core/book";
import { contentOf, prefetch } from "../../core/chapters";
import { byId, parts, type Chapter } from "../../core/graph";
import { paths, type View } from "../../core/paths";
import { chapterStatus, statusInfo, written } from "../../core/status";
import type { Note, Progress, SetProgress } from "../../core/storage";
import { InlineNotes } from "../notes/InlineNotes";
import { Link, Readings, StatusBadge } from "../shared/components";
import { statusTier } from "../shared/constellation";
import { IconArrowLeft } from "../shared/icons";
import { ChapterMinimap } from "./ChapterMinimap";
import { DetourBar } from "./detour";
import { components, Reading, Tick } from "./Section";
import { TourStepper, TourStrip } from "./TourNav";

// A chapter page: the way back to the map, the text, and the minimap and notes.
export function ReaderPage({
  n,
  view,
  notes,
  setNotes,
  progress,
  setProgress,
}: {
  n: Chapter;
  view: View;
  notes: Note[];
  setNotes: (notes: Note[]) => void;
  progress: Progress;
  setProgress: SetProgress;
}) {
  const { id } = n;
  return (
    <main className="reader">
      <aside>
        <a className="back-link" href="#/map">
          <IconArrowLeft width={13} height={13} /> Map
        </a>
        <p>{parts[n.part]}</p>
      </aside>
      <Article
        key={id}
        n={n}
        view={view}
        progress={progress}
        setProgress={setProgress}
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
        <InlineNotes
          key={"notes-" + id}
          chapter={id}
          notes={notes}
          setNotes={setNotes}
          progress={progress}
        />
      </div>
    </main>
  );
}

// Fetches the next stop's text when the browser is idle.
function usePrefetch(nextId: string) {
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
}

const Article = memo(function Article({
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
  const Content = contentOf(n.id);
  const recall = book.exercises[n.id]?.recall;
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
  const next = stop >= 0 && path.stops[stop + 1];
  const status = chapterStatus(n.id);
  const statusMeta = statusInfo[status];
  const tier = statusTier(status);
  usePrefetch(next ? next.id : "");
  return (
    <Reading value={{ id: n.id, ticks, toggle }}>
      <article className={onTour ? "on-tour" : ""}>
        <DetourBar chapter={n.id} />
        {onTour && <TourStrip path={path} stop={stop} progress={progress} />}
        {written(n.id) && tier === "wip" && (
          <div className="wip-strip" data-status={status} role="status">
            <strong>{statusMeta.label}</strong> — {statusMeta.summary}
          </div>
        )}
        <div className="chapter-meta-row">
          <div className="kicker">
            Part 0{n.part}
            {stop >= 0 ? "　/　" + path.short + " " + (stop + 1) : ""}
          </div>
          <div className="chapter-meta-controls">
            <StatusBadge status={status} />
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
          <div className="planned-callout" data-status={status}>
            <p>
              <strong>{statusMeta.label}</strong> — {statusMeta.summary}
            </p>
            <p>
              <strong>{n.question}</strong> {n.idea}
            </p>
          </div>
        )}
        {!!recall?.length && (
          <div className="recall">
            <h2>Quick revision</h2>
            <ul>
              {recall.map(({ section, text }) => (
                <li key={section}>
                  {text}{" "}
                  <a
                    aria-label={"Revisit " + section}
                    href={"#/" + n.id + "/" + section}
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
        {written(n.id) && <Tick id="done" label="Mark chapter read" />}
        {onTour ? (
          <TourStepper path={path} stop={stop} />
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

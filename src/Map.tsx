import { useMemo, useState, useRef, useEffect } from "react";
import { graph, parts, byId, pathTo, type Chapter } from "./graph";
import {
  Link,
  Readings,
  StatusBadge,
  StatusDot,
  chapterStatus,
  statusInfo,
  statusOrder,
  written,
  useStored,
  type Progress,
} from "./shared";
import { paths, type View } from "./views";
import { MegaMap } from "./MegaMap";
import {
  IconUnread,
  IconReading,
  IconDone,
  IconNote,
  IconPlus,
  IconMinus,
  IconArrowLeft,
  IconArrowRight,
  IconBook,
} from "./icons";

const childrenById = new Map<string, Chapter[]>();
for (const n of graph) {
  if (!n.parent) continue;
  const list = childrenById.get(n.parent);
  if (list) list.push(n);
  else childrenById.set(n.parent, [n]);
}
const descendantsById = new Map<string, Chapter[]>();
function buildDescendants(n: Chapter): Chapter[] {
  const cached = descendantsById.get(n.id);
  if (cached) return cached;
  const list = [n, ...(childrenById.get(n.id) ?? []).flatMap(buildDescendants)];
  descendantsById.set(n.id, list);
  return list;
}
for (const n of graph) buildDescendants(n);

function children(n: Chapter) {
  return childrenById.get(n.id) ?? [];
}
function descendants(n: Chapter): Chapter[] {
  return descendantsById.get(n.id) ?? [n];
}
const tourStops = paths.tour.stops;
const tourStopsSet = new Set(tourStops);
const partTourCounts = parts.map(
  (_, i) => graph.filter((n) => n.part === i && tourStopsSet.has(n)).length,
);
const statusCounts = statusOrder.reduce(
  (acc, s) => {
    acc[s] = graph.filter((n) => chapterStatus(n.id) === s).length;
    return acc;
  },
  {} as Record<(typeof statusOrder)[number], number>,
);
const views: [View, string][] = [
  ["llm", paths.llm.title],
  ["tour", "Follow TinyCLIP tour"],
  ["all", "Show all chapters"],
];
export function Atlas({
  view,
  setView,
  params,
  progress,
  noted,
}: {
  view: View;
  setView: (view: View) => void;
  params: URLSearchParams;
  progress: Progress;
  noted: Set<string>;
}) {
  const [storedFocus, setStoredFocus] = useStored("focus", "scaling");
  const nodeParam = params.get("node");
  const focus = nodeParam && byId.has(nodeParam) ? nodeParam : storedFocus;
  const selected = byId.get(focus) ?? graph[0];
  const partParam = params.get("part");
  const parsedPart = partParam !== null ? Number(partParam) : NaN;
  const part =
    Number.isInteger(parsedPart) && parsedPart >= 0 && parsedPart < parts.length
      ? (parsedPart as Chapter["part"])
      : selected.part;
  const { title, stages, stops } = paths[view];
  const guided = view !== "all";
  const [storedZoom, setZoom] = useStored("zoom", 1);
  const zoom = storedZoom === 2 ? 2 : 1; // Parts view removed; default to Chapters (1).
  const [mapScale, setMapScale] = useState(1);
  const mega = params.get("mega") === "1";
  const trace = params.get("trace") === "1";
  const [closed, fold] = useStored<string[]>("closed", []);
  const [hover, point] = useState("");
  const viewport = useRef<HTMLDivElement>(null);
  const stagesRef = useRef<HTMLDivElement>(null);
  const drag = useRef<number[]>([]);
  const pushMapUrl = (patch: {
    view?: View;
    mega?: boolean;
    part?: number;
    node?: string;
    trace?: boolean;
  }) => {
    const next = new URLSearchParams();
    const v = patch.view ?? view;
    const m = patch.mega ?? mega;
    const p = patch.part ?? part;
    const nd = patch.node ?? selected.id;
    const tr = patch.trace ?? trace;
    next.set("view", v);
    if (m) next.set("mega", "1");
    next.set("part", String(p));
    next.set("node", nd);
    if (tr) next.set("trace", "1");
    const target = "#/map?" + next.toString();
    if (location.hash !== target) location.hash = target;
  };
  useEffect(() => {
    if (nodeParam && byId.has(nodeParam) && nodeParam !== storedFocus) {
      setStoredFocus(nodeParam);
    }
  }, [nodeParam]);
  const setFocus = (id: string) => {
    setStoredFocus(id);
  };
  const setMega = (val: boolean | ((prev: boolean) => boolean)) => {
    const nextMega = typeof val === "function" ? val(mega) : val;
    pushMapUrl({ mega: nextMega });
  };
  const tracePath = (val: boolean | ((prev: boolean) => boolean)) => {
    const nextTrace = typeof val === "function" ? val(trace) : val;
    pushMapUrl({ trace: nextTrace });
  };
  const zoomMapBy = (factor: number) =>
    setMapScale((s) => Math.max(0.45, Math.min(2.2, Number((s * factor).toFixed(3)))));
  // Native non-passive wheel & Safari gesture listeners prevent browser page zoom.
  useEffect(() => {
    const el = viewport.current;
    if (!el || mega) return;
    const onWheel = (e: WheelEvent) => {
      if (e.ctrlKey || e.metaKey) {
        e.preventDefault();
        e.stopPropagation();
        zoomMapBy(Math.exp(-e.deltaY * 0.008));
      }
    };
    const stopGesture = (e: Event) => {
      e.preventDefault();
      e.stopPropagation();
    };
    el.addEventListener("wheel", onWheel, { passive: false });
    el.addEventListener("gesturestart", stopGesture, { passive: false });
    el.addEventListener("gesturechange", stopGesture, { passive: false });
    el.addEventListener("gestureend", stopGesture, { passive: false });
    return () => {
      el.removeEventListener("wheel", onWheel);
      el.removeEventListener("gesturestart", stopGesture);
      el.removeEventListener("gesturechange", stopGesture);
      el.removeEventListener("gestureend", stopGesture);
    };
  }, [mega]);
  const [tourOpen, setTourOpen] = useState(view === "tour");
  useEffect(() => {
    setTourOpen(view === "tour");
  }, [view]);
  useEffect(() => {
    if (!tourOpen) return;
    const container = stagesRef.current;
    const activeRow = container?.querySelector<HTMLElement>(
      'button[aria-current="true"]',
    );
    if (!container || !activeRow) return;
    const cRect = container.getBoundingClientRect();
    const rRect = activeRow.getBoundingClientRect();
    if (rRect.top < cRect.top) {
      container.scrollTop -= cRect.top - rRect.top + 8;
    } else if (rRect.bottom > cRect.bottom) {
      container.scrollTop += rRect.bottom - cRect.bottom + 8;
    }
  }, [selected.id, tourOpen]);
  const done = useMemo(
    () =>
      new Set(
        Object.keys(progress).filter((k) => progress[k].includes("done")),
      ),
    [progress],
  );
  const path = useMemo(() => pathTo(selected.id, done), [selected.id, done]);
  const active = byId.get(hover) ?? selected;
  const { roots, local, width, height, positions, columns, row } =
    useMemo(() => {
      const roots = graph.filter((n) => n.part === part && !n.parent);
      const local = graph.filter((n) => n.part === part);
      const width = zoom === 2 ? 340 : 234;
      const height = zoom === 2 ? 244 : 86;
      const positions = new Map<Chapter, { x: number; y: number }>();
      let row = 0,
        columns = 0;
      function layout(n: Chapter, col: number): number {
        const ys = children(n).map((k) => layout(k, col + 1));
        const y = ys.length ? (ys[0] + ys.at(-1)!) / 2 : row++ * height + 52;
        positions.set(n, { x: col * width + 30, y });
        columns = Math.max(columns, col + 1);
        return y;
      }
      roots.forEach((n) => layout(n, 0));
      return { roots, local, width, height, positions, columns, row };
    }, [part, zoom]);
  function visible(n: Chapter): boolean {
    return (
      !n.parent || (!closed.includes(n.parent) && visible(byId.get(n.parent)!))
    );
  }
  const nodes = local.filter(visible);
  function select(n: Chapter) {
    setFocus(n.id);
    if (!zoom) setZoom(1);
    fold(closed.filter((k) => !descendants(byId.get(k)!).slice(1).includes(n)));
    pushMapUrl({ node: n.id, part: n.part });
  }
  useEffect(() => {
    const p = positions.get(selected),
      v = viewport.current;
    if (v && p)
      v.scrollTo(
        Math.max(0, (p.x + width / 2) * mapScale - v.clientWidth / 2),
        Math.max(0, (p.y + height / 2) * mapScale - v.clientHeight / 2),
      );
  }, [focus, zoom, part]);
  function state(n: Chapter) {
    const isDone = done.has(n.id);
    const isReading = !isDone && !!progress[n.id]?.length;
    return (
      <span className="node-state" aria-hidden="true">
        {isDone ? <IconDone width={13} height={13} /> : isReading ? <IconReading width={13} height={13} /> : <IconUnread width={13} height={13} />}
        {noted.has(n.id) && <IconNote width={12} height={12} className="note-mark" />}
      </span>
    );
  }
  function count(list: Chapter[]) {
    return list.filter((n) => done.has(n.id)).length + " / " + list.length;
  }
  function toggle(n: Chapter) {
    if (!closed.includes(n.id) && descendants(n).includes(selected))
      setFocus(n.id);
    fold(
      closed.includes(n.id)
        ? closed.filter((k) => k !== n.id)
        : [...closed, n.id],
    );
  }
  const isTour = view === "tour";
  const tourStart = tourStops[0];
  const tourEnd = tourStops[tourStops.length - 1];
  const doneInStops = stops.filter((n) => done.has(n.id)).length;
  const progressPct = stops.length
    ? Math.round((doneInStops / stops.length) * 100)
    : 0;
  function stopMeta(n: Chapter) {
    const idx = isTour ? stops.indexOf(n) : -1;
    const isStart = isTour && n === tourStart;
    const isEnd = isTour && n === tourEnd;
    const isNext = isTour && n === next;
    return { idx, isStart, isEnd, isNext };
  }
  function branch(n: Chapter, outline = false) {
    const nested = descendants(n).slice(1);
    const { idx, isStart, isEnd, isNext } = stopMeta(n);
    return (
      <div className="branch">
        <button
          className="label"
          data-node={n.id}
          onKeyDown={(event) => {
            const key = event.key;
            if (key === "Enter" && n === selected) {
              event.preventDefault();
              location.hash = "/" + n.id;
              return;
            }
            if (
              ![
                "ArrowUp",
                "ArrowDown",
                "ArrowLeft",
                "ArrowRight",
                "Home",
                "End",
              ].includes(key)
            )
              return;
            event.preventDefault();
            const labels = Array.from(
              event.currentTarget
                .closest(".outline,.canvas")!
                .querySelectorAll<HTMLButtonElement>(".label"),
            );
            const index = labels.indexOf(event.currentTarget);
            let target =
              key === "Home"
                ? labels[0]
                : key === "End"
                  ? labels[labels.length - 1]
                  : labels[index + (key === "ArrowUp" ? -1 : 1)];
            if (key === "ArrowLeft" || key === "ArrowRight") {
              const goBack = key === "ArrowLeft";
              if (!goBack && closed.includes(n.id)) {
                toggle(n);
                return;
              }
              const id = goBack ? n.parent : children(n)[0]?.id;
              target =
                labels.find((b) => b.dataset.node === id) ??
                event.currentTarget;
            }
            target?.focus();
            if (target?.dataset.node) select(byId.get(target.dataset.node)!);
          }}
          onClick={() => select(n)}
          onDoubleClick={() => (location.hash = "/" + n.id)}
          aria-current={n === selected}
          data-status={chapterStatus(n.id)}
          title={n.question + " " + n.idea}
        >
          {(isStart || isEnd || isNext) && (
            <span className="tour-badges">
              {isStart && <span className="tour-badge start">Start</span>}
              {isEnd && <span className="tour-badge end">Finish</span>}
              {isNext && !isStart && !isEnd && (
                <span className="tour-badge next">Next</span>
              )}
            </span>
          )}
          <span
            aria-label={
              (done.has(n.id)
                ? "Done"
                : progress[n.id]?.length
                  ? "Reading"
                  : "Unread") + (noted.has(n.id) ? ", has notes" : "")
            }
          >
            {state(n)}
          </span>{" "}
          {n.title}
          {idx >= 0 && (
            <sup className={done.has(n.id) ? "stop-done" : ""}>{idx + 1}</sup>
          )}
          {zoom === 2 && !outline && (
            <small>
              {n.question}
              <br />
              {n.idea}
            </small>
          )}
        </button>
        {!!nested.length && (
          <button
            className="fold"
            aria-label={"Toggle " + n.title}
            aria-expanded={!closed.includes(n.id)}
            onClick={() => toggle(n)}
          >
            {closed.includes(n.id) ? (
              <span className="fold-inner">
                <IconPlus width={12} height={12} /> {count(nested)}
              </span>
            ) : (
              <IconMinus width={12} height={12} />
            )}
          </button>
        )}
        {!outline && (
          <div className="node-actions" aria-label={`Actions for ${n.title}`}>
            <a
              href={"#/" + n.id}
              className="node-action-btn"
              title={written(n.id) ? "Read chapter" : "View plan"}
              aria-label={(written(n.id) ? "Read " : "View plan for ") + n.title}
            >
              <IconBook width={12} height={12} />
            </a>
            <button
              type="button"
              className="node-action-btn"
              title={noted.has(n.id) ? "Read or write notes" : "Write a note"}
              aria-label={
                (noted.has(n.id) ? "Read or write notes for " : "Write note for ") +
                n.title
              }
              onClick={(e) => {
                e.stopPropagation();
                try {
                  sessionStorage.setItem("atlas-open-note", n.id);
                } catch {
                  /* ignore */
                }
                location.hash = "/" + n.id;
              }}
            >
              <IconNote width={12} height={12} />
            </button>
          </div>
        )}
      </div>
    );
  }
  function outline(n: Chapter): React.ReactNode {
    const { isStart, isEnd, isNext } = stopMeta(n);
    return (
      <li
        key={n.id}
        className={[
          n.onRoute ? "route" : "",
          stops.includes(n) ? "stop" : "",
          done.has(n.id) ? "is-done" : "",
          isStart ? "tour-start" : "",
          isEnd ? "tour-end" : "",
          isNext ? "tour-next" : "",
          trace && path.includes(n) ? "lit" : "",
        ].join(" ")}
      >
        {branch(n, true)}
        {n === selected && (
          <div className="node-detail">
            <StatusBadge status={chapterStatus(n.id)} compact />
            <p>{n.question}</p>
            <a href={"#/" + n.id}>
              {written(n.id) ? "Read chapter" : "View plan"}
            </a>
          </div>
        )}
        {!closed.includes(n.id) && <ul>{children(n).map(outline)}</ul>}
      </li>
    );
  }
  function line(a: Chapter, b: Chapter, cross = false) {
    const p = positions.get(a),
      q = positions.get(b);
    if (!p || !q || !visible(a) || !visible(b)) return null;
    const x = p.x + width - 44,
      y = p.y + 24,
      end = q.y + 24;
    const dx = Math.max(28, (q.x - x) * 0.48);
    const d = cross
      ? "M" +
        p.x +
        " " +
        y +
        " Q" +
        Math.max(8, Math.min(p.x, q.x) - 55) +
        " " +
        (y + end) / 2 +
        " " +
        q.x +
        " " +
        end
      : "M" +
        x +
        " " +
        y +
        " C" +
        (x + dx) +
        " " +
        y +
        " " +
        (q.x - dx) +
        " " +
        end +
        " " +
        q.x +
        " " +
        end;
    const targetStatus = chapterStatus(b.id);
    const wipEdge = targetStatus === "drafted" || targetStatus === "planned";
    return (
      <path
        key={a.id + b.id + cross}
        className={[
          cross ? "cross" : isTour && a.onRoute && b.onRoute ? "route" : "",
          wipEdge ? `is-${targetStatus}` : "",
        ]
          .filter(Boolean)
          .join(" ")}
        d={d}
      />
    );
  }
  const next = stops.find((n) => !done.has(n.id));
  const selectedStopIdx = isTour ? tourStops.indexOf(selected) : -1;
  const prevStop = selectedStopIdx > 0 ? tourStops[selectedStopIdx - 1] : undefined;
  const nextStop =
    selectedStopIdx >= 0 && selectedStopIdx < tourStops.length - 1
      ? tourStops[selectedStopIdx + 1]
      : undefined;
  return (
    <main className={"atlas " + view + (guided ? " dim" : "")}>
      <aside className="parts">
        <h2>Contents</h2>
        {parts.map((title, i) => {
          const list = graph.filter((n) => n.part === i);
          const partStops = isTour
            ? list.filter((n) => tourStops.includes(n)).length
            : 0;
          return (
            <button
              key={title}
              aria-pressed={part === i}
              className={partStops ? "has-tour" : ""}
              onClick={() => select(list[0])}
            >
              <span>0{i}</span>
              {title}
              <small>
                {count(list)}
                {partStops > 0 && (
                  <em className="part-tour-count">{partStops} tour</em>
                )}
              </small>
            </button>
          );
        })}
        <div className="legend">
          <span className="legend-row">
            <IconUnread width={12} height={12} /> Unread
          </span>{" "}
          <span className="legend-row">
            <IconReading width={12} height={12} /> Reading
          </span>{" "}
          <span className="legend-row">
            <IconDone width={12} height={12} /> Done
          </span>
          <br />
          <span className="legend-row">
            <IconNote width={12} height={12} /> Notes
          </span>
          {view === "tour" && (
            <>
              {"　"}
              <em>01 TinyCLIP tour</em>
            </>
          )}
        </div>
        <div className="legend status-legend" aria-label="Chapter status legend">
          {statusOrder.map((s) => (
            <span
              className="legend-row"
              key={s}
              title={statusInfo[s].summary}
            >
              <StatusDot status={s} /> {statusInfo[s].label}{" "}
              <small>{statusCounts[s]}</small>
            </span>
          ))}
        </div>
      </aside>
      <div className="map">
        <div className="tools">
          <select
            aria-label="Part"
            value={part}
            onChange={(e) =>
              select(graph.find((n) => n.part === Number(e.target.value))!)
            }
          >
            {parts.map((p, i) => (
              <option key={p} value={i}>
                {i}. {p}
                {isTour && partTourCounts[i] > 0
                  ? ` (${partTourCounts[i]} tour)`
                  : ""}
              </option>
            ))}
          </select>
          {!mega && (
            <div className="views" role="group" aria-label="View">
              {views.map(([key, label]) => (
                <button
                  key={key}
                  aria-pressed={view === key}
                  onClick={() => {
                    setView(key);
                    pushMapUrl({ view: key });
                  }}
                >
                  {label}
                </button>
              ))}
              {guided && next && (
                <a
                  className={isTour ? "continue-cta" : ""}
                  href={"#/" + next.id}
                >
                  Continue
                </a>
              )}
            </div>
          )}
          <button
            type="button"
            className="mega-mobile-btn"
            aria-pressed={mega}
            onClick={() => setMega((v) => !v)}
          >
            Mega map
          </button>
          <div className="zoom">
            <button
              aria-pressed={mega}
              onClick={() => setMega((v) => !v)}
            >
              Mega
            </button>
            {[
              [1, "Chapters"],
              [2, "Ideas"],
            ].map(([val, s]) => (
              <button
                key={s}
                aria-pressed={!mega && val === zoom}
                onClick={() => {
                  setMega(false);
                  setZoom(val as number);
                }}
              >
                {s}
              </button>
            ))}
          </div>
        </div>
        {isTour && (
          <div className="tour-banner" role="region" aria-label="TinyCLIP tour route">
            <button
              className="tour-endpoint"
              aria-current={selected === tourStart ? "true" : undefined}
              onClick={() => select(tourStart)}
              title={"Jump to start: " + tourStart.title}
            >
              <span className="tour-badge start">Start</span>
              <span className="tour-endpoint-title">
                1 · {tourStart.title}
              </span>
            </button>
            <div className="tour-banner-progress">
              <div className="tour-banner-stats">
                <strong>
                  {doneInStops} / {stops.length} stops
                </strong>
                <span>{progressPct}% complete</span>
              </div>
              <div
                className="tour-progress-track"
                role="progressbar"
                aria-valuenow={doneInStops}
                aria-valuemin={0}
                aria-valuemax={stops.length}
                aria-label="TinyCLIP tour completion"
              >
                <div
                  className="tour-progress-fill"
                  style={{ width: progressPct + "%" }}
                />
              </div>
            </div>
            <div className="tour-banner-controls">
              <button
                type="button"
                disabled={!prevStop}
                onClick={() => prevStop && select(prevStop)}
                title={prevStop ? "Previous stop: " + prevStop.title : "No previous stop"}
              >
                <IconArrowLeft width={12} height={12} /> Prev
              </button>
              <button
                type="button"
                disabled={!nextStop}
                onClick={() => nextStop && select(nextStop)}
                title={nextStop ? "Next stop: " + nextStop.title : "No next stop"}
              >
                Next <IconArrowRight width={12} height={12} />
              </button>
              {next && (
                <button
                  type="button"
                  className="tour-locate"
                  onClick={() => select(next)}
                  title={"Locate next incomplete: " + next.title}
                >
                  Locate next incomplete
                </button>
              )}
            </div>
            <button
              className="tour-endpoint"
              aria-current={selected === tourEnd ? "true" : undefined}
              onClick={() => select(tourEnd)}
              title={"Jump to finish: " + tourEnd.title}
            >
              <span className="tour-endpoint-title">
                {stops.length} · {tourEnd.title}
              </span>
              <span className="tour-badge end">Finish</span>
            </button>
          </div>
        )}
        {mega ? (
          <MegaMap
            selectedId={selected.id}
            onSelect={(ch) => {
              setFocus(ch.id);
              pushMapUrl({ node: ch.id, part: ch.part });
            }}
            onOpenPart={(p) => {
              const first = graph.find((n) => n.part === p);
              if (first) setFocus(first.id);
              setZoom(1);
              pushMapUrl({
                mega: false,
                part: p,
                node: first?.id ?? selected.id,
              });
            }}
            done={done}
          />
        ) : (
        <>
          <div className="map-stage">
          <div
            className="canvas"
            ref={viewport}
            onPointerDown={(e) => {
              if ((e.target as Element).closest("button, a")) return;
              const v = e.currentTarget;
              v.setPointerCapture(e.pointerId);
              drag.current = [e.clientX + v.scrollLeft, e.clientY + v.scrollTop];
            }}
            onPointerMove={(e) => {
              if (drag.current.length)
                e.currentTarget.scrollTo(
                  drag.current[0] - e.clientX,
                  drag.current[1] - e.clientY,
                );
            }}
            onLostPointerCapture={() => (drag.current = [])}
          >
            <div
              style={{
                width: Math.ceil((columns * width + 60) * mapScale),
                height: Math.ceil((row * height + 110) * mapScale),
                position: "relative",
              }}
            >
            <div
              style={{
                width: columns * width + 60,
                height: row * height + 110,
                position: "relative",
                transform: `scale(${mapScale})`,
                transformOrigin: "0 0",
              }}
            >
              <svg aria-hidden width="100%" height="100%">
                {nodes.map((n) => n.parent && line(byId.get(n.parent)!, n))}
                {[
                  ...new Set([
                    ...active.needs.filter((id) => id !== active.parent),
                    ...active.sameIdeaAs.map((l) => l.id),
                  ]),
                ].map((id) => line(active, byId.get(id)!, true))}
              </svg>
              {nodes.map((n) => {
                const p = positions.get(n)!;
                const { isStart, isEnd, isNext } = stopMeta(n);
                return (
                  <div
                    key={n.id}
                    style={{ left: p.x, top: p.y, width: width - 44 }}
                    className={[
                      "node",
                      n.onRoute ? "route" : "",
                      stops.includes(n) ? "stop" : "",
                      done.has(n.id) ? "is-done" : "",
                      isStart ? "tour-start" : "",
                      isEnd ? "tour-end" : "",
                      isNext ? "tour-next" : "",
                      trace && path.includes(n) ? "lit" : "",
                      n === selected ? "selected" : "",
                    ].join(" ")}
                    data-status={chapterStatus(n.id)}
                    onMouseEnter={() => point(n.id)}
                    onMouseLeave={() => point("")}
                  >
                    {branch(n)}
                  </div>
                );
              })}
            </div>
            </div>
          </div>
          <div className="map-zoom-dock mega-zoom-controls" role="group" aria-label="Chapter map zoom">
            <button
              type="button"
              onClick={() => zoomMapBy(1 / 1.2)}
              aria-label="Zoom out chapter map"
              title="Zoom out"
            >
              <IconMinus width={13} height={13} />
            </button>
            <input
              type="range"
              className="map-zoom-slider"
              min="0.45"
              max="2.2"
              step="0.05"
              value={mapScale}
              aria-label="Chapter map zoom level"
              onChange={(e) => setMapScale(Number(e.target.value))}
            />
            <span className="mega-zoom-readout">{Math.round(mapScale * 100)}%</span>
            <button
              type="button"
              onClick={() => zoomMapBy(1.2)}
              aria-label="Zoom in chapter map"
              title="Zoom in"
            >
              <IconPlus width={13} height={13} />
            </button>
            <button
              type="button"
              onClick={() => setMapScale(1)}
              className="mega-fit-btn"
            >
              Reset
            </button>
          </div>
          {guided && (
            <div className="map-tour-dock">
              <details
                className="tour-list"
                open={tourOpen}
                onToggle={(e) => setTourOpen(e.currentTarget.open)}
              >
                <summary>
                  {title} · {count(stops)}
                </summary>
                {isTour && (
                  <>
                    <div className="tour-progress-track tour-list-bar">
                      <div
                        className="tour-progress-fill"
                        style={{ width: progressPct + "%" }}
                      />
                    </div>
                    <div className="ms-grid" aria-label="TinyCLIP milestone stops">
                      {stages.map(([stage, chapters]) => (
                        <div className="ms-group" key={stage}>
                          <span className="ms-label">{stage}</span>
                          <div className="ms-squares">
                            {chapters.map((n) => {
                              const idx = stops.indexOf(n) + 1;
                              return (
                                <button
                                  key={n.id}
                                  type="button"
                                  className={[
                                    "ms-sq",
                                    done.has(n.id) ? "done" : "",
                                    n === next ? "cur" : "",
                                    n === selected ? "sel" : "",
                                  ].join(" ")}
                                  aria-current={n === selected ? "true" : undefined}
                                  aria-label={
                                    `Stop ${idx}: ${n.title}` +
                                    (done.has(n.id)
                                      ? ", done"
                                      : n === next
                                        ? ", next"
                                        : ", unread") +
                                    (n === selected ? ", selected" : "")
                                  }
                                  title={`Stop ${idx} · ${n.title}\n${n.question}`}
                                  onClick={() => select(n)}
                                />
                              );
                            })}
                          </div>
                        </div>
                      ))}
                    </div>
                  </>
                )}
                <div className="stages" ref={stagesRef}>
                  {stages.map(([stage, chapters]) => (
                    <section key={stage}>
                      {stage && (
                        <h3>
                          {stage} <small>{count(chapters)}</small>
                        </h3>
                      )}
                      <ol start={stops.indexOf(chapters[0]) + 1}>
                        {chapters.map((n) => {
                          const isStart = isTour && n === tourStart;
                          const isEnd = isTour && n === tourEnd;
                          const isNext = isTour && n === next;
                          return (
                            <li
                              key={n.id}
                              className={
                                isNext
                                  ? "is-next"
                                  : done.has(n.id)
                                    ? "is-done"
                                    : ""
                              }
                            >
                              <button
                                aria-current={n === selected}
                                onClick={() => select(n)}
                              >
                                {state(n)} <StatusDot status={chapterStatus(n.id)} />{" "}
                                {n.title}
                                {isStart && (
                                  <span className="tour-badge start">Start</span>
                                )}
                                {isEnd && (
                                  <span className="tour-badge end">Finish</span>
                                )}
                                {isNext && (
                                  <span className="tour-badge next">Next</span>
                                )}
                              </button>
                            </li>
                          );
                        })}
                      </ol>
                    </section>
                  ))}
                </div>
              </details>
            </div>
          )}
          </div>
          <ul className="outline">{roots.map(outline)}</ul>
        </>
        )}
      </div>
      <aside className="preview" aria-label="Selected chapter">
        <div className="preview-detail" key={selected.id}>
          <div className="chapter-meta-row">
            <div className="kicker">
              Part 0{part} / {selected.tier}
            </div>
            <StatusBadge status={chapterStatus(selected.id)} compact />
          </div>
          <h2 aria-live="polite">{selected.title}</h2>
          <p>
            <strong>{selected.question}</strong>
          </p>
          <p>{selected.idea}</p>
          <a className="primary" href={"#/" + selected.id}>
            {written(selected.id)
              ? "Read chapter"
              : "Not written yet · View plan"}
          </a>
          <button onClick={() => tracePath(!trace)} aria-expanded={trace}>
            How do I get there? ({path.length})
          </button>
          {trace && (
            <ol>
              {path.map((n) => (
                <li key={n.id}>
                  <button onClick={() => select(n)}>{n.title}</button>
                </li>
              ))}
            </ol>
          )}
          {selected.sameIdeaAs.map((l) => (
            <p key={l.id}>
              <Link id={l.id} />
              <br />
              {l.why}
            </p>
          ))}
          <Readings node={selected} />
        </div>
      </aside>
    </main>
  );
}

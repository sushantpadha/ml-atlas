import { useEffect, useMemo, useRef, useState } from "react";
import { graph, parts, byId, pathTo, type Chapter } from "../../core/graph";
import { Link, Readings, StatusBadge, StatusDot } from "../shared/components";
import {
  chapterStatus,
  statusInfo,
  statusOrder,
  written,
} from "../../core/status";
import { useStored, type Progress } from "../../core/storage";
import { paths, type View } from "../../core/paths";
import { MegaMap } from "./MegaMap";
import { PrereqDag } from "./PrereqDag";
import { descendants, layoutPart } from "./tree";
import { count, TreeCanvas, TreeOutline, type Tree } from "./TreeMap";
import { IconUnread, IconReading, IconDone, IconNote } from "../shared/icons";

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
  const nodeParam = params.get("node");
  const focus = nodeParam && byId.has(nodeParam) ? nodeParam : "scaling";
  const selected = byId.get(focus) ?? graph[0];
  const partParam = params.get("part");
  const parsedPart = partParam !== null ? Number(partParam) : NaN;
  const part =
    Number.isInteger(parsedPart) && parsedPart >= 0 && parsedPart < parts.length
      ? (parsedPart as Chapter["part"])
      : selected.part;
  const { stops } = paths[view];
  const guided = view !== "all";
  const [mapScale, setMapScale] = useState(1);
  const mega = params.get("mega") === "1";
  const trace = params.get("trace") === "1";
  const [closed, fold] = useStored<string[]>("closed", []);
  const [hover, point] = useState("");
  const viewport = useRef<HTMLDivElement>(null);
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
  const setMega = (val: boolean | ((prev: boolean) => boolean)) => {
    const nextMega = typeof val === "function" ? val(mega) : val;
    pushMapUrl({ mega: nextMega });
  };
  const tracePath = (val: boolean | ((prev: boolean) => boolean)) => {
    const nextTrace = typeof val === "function" ? val(trace) : val;
    pushMapUrl({ trace: nextTrace });
  };
  const done = useMemo(
    () =>
      new Set(
        Object.keys(progress).filter((k) => progress[k].includes("done")),
      ),
    [progress],
  );
  const path = useMemo(() => pathTo(selected.id, done), [selected.id, done]);
  const layout = useMemo(() => layoutPart(part), [part]);
  function select(n: Chapter) {
    fold(closed.filter((k) => !descendants(byId.get(k)!).slice(1).includes(n)));
    pushMapUrl({ node: n.id, part: n.part });
  }
  useEffect(() => {
    const p = layout.positions.get(selected),
      v = viewport.current;
    if (v && p)
      v.scrollTo(
        Math.max(0, (p.x + layout.width / 2) * mapScale - v.clientWidth / 2),
        Math.max(0, (p.y + layout.height / 2) * mapScale - v.clientHeight / 2),
      );
  }, [focus, part]);
  function toggle(n: Chapter) {
    if (!closed.includes(n.id) && descendants(n).includes(selected))
      pushMapUrl({ node: n.id, part: n.part });
    fold(
      closed.includes(n.id)
        ? closed.filter((k) => k !== n.id)
        : [...closed, n.id],
    );
  }
  const isTour = view === "tour";
  const next = stops.find((n) => !done.has(n.id));
  const tree: Tree = {
    selected,
    closed,
    done,
    progress,
    noted,
    stops,
    isTour,
    next,
    path,
    trace,
    select,
    toggle,
  };
  return (
    <main className={"atlas " + view + (guided ? " dim" : "")}>
      <aside className="parts">
        <h2>Contents</h2>
        {parts.map((title, i) => {
          const list = graph.filter((n) => n.part === i);
          const partStops = isTour
            ? list.filter((n) => stops.includes(n)).length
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
              <small>{count(list, done)}</small>
            </button>
          );
        })}
        <div className="legend" aria-label="Your reading progress legend">
          <div className="legend-title">Your reading</div>
          <span className="legend-row">
            <IconUnread width={12} height={12} /> Unread
          </span>{" "}
          <span className="legend-row">
            <IconReading width={12} height={12} /> Reading
          </span>{" "}
          <span className="legend-row">
            <IconDone width={12} height={12} /> Read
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
        <div
          className="legend status-legend"
          aria-label="Chapter status legend (workflow order)"
        >
          <div className="legend-title">Chapter status</div>
          <ol className="status-legend-list">
            {statusOrder.map((s) => (
              <li
                className="legend-row"
                key={s}
                title={statusInfo[s].summary}
              >
                <StatusDot status={s} />{" "}
                <span className="status-legend-label">
                  {statusInfo[s].label}
                </span>{" "}
                <small>{statusCounts[s]}</small>
              </li>
            ))}
          </ol>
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
              type="button"
              aria-pressed={mega}
              onClick={() => setMega((v) => !v)}
            >
              Mega
            </button>
          </div>
        </div>
        {mega ? (
          <MegaMap
            selectedId={selected.id}
            onSelect={(ch) => {
              pushMapUrl({ node: ch.id, part: ch.part });
            }}
            done={done}
          />
        ) : (
          <>
            <TreeCanvas
              tree={tree}
              layout={layout}
              viewport={viewport}
              scale={mapScale}
              setScale={setMapScale}
              active={byId.get(hover) ?? selected}
              onHover={point}
            />
            <TreeOutline tree={tree} roots={layout.roots} />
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
              : `${statusInfo[chapterStatus(selected.id)].label} · View plan`}
          </a>
          <button onClick={() => tracePath(!trace)} aria-expanded={trace}>
            How do I get there? ({path.length})
          </button>
          {trace && (
            <PrereqDag targetId={selected.id} done={done} onSelect={select} />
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

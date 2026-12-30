// The chapter tree of one part: the canvas on a wide screen, the outline on a phone.
import {
  useEffect,
  useRef,
  type Dispatch,
  type RefObject,
  type SetStateAction,
} from "react";
import { byId, type Chapter } from "../../core/graph";
import { chapterStatus, statusInfo, written } from "../../core/status";
import type { Progress } from "../../core/storage";
import { StatusBadge } from "../shared/components";
import { statusTier } from "../shared/constellation";
import { children, descendants, visible, type layoutPart } from "./tree";
import {
  IconUnread,
  IconReading,
  IconDone,
  IconNote,
  IconPlus,
  IconMinus,
  IconBook,
} from "../shared/icons";

export type Tree = {
  selected: Chapter;
  closed: string[];
  done: ReadonlySet<string>;
  progress: Progress;
  noted: Set<string>;
  stops: Chapter[];
  isTour: boolean;
  next: Chapter | undefined;
  path: Chapter[];
  trace: boolean;
  select: (n: Chapter) => void;
  toggle: (n: Chapter) => void;
};

function stopMeta(n: Chapter, { stops, isTour, next }: Tree) {
  const idx = isTour ? stops.indexOf(n) : -1;
  const isStart = isTour && n === stops[0];
  const isEnd = isTour && n === stops[stops.length - 1];
  const isNext = isTour && n === next;
  return { idx, isStart, isEnd, isNext };
}
export function count(list: Chapter[], done: ReadonlySet<string>) {
  return list.filter((n) => done.has(n.id)).length + " / " + list.length;
}
function Branch({
  tree,
  n,
  outline = false,
}: {
  tree: Tree;
  n: Chapter;
  outline?: boolean;
}) {
  const { selected, closed, done, progress, noted, select, toggle } = tree;
  const nested = descendants(n).slice(1);
  const { idx, isStart, isEnd, isNext } = stopMeta(n, tree);
  const reading = !done.has(n.id) && !!progress[n.id]?.length;
  const status = chapterStatus(n.id);
  const statusLabel = statusInfo[status].label;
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
              labels.find((b) => b.dataset.node === id) ?? event.currentTarget;
          }
          target?.focus();
          if (target?.dataset.node) select(byId.get(target.dataset.node)!);
        }}
        onClick={() => select(n)}
        onDoubleClick={() => (location.hash = "/" + n.id)}
        aria-current={n === selected}
        data-status={status}
        title={`${statusLabel} — ${n.question} ${n.idea}`}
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
            `Reading: ${
              done.has(n.id)
                ? "Read"
                : progress[n.id]?.length
                  ? "Reading"
                  : "Unread"
            }` +
            (noted.has(n.id) ? ", has notes" : "") +
            `. Chapter status: ${statusLabel}`
          }
        >
          <span className="node-state" aria-hidden="true">
            {done.has(n.id) ? (
              <IconDone width={13} height={13} />
            ) : reading ? (
              <IconReading width={13} height={13} />
            ) : (
              <IconUnread width={13} height={13} />
            )}
            {noted.has(n.id) && (
              <IconNote width={12} height={12} className="note-mark" />
            )}
          </span>
        </span>{" "}
        {n.title}
        {idx >= 0 && (
          <sup className={done.has(n.id) ? "stop-done" : ""}>{idx + 1}</sup>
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
              <IconPlus width={12} height={12} /> {count(nested, done)}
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
              (noted.has(n.id)
                ? "Read or write notes for "
                : "Write note for ") + n.title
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
function OutlineItem({ tree, n }: { tree: Tree; n: Chapter }) {
  const { selected, closed, done, stops, path, trace } = tree;
  const { isStart, isEnd, isNext } = stopMeta(n, tree);
  return (
    <li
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
      <Branch tree={tree} n={n} outline />
      {n === selected && (
        <div className="node-detail">
          <StatusBadge status={chapterStatus(n.id)} compact />
          <p>{n.question}</p>
          <a href={"#/" + n.id}>
            {written(n.id) ? "Read chapter" : "View plan"}
          </a>
        </div>
      )}
      {!closed.includes(n.id) && (
        <ul>
          {children(n).map((k) => (
            <OutlineItem key={k.id} tree={tree} n={k} />
          ))}
        </ul>
      )}
    </li>
  );
}
export function TreeOutline({ tree, roots }: { tree: Tree; roots: Chapter[] }) {
  return (
    <ul className="outline">
      {roots.map((n) => (
        <OutlineItem key={n.id} tree={tree} n={n} />
      ))}
    </ul>
  );
}

export function TreeCanvas({
  tree,
  layout,
  viewport,
  scale,
  setScale,
  active,
  onHover,
}: {
  tree: Tree;
  layout: ReturnType<typeof layoutPart>;
  viewport: RefObject<HTMLDivElement | null>;
  scale: number;
  setScale: Dispatch<SetStateAction<number>>;
  // The chapter whose cross-links are drawn.
  active: Chapter;
  onHover: (id: string) => void;
}) {
  const { selected, closed, done, stops, isTour, path, trace } = tree;
  const { local, width, height, positions, columns, row } = layout;
  const nodes = local.filter((n) => visible(n, closed));
  const drag = useRef<number[]>([]);
  const zoomBy = (factor: number) =>
    setScale((s) =>
      Math.max(0.45, Math.min(2.2, Number((s * factor).toFixed(3)))),
    );
  // Native non-passive wheel & Safari gesture listeners prevent browser page zoom.
  useEffect(() => {
    const el = viewport.current;
    if (!el) return;
    const onWheel = (e: WheelEvent) => {
      if (e.ctrlKey || e.metaKey) {
        e.preventDefault();
        e.stopPropagation();
        zoomBy(Math.exp(-e.deltaY * 0.008));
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
  }, []);
  function line(a: Chapter, b: Chapter, cross = false) {
    const p = positions.get(a),
      q = positions.get(b);
    if (!p || !q || !visible(a, closed) || !visible(b, closed)) return null;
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
    const tier = statusTier(targetStatus);
    return (
      <path
        key={a.id + b.id + cross}
        className={[
          cross ? "cross" : isTour && a.onRoute && b.onRoute ? "route" : "",
          tier !== "ready" ? `is-${tier}` : "",
        ]
          .filter(Boolean)
          .join(" ")}
        d={d}
      />
    );
  }
  return (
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
            width: Math.ceil((columns * width + 60) * scale),
            height: Math.ceil((row * height + 110) * scale),
            position: "relative",
          }}
        >
          <div
            style={{
              width: columns * width + 60,
              height: row * height + 110,
              position: "relative",
              transform: `scale(${scale})`,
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
              const { isStart, isEnd, isNext } = stopMeta(n, tree);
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
                  onMouseEnter={() => onHover(n.id)}
                  onMouseLeave={() => onHover("")}
                >
                  <Branch tree={tree} n={n} />
                </div>
              );
            })}
          </div>
        </div>
      </div>
      <div
        className="map-zoom-dock mega-zoom-controls"
        role="group"
        aria-label="Chapter map zoom"
      >
        <button
          type="button"
          onClick={() => zoomBy(1 / 1.2)}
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
          value={scale}
          aria-label="Chapter map zoom level"
          onChange={(e) => setScale(Number(e.target.value))}
        />
        <span className="mega-zoom-readout">{Math.round(scale * 100)}%</span>
        <button
          type="button"
          onClick={() => zoomBy(1.2)}
          aria-label="Zoom in chapter map"
          title="Zoom in"
        >
          <IconPlus width={13} height={13} />
        </button>
        <button
          type="button"
          onClick={() => setScale(1)}
          className="mega-fit-btn"
        >
          Reset
        </button>
      </div>
    </div>
  );
}

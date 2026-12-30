import { useEffect, useMemo, useRef, useState } from "react";
import { parts, relationLabels, type Chapter } from "../../core/graph";
import { book } from "../../core/book";
import { chapterStatus } from "../../core/status";
import { StatusBadge } from "../shared/components";
import { IconMinus, IconPlus } from "../shared/icons";
import {
  graphData,
  startMegaCanvas,
  type Drag,
  type GroupKind,
} from "./megaCanvas";

type Props = {
  selectedId: string;
  onSelect: (chapter: Chapter) => void;
  done: ReadonlySet<string>;
};

const GROUP_META: ReadonlyArray<{
  id: GroupKind;
  label: string;
  dash: string;
}> = [
  { id: "needs", label: "Needs", dash: "solid" },
  { id: "related", label: "Related", dash: "dashed" },
];

export function MegaMap({ selectedId, onSelect, done }: Props) {
  const [activeGroups, setActiveGroups] = useState<Set<GroupKind>>(
    () => new Set(["needs", "related"]),
  );
  const [scale, setScale] = useState(1);
  const [previewIdx, setPreviewIdx] = useState<number>(() =>
    Math.max(0, graphData.idToIndex.get(selectedId) ?? 0),
  );
  const [touchArmedIdx, setTouchArmedIdx] = useState<number>(-1);

  const stageRef = useRef<HTMLDivElement>(null);
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const listRef = useRef<HTMLUListElement>(null);
  const cardHoveredRef = useRef(false);
  const viewRef = useRef({ scale: 1, panX: 0, panY: 0 });
  const activeGroupsRef = useRef(activeGroups);
  const doneRef = useRef(done);
  const leadIdxRef = useRef(previewIdx);
  const hoverIdxRef = useRef(-1);
  const dragRef = useRef<Drag | null>(null);
  const drawRef = useRef<(() => void) | null>(null);

  activeGroupsRef.current = activeGroups;
  doneRef.current = done;
  viewRef.current.scale = scale;

  const counts = useMemo(() => {
    let needs = 0;
    let related = 0;
    for (const e of graphData.edges) {
      if (e.relation.kind === "needs") needs += 1;
      else related += 1;
    }
    return { needs, related };
  }, []);

  const toggleGroup = (gid: GroupKind) => {
    setActiveGroups((prev) => {
      const next = new Set(prev);
      if (next.has(gid) && next.size > 1) next.delete(gid);
      else next.add(gid);
      return next;
    });
  };

  const zoomBy = (factor: number) => {
    setScale((s) => {
      const next = Math.max(
        0.65,
        Math.min(3.5, Number((s * factor).toFixed(2))),
      );
      viewRef.current.scale = next;
      drawRef.current?.();
      return next;
    });
  };

  const resetView = () => {
    viewRef.current.panX = 0;
    viewRef.current.panY = 0;
    setScale(1);
    viewRef.current.scale = 1;
    drawRef.current?.();
  };

  useEffect(() => {
    const idx = graphData.idToIndex.get(selectedId);
    if (idx !== undefined) {
      leadIdxRef.current = idx;
      setPreviewIdx(idx);
      drawRef.current?.();
    }
  }, [selectedId]);

  useEffect(() => {
    if (listRef.current) listRef.current.scrollTop = 0;
  }, [previewIdx]);

  useEffect(() => {
    drawRef.current?.();
  }, [activeGroups, done, scale]);

  useEffect(() => {
    const stage = stageRef.current;
    const canvas = canvasRef.current;
    if (!stage || !canvas) return;
    const ctx = canvas.getContext("2d");
    if (!ctx) return;

    return startMegaCanvas(stage, canvas, ctx, {
      viewRef,
      leadIdxRef,
      hoverIdxRef,
      cardHoveredRef,
      activeGroupsRef,
      doneRef,
      dragRef,
      drawRef,
      touchArmedIdx,
      setTouchArmedIdx,
      setPreviewIdx,
      onSelect,
      zoomBy,
    });
  }, [touchArmedIdx]);

  const previewNode = graphData.nodes[previewIdx] ?? graphData.nodes[0];
  const visibleInc = useMemo(() => {
    const list = (graphData.incident[previewNode.index] ?? []).filter((item) =>
      activeGroups.has(
        item.edge.relation.kind === "needs" ? "needs" : "related",
      ),
    );
    list.sort((a, b) => {
      const score = (x: typeof a) =>
        (x.edge.relation.source ? 4 : 0) +
        (x.edge.relation.kind !== "needs" ? 2 : 0);
      return score(b) - score(a);
    });
    return list;
  }, [previewNode.index, activeGroups]);

  return (
    <section
      className="mega-map"
      aria-label="Mega map of all nine parts"
      onKeyDown={(e) => {
        const target = e.target as HTMLElement | null;
        if (target?.closest(".mega-hover-card")) {
          if (e.key === "Escape") {
            setTouchArmedIdx(-1);
            stageRef.current?.focus();
          }
          return;
        }
        if (e.key === "+" || e.key === "=") {
          e.preventDefault();
          zoomBy(1.2);
        } else if (e.key === "-") {
          e.preventDefault();
          zoomBy(1 / 1.2);
        } else if (e.key === "0" || e.key.toLowerCase() === "f") {
          resetView();
        } else if (e.key === "Escape") {
          setTouchArmedIdx(-1);
        } else if (e.key === "ArrowRight" || e.key === "ArrowDown") {
          e.preventDefault();
          const nextIdx = (leadIdxRef.current + 1) % graphData.nodes.length;
          leadIdxRef.current = nextIdx;
          setPreviewIdx(nextIdx);
          onSelect(graphData.nodes[nextIdx].chapter);
          drawRef.current?.();
        } else if (e.key === "ArrowLeft" || e.key === "ArrowUp") {
          e.preventDefault();
          const nextIdx =
            (leadIdxRef.current - 1 + graphData.nodes.length) %
            graphData.nodes.length;
          leadIdxRef.current = nextIdx;
          setPreviewIdx(nextIdx);
          onSelect(graphData.nodes[nextIdx].chapter);
          drawRef.current?.();
        } else if (e.key === "Enter" || e.key === " ") {
          if (e.target === stageRef.current || e.target === canvasRef.current) {
            e.preventDefault();
            location.hash = "/" + previewNode.chapter.id;
          }
        }
      }}
    >
      <div className="mega-toolbar">
        <div
          className="mega-filters"
          role="group"
          aria-label="Filter relation kinds"
        >
          {GROUP_META.map((g) => {
            const on = activeGroups.has(g.id);
            return (
              <button
                key={g.id}
                type="button"
                className={on ? "mega-chip is-on" : "mega-chip"}
                aria-pressed={on}
                onClick={() => toggleGroup(g.id)}
              >
                <span
                  className={"mega-chip-swatch is-" + g.dash}
                  aria-hidden="true"
                />
                <span>{g.label}</span>
                <span className="mega-chip-count">{counts[g.id]}</span>
              </button>
            );
          })}
        </div>
        <div className="mega-zoom-controls" role="group" aria-label="Map zoom">
          <button
            type="button"
            onClick={() => zoomBy(1 / 1.25)}
            aria-label="Zoom out mega map"
            title="Zoom out (−)"
          >
            <IconMinus width={13} height={13} />
          </button>
          <span className="mega-zoom-readout">{Math.round(scale * 100)}%</span>
          <button
            type="button"
            onClick={() => zoomBy(1.25)}
            aria-label="Zoom in mega map"
            title="Zoom in (+)"
          >
            <IconPlus width={13} height={13} />
          </button>
          <button type="button" onClick={resetView} className="mega-fit-btn">
            Fit
          </button>
        </div>
      </div>

      <div
        ref={stageRef}
        className="mega-stage"
        tabIndex={0}
        aria-label={`Interactive canvas of ${graphData.nodes.length} chapters. Use arrow keys to step between nodes and Enter to open.`}
      >
        <canvas ref={canvasRef} className="mega-canvas" />
        <aside
          className="mega-hover-card"
          aria-label={`Details for ${previewNode.chapter.title}`}
          onPointerEnter={() => {
            cardHoveredRef.current = true;
            hoverIdxRef.current = -1;
          }}
          onPointerLeave={() => {
            cardHoveredRef.current = false;
          }}
        >
          <div className="mega-hc-head" aria-live="polite">
            <span
              className="mega-swatch"
              style={{ background: `var(--part-${previewNode.part})` }}
              aria-hidden="true"
            />
            <strong>{previewNode.chapter.title}</strong>
          </div>
          <div className="mega-hc-meta">
            <span>
              0{previewNode.part} {parts[previewNode.part]}
            </span>
            <span>
              · {visibleInc.length} {visibleInc.length === 1 ? "link" : "links"}
            </span>
            <StatusBadge
              status={chapterStatus(previewNode.chapter.id)}
              compact
            />
          </div>
          {visibleInc.length > 0 && (
            <ul
              ref={listRef}
              className="mega-hc-list"
              tabIndex={0}
              aria-label={`Relations for ${previewNode.chapter.title}`}
            >
              {visibleInc.map((rel, i) => {
                const target = graphData.nodes[rel.other];
                const srcKey = rel.edge.relation.source;
                const src = srcKey ? book.sources[srcKey] : undefined;
                return (
                  <li
                    key={`${rel.edge.relation.from}-${rel.edge.relation.to}-${rel.edge.relation.kind}-${i}`}
                    className="mega-hc-rel"
                  >
                    <div className="mega-hc-rel-head">
                      <span className="mega-hc-kind">
                        {relationLabels[rel.edge.relation.kind]}
                      </span>
                      <span
                        className="mega-hc-dir"
                        aria-label={rel.out ? "to" : "from"}
                      >
                        {rel.out ? "→" : "←"}
                      </span>
                      <a
                        className="mega-hc-target"
                        href={"#/" + target.chapter.id}
                      >
                        {target.chapter.title}
                      </a>
                    </div>
                    <p className="mega-hc-why">{rel.edge.relation.why}</p>
                    {src && (
                      <a className="mega-hc-src" href={src.url}>
                        {src.title}
                      </a>
                    )}
                  </li>
                );
              })}
            </ul>
          )}
          <a className="mega-hc-open" href={"#/" + previewNode.chapter.id}>
            {touchArmedIdx === previewNode.index
              ? "Tap again or click to open"
              : "Open chapter"}
          </a>
        </aside>
      </div>
    </section>
  );
}

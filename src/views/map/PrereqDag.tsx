import { useEffect, useMemo, useRef, useState } from "react";
import { byId, type Chapter } from "../../core/graph";
import { chapterStatus, statusInfo } from "../../core/status";
import { onThemeChange } from "../../theme/canvas";
import { StatusBadge } from "../shared/components";
import { IconArrowRight } from "../shared/icons";
import { buildPrereqGraph, drawDag, type LayoutNode } from "./dagCanvas";

type Props = {
  targetId: string;
  done: ReadonlySet<string>;
  onSelect: (chapter: Chapter) => void;
};

function DagCanvas({
  dag,
  targetId,
  done,
  selectedId,
  expanded,
  onPick,
}: {
  dag: ReturnType<typeof buildPrereqGraph>;
  targetId: string;
  done: ReadonlySet<string>;
  selectedId: string;
  expanded: boolean;
  onPick: (ch: Chapter) => void;
}) {
  const wrapRef = useRef<HTMLDivElement>(null);
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const [hovered, setHovered] = useState<{
    chapter: Chapter;
    x: number;
    y: number;
  } | null>(null);
  const layoutRef = useRef<LayoutNode[]>([]);

  useEffect(() => {
    const wrap = wrapRef.current;
    const canvas = canvasRef.current;
    if (!wrap || !canvas) return;
    const ctx = canvas.getContext("2d");
    if (!ctx) return;

    const render = () => {
      layoutRef.current = drawDag(wrap, canvas, ctx, {
        dag,
        targetId,
        done,
        selectedId,
        expanded,
        hoveredId: hovered?.chapter.id,
      });
    };

    render();
    const ro = new ResizeObserver(render);
    ro.observe(wrap);
    const stopThemeWatch = onThemeChange(render);
    return () => {
      ro.disconnect();
      stopThemeWatch();
    };
  }, [dag, targetId, done, selectedId, expanded, hovered?.chapter.id]);

  const hitTest = (cx: number, cy: number): LayoutNode | null => {
    let best: LayoutNode | null = null;
    let bestD2 = 16 * 16;
    for (const n of layoutRef.current) {
      const dx = n.x - cx;
      const dy = n.y - cy;
      const d2 = dx * dx + dy * dy;
      if (d2 < bestD2) {
        bestD2 = d2;
        best = n;
      }
    }
    return best;
  };

  return (
    <div
      ref={wrapRef}
      className={
        expanded ? "prereq-canvas-wrap is-expanded" : "prereq-canvas-wrap"
      }
    >
      <canvas
        ref={canvasRef}
        className="prereq-canvas"
        tabIndex={0}
        role="img"
        aria-label={`Prerequisite graph for ${byId.get(targetId)?.title ?? targetId} with ${dag.nodes.length} chapters. Hover or use arrow keys to inspect nodes.`}
        onPointerMove={(e) => {
          const rect = e.currentTarget.getBoundingClientRect();
          const hit = hitTest(e.clientX - rect.left, e.clientY - rect.top);
          e.currentTarget.style.cursor = hit ? "pointer" : "default";
          setHovered(hit ? { chapter: hit.chapter, x: hit.x, y: hit.y } : null);
        }}
        onPointerLeave={() => setHovered(null)}
        onClick={(e) => {
          const rect = e.currentTarget.getBoundingClientRect();
          const hit = hitTest(e.clientX - rect.left, e.clientY - rect.top);
          if (hit) onPick(hit.chapter);
        }}
        onKeyDown={(e) => {
          const idx = dag.nodes.findIndex((c) => c.id === selectedId);
          if (e.key === "ArrowRight" || e.key === "ArrowDown") {
            e.preventDefault();
            const next = dag.nodes[(idx + 1) % dag.nodes.length];
            onPick(next);
            const pos = layoutRef.current.find((n) => n.chapter.id === next.id);
            if (pos) setHovered({ chapter: next, x: pos.x, y: pos.y });
          } else if (e.key === "ArrowLeft" || e.key === "ArrowUp") {
            e.preventDefault();
            const next =
              dag.nodes[(idx - 1 + dag.nodes.length) % dag.nodes.length];
            onPick(next);
            const pos = layoutRef.current.find((n) => n.chapter.id === next.id);
            if (pos) setHovered({ chapter: next, x: pos.x, y: pos.y });
          } else if (e.key === "Enter") {
            e.preventDefault();
            location.hash = "/" + selectedId;
          }
        }}
      />
      {!expanded && hovered && (
        <div
          className="prereq-tooltip"
          style={{
            left: Math.min(
              Math.max(8, hovered.x - 40),
              (wrapRef.current?.clientWidth ?? 240) - 160,
            ),
            top: Math.max(6, hovered.y - 34),
          }}
        >
          {hovered.chapter.title} ·{" "}
          {statusInfo[chapterStatus(hovered.chapter.id)].label} ·{" "}
          {done.has(hovered.chapter.id) ? "Read" : "Unread"}
        </div>
      )}
    </div>
  );
}

export function PrereqDag({ targetId, done, onSelect }: Props) {
  const dag = useMemo(() => buildPrereqGraph(targetId), [targetId]);
  const [expanded, setExpanded] = useState(false);
  const [selectedId, setSelectedId] = useState(targetId);
  const modalRef = useRef<HTMLDivElement>(null);
  const closeBtnRef = useRef<HTMLButtonElement>(null);
  const prevFocusRef = useRef<HTMLElement | null>(null);

  useEffect(() => {
    setSelectedId(targetId);
  }, [targetId]);

  useEffect(() => {
    if (!expanded) return;
    prevFocusRef.current = document.activeElement as HTMLElement | null;
    closeBtnRef.current?.focus();

    const onKey = (e: KeyboardEvent) => {
      if (e.key === "Escape") {
        e.preventDefault();
        e.stopPropagation();
        setExpanded(false);
        return;
      }
      if (e.key === "Tab" && modalRef.current) {
        const focusable = Array.from(
          modalRef.current.querySelectorAll<HTMLElement>(
            'button:not(:disabled), a[href], canvas[tabindex="0"], [tabindex]:not([tabindex="-1"])',
          ),
        );
        if (!focusable.length) return;
        const first = focusable[0];
        const last = focusable[focusable.length - 1];
        const active = document.activeElement;
        if (
          e.shiftKey &&
          (active === first || !modalRef.current.contains(active))
        ) {
          e.preventDefault();
          last.focus();
        } else if (
          !e.shiftKey &&
          (active === last || !modalRef.current.contains(active))
        ) {
          e.preventDefault();
          first.focus();
        }
      }
    };
    window.addEventListener("keydown", onKey, true);
    return () => {
      window.removeEventListener("keydown", onKey, true);
      const prev = prevFocusRef.current;
      prevFocusRef.current = null;
      if (prev && document.contains(prev)) prev.focus();
    };
  }, [expanded]);

  const doneCount = dag.nodes.filter((c) => done.has(c.id)).length;
  const active = byId.get(selectedId) ?? byId.get(targetId)!;
  const activeDone = done.has(active.id);

  return (
    <div className="prereq-dag">
      <div className="prereq-dag-head">
        <span className="prereq-dag-stats">
          {doneCount} / {dag.nodes.length} read
        </span>
        <button
          type="button"
          className="prereq-expand-btn"
          onClick={() => setExpanded(true)}
        >
          Expand
        </button>
      </div>
      <div className="prereq-dag-legend" aria-hidden="true">
        <span>
          <i className="prereq-dot is-done" />
          Read
        </span>
        <span>
          <i className="prereq-dot is-unread" />
          Unread
        </span>
        <span>
          <i className="prereq-dot is-target" />
          Target
        </span>
      </div>
      <DagCanvas
        dag={dag}
        targetId={targetId}
        done={done}
        selectedId={selectedId}
        expanded={false}
        onPick={(ch) => setSelectedId(ch.id)}
      />
      <div className="prereq-inspector">
        <strong>{active.title}</strong>
        <span className="prereq-inspector-badges">
          <span
            className={
              activeDone ? "prereq-state is-done" : "prereq-state is-unread"
            }
          >
            {activeDone ? "Read" : "Unread"}
          </span>
          <StatusBadge status={chapterStatus(active.id)} compact />
        </span>
        <div className="prereq-inspector-actions">
          {active.id !== targetId && (
            <button type="button" onClick={() => onSelect(active)}>
              Focus on map
            </button>
          )}
          <a href={"#/" + active.id}>
            Open <IconArrowRight width={12} height={12} />
          </a>
        </div>
      </div>

      {expanded && (
        <div
          className="prereq-modal-backdrop"
          role="dialog"
          aria-modal="true"
          aria-label={`Prerequisite graph for ${byId.get(targetId)?.title ?? targetId}`}
          onClick={(e) => {
            if (e.target === e.currentTarget) setExpanded(false);
          }}
        >
          <div className="prereq-modal" ref={modalRef}>
            <div className="prereq-modal-head">
              <div>
                <h3>How do I get there? — {byId.get(targetId)?.title}</h3>
                <p>
                  {doneCount} of {dag.nodes.length} read. Filled = read; hollow
                  = unread. Border = status (dotted = unwritten, dashed = in
                  progress, solid = reviewed or later).
                </p>
              </div>
              <button
                ref={closeBtnRef}
                type="button"
                className="prereq-expand-btn"
                onClick={() => setExpanded(false)}
              >
                Close
              </button>
            </div>
            <div className="prereq-modal-scroll">
              <DagCanvas
                dag={dag}
                targetId={targetId}
                done={done}
                selectedId={selectedId}
                expanded={true}
                onPick={(ch) => setSelectedId(ch.id)}
              />
            </div>
            <div className="prereq-inspector is-modal">
              <div>
                <strong>{active.title}</strong>{" "}
                <span className="prereq-inspector-badges">
                  <span
                    className={
                      activeDone
                        ? "prereq-state is-done"
                        : "prereq-state is-unread"
                    }
                  >
                    {activeDone ? "Read" : "Unread"}
                  </span>
                  <StatusBadge status={chapterStatus(active.id)} compact />
                </span>
                <p className="prereq-inspector-q">{active.question}</p>
              </div>
              <div className="prereq-inspector-actions">
                {active.id !== targetId && (
                  <button
                    type="button"
                    onClick={() => {
                      setExpanded(false);
                      onSelect(active);
                    }}
                  >
                    Focus on map
                  </button>
                )}
                <a href={"#/" + active.id} onClick={() => setExpanded(false)}>
                  Open chapter <IconArrowRight width={12} height={12} />
                </a>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

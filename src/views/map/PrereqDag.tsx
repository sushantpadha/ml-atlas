import { useEffect, useMemo, useRef, useState } from "react";
import { byId, type Chapter } from "../../core/graph";
import { readCanvasPalette, rgba } from "../shared/constellation";
import { chapterStatus } from "../../core/status";
import { IconArrowRight } from "../shared/icons";

type Props = {
  targetId: string;
  done: ReadonlySet<string>;
  onSelect: (chapter: Chapter) => void;
};

type LayoutNode = {
  chapter: Chapter;
  depth: number;
  x: number;
  y: number;
  r: number;
  lines: string[];
};

function wrapLabel(
  ctx: CanvasRenderingContext2D,
  text: string,
  maxWidth: number,
): string[] {
  const words = text.split(/\s+/);
  const lines: string[] = [];
  let line = "";
  for (const word of words) {
    const candidate = line ? `${line} ${word}` : word;
    if (ctx.measureText(candidate).width <= maxWidth || !line) {
      line = candidate;
    } else {
      lines.push(line);
      line = word;
    }
  }
  if (line) lines.push(line);
  return lines;
}

/** Build the full prerequisite DAG leading to `targetId` (including already-done chapters). */
function buildPrereqGraph(targetId: string) {
  const seen = new Set<string>();
  const nodes: Chapter[] = [];
  const visit = (id: string) => {
    if (seen.has(id) || !byId.has(id)) return;
    seen.add(id);
    const ch = byId.get(id)!;
    for (const dep of ch.needs) visit(dep);
    nodes.push(ch);
  };
  visit(targetId);

  const nodeSet = new Set(nodes.map((n) => n.id));
  const edges: [string, string][] = [];
  for (const ch of nodes) {
    for (const dep of ch.needs) {
      if (nodeSet.has(dep)) edges.push([dep, ch.id]);
    }
  }

  const depthMap = new Map<string, number>();
  const getDepth = (id: string): number => {
    if (depthMap.has(id)) return depthMap.get(id)!;
    const ch = byId.get(id)!;
    const deps = ch.needs.filter((d) => nodeSet.has(d));
    const d = deps.length === 0 ? 0 : 1 + Math.max(...deps.map(getDepth));
    depthMap.set(id, d);
    return d;
  };
  for (const ch of nodes) getDepth(ch.id);

  const maxDepth = Math.max(0, ...depthMap.values());
  const layers: Chapter[][] = Array.from({ length: maxDepth + 1 }, () => []);
  for (const ch of nodes) {
    layers[depthMap.get(ch.id) ?? 0].push(ch);
  }
  return { nodes, edges, layers, maxDepth, depthMap };
}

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
      const pal = readCanvasPalette();
      const numCols = Math.max(1, dag.maxDepth + 1);
      const wrapW = wrap.clientWidth || (expanded ? 980 : 240);
      // On desktop expanded modal, fit the whole graph inside the dialog.
      // On narrow phone widths (< 640px), allow horizontal scrolling so labels stay legible.
      const w = expanded
        ? wrapW >= 640
          ? wrapW
          : Math.max(wrapW, numCols * 150)
        : Math.max(220, wrapW);

      const padL = expanded ? 18 : 18;
      const padR = expanded ? 18 : 18;
      const colW = (w - padL - padR) / numCols;
      const labelMaxW = Math.max(76, colW - 22);
      const lineH = 15;

      // Measure wrapped full titles so zero text is truncated or clipped.
      const wrappedById = new Map<string, string[]>();
      if (expanded) {
        for (const ch of dag.nodes) {
          const isBold = ch.id === targetId || ch.id === selectedId;
          ctx.font = (isBold ? "600 " : "500 ") + '13px "IBM Plex Sans", sans-serif';
          wrappedById.set(ch.id, wrapLabel(ctx, ch.title, labelMaxW));
        }
      }

      const layerHeights = dag.layers.map((layer) => {
        if (!expanded) return layer.length * 36;
        return layer.reduce((sum, ch) => {
          const lines = wrappedById.get(ch.id) ?? [ch.title];
          return sum + Math.max(46, lines.length * lineH + 22);
        }, 0);
      });
      const maxLayerH = Math.max(200, ...layerHeights);
      const padT = 24;
      const padB = 24;
      const h = expanded
        ? Math.max(400, maxLayerH + padT + padB)
        : Math.max(220, Math.min(340, maxLayerH + padT + padB));
      const dpr = Math.min(window.devicePixelRatio || 1, 2);

      canvas.width = Math.round(w * dpr);
      canvas.height = Math.round(h * dpr);
      canvas.style.width = w + "px";
      canvas.style.height = h + "px";
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

      ctx.clearRect(0, 0, w, h);
      ctx.fillStyle = pal.paper;
      ctx.fillRect(0, 0, w, h);

      // Quiet dot grid matching welcome aesthetic
      ctx.fillStyle = rgba(pal.ink, pal.isDark ? 0.09 : 0.07);
      for (let gx = 18; gx < w; gx += 28) {
        for (let gy = 18; gy < h; gy += 28) {
          ctx.fillRect(gx, gy, 1.5, 1.5);
        }
      }

      const posMap = new Map<string, LayoutNode>();
      const layout: LayoutNode[] = [];

      dag.layers.forEach((layer, col) => {
        const x = expanded
          ? padL + col * colW + 10
          : dag.maxDepth === 0
            ? (w - padR + padL) * 0.5
            : padL + (col / dag.maxDepth) * (w - padL - padR);
        const total = layer.length;
        const innerH = h - padT - padB;
        let yCursor = padT + Math.max(0, (innerH - layerHeights[col]) * 0.5);
        layer.forEach((ch, row) => {
          const isTarget = ch.id === targetId;
          const isSel = ch.id === selectedId;
          const r = isTarget ? 7 : isSel ? 6 : expanded ? 5.5 : 4.5;
          const lines = wrappedById.get(ch.id) ?? [];
          let y: number;
          if (expanded) {
            const slotH = Math.max(46, lines.length * lineH + 22);
            y = yCursor + slotH * 0.5;
            yCursor += slotH;
          } else {
            y = padT + ((row + 0.5) / total) * innerH;
          }
          const node: LayoutNode = { chapter: ch, depth: col, x, y, r, lines };
          posMap.set(ch.id, node);
          layout.push(node);
        });
      });
      layoutRef.current = layout;

      // Curved Bezier edges: drafted/planned ALWAYS dashed/dotted regardless of read state.
      for (const [aId, bId] of dag.edges) {
        const pa = posMap.get(aId);
        const pb = posMap.get(bId);
        if (!pa || !pb) continue;
        const bothDone = done.has(aId) && done.has(bId);
        const dstStatus = chapterStatus(bId);
        const touchesSel =
          aId === selectedId ||
          bId === selectedId ||
          aId === hovered?.chapter.id ||
          bId === hovered?.chapter.id;
        const col = pal.parts[pb.chapter.part] ?? pal.ink;
        const cx = (pa.x + pb.x) * 0.5;
        ctx.save();
        ctx.beginPath();
        if (dstStatus === "planned") ctx.setLineDash([2, 3]);
        else if (dstStatus === "drafted") ctx.setLineDash([5, 3]);
        ctx.moveTo(pa.x, pa.y);
        ctx.bezierCurveTo(cx, pa.y, cx, pb.y, pb.x, pb.y);
        ctx.lineWidth = touchesSel ? 2.2 : bothDone ? 1.8 : 1.05;
        ctx.strokeStyle = rgba(col, touchesSel ? 0.92 : bothDone ? 0.72 : 0.36);
        ctx.stroke();
        ctx.restore();
      }

      // Nodes: fill = read state (solid filled = done, hollow = unread).
      // Border = editorial status (dashed = drafted, dotted = planned, solid = reviewed/done).
      for (const n of layout) {
        const col = pal.parts[n.chapter.part] ?? pal.ink;
        const isDone = done.has(n.chapter.id);
        const status = chapterStatus(n.chapter.id);
        const isWip = status === "drafted" || status === "planned";
        const isTarget = n.chapter.id === targetId;
        const isSel = n.chapter.id === selectedId;
        const isHov = n.chapter.id === hovered?.chapter.id;

        if (isTarget || isSel || isHov) {
          ctx.beginPath();
          ctx.arc(n.x, n.y, n.r + 5, 0, Math.PI * 2);
          ctx.fillStyle = rgba(col, isTarget ? 0.2 : 0.14);
          ctx.fill();
        }

        ctx.save();
        ctx.beginPath();
        ctx.arc(n.x, n.y, n.r, 0, Math.PI * 2);
        ctx.fillStyle = isDone ? col : pal.paper;
        ctx.fill();
        if (isWip) {
          ctx.setLineDash(status === "planned" ? [1.8, 1.8] : [3, 2]);
          ctx.lineWidth = isTarget ? 2.2 : 1.65;
          ctx.strokeStyle = isDone ? pal.ink : col;
          ctx.stroke();
        } else if (!isDone) {
          ctx.lineWidth = isTarget ? 2.2 : 1.65;
          ctx.strokeStyle = col;
          ctx.stroke();
        }
        ctx.restore();

        if (isSel || isHov) {
          ctx.beginPath();
          ctx.arc(n.x, n.y, n.r + 2.8, 0, Math.PI * 2);
          ctx.lineWidth = 1.25;
          ctx.strokeStyle = pal.ink;
          ctx.stroke();
        }

        if (expanded) {
          ctx.save();
          ctx.font =
            (isTarget || isSel ? "600 " : "500 ") +
            '13px "IBM Plex Sans", sans-serif';
          ctx.textAlign = "left";
          ctx.lineWidth = 4;
          ctx.lineJoin = "round";
          ctx.strokeStyle = pal.paper;
          const totalH = (n.lines.length - 1) * lineH;
          const startY = n.y - totalH * 0.5 + 4.5;
          n.lines.forEach((line, li) => {
            const ly = startY + li * lineH;
            ctx.strokeText(line, n.x + n.r + 6, ly);
            ctx.fillStyle = isDone || isTarget || isSel ? pal.ink : pal.muted;
            ctx.fillText(line, n.x + n.r + 6, ly);
          });
          ctx.restore();
        }
      }
    };

    render();
    const ro = new ResizeObserver(render);
    ro.observe(wrap);
    const mo = new MutationObserver(render);
    mo.observe(document.documentElement, {
      attributes: true,
      attributeFilter: ["data-theme"],
    });
    return () => {
      ro.disconnect();
      mo.disconnect();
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
      className={expanded ? "prereq-canvas-wrap is-expanded" : "prereq-canvas-wrap"}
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
            left: Math.min(Math.max(8, hovered.x - 40), (wrapRef.current?.clientWidth ?? 240) - 160),
            top: Math.max(6, hovered.y - 34),
          }}
        >
          {hovered.chapter.title} ({done.has(hovered.chapter.id) ? "done" : "unread"})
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
        if (e.shiftKey && (active === first || !modalRef.current.contains(active))) {
          e.preventDefault();
          last.focus();
        } else if (!e.shiftKey && (active === last || !modalRef.current.contains(active))) {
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
          {doneCount} / {dag.nodes.length} done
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
        <span><i className="prereq-dot is-done" />Done</span>
        <span><i className="prereq-dot is-unread" />Unread</span>
        <span><i className="prereq-dot is-target" />Target</span>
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
        <span className={activeDone ? "prereq-state is-done" : "prereq-state is-unread"}>
          {activeDone ? "Done" : "Unread"}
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
                  {doneCount} of {dag.nodes.length} done. Filled = read; hollow
                  = unread. Dashed = drafted or planned.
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
                <span className={activeDone ? "prereq-state is-done" : "prereq-state is-unread"}>
                  {activeDone ? "Done" : "Unread"}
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

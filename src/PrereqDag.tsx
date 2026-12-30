import { useEffect, useMemo, useRef, useState } from "react";
import { byId, type Chapter } from "./graph";
import { readCanvasPalette, rgba } from "./graphCanvas";
import { IconArrowRight } from "./icons";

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
};

function shortTitle(title: string, max = 20): string {
  if (title.length <= max) return title;
  return title.slice(0, max - 1).trimEnd() + "…";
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
      const maxLayerSize = Math.max(1, ...dag.layers.map((l) => l.length));
      const baseW = wrap.clientWidth || (expanded ? 860 : 240);
      const w = expanded
        ? Math.max(baseW, (dag.maxDepth + 1) * 195 + 60)
        : Math.max(220, baseW);
      const h = expanded
        ? Math.max(420, Math.min(720, maxLayerSize * 54 + 80))
        : Math.max(220, Math.min(340, maxLayerSize * 34 + 52));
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

      const padL = expanded ? 28 : 18;
      const padR = expanded ? 190 : 18;
      const padT = 28;
      const padB = 28;
      const colSpan = Math.max(1, dag.maxDepth);

      const posMap = new Map<string, LayoutNode>();
      const layout: LayoutNode[] = [];

      dag.layers.forEach((layer, col) => {
        const x =
          dag.maxDepth === 0
            ? (w - padR + padL) * 0.5
            : padL + (col / colSpan) * (w - padL - padR);
        layer.forEach((ch, row) => {
          const y = padT + ((row + 0.5) / layer.length) * (h - padT - padB);
          const isTarget = ch.id === targetId;
          const isSel = ch.id === selectedId;
          const r = isTarget ? 7 : isSel ? 6 : expanded ? 5.5 : 4.5;
          const node: LayoutNode = { chapter: ch, depth: col, x, y, r };
          posMap.set(ch.id, node);
          layout.push(node);
        });
      });
      layoutRef.current = layout;

      // Curved Bezier edges (solid if both done, dashed otherwise)
      for (const [aId, bId] of dag.edges) {
        const pa = posMap.get(aId);
        const pb = posMap.get(bId);
        if (!pa || !pb) continue;
        const bothDone = done.has(aId) && done.has(bId);
        const touchesSel = aId === selectedId || bId === selectedId || aId === hovered?.chapter.id || bId === hovered?.chapter.id;
        const col = pal.parts[pb.chapter.part] ?? pal.ink;
        const cx = (pa.x + pb.x) * 0.5;
        ctx.save();
        ctx.beginPath();
        if (!bothDone && !touchesSel) ctx.setLineDash([4, 3]);
        ctx.moveTo(pa.x, pa.y);
        ctx.bezierCurveTo(cx, pa.y, cx, pb.y, pb.x, pb.y);
        ctx.lineWidth = touchesSel ? 2.1 : bothDone ? 1.5 : 1.1;
        ctx.strokeStyle = rgba(col, touchesSel ? 0.92 : bothDone ? 0.62 : 0.42);
        ctx.stroke();
        ctx.restore();
      }

      // Nodes: solid filled = done, hollow dashed = unread, halo = target
      for (const n of layout) {
        const col = pal.parts[n.chapter.part] ?? pal.ink;
        const isDone = done.has(n.chapter.id);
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
        if (isDone) {
          ctx.fillStyle = col;
          ctx.fill();
        } else {
          ctx.fillStyle = pal.paper;
          ctx.fill();
          ctx.setLineDash(isTarget ? [] : [2.4, 1.8]);
          ctx.lineWidth = isTarget ? 2.2 : 1.6;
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

        // Expanded view labels every node clearly.
        if (expanded) {
          ctx.save();
          ctx.font =
            (isTarget || isSel ? "600 " : "500 ") +
            '13px "IBM Plex Sans", sans-serif';
          ctx.textAlign = "left";
          ctx.lineWidth = 4;
          ctx.lineJoin = "round";
          ctx.strokeStyle = pal.paper;
          const lbl = shortTitle(n.chapter.title);
          ctx.strokeText(lbl, n.x + n.r + 6, n.y + 4.5);
          ctx.fillStyle = isDone || isTarget || isSel ? pal.ink : pal.muted;
          ctx.fillText(lbl, n.x + n.r + 6, n.y + 4.5);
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
      {/* Native title attribute updates dynamically on hover; crisp floating tooltip shows on hover/focus in compact mode */}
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

  useEffect(() => {
    setSelectedId(targetId);
  }, [targetId]);

  useEffect(() => {
    if (!expanded) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === "Escape") {
        e.preventDefault();
        setExpanded(false);
      }
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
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
          <div className="prereq-modal">
            <div className="prereq-modal-head">
              <div>
                <h3>How do I get there? — {byId.get(targetId)?.title}</h3>
                <p>
                  {doneCount} of {dag.nodes.length} chapters done. Solid nodes
                  are done; dashed nodes are unread.
                </p>
              </div>
              <button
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

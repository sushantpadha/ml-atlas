import { useEffect, useMemo, useRef, useState } from "react";
import {
  parts,
  relationLabels,
  type Chapter,
} from "../../core/graph";
import { book } from "../../core/book";
import {
  buildConstellation,
  CLUSTER_CENTERS_COMPACT,
  computeAttentionWeights,
  drawClusterLabels,
  drawCurvedEdge,
  drawHaloAndNode,
  drawVectorFieldTicks,
  readCanvasPalette,
  rgba,
} from "../shared/constellation";
import { IconMinus, IconPlus } from "../shared/icons";

type Props = {
  selectedId: string;
  onSelect: (chapter: Chapter) => void;
  done: ReadonlySet<string>;
};

type GroupKind = "needs" | "related";

const GROUP_META: ReadonlyArray<{ id: GroupKind; label: string; dash: string }> = [
  { id: "needs", label: "Needs", dash: "solid" },
  { id: "related", label: "Related", dash: "dashed" },
];

const graphData = buildConstellation();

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
  const dragRef = useRef<{
    sx: number;
    sy: number;
    px: number;
    py: number;
    moved: boolean;
  } | null>(null);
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
      const next = Math.max(0.65, Math.min(3.5, Number((s * factor).toFixed(2))));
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

    const motionQuery = window.matchMedia("(prefers-reduced-motion: reduce)");
    let reducedMotion = motionQuery.matches;
    let palette = readCanvasPalette();

    const { nodes, edges, incident } = graphData;
    const scores = new Float64Array(nodes.length);
    const topIndices = new Int32Array(10);

    let width = 760;
    let height = 520;
    let dpr = 1;
    let pointerInside = false;
    let qx = 0;
    let qy = 0;
    let tqx = 0;
    let tqy = 0;
    let lastPreviewUpdate = 0;
    let lastPreviewId = "";

    const worldToScreen = (wx: number, wy: number): [number, number] => {
      const padX = width < 520 ? 18 : 34;
      const padY = width < 520 ? 22 : 34;
      const bx = padX + wx * (width - padX * 2);
      const by = padY + wy * (height - padY * 2);
      const { scale: s, panX, panY } = viewRef.current;
      return [
        (bx - width * 0.5) * s + width * 0.5 + panX,
        (by - height * 0.5) * s + height * 0.5 + panY,
      ];
    };

    const edgeVisible = (kind: string) =>
      activeGroupsRef.current.has(kind === "needs" ? "needs" : "related");

    const applySize = () => {
      const rect = stage.getBoundingClientRect();
      width = Math.max(260, Math.round(rect.width));
      height = width < 520 ? 340 : Math.max(460, Math.min(680, Math.round(window.innerHeight * 0.72)));
      dpr = Math.min(window.devicePixelRatio || 1, 2);
      canvas.width = Math.round(width * dpr);
      canvas.height = Math.round(height * dpr);
      canvas.style.height = height + "px";
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      const anchor = nodes[leadIdxRef.current] ?? nodes[0];
      const [ax, ay] = worldToScreen(anchor.wx, anchor.wy);
      if (!pointerInside) {
        qx = tqx = ax;
        qy = tqy = ay;
      }
    };

    applySize();

    const draw = (now: number) => {
      const t = now * 0.001;
      for (let i = 0; i < nodes.length; i++) {
        const n = nodes[i];
        const [sx, sy] = worldToScreen(n.wx, n.wy);
        n.x = sx;
        n.y = sy;
      }

      if (!pointerInside) {
        const anchor = nodes[hoverIdxRef.current >= 0 ? hoverIdxRef.current : leadIdxRef.current] ?? nodes[0];
        tqx = anchor.x;
        tqy = anchor.y;
      }
      const ease = reducedMotion ? 1 : pointerInside ? 0.24 : 0.1;
      qx += (tqx - qx) * ease;
      qy += (tqy - qy) * ease;

      const tau = Math.max(70, Math.min(140, Math.min(width, height) * 0.22));
      const topCount = computeAttentionWeights(nodes, qx, qy, tau, scores, topIndices, 8);
      const leadIdx =
        hoverIdxRef.current >= 0
          ? hoverIdxRef.current
          : pointerInside && topCount > 0
            ? topIndices[0]
            : leadIdxRef.current;

      if (
        !cardHoveredRef.current &&
        leadIdx !== leadIdxRef.current &&
        pointerInside &&
        now - lastPreviewUpdate > 90
      ) {
        lastPreviewUpdate = now;
        const nextId = nodes[leadIdx].chapter.id;
        if (nextId !== lastPreviewId) {
          lastPreviewId = nextId;
          leadIdxRef.current = leadIdx;
          setPreviewIdx(leadIdx);
        }
      }

      ctx.clearRect(0, 0, width, height);
      ctx.fillStyle = palette.paper;
      ctx.fillRect(0, 0, width, height);

      drawVectorFieldTicks(ctx, width, height, qx, qy, palette, {
        mode: "attention",
        t,
        step: width < 520 ? 44 : 50,
        maxRadius: 190,
      });

      // Quiet baseline edges grouped by solid / drafted / planned / related so status never relies on colour alone.
      const buckets: Array<{ dash: number[]; color: string; lines: number[] }> = [
        { dash: [], color: rgba(palette.line, palette.isDark ? 0.36 : 0.44), lines: [] },
        { dash: [5, 3], color: rgba(palette.line, palette.isDark ? 0.42 : 0.5), lines: [] },
        { dash: [2, 3], color: rgba(palette.line, palette.isDark ? 0.42 : 0.5), lines: [] },
      ];
      for (let i = 0; i < edges.length; i++) {
        const e = edges[i];
        if (!edgeVisible(e.relation.kind)) continue;
        if (!e.samePart && e.relation.kind === "needs") continue;
        if (e.a === leadIdx || e.b === leadIdx) continue;
        const na = nodes[e.a];
        const nb = nodes[e.b];
        const bucketIdx =
          e.relation.kind !== "needs"
            ? 1
            : nb.status === "planned"
              ? 2
              : nb.status === "drafted"
                ? 1
                : 0;
        buckets[bucketIdx].lines.push(na.x, na.y, nb.x, nb.y);
      }
      ctx.lineWidth = 0.85;
      for (const bucket of buckets) {
        if (!bucket.lines.length) continue;
        ctx.save();
        ctx.setLineDash(bucket.dash);
        ctx.beginPath();
        for (let i = 0; i < bucket.lines.length; i += 4) {
          ctx.moveTo(bucket.lines[i], bucket.lines[i + 1]);
          ctx.lineTo(bucket.lines[i + 2], bucket.lines[i + 3]);
        }
        ctx.strokeStyle = bucket.color;
        ctx.stroke();
        ctx.restore();
      }

      // Highlighted curved edges touching the active node
      const inc = incident[leadIdx] ?? [];
      const leadColor = palette.parts[nodes[leadIdx]?.part ?? 0] ?? palette.ink;
      for (let i = 0; i < inc.length; i++) {
        const { edge: e } = inc[i];
        if (!edgeVisible(e.relation.kind)) continue;
        const na = nodes[e.a];
        const nb = nodes[e.b];
        const bend = (i % 2 === 0 ? 1 : -1) * 0.14;
        const isNeeds = e.relation.kind === "needs";
        const dash = isNeeds
          ? nodes[e.b].status === "planned"
            ? [2, 3]
            : nodes[e.b].status === "drafted"
              ? [5, 3]
              : undefined
          : [4, 3];
        drawCurvedEdge(
          ctx,
          na.x,
          na.y,
          nb.x,
          nb.y,
          bend,
          rgba(leadColor, palette.isDark ? 0.7 : 0.62),
          isNeeds ? 1.5 : 1.85,
          dash,
        );
      }

      // Curved Bezier attention beams toward top-attended nodes
      const beamCount = Math.min(6, topCount);
      for (let k = beamCount - 1; k >= 0; k--) {
        const n = nodes[topIndices[k]];
        if (n.weight < 0.04 || n.index === leadIdx) continue;
        const bend = (k % 2 === 0 ? 1 : -1) * 0.16;
        drawCurvedEdge(
          ctx,
          qx,
          qy,
          n.x,
          n.y,
          bend,
          rgba(palette.parts[n.part], Math.min(0.45, 0.1 + n.weight * 0.9)),
          0.8 + n.weight * 2.6,
        );
      }

      // Nodes (with dashed rings for drafted/planned WIP status)
      const doneSet = doneRef.current;
      for (let i = 0; i < nodes.length; i++) {
        const n = nodes[i];
        const isLead = i === leadIdx;
        const isHovered = i === hoverIdxRef.current;
        const col = palette.parts[n.part] ?? palette.ink;
        const r = n.radius + n.weight * 3.1 + (isHovered ? 1.8 : 0);
        drawHaloAndNode(ctx, n.x, n.y, r, col, palette, {
          weight: n.weight,
          isLead,
          isHovered,
          isDone: doneSet.has(n.chapter.id),
          status: n.status,
          alpha: 0.72,
        });
      }

      // Quiet cluster labels
      if (width >= 520) {
        const screenCenters = CLUSTER_CENTERS_COMPACT.map(([wx, wy]) =>
          worldToScreen(wx, wy),
        );
        drawClusterLabels(ctx, screenCenters, parts, palette, {
          minY: 20,
          maxY: height - 12,
          offsetFn: (p) => (p === 0 || p === 1 || p === 2 ? -54 * viewRef.current.scale : 56 * viewRef.current.scale),
        });
      }
    };

    let rafId = 0;
    const renderOnce = () => draw(performance.now());
    drawRef.current = renderOnce;

    const loop = (now: number) => {
      draw(now);
      if (pointerInside && !reducedMotion) {
        rafId = requestAnimationFrame(loop);
      } else {
        rafId = 0;
      }
    };

    const ensureLoop = () => {
      if (!reducedMotion && rafId === 0) rafId = requestAnimationFrame(loop);
    };

    renderOnce();

    const ro = new ResizeObserver(() => {
      applySize();
      renderOnce();
    });
    ro.observe(stage);

    const mo = new MutationObserver(() => {
      palette = readCanvasPalette();
      renderOnce();
    });
    mo.observe(document.documentElement, {
      attributes: true,
      attributeFilter: ["data-theme"],
    });

    const onMotion = (e: MediaQueryListEvent) => {
      reducedMotion = e.matches;
      if (reducedMotion && rafId) {
        cancelAnimationFrame(rafId);
        rafId = 0;
      }
      renderOnce();
    };
    motionQuery.addEventListener("change", onMotion);

    const hitTest = (cx: number, cy: number): number => {
      let best = -1;
      let bestD2 = 22 * 22;
      for (let i = 0; i < nodes.length; i++) {
        const dx = nodes[i].x - cx;
        const dy = nodes[i].y - cy;
        const d2 = dx * dx + dy * dy;
        if (d2 < bestD2) {
          bestD2 = d2;
          best = i;
        }
      }
      return best;
    };

    const onPointerDown = (e: PointerEvent) => {
      if (e.button !== 0) return;
      canvas.setPointerCapture(e.pointerId);
      dragRef.current = {
        sx: e.clientX,
        sy: e.clientY,
        px: viewRef.current.panX,
        py: viewRef.current.panY,
        moved: false,
      };
    };

    const onPointerMove = (e: PointerEvent) => {
      const rect = canvas.getBoundingClientRect();
      const cx = e.clientX - rect.left;
      const cy = e.clientY - rect.top;
      if (dragRef.current) {
        const dx = e.clientX - dragRef.current.sx;
        const dy = e.clientY - dragRef.current.sy;
        if (Math.hypot(dx, dy) > 4) dragRef.current.moved = true;
        if (dragRef.current.moved) {
          viewRef.current.panX = dragRef.current.px + dx;
          viewRef.current.panY = dragRef.current.py + dy;
          renderOnce();
          return;
        }
      }
      pointerInside = true;
      tqx = cx;
      tqy = cy;
      const hit = hitTest(cx, cy);
      hoverIdxRef.current = hit;
      canvas.style.cursor = dragRef.current?.moved
        ? "grabbing"
        : hit >= 0
          ? "pointer"
          : "grab";
      if (hit >= 0 && hit !== leadIdxRef.current) {
        leadIdxRef.current = hit;
        setPreviewIdx(hit);
      }
      if (reducedMotion) renderOnce();
      else ensureLoop();
    };

    const onPointerUp = (e: PointerEvent) => {
      const drag = dragRef.current;
      dragRef.current = null;
      if (!drag || drag.moved) {
        canvas.style.cursor = "grab";
        return;
      }
      const rect = canvas.getBoundingClientRect();
      const hit = hitTest(e.clientX - rect.left, e.clientY - rect.top);
      if (hit < 0) return;
      const node = nodes[hit];
      if (e.pointerType === "touch") {
        // First tap previews; second tap opens the chapter.
        if (touchArmedIdx === hit) {
          location.hash = "/" + node.chapter.id;
        } else {
          leadIdxRef.current = hit;
          setPreviewIdx(hit);
          setTouchArmedIdx(hit);
          onSelect(node.chapter);
          renderOnce();
        }
      } else {
        location.hash = "/" + node.chapter.id;
      }
    };

    const onPointerLeave = () => {
      pointerInside = false;
      hoverIdxRef.current = -1;
      dragRef.current = null;
      canvas.style.cursor = "grab";
      renderOnce();
    };

    const onWheel = (e: WheelEvent) => {
      if (e.ctrlKey || e.metaKey || Math.abs(e.deltaY) > 0) {
        e.preventDefault();
        e.stopPropagation();
        zoomBy(Math.exp(-e.deltaY * 0.002));
      }
    };

    canvas.addEventListener("pointerdown", onPointerDown);
    canvas.addEventListener("pointermove", onPointerMove);
    canvas.addEventListener("pointerup", onPointerUp);
    canvas.addEventListener("pointerleave", onPointerLeave);
    canvas.addEventListener("wheel", onWheel, { passive: false });

    return () => {
      if (rafId) cancelAnimationFrame(rafId);
      drawRef.current = null;
      ro.disconnect();
      mo.disconnect();
      motionQuery.removeEventListener("change", onMotion);
      canvas.removeEventListener("pointerdown", onPointerDown);
      canvas.removeEventListener("pointermove", onPointerMove);
      canvas.removeEventListener("pointerup", onPointerUp);
      canvas.removeEventListener("pointerleave", onPointerLeave);
      canvas.removeEventListener("wheel", onWheel);
    };
  }, [touchArmedIdx]);

  const previewNode = graphData.nodes[previewIdx] ?? graphData.nodes[0];
  const visibleInc = useMemo(() => {
    const list = (graphData.incident[previewNode.index] ?? []).filter((item) =>
      activeGroups.has(item.edge.relation.kind === "needs" ? "needs" : "related"),
    );
    list.sort((a, b) => {
      const score = (x: typeof a) =>
        (x.edge.relation.source ? 4 : 0) + (x.edge.relation.kind !== "needs" ? 2 : 0);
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
        <div className="mega-filters" role="group" aria-label="Filter relation kinds">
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
                <span className={"mega-chip-swatch is-" + g.dash} aria-hidden="true" />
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

import { useEffect, useMemo, useRef, useState } from "react";
import {
  byId,
  graph,
  parts,
  relationKinds,
  relationLabels,
  relations,
  type Chapter,
  type Relation,
  type RelationKind,
} from "./graph";
import sources from "./sources.json";
import { StatusBadge, StatusDot, chapterStatus, written } from "./shared";
import {
  IconArrowLeft,
  IconArrowRight,
  IconMinus,
  IconPlus,
} from "./icons";

type Props = {
  selectedId: string;
  onSelect: (chapter: Chapter) => void;
  onOpenPart: (part: number) => void;
  done: ReadonlySet<string>;
};

const partVar = (i: number) => `var(--part-${i})`;

const WORLD_W = 1900;
const WORLD_H = 1260;

// Deterministic archipelago centers for all 9 subgraphs (spread generously).
const PART_ANCHORS: [number, number][] = [
  [330, 310],   // 0 Mathematics
  [790, 220],   // 1 Classical ML
  [1290, 250],  // 2 Deep networks
  [1580, 590],  // 3 Attention & transformers
  [1040, 620],  // 4 Contrastive learning
  [520, 740],   // 5 Model compression
  [1480, 990],  // 6 GPUs & memory
  [970, 1020],  // 7 Scale & frontier models
  [310, 1010],  // 8 TinyCLIP
];

type Pos = { x: number; y: number };

// Fast deterministic force-directed relaxation computed once at module load.
// Intra-part `parent → child` edges stay tight so each part forms a crisp branching subgraph;
// cross-part edges gently orient neighboring subgraphs without collapsing them.
const { worldPos, partCentroids, nodeDegree } = (() => {
  const n = graph.length;
  const idxOf = new Map<string, number>();
  graph.forEach((c, i) => idxOf.set(c.id, i));

  // Count degree so hub nodes render larger and keep labels visible at wider zoom.
  const deg = new Map<string, number>();
  for (const c of graph) deg.set(c.id, c.parent ? 1 : 0);
  for (const r of relations) {
    deg.set(r.from, (deg.get(r.from) ?? 0) + 1);
    deg.set(r.to, (deg.get(r.to) ?? 0) + 1);
  }

  // Deterministic pseudo-random seed (golden-angle spiral per part).
  const countInPart = new Array<number>(parts.length).fill(0);
  const xs = new Float64Array(n);
  const ys = new Float64Array(n);
  const vx = new Float64Array(n);
  const vy = new Float64Array(n);

  graph.forEach((c, i) => {
    const k = countInPart[c.part]++;
    const [ax, ay] = PART_ANCHORS[c.part];
    const angle = k * 2.399963229728653; // golden angle
    const radius = 26 + Math.sqrt(k) * 28;
    xs[i] = ax + Math.cos(angle) * radius;
    ys[i] = ay + Math.sin(angle) * radius;
  });

  // Build spring lists.
  const treeEdges: [number, number][] = [];
  for (const c of graph) {
    if (!c.parent) continue;
    const a = idxOf.get(c.parent);
    const b = idxOf.get(c.id);
    if (a !== undefined && b !== undefined) treeEdges.push([a, b]);
  }
  const crossEdges: [number, number][] = [];
  for (const r of relations) {
    const a = idxOf.get(r.from);
    const b = idxOf.get(r.to);
    if (a !== undefined && b !== undefined && a !== b) {
      if (graph[a].part !== graph[b].part) crossEdges.push([a, b]);
    }
  }

  const ITERS = 140;
  for (let iter = 0; iter < ITERS; iter++) {
    const cooling = 1 - iter / ITERS;
    vx.fill(0);
    vy.fill(0);

    // Pairwise repulsion (stronger inside the same part to open crisp branches).
    for (let i = 0; i < n; i++) {
      const pi = graph[i].part;
      for (let j = i + 1; j < n; j++) {
        let dx = xs[i] - xs[j];
        let dy = ys[i] - ys[j];
        let d2 = dx * dx + dy * dy;
        if (d2 < 1) {
          dx = (i % 2 === 0 ? 1 : -1) * 0.5;
          dy = (j % 2 === 0 ? 1 : -1) * 0.5;
          d2 = 0.5;
        }
        const same = pi === graph[j].part;
        const maxD = same ? 220 : 140;
        if (d2 > maxD * maxD) continue;
        const d = Math.sqrt(d2);
        const f = (same ? 2600 : 1800) / (d2 + 120);
        const fx = (dx / d) * f;
        const fy = (dy / d) * f;
        vx[i] += fx;
        vy[i] += fy;
        vx[j] -= fx;
        vy[j] -= fy;
      }
    }

    // Tight intra-part tree springs.
    for (const [a, b] of treeEdges) {
      const dx = xs[b] - xs[a];
      const dy = ys[b] - ys[a];
      const d = Math.hypot(dx, dy) || 1;
      const target = 56;
      const f = (d - target) * 0.085;
      const fx = (dx / d) * f;
      const fy = (dy / d) * f;
      vx[a] += fx;
      vy[a] += fy;
      vx[b] -= fx;
      vy[b] -= fy;
    }

    // Very gentle cross-part relation pull (keeps subgraphs legible, not tangled).
    for (const [a, b] of crossEdges) {
      const dx = xs[b] - xs[a];
      const dy = ys[b] - ys[a];
      const d = Math.hypot(dx, dy) || 1;
      if (d < 220) continue;
      const f = (d - 220) * 0.00075;
      const fx = (dx / d) * f;
      const fy = (dy / d) * f;
      vx[a] += fx;
      vy[a] += fy;
      vx[b] -= fx;
      vy[b] -= fy;
    }

    // Gentle gravity toward each part's archipelago center.
    for (let i = 0; i < n; i++) {
      const [ax, ay] = PART_ANCHORS[graph[i].part];
      vx[i] += (ax - xs[i]) * 0.022;
      vy[i] += (ay - ys[i]) * 0.022;
    }

    // Integrate with clamping inside world bounds.
    const stepMax = 28 * cooling + 2;
    for (let i = 0; i < n; i++) {
      const mag = Math.hypot(vx[i], vy[i]);
      const scale = mag > stepMax ? stepMax / mag : 1;
      xs[i] = Math.max(70, Math.min(WORLD_W - 70, xs[i] + vx[i] * scale));
      ys[i] = Math.max(70, Math.min(WORLD_H - 70, ys[i] + vy[i] * scale));
    }
  }

  const pos = new Map<string, Pos>();
  const sums = parts.map(() => ({ x: 0, y: 0, n: 0 }));
  graph.forEach((c, i) => {
    pos.set(c.id, { x: xs[i], y: ys[i] });
    sums[c.part].x += xs[i];
    sums[c.part].y += ys[i];
    sums[c.part].n += 1;
  });

  const centroids = sums.map((s) => ({
    x: s.x / Math.max(1, s.n),
    y: s.y / Math.max(1, s.n),
  }));

  return { worldPos: pos, partCentroids: centroids, nodeDegree: deg };
})();

function curve(ax: number, ay: number, bx: number, by: number, bend = 0.14) {
  const dx = bx - ax;
  const dy = by - ay;
  const mx = (ax + bx) / 2;
  const my = (ay + by) / 2;
  const nx = -dy * bend;
  const ny = dx * bend;
  return `M${ax.toFixed(1)} ${ay.toFixed(1)} Q${(mx + nx).toFixed(1)} ${(my + ny).toFixed(1)} ${bx.toFixed(1)} ${by.toFixed(1)}`;
}

export function MegaMap({ selectedId, onSelect, onOpenPart, done }: Props) {
  const [activeKinds, setActiveKinds] = useState<Set<RelationKind>>(
    () => new Set(relationKinds),
  );
  const [focusChapter, setFocusChapter] = useState<string>(selectedId);
  useEffect(() => {
    setFocusChapter(selectedId);
  }, [selectedId]);
  const [hoverChapter, setHoverChapter] = useState<string>("");
  const [selectedRel, setSelectedRel] = useState<Relation | null>(null);
  const [expandedPhone, setExpandedPhone] = useState<string | null>(selectedId);
  const [scale, setScale] = useState(1);
  const [pan, setPan] = useState({ x: 0, y: 0 });
  const wrapRef = useRef<HTMLDivElement>(null);
  const dragRef = useRef<{
    sx: number;
    sy: number;
    px: number;
    py: number;
    moved: boolean;
  } | null>(null);

  const kindCounts = useMemo(() => {
    const counts = new Map<RelationKind, number>();
    for (const k of relationKinds) counts.set(k, 0);
    for (const r of relations) counts.set(r.kind, (counts.get(r.kind) ?? 0) + 1);
    return counts;
  }, []);

  const filtered = useMemo(
    () => relations.filter((r) => activeKinds.has(r.kind)),
    [activeKinds],
  );

  const chaptersByPart = useMemo(
    () => parts.map((_, i) => graph.filter((n) => n.part === i)),
    [],
  );

  const activeId = hoverChapter || focusChapter || selectedId;
  const activeNode = byId.get(activeId) ?? graph[0];
  const focusedChapter = byId.get(focusChapter) ?? byId.get(selectedId) ?? graph[0];

  const neighborIds = useMemo(() => {
    const s = new Set<string>([activeNode.id]);
    for (const r of filtered) {
      if (r.from === activeNode.id) s.add(r.to);
      if (r.to === activeNode.id) s.add(r.from);
    }
    return s;
  }, [filtered, activeNode.id]);

  const focusedRelations = useMemo(
    () =>
      filtered.filter(
        (r) => r.from === focusedChapter.id || r.to === focusedChapter.id,
      ),
    [filtered, focusedChapter.id],
  );

  function toggleKind(kind: RelationKind) {
    setActiveKinds((prev) => {
      const next = new Set(prev);
      if (next.has(kind) && next.size > 1) next.delete(kind);
      else if (next.has(kind)) return prev;
      else next.add(kind);
      return next;
    });
  }

  function pickChapter(ch: Chapter) {
    setFocusChapter(ch.id);
    setSelectedRel(null);
    onSelect(ch);
  }

  function zoomBy(factor: number) {
    setScale((s) => Math.max(0.55, Math.min(3.2, Number((s * factor).toFixed(3)))));
  }

  // Native non-passive wheel & Safari gesture listeners prevent browser page zoom.
  useEffect(() => {
    const el = wrapRef.current;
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

  function resetView() {
    setScale(1);
    setPan({ x: 0, y: 0 });
  }

  const relKey = (r: Relation, i: number) => `${r.from}-${r.kind}-${r.to}-${i}`;

  return (
    <section
      className="mega-map"
      aria-label="Mega map of all nine parts"
      onKeyDown={(e) => {
        if (e.key === "Escape") {
          setSelectedRel(null);
          setHoverChapter("");
        } else if (e.key === "+" || e.key === "=") {
          zoomBy(1.2);
        } else if (e.key === "-") {
          zoomBy(1 / 1.2);
        }
      }}
    >
      <div className="mega-toolbar">
        <div className="mega-filters" role="group" aria-label="Filter relation kinds">
          {relationKinds.map((kind) => {
            const on = activeKinds.has(kind);
            return (
              <button
                key={kind}
                type="button"
                className={on ? `mega-chip is-on kind-${kind}` : `mega-chip kind-${kind}`}
                aria-pressed={on}
                onClick={() => toggleKind(kind)}
              >
                <span className="mega-chip-label">{relationLabels[kind]}</span>
                <span className="mega-chip-count">{kindCounts.get(kind) ?? 0}</span>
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
          <input
            type="range"
            className="map-zoom-slider"
            min="0.55"
            max="3.2"
            step="0.05"
            value={scale}
            aria-label="Mega map zoom level"
            onChange={(e) => setScale(Number(e.target.value))}
          />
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

      <div className="mega-legend" aria-label="Part colors">
        {parts.map((title, i) => (
          <button
            key={title}
            type="button"
            className="mega-part-key"
            onClick={() => onOpenPart(i)}
            title={`Open part 0${i} map`}
          >
            <span
              className="mega-swatch"
              style={{ background: partVar(i) }}
              aria-hidden="true"
            />
            <span>
              0{i} {title}
            </span>
          </button>
        ))}
      </div>

      {/* Organic node-and-subgraph network canvas (desktop) */}
      <div
        ref={wrapRef}
        className="mega-canvas-wrap"
        onPointerDown={(e) => {
          if ((e.target as Element).closest(".mega-node, .mega-edge, button")) return;
          e.currentTarget.setPointerCapture(e.pointerId);
          dragRef.current = {
            sx: e.clientX,
            sy: e.clientY,
            px: pan.x,
            py: pan.y,
            moved: false,
          };
        }}
        onPointerMove={(e) => {
          if (!dragRef.current) return;
          const dx = e.clientX - dragRef.current.sx;
          const dy = e.clientY - dragRef.current.sy;
          if (Math.abs(dx) > 3 || Math.abs(dy) > 3) dragRef.current.moved = true;
          setPan({ x: dragRef.current.px + dx, y: dragRef.current.py + dy });
        }}
        onLostPointerCapture={() => {
          dragRef.current = null;
        }}
      >
        <svg
          className="mega-svg mega-network"
          viewBox={`0 0 ${WORLD_W} ${WORLD_H}`}
          role="img"
          aria-label={`Organic network map of all nine parts and ${filtered.length} relations`}
        >
          <g
            transform={`translate(${WORLD_W / 2 + pan.x} ${WORLD_H / 2 + pan.y}) scale(${scale}) translate(${-WORLD_W / 2} ${-WORLD_H / 2})`}
          >
            {/* Subtle halo behind each subgraph cluster (no rectangles, no borders) */}
            {parts.map((title, i) => {
              const c = partCentroids[i];
              return (
                <circle
                  key={"halo-" + title}
                  cx={c.x}
                  cy={c.y}
                  r={chaptersByPart[i].length > 26 ? 215 : 155}
                  className="mega-halo"
                  style={{ fill: partVar(i) }}
                  aria-hidden="true"
                />
              );
            })}

            {/* Intra-part branching tree edges */}
            {graph.map((ch) => {
              if (!ch.parent) return null;
              const a = worldPos.get(ch.parent);
              const b = worldPos.get(ch.id);
              if (!a || !b) return null;
              const isFocus = ch.id === activeNode.id || ch.parent === activeNode.id;
              return (
                <path
                  key={"tree-" + ch.id}
                  d={curve(a.x, a.y, b.x, b.y, 0.08)}
                  className={isFocus ? "mega-tree-edge is-focus" : "mega-tree-edge"}
                  style={{ stroke: partVar(ch.part) }}
                  aria-hidden="true"
                />
              );
            })}

            {/* Direct node-to-node relation edges (cross-part & typed links drawn without hover) */}
            {filtered.map((r, i) => {
              const pa = worldPos.get(r.from);
              const pb = worldPos.get(r.to);
              if (!pa || !pb) return null;
              const chA = byId.get(r.from)!;
              const chB = byId.get(r.to)!;
              const samePart = chA.part === chB.part;
              if (samePart && r.kind === "needs") return null; // already shown by tree edge
              const touchesFocus = r.from === activeNode.id || r.to === activeNode.id;
              const isSel =
                selectedRel?.from === r.from &&
                selectedRel?.to === r.to &&
                selectedRel?.kind === r.kind;
              const bend = samePart ? 0.16 : 0.12 * (i % 2 === 0 ? 1 : -1);
              return (
                <path
                  key={relKey(r, i)}
                  d={curve(pa.x, pa.y, pb.x, pb.y, bend)}
                  className={[
                    "mega-edge",
                    `kind-${r.kind}`,
                    samePart ? "is-intra" : "is-cross",
                    touchesFocus ? "is-focus" : "is-quiet",
                    isSel ? "is-selected" : "",
                  ].join(" ")}
                  style={
                    touchesFocus || isSel
                      ? { stroke: partVar(chA.part) }
                      : undefined
                  }
                  role="button"
                  tabIndex={touchesFocus ? 0 : -1}
                  aria-label={`${chA.title} — ${relationLabels[r.kind]} — ${chB.title}`}
                  onClick={() => setSelectedRel(r)}
                  onKeyDown={(e) => {
                    if (e.key === "Enter" || e.key === " ") {
                      e.preventDefault();
                      setSelectedRel(r);
                    }
                  }}
                >
                  <title>{`${chA.title} · ${relationLabels[r.kind]} · ${chB.title}: ${r.why}`}</title>
                </path>
              );
            })}

            {/* Chapter nodes */}
            {graph.map((ch) => {
              const p = worldPos.get(ch.id)!;
              const deg = nodeDegree.get(ch.id) ?? 1;
              const isFocus = ch.id === activeNode.id;
              const isSelected = ch.id === focusedChapter.id;
              const isNeighbor = neighborIds.has(ch.id);
              const baseR = Math.min(9.5, 4.2 + Math.sqrt(deg) * 1.15);
              const r = isFocus ? baseR + 3 : isNeighbor ? baseR + 1.1 : baseR;
              const showLabel =
                isFocus ||
                isSelected ||
                isNeighbor ||
                scale >= 1.55 ||
                (scale >= 0.95 && deg >= 10);
              return (
                <g
                  key={ch.id}
                  className={[
                    "mega-node",
                    isFocus ? "is-focus" : "",
                    isNeighbor ? "is-neighbor" : "is-other",
                    done.has(ch.id) ? "is-done" : "",
                  ].join(" ")}
                  role="button"
                  tabIndex={0}
                  aria-label={`${ch.title} (Part 0${ch.part}: ${parts[ch.part]})`}
                  aria-pressed={isSelected}
                  onMouseEnter={() => setHoverChapter(ch.id)}
                  onMouseLeave={() => setHoverChapter("")}
                  onFocus={() => setHoverChapter(ch.id)}
                  onBlur={() => setHoverChapter("")}
                  onClick={() => pickChapter(ch)}
                  onDoubleClick={() => (location.hash = "/" + ch.id)}
                  onKeyDown={(e) => {
                    if (e.key === "Enter" || e.key === " ") {
                      e.preventDefault();
                      pickChapter(ch);
                    }
                  }}
                >
                  <circle
                    cx={p.x}
                    cy={p.y}
                    r={r}
                    style={{
                      fill: isFocus || isSelected || done.has(ch.id) ? partVar(ch.part) : "var(--paper)",
                      stroke: partVar(ch.part),
                    }}
                  />
                  {showLabel && (
                    <text
                      x={p.x + r + 5}
                      y={p.y + 3.5}
                      className={isFocus || isSelected ? "mega-node-label is-focus" : "mega-node-label"}
                    >
                      {ch.title}
                    </text>
                  )}
                  <title>{`${ch.title} (Part 0${ch.part}: ${parts[ch.part]})`}</title>
                </g>
              );
            })}

            {/* Floating subgraph typography labels (no boxes or rectangles) */}
            {parts.map((title, i) => {
              const c = partCentroids[i];
              return (
                <text
                  key={"label-" + title}
                  x={c.x}
                  y={c.y - (chaptersByPart[i].length > 26 ? 195 : 138)}
                  textAnchor="middle"
                  className="mega-cluster-title"
                  style={{ fill: partVar(i) }}
                >
                  {`0${i}  ${title}`}
                </text>
              );
            })}
          </g>
        </svg>
      </div>

      {/* Inspector for selected relation & chapter */}
      <div className="mega-inspector" aria-live="polite">
        {selectedRel && (
          <div className="mega-rel-card">
            <div className="mega-rel-head">
              <span className={`mega-rel-kind kind-${selectedRel.kind}`}>
                {relationLabels[selectedRel.kind]}
              </span>
              <strong>
                <button
                  type="button"
                  className="mega-jump"
                  onClick={() => {
                    const ch = byId.get(selectedRel.from);
                    if (ch) pickChapter(ch);
                  }}
                >
                  {byId.get(selectedRel.from)?.title}
                </button>{" "}
                <IconArrowRight width={12} height={12} />{" "}
                <button
                  type="button"
                  className="mega-jump"
                  onClick={() => {
                    const ch = byId.get(selectedRel.to);
                    if (ch) pickChapter(ch);
                  }}
                >
                  {byId.get(selectedRel.to)?.title}
                </button>
              </strong>
            </div>
            <p className="mega-rel-why">{selectedRel.why}</p>
            {selectedRel.source && sources[selectedRel.source] && (
              <p className="mega-rel-source">
                Source:{" "}
                <a href={sources[selectedRel.source].url}>
                  {sources[selectedRel.source].title}
                </a>
              </p>
            )}
          </div>
        )}

        <div className="mega-chapter-card">
          <div className="mega-list-head">
            <span>
              <span
                className="mega-swatch"
                style={{ background: partVar(focusedChapter.part) }}
                aria-hidden="true"
              />{" "}
              <strong>{focusedChapter.title}</strong> · 0{focusedChapter.part}{" "}
              {parts[focusedChapter.part]}{" "}
              <StatusBadge status={chapterStatus(focusedChapter.id)} compact />
            </span>
            <a className="mega-open-link" href={"#/" + focusedChapter.id}>
              {written(focusedChapter.id) ? "Read chapter" : "View plan"}
            </a>
          </div>
          <p className="mega-rel-count">
            {focusedRelations.length}{" "}
            {focusedRelations.length === 1 ? "relation" : "relations"} shown
          </p>
          <ul className="mega-rel-list">
            {focusedRelations.map((r, i) => {
              const outgoing = r.from === focusedChapter.id;
              const other = byId.get(outgoing ? r.to : r.from)!;
              return (
                <li key={relKey(r, i)}>
                  <button
                    type="button"
                    className="mega-rel-row"
                    onClick={() => setSelectedRel(r)}
                  >
                    <span className={`mega-rel-kind kind-${r.kind}`}>
                      {outgoing ? (
                        <IconArrowRight width={11} height={11} />
                      ) : (
                        <IconArrowLeft width={11} height={11} />
                      )}{" "}
                      {relationLabels[r.kind]}
                    </span>
                    <span className="mega-rel-target">
                      <span
                        className="mega-swatch"
                        style={{ background: partVar(other.part) }}
                        aria-hidden="true"
                      />{" "}
                      {other.title} <small>(0{other.part})</small>
                    </span>
                  </button>
                  <p className="mega-rel-why-inline">{r.why}</p>
                </li>
              );
            })}
          </ul>
        </div>
      </div>

      {/* Phone text-form outline of all 9 parts & relations */}
      <div className="mega-outline" aria-label="Text outline of all parts and relations">
        {parts.map((title, i) => {
          const list = chaptersByPart[i];
          return (
            <details key={title} className="mega-part-details" open={i === focusedChapter.part}>
              <summary style={{ borderLeftColor: partVar(i) }}>
                <span
                  className="mega-swatch"
                  style={{ background: partVar(i) }}
                  aria-hidden="true"
                />{" "}
                <strong>
                  0{i} {title}
                </strong>{" "}
                <small>{list.length}</small>
              </summary>
              <ul>
                {list.map((ch) => {
                  const rels = filtered.filter(
                    (r) => r.from === ch.id || r.to === ch.id,
                  );
                  const isOpen = expandedPhone === ch.id;
                  return (
                    <li key={ch.id} className="mega-outline-ch">
                      <button
                        type="button"
                        className="mega-outline-btn"
                        aria-expanded={isOpen}
                        onClick={() => {
                          setExpandedPhone(isOpen ? null : ch.id);
                          pickChapter(ch);
                        }}
                      >
                        <span>
                          <StatusDot status={chapterStatus(ch.id)} /> {ch.title}
                        </span>
                        <small>{rels.length}</small>
                      </button>
                      {isOpen && (
                        <div className="mega-outline-rels">
                          <StatusBadge status={chapterStatus(ch.id)} compact />{" "}
                          <a href={"#/" + ch.id}>
                            {written(ch.id) ? "Read chapter" : "View plan"}
                          </a>
                          {rels.map((r, ri) => {
                            const outgoing = r.from === ch.id;
                            const other = byId.get(outgoing ? r.to : r.from)!;
                            return (
                              <div className="mega-outline-rel" key={relKey(r, ri)}>
                                <span className={`mega-rel-kind kind-${r.kind}`}>
                                  {outgoing ? <IconArrowRight /> : <IconArrowLeft />}{" "}
                                  {relationLabels[r.kind]}
                                </span>{" "}
                                <button
                                  type="button"
                                  className="mega-jump"
                                  onClick={() => {
                                    setExpandedPhone(other.id);
                                    pickChapter(other);
                                  }}
                                >
                                  {other.title} (0{other.part})
                                </button>
                                <p>{r.why}</p>
                                {r.source && sources[r.source] && (
                                  <a href={sources[r.source].url}>
                                    {sources[r.source].title}
                                  </a>
                                )}
                              </div>
                            );
                          })}
                        </div>
                      )}
                    </li>
                  );
                })}
              </ul>
            </details>
          );
        })}
      </div>
    </section>
  );
}

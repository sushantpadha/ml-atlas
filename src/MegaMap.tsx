import { useMemo, useState } from "react";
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
import { written } from "./shared";
import { IconArrowLeft, IconArrowRight } from "./icons";

type Props = {
  selectedId: string;
  onSelect: (chapter: Chapter) => void;
  onOpenPart: (part: number) => void;
  done: ReadonlySet<string>;
};

const partVar = (i: number) => `var(--part-${i})`;

// Stable 3×3 grid coordinates (SVG logical units) for all 9 parts.
const COLS = 3;
const CELL_W = 340;
const CELL_H = 260;
const GAP_X = 64;
const GAP_Y = 54;
const PAD = 24;
const SVG_W = PAD * 2 + COLS * CELL_W + (COLS - 1) * GAP_X;
const SVG_H = PAD * 2 + 3 * CELL_H + 2 * GAP_Y;

function partRect(part: number) {
  const col = part % COLS;
  const row = Math.floor(part / COLS);
  return {
    x: PAD + col * (CELL_W + GAP_X),
    y: PAD + row * (CELL_H + GAP_Y),
    w: CELL_W,
    h: CELL_H,
    cx: PAD + col * (CELL_W + GAP_X) + CELL_W / 2,
    cy: PAD + row * (CELL_H + GAP_Y) + CELL_H / 2,
  };
}

function edgeCurve(ax: number, ay: number, bx: number, by: number, bend = 0) {
  const mx = (ax + bx) / 2;
  const my = (ay + by) / 2;
  const dx = bx - ax;
  const dy = by - ay;
  const len = Math.hypot(dx, dy) || 1;
  const nx = (-dy / len) * bend;
  const ny = (dx / len) * bend;
  return `M${ax.toFixed(1)} ${ay.toFixed(1)} Q${(mx + nx).toFixed(1)} ${(my + ny).toFixed(1)} ${bx.toFixed(1)} ${by.toFixed(1)}`;
}

function edgeMid(ax: number, ay: number, bx: number, by: number, bend = 0) {
  const mx = (ax + bx) / 2;
  const my = (ay + by) / 2;
  const dx = bx - ax;
  const dy = by - ay;
  const len = Math.hypot(dx, dy) || 1;
  const nx = (-dy / len) * bend * 0.5;
  const ny = (dx / len) * bend * 0.5;
  return { x: mx + nx, y: my + ny };
}

export function MegaMap({ selectedId, onSelect, onOpenPart, done }: Props) {
  const [activeKinds, setActiveKinds] = useState<Set<RelationKind>>(
    () => new Set(relationKinds),
  );
  const [bundled, setBundled] = useState(true);
  const [focusChapter, setFocusChapter] = useState<string>(selectedId);
  const [selectedBundle, setSelectedBundle] = useState<string | null>(null);
  const [selectedRel, setSelectedRel] = useState<Relation | null>(null);
  const [expandedPhone, setExpandedPhone] = useState<string | null>(selectedId);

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

  // Deterministic dot positions for every chapter inside its part frame.
  const nodePos = useMemo(() => {
    const map = new Map<string, { x: number; y: number; part: number }>();
    chaptersByPart.forEach((list, p) => {
      const rect = partRect(p);
      const innerTop = rect.y + 42;
      const innerH = rect.h - 54;
      const innerLeft = rect.x + 16;
      const innerW = rect.w - 32;
      const cols = Math.max(4, Math.ceil(Math.sqrt(list.length * 1.45)));
      const rows = Math.ceil(list.length / cols);
      list.forEach((ch, idx) => {
        const c = idx % cols;
        const r = Math.floor(idx / cols);
        const x =
          cols === 1 ? innerLeft + innerW / 2 : innerLeft + (c / (cols - 1)) * innerW;
        const y =
          rows === 1 ? innerTop + innerH / 2 : innerTop + (r / (rows - 1)) * innerH;
        map.set(ch.id, { x, y, part: p });
      });
    });
    return map;
  }, [chaptersByPart]);

  // Cross-part bundles aggregated by unordered part pair.
  const bundles = useMemo(() => {
    const map = new Map<
      string,
      { key: string; a: number; b: number; items: Relation[] }
    >();
    for (const r of filtered) {
      const pa = byId.get(r.from)?.part;
      const pb = byId.get(r.to)?.part;
      if (pa === undefined || pb === undefined || pa === pb) continue;
      const a = Math.min(pa, pb);
      const b = Math.max(pa, pb);
      const key = `${a}-${b}`;
      let entry = map.get(key);
      if (!entry) {
        entry = { key, a, b, items: [] };
        map.set(key, entry);
      }
      entry.items.push(r);
    }
    return [...map.values()].sort((x, y) => y.items.length - x.items.length);
  }, [filtered]);

  const focusedChapter = byId.get(focusChapter) ?? byId.get(selectedId) ?? graph[0];
  const neighborIds = useMemo(() => {
    const s = new Set<string>([focusedChapter.id]);
    for (const r of filtered) {
      if (r.from === focusedChapter.id) s.add(r.to);
      if (r.to === focusedChapter.id) s.add(r.from);
    }
    return s;
  }, [filtered, focusedChapter.id]);

  const focusedRelations = useMemo(
    () =>
      filtered.filter(
        (r) => r.from === focusedChapter.id || r.to === focusedChapter.id,
      ),
    [filtered, focusedChapter.id],
  );

  const activeBundle = useMemo(
    () => bundles.find((b) => b.key === selectedBundle) ?? null,
    [bundles, selectedBundle],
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
    setSelectedBundle(null);
    setSelectedRel(null);
    onSelect(ch);
  }

  function pickRelation(r: Relation) {
    setSelectedRel(r);
  }

  const relKey = (r: Relation, i: number) => `${r.from}-${r.kind}-${r.to}-${i}`;

  return (
    <section
      className="mega-map"
      aria-label="Mega map of all nine parts"
      onKeyDown={(e) => {
        if (e.key === "Escape") {
          setSelectedBundle(null);
          setSelectedRel(null);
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
        <div className="mega-mode" role="group" aria-label="Arrow density">
          <button
            type="button"
            aria-pressed={bundled}
            onClick={() => setBundled(true)}
          >
            Bundled
          </button>
          <button
            type="button"
            aria-pressed={!bundled}
            onClick={() => setBundled(false)}
          >
            All arrows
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

      {/* Desktop interactive 9-part SVG + HTML map */}
      <div className="mega-canvas-wrap">
        <svg
          className="mega-svg"
          viewBox={`0 0 ${SVG_W} ${SVG_H}`}
          role="img"
          aria-label={`All nine parts with ${filtered.length} active relations`}
        >
          {/* Part frames */}
          {parts.map((title, i) => {
            const r = partRect(i);
            const count = chaptersByPart[i].length;
            const doneCount = chaptersByPart[i].filter((c) => done.has(c.id)).length;
            return (
              <g key={title} className="mega-part-frame">
                <rect
                  x={r.x}
                  y={r.y}
                  width={r.w}
                  height={r.h}
                  rx="4"
                  className="mega-part-bg"
                  style={{ stroke: partVar(i) }}
                />
                <rect
                  x={r.x}
                  y={r.y}
                  width={r.w}
                  height="26"
                  rx="4"
                  className="mega-part-cap"
                  style={{ fill: partVar(i) }}
                />
                <text
                  x={r.x + 12}
                  y={r.y + 17}
                  className="mega-part-title"
                >
                  {`0${i}  ${title}`}
                </text>
                <text
                  x={r.x + r.w - 12}
                  y={r.y + 17}
                  textAnchor="end"
                  className="mega-part-meta"
                >
                  {`${doneCount}/${count}`}
                </text>
              </g>
            );
          })}

          {/* Cross-part bundles (drawn without hover) */}
          {bundled &&
            bundles.map((b, idx) => {
              const ra = partRect(b.a);
              const rb = partRect(b.b);
              const bend = (idx % 2 === 0 ? 1 : -1) * (18 + (b.b - b.a) * 4);
              const d = edgeCurve(ra.cx, ra.cy, rb.cx, rb.cy, bend);
              const mid = edgeMid(ra.cx, ra.cy, rb.cx, rb.cy, bend);
              const isSel = selectedBundle === b.key;
              const width = Math.min(4.2, 1.1 + Math.log2(b.items.length + 1) * 0.7);
              return (
                <g
                  key={b.key}
                  className={isSel ? "mega-bundle is-selected" : "mega-bundle"}
                  role="button"
                  tabIndex={0}
                  aria-label={`${b.items.length} relations between ${parts[b.a]} and ${parts[b.b]}`}
                  onClick={() => {
                    setSelectedBundle(b.key);
                    setSelectedRel(b.items[0] ?? null);
                  }}
                  onKeyDown={(e) => {
                    if (e.key === "Enter" || e.key === " ") {
                      e.preventDefault();
                      setSelectedBundle(b.key);
                      setSelectedRel(b.items[0] ?? null);
                    }
                  }}
                >
                  <path d={d} strokeWidth={width} className="mega-bundle-line" />
                  <circle cx={mid.x} cy={mid.y} r="11" className="mega-bundle-badge" />
                  <text
                    x={mid.x}
                    y={mid.y + 3.5}
                    textAnchor="middle"
                    className="mega-bundle-count"
                  >
                    {b.items.length}
                  </text>
                </g>
              );
            })}

          {/* Individual edges (always drawn in All arrows mode, or for focused chapter in Bundled mode) */}
          {filtered.map((r, i) => {
            const touchesFocus =
              r.from === focusedChapter.id || r.to === focusedChapter.id;
            if (bundled && !touchesFocus) return null;
            const pa = nodePos.get(r.from);
            const pb = nodePos.get(r.to);
            if (!pa || !pb) return null;
            const samePart = pa.part === pb.part;
            const d = edgeCurve(pa.x, pa.y, pb.x, pb.y, samePart ? 14 : 24);
            const isSel =
              selectedRel?.from === r.from &&
              selectedRel?.to === r.to &&
              selectedRel?.kind === r.kind;
            return (
              <path
                key={relKey(r, i)}
                d={d}
                className={[
                  "mega-edge",
                  `kind-${r.kind}`,
                  touchesFocus ? "is-focus" : "",
                  isSel ? "is-selected" : "",
                ].join(" ")}
                role="button"
                tabIndex={touchesFocus ? 0 : -1}
                aria-label={`${byId.get(r.from)?.title} — ${relationLabels[r.kind]} — ${byId.get(r.to)?.title}`}
                onClick={() => pickRelation(r)}
                onKeyDown={(e) => {
                  if (e.key === "Enter" || e.key === " ") {
                    e.preventDefault();
                    pickRelation(r);
                  }
                }}
              >
                <title>
                  {`${byId.get(r.from)?.title} · ${relationLabels[r.kind]} · ${byId.get(r.to)?.title}: ${r.why}`}
                </title>
              </path>
            );
          })}

          {/* Chapter nodes across all 9 parts */}
          {graph.map((ch) => {
            const p = nodePos.get(ch.id);
            if (!p) return null;
            const isFocus = ch.id === focusedChapter.id;
            const isNeighbor = neighborIds.has(ch.id);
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
                aria-pressed={isFocus}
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
                  r={isFocus ? 7 : isNeighbor ? 5.2 : 3.8}
                  style={{
                    fill: isFocus ? partVar(ch.part) : "var(--paper)",
                    stroke: partVar(ch.part),
                  }}
                />
                <title>{`${ch.title} (Part 0${ch.part})`}</title>
              </g>
            );
          })}
        </svg>
      </div>

      {/* Inspector for selected relation / bundle / chapter */}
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
                </button>
                {" "}
                <IconArrowRight width={12} height={12} />
                {" "}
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

        {activeBundle && (
          <div className="mega-list-card">
            <div className="mega-list-head">
              <strong>
                {`0${activeBundle.a} ${parts[activeBundle.a]}`}
                {" ↔ "}
                {`0${activeBundle.b} ${parts[activeBundle.b]}`}
                {` (${activeBundle.items.length})`}
              </strong>
              <button
                type="button"
                className="mega-clear"
                onClick={() => setSelectedBundle(null)}
              >
                Close
              </button>
            </div>
            <ul className="mega-rel-list">
              {activeBundle.items.map((r, i) => (
                <li key={relKey(r, i)}>
                  <button
                    type="button"
                    className="mega-rel-row"
                    onClick={() => pickRelation(r)}
                  >
                    <span className={`mega-rel-kind kind-${r.kind}`}>
                      {relationLabels[r.kind]}
                    </span>
                    <span>
                      {byId.get(r.from)?.title} → {byId.get(r.to)?.title}
                    </span>
                  </button>
                </li>
              ))}
            </ul>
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
              {parts[focusedChapter.part]}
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
                    onClick={() => pickRelation(r)}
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
                        <span>{ch.title}</span>
                        <small>{rels.length}</small>
                      </button>
                      {isOpen && (
                        <div className="mega-outline-rels">
                          <a href={"#/" + ch.id}>
                            {written(ch.id) ? "Read chapter" : "View plan"}
                          </a>
                          {rels.map((r, ri) => {
                            const outgoing = r.from === ch.id;
                            const other = byId.get(outgoing ? r.to : r.from)!;
                            return (
                              <div className="mega-outline-rel" key={relKey(r, ri)}>
                                <span className={`mega-rel-kind kind-${r.kind}`}>
                                  {outgoing ? "→" : "←"} {relationLabels[r.kind]}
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

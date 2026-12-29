import { useEffect, useRef, useState } from "react";
import { graph, parts, relations, type Chapter } from "./graph";
import { IconArrowRight, IconInfo, IconSearch } from "./icons";
import "./welcome.css";

type FieldMode = "attention" | "flow" | "geodesics";

interface Palette {
  paper: string;
  panel: string;
  ink: string;
  muted: string;
  line: string;
  link: string;
  parts: string[];
  isDark: boolean;
}

interface SimNode {
  index: number;
  chapter: Chapter;
  part: number;
  degree: number;
  /** Normalized rest coords in [0, 1] space */
  nx: number;
  ny: number;
  /** Current pixel coords */
  x: number;
  y: number;
  /** Target rest pixel coords */
  rx: number;
  ry: number;
  /** Velocity for subtle spring return */
  vx: number;
  vy: number;
  /** Deterministic ambient drift phase */
  phase: number;
  speed: number;
  radius: number;
  weight: number;
}

interface SimEdge {
  a: number;
  b: number;
  samePart: boolean;
  isSameIdea: boolean;
}

function readPalette(): Palette {
  const cs = getComputedStyle(document.documentElement);
  const get = (name: string, fallback: string) =>
    cs.getPropertyValue(name).trim() || fallback;
  const isDark = document.documentElement.dataset.theme === "dark";
  return {
    paper: get("--paper", isDark ? "#141b21" : "#faf8f1"),
    panel: get("--panel", isDark ? "#1e282e" : "#f2efe5"),
    ink: get("--ink", isDark ? "#efece2" : "#202a30"),
    muted: get("--muted", isDark ? "#b4bdc2" : "#586166"),
    line: get("--line", isDark ? "#48565c" : "#c8c7bc"),
    link: get("--link", isDark ? "#adccf2" : "#355579"),
    parts: [
      get("--part-0", isDark ? "#8cb0e0" : "#3f5f8a"),
      get("--part-1", isDark ? "#dbb26b" : "#8a611e"),
      get("--part-2", isDark ? "#e08c75" : "#9c4430"),
      get("--part-3", isDark ? "#c09ad9" : "#6b4585"),
      get("--part-4", isDark ? "#a9be70" : "#55682a"),
      get("--part-5", isDark ? "#db88a3" : "#8c3853"),
      get("--part-6", isDark ? "#d39b74" : "#7c4c2d"),
      get("--part-7", isDark ? "#9fa3e3" : "#494b8c"),
      get("--part-8", isDark ? "#b6bbc0" : "#4d5156"),
    ],
    isDark,
  };
}

function hexToRgb(hex: string): [number, number, number] {
  const clean = hex.replace("#", "").trim();
  if (clean.length === 3) {
    return [
      parseInt(clean[0] + clean[0], 16),
      parseInt(clean[1] + clean[1], 16),
      parseInt(clean[2] + clean[2], 16),
    ];
  }
  const n = parseInt(clean.slice(0, 6), 16);
  if (Number.isNaN(n)) return [32, 42, 48];
  return [(n >> 16) & 255, (n >> 8) & 255, n & 255];
}

function rgba(hex: string, alpha: number): string {
  const [r, g, b] = hexToRgb(hex);
  return `rgba(${r}, ${g}, ${b}, ${alpha.toFixed(3)})`;
}

/** Deterministic hash in [0, 1) */
function hash01(seed: number): number {
  const x = Math.sin(seed * 127.1 + 311.7) * 43758.5453123;
  return x - Math.floor(x);
}

/** Semantic constellation centers for parts 0..8 in normalized [0,1] space. */
const CLUSTER_CENTERS_WIDE: ReadonlyArray<[number, number]> = [
  [0.52, 0.24], // 0: Mathematics
  [0.64, 0.19], // 1: Classical ML
  [0.77, 0.27], // 2: Deep networks
  [0.69, 0.45], // 3: Attention and transformers (hero heart)
  [0.85, 0.48], // 4: Contrastive learning
  [0.82, 0.69], // 5: Model compression
  [0.65, 0.69], // 6: GPUs and memory
  [0.51, 0.61], // 7: Scale and frontier models
  [0.91, 0.60], // 8: TinyCLIP
];

const CLUSTER_CENTERS_COMPACT: ReadonlyArray<[number, number]> = [
  [0.18, 0.28], // 0: Mathematics
  [0.48, 0.20], // 1: Classical ML
  [0.78, 0.28], // 2: Deep networks
  [0.50, 0.50], // 3: Attention and transformers
  [0.84, 0.52], // 4: Contrastive learning
  [0.78, 0.76], // 5: Model compression
  [0.48, 0.79], // 6: GPUs and memory
  [0.18, 0.68], // 7: Scale and frontier models
  [0.88, 0.70], // 8: TinyCLIP
];

function buildSimulation(): { nodes: SimNode[]; edges: SimEdge[] } {
  const idToIndex = new Map<string, number>();
  graph.forEach((ch, i) => idToIndex.set(ch.id, i));

  const degrees = new Array<number>(graph.length).fill(0);
  const edges: SimEdge[] = [];
  const seenEdge = new Set<string>();

  for (const rel of relations) {
    const a = idToIndex.get(rel.from);
    const b = idToIndex.get(rel.to);
    if (a === undefined || b === undefined || a === b) continue;
    degrees[a] += 1;
    degrees[b] += 1;
    const key = a < b ? `${a}:${b}` : `${b}:${a}`;
    if (seenEdge.has(key)) continue;
    seenEdge.add(key);
    edges.push({
      a,
      b,
      samePart: graph[a].part === graph[b].part,
      isSameIdea: rel.kind === "sameIdea",
    });
  }

  // Group chapters by part for deterministic phyllotaxis placement.
  const byPart = new Map<number, number[]>();
  for (let i = 0; i < graph.length; i++) {
    const p = graph[i].part;
    let list = byPart.get(p);
    if (!list) {
      list = [];
      byPart.set(p, list);
    }
    list.push(i);
  }

  const nodes: SimNode[] = new Array(graph.length);
  const goldenAngle = Math.PI * (3 - Math.sqrt(5));

  byPart.forEach((indices, part) => {
    // Place higher-degree hubs closer to the cluster core.
    const sorted = [...indices].sort((ia, ib) => degrees[ib] - degrees[ia]);
    const n = sorted.length;
    const spread = n > 28 ? 0.115 : n > 14 ? 0.088 : 0.062;

    sorted.forEach((idx, rank) => {
      const ch = graph[idx];
      const deg = degrees[idx];
      const t = n <= 1 ? 0 : Math.sqrt((rank + 0.65) / n);
      const jitterR = 0.86 + 0.28 * hash01(idx * 3.1 + 1);
      const angle = rank * goldenAngle + part * 0.9 + (hash01(idx * 7.3) - 0.5) * 0.28;
      const nx = Math.cos(angle) * t * spread * jitterR;
      const ny = Math.sin(angle) * t * spread * jitterR * 1.15;

      const baseRadius =
        deg >= 14 ? 4.4 : deg >= 8 ? 3.5 : deg >= 4 ? 2.75 : 2.15;

      nodes[idx] = {
        index: idx,
        chapter: ch,
        part,
        degree: deg,
        nx,
        ny,
        x: 0,
        y: 0,
        rx: 0,
        ry: 0,
        vx: 0,
        vy: 0,
        phase: hash01(idx * 11.7) * Math.PI * 2,
        speed: 0.22 + hash01(idx * 5.9) * 0.28,
        radius: baseRadius,
        weight: 0,
      };
    });
  });

  return { nodes, edges };
}

function layoutRestPositions(
  nodes: SimNode[],
  width: number,
  height: number,
): [number, number][] {
  const isWide = width >= 900;
  const centers = isWide ? CLUSTER_CENTERS_WIDE : CLUSTER_CENTERS_COMPACT;
  const scaleX = isWide ? width * 1.02 : width * 0.92;
  const scaleY = isWide ? height * 0.96 : height * 0.78;
  const offX = isWide ? -width * 0.03 : width * 0.04;
  const offY = isWide ? height * 0.02 : height * 0.14;

  const worldCenters: [number, number][] = centers.map(([cx, cy]) => [
    Math.max(28, Math.min(width - 28, cx * width)),
    Math.max(66, Math.min(height - 96, offY + cy * scaleY)),
  ]);

  for (const node of nodes) {
    const [cx, cy] = centers[node.part] ?? [0.5, 0.5];
    const rx = offX + (cx + node.nx) * scaleX;
    const ry = offY + (cy + node.ny) * scaleY;
    node.rx = Math.max(18, Math.min(width - 18, rx));
    node.ry = Math.max(58, Math.min(height - 84, ry));
    if (node.x === 0 && node.y === 0) {
      node.x = node.rx;
      node.y = node.ry;
    }
  }

  return worldCenters;
}

const MODE_LABELS: ReadonlyArray<{ id: FieldMode; label: string }> = [
  { id: "attention", label: "Attention" },
  { id: "flow", label: "Gradient flow" },
  { id: "geodesics", label: "Geodesics" },
];

export default function WelcomeView({
  onOpenShortcuts,
}: {
  onOpenShortcuts?: () => void;
}) {
  const [mode, setMode] = useState<FieldMode>("attention");
  const modeRef = useRef<FieldMode>(mode);
  modeRef.current = mode;

  const rootRef = useRef<HTMLDivElement>(null);
  const canvasRef = useRef<HTMLCanvasElement>(null);

  // Direct DOM refs for the live floating readout pill (zero React re-renders at 60fps).
  const readoutLinkRef = useRef<HTMLAnchorElement>(null);
  const readoutDotRef = useRef<HTMLSpanElement>(null);
  const readoutTitleRef = useRef<HTMLSpanElement>(null);
  const readoutPartRef = useRef<HTMLSpanElement>(null);
  const weightTextRefs = useRef<(HTMLSpanElement | null)[]>([]);
  const weightFillRefs = useRef<(HTMLSpanElement | null)[]>([]);

  const defaultChapter =
    graph.find((c) => c.id === "attention") ?? graph[0];

  const triggerDrawRef = useRef<(() => void) | null>(null);

  useEffect(() => {
    triggerDrawRef.current?.();
  }, [mode]);

  useEffect(() => {
    const canvas = canvasRef.current;
    const root = rootRef.current;
    if (!canvas || !root) return;
    const ctx = canvas.getContext("2d");
    if (!ctx) return;

    const motionQuery = window.matchMedia("(prefers-reduced-motion: reduce)");
    let reducedMotion = motionQuery.matches;

    let palette = readPalette();
    const { nodes, edges } = buildSimulation();
    const topIndices = new Int32Array(12);
    const scores = new Float64Array(nodes.length);

    let width = root.clientWidth || window.innerWidth;
    let height = root.clientHeight || window.innerHeight;
    let dpr = Math.min(window.devicePixelRatio || 1, 2);
    let clusterCenters = layoutRestPositions(nodes, width, height);

    // Seed resting query over the "attention" chapter so first paint looks intentional.
    const seedNode =
      nodes.find((n) => n.chapter.id === "attention") ??
      nodes[Math.floor(nodes.length / 2)];
    let qx = seedNode.rx;
    let qy = seedNode.ry;
    let targetQx = seedNode.rx;
    let targetQy = seedNode.ry;
    let pointerActive = false;
    let hoveredNodeIdx = -1;
    let lastReadoutId = "";
    let lastReadoutTick = 0;

    function applySize() {
      const rect = root!.getBoundingClientRect();
      width = Math.max(320, Math.round(rect.width));
      height = Math.max(420, Math.round(rect.height));
      dpr = Math.min(window.devicePixelRatio || 1, 2);
      canvas!.width = Math.round(width * dpr);
      canvas!.height = Math.round(height * dpr);
      ctx!.setTransform(dpr, 0, 0, dpr, 0, 0);
      clusterCenters = layoutRestPositions(nodes, width, height);
      if (!pointerActive) {
        qx = seedNode.rx;
        qy = seedNode.ry;
        targetQx = seedNode.rx;
        targetQy = seedNode.ry;
      }
    }

    applySize();

    // Update DOM readout without triggering React state updates.
    function updateReadout(topCount: number, now: number, force = false) {
      if (topCount <= 0) return;
      const lead = nodes[topIndices[0]];
      if (!lead) return;
      const idChanged = lead.chapter.id !== lastReadoutId;
      if (!force && !idChanged && now - lastReadoutTick < 110) return;
      lastReadoutTick = now;
      lastReadoutId = lead.chapter.id;

      const partColor = palette.parts[lead.part] ?? palette.ink;
      if (readoutLinkRef.current) {
        readoutLinkRef.current.href = `#/${lead.chapter.id}`;
      }
      if (readoutDotRef.current) {
        readoutDotRef.current.style.background = partColor;
      }
      if (readoutTitleRef.current) {
        readoutTitleRef.current.textContent = lead.chapter.title;
      }
      if (readoutPartRef.current) {
        readoutPartRef.current.textContent = parts[lead.part] ?? "";
      }
      for (let k = 0; k < 3; k++) {
        const idx = topIndices[k];
        const w = idx !== undefined && k < topCount ? nodes[idx].weight : 0;
        const c = idx !== undefined ? palette.parts[nodes[idx].part] : partColor;
        const textEl = weightTextRefs.current[k];
        const fillEl = weightFillRefs.current[k];
        if (textEl) textEl.textContent = w.toFixed(2);
        if (fillEl) {
          fillEl.style.width = `${Math.max(4, Math.min(100, Math.round(w * 210)))}%`;
          fillEl.style.background = c;
        }
      }
    }

    function drawFrame(now: number, stepPhysics: boolean) {
      const t = now * 0.001;
      const activeMode = modeRef.current;

      // Ambient query drift when idle (gentle Lissajous path inside the manifold).
      if (!pointerActive && !reducedMotion && stepPhysics) {
        const anchorX = width >= 900 ? width * 0.69 : width * 0.52;
        const anchorY = width >= 900 ? height * 0.46 : height * 0.50;
        const ampX = width >= 900 ? width * 0.14 : width * 0.24;
        const ampY = width >= 900 ? height * 0.18 : height * 0.16;
        targetQx = anchorX + Math.sin(t * 0.21) * ampX + Math.sin(t * 0.09) * (ampX * 0.25);
        targetQy = anchorY + Math.cos(t * 0.17) * ampY;
      }

      if (stepPhysics) {
        const ease = pointerActive ? 0.14 : 0.04;
        qx += (targetQx - qx) * ease;
        qy += (targetQy - qy) * ease;
      }

      // Compute soft attention weights: softmax(-dist² / (2 τ²))
      const tau = Math.max(92, Math.min(185, Math.min(width, height) * 0.22));
      const invTwoTauSq = 1 / (2 * tau * tau);
      let maxScore = -Infinity;
      for (let i = 0; i < nodes.length; i++) {
        const n = nodes[i];
        const dx = n.x - qx;
        const dy = n.y - qy;
        const s = -(dx * dx + dy * dy) * invTwoTauSq;
        scores[i] = s;
        if (s > maxScore) maxScore = s;
      }

      // Track top 10 highest-scored nodes for crisp beams & readout.
      const K = 10;
      const topUsed = new Uint8Array(nodes.length);
      let topCount = 0;
      let sumExp = 0;
      for (let k = 0; k < K; k++) {
        let bestIdx = -1;
        let bestS = -Infinity;
        for (let i = 0; i < nodes.length; i++) {
          if (topUsed[i]) continue;
          if (scores[i] > bestS) {
            bestS = scores[i];
            bestIdx = i;
          }
        }
        if (bestIdx === -1) break;
        topUsed[bestIdx] = 1;
        topIndices[topCount++] = bestIdx;
        sumExp += Math.exp(scores[bestIdx] - maxScore);
      }

      const norm = sumExp > 0 ? 1 / sumExp : 1;
      for (let i = 0; i < nodes.length; i++) {
        nodes[i].weight = 0;
      }
      for (let k = 0; k < topCount; k++) {
        const idx = topIndices[k];
        nodes[idx].weight = Math.exp(scores[idx] - maxScore) * norm;
      }

      // Spring-return + gentle attention pull + ambient breathing.
      let nextHover = -1;
      let hoverDistSq = 22 * 22;
      for (let i = 0; i < nodes.length; i++) {
        const n = nodes[i];
        const driftX = reducedMotion ? 0 : Math.sin(t * n.speed + n.phase) * 3.8;
        const driftY = reducedMotion ? 0 : Math.cos(t * n.speed * 0.85 + n.phase) * 3.2;

        let tx = n.rx + driftX;
        let ty = n.ry + driftY;

        if (n.weight > 0.005) {
          const pullStrength =
            activeMode === "attention" ? 18 : activeMode === "flow" ? 26 : 10;
          const dx = qx - tx;
          const dy = qy - ty;
          const dist = Math.hypot(dx, dy) || 1;
          const pull = Math.min(dist * 0.24, n.weight * pullStrength * 2.2);
          tx += (dx / dist) * pull;
          ty += (dy / dist) * pull;
        }

        if (stepPhysics) {
          n.vx = (n.vx + (tx - n.x) * 0.085) * 0.78;
          n.vy = (n.vy + (ty - n.y) * 0.085) * 0.78;
          n.x += n.vx;
          n.y += n.vy;
        } else {
          n.x = tx;
          n.y = ty;
        }

        if (pointerActive) {
          const hdx = n.x - targetQx;
          const hdy = n.y - targetQy;
          const d2 = hdx * hdx + hdy * hdy;
          if (d2 < hoverDistSq) {
            hoverDistSq = d2;
            nextHover = i;
          }
        }
      }

      hoveredNodeIdx = nextHover;
      canvas!.style.cursor = hoveredNodeIdx !== -1 ? "pointer" : "default";

      // === RENDER ===
      ctx!.clearRect(0, 0, width, height);
      ctx!.fillStyle = palette.paper;
      ctx!.fillRect(0, 0, width, height);

      // 1. Subtle background coordinate / vector field of hairline ticks.
      const gridStep = width < 560 ? 44 : 50;
      const tickBaseAlpha = palette.isDark ? 0.11 : 0.09;
      ctx!.lineWidth = 1;
      ctx!.lineCap = "round";
      ctx!.beginPath();
      for (let gx = gridStep * 0.5; gx < width; gx += gridStep) {
        for (let gy = gridStep * 0.5; gy < height; gy += gridStep) {
          const dx = qx - gx;
          const dy = qy - gy;
          const dist = Math.hypot(dx, dy) || 1;
          const prox = Math.exp(-(dist * dist) / (2 * 240 * 240));

          let angle: number;
          if (activeMode === "attention") {
            angle = Math.atan2(dy, dx);
          } else if (activeMode === "flow") {
            // Smooth curl/descent flow spiraling toward the query sink.
            const swirl = Math.sin(gx * 0.008 + t * 0.25) * 0.45 + Math.cos(gy * 0.009 - t * 0.2) * 0.35;
            angle = Math.atan2(dy, dx) + swirl + (1 - prox) * 0.65;
          } else {
            // Geodesic contour tangents perpendicular to query vector.
            angle = Math.atan2(dy, dx) + Math.PI * 0.5;
          }

          const len = 5 + prox * 6.5;
          const hx = Math.cos(angle) * len * 0.5;
          const hy = Math.sin(angle) * len * 0.5;
          ctx!.moveTo(gx - hx, gy - hy);
          ctx!.lineTo(gx + hx, gy + hy);
        }
      }
      ctx!.strokeStyle = rgba(palette.ink, tickBaseAlpha);
      ctx!.stroke();

      // 2. Mode-specific subtle geometric layer behind edges.
      if (activeMode === "geodesics") {
        // Concentric manifold iso-distance rings around query Q.
        ctx!.save();
        ctx!.strokeStyle = rgba(palette.line, palette.isDark ? 0.28 : 0.42);
        ctx!.setLineDash([3, 6]);
        ctx!.lineWidth = 1;
        for (let r = 64; r <= 256; r += 64) {
          ctx!.beginPath();
          ctx!.arc(qx, qy, r, 0, Math.PI * 2);
          ctx!.stroke();
        }
        ctx!.setLineDash([]);

        // Curved geodesic arcs linking adjacent semantic part centroids.
        ctx!.strokeStyle = rgba(palette.ink, palette.isDark ? 0.09 : 0.065);
        for (let p = 0; p < clusterCenters.length - 1; p++) {
          const [x1, y1] = clusterCenters[p];
          const [x2, y2] = clusterCenters[p + 1];
          const mx = (x1 + x2) * 0.5 + (y2 - y1) * 0.14;
          const my = (y1 + y2) * 0.5 - (x2 - x1) * 0.14;
          ctx!.beginPath();
          ctx!.moveTo(x1, y1);
          ctx!.quadraticCurveTo(mx, my, x2, y2);
          ctx!.stroke();
        }
        ctx!.restore();
      } else if (activeMode === "flow") {
        // Smooth gradient-flow streamlines converging from constellation hubs toward Q.
        ctx!.save();
        ctx!.lineWidth = 1;
        for (let s = 0; s < 14; s++) {
          const baseAngle = (s / 14) * Math.PI * 2 + (reducedMotion ? 0 : t * 0.05);
          let sx = qx + Math.cos(baseAngle) * Math.min(width, height) * 0.42;
          let sy = qy + Math.sin(baseAngle) * Math.min(width, height) * 0.36;
          ctx!.beginPath();
          ctx!.moveTo(sx, sy);
          for (let step = 0; step < 18; step++) {
            const dx = qx - sx;
            const dy = qy - sy;
            const d = Math.hypot(dx, dy);
            if (d < 18) break;
            const swirl = Math.sin(sx * 0.009 + t * 0.25) * 0.42 + Math.cos(sy * 0.009) * 0.32;
            const a = Math.atan2(dy, dx) + swirl * Math.min(1, d / 160);
            sx += Math.cos(a) * 16;
            sy += Math.sin(a) * 16;
            ctx!.lineTo(sx, sy);
          }
          ctx!.strokeStyle = rgba(palette.link, palette.isDark ? 0.17 : 0.14);
          ctx!.stroke();
        }
        ctx!.restore();
      }

      // 3. Real chapter relation edges (delicate baseline + highlighted neighborhood).
      const leadIdx = topCount > 0 ? topIndices[0] : -1;
      ctx!.lineWidth = 0.85;
      ctx!.beginPath();
      for (let i = 0; i < edges.length; i++) {
        const e = edges[i];
        if (!e.samePart && !e.isSameIdea) continue;
        const na = nodes[e.a];
        const nb = nodes[e.b];
        if (na.weight > 0.04 || nb.weight > 0.04) continue;
        ctx!.moveTo(na.x, na.y);
        ctx!.lineTo(nb.x, nb.y);
      }
      ctx!.strokeStyle = rgba(
        palette.line,
        activeMode === "geodesics"
          ? palette.isDark ? 0.34 : 0.44
          : palette.isDark ? 0.2 : 0.26,
      );
      ctx!.stroke();

      // Highlighted cross-chapter edges touching the top-attended nodes.
      if (leadIdx !== -1) {
        for (let i = 0; i < edges.length; i++) {
          const e = edges[i];
          const na = nodes[e.a];
          const nb = nodes[e.b];
          const touchesLead = e.a === leadIdx || e.b === leadIdx;
          const touchesTop =
            na.weight > 0.055 && nb.weight > 0.055;
          if (!touchesLead && !(activeMode === "geodesics" && touchesTop)) continue;

          const color = palette.parts[touchesLead ? nodes[leadIdx].part : na.part];
          ctx!.beginPath();
          if (activeMode === "geodesics") {
            const mx = (na.x + nb.x) * 0.5 + (nb.y - na.y) * 0.18;
            const my = (na.y + nb.y) * 0.5 - (nb.x - na.x) * 0.18;
            ctx!.moveTo(na.x, na.y);
            ctx!.quadraticCurveTo(mx, my, nb.x, nb.y);
          } else {
            ctx!.moveTo(na.x, na.y);
            ctx!.lineTo(nb.x, nb.y);
          }
          ctx!.lineWidth = touchesLead ? 1.35 : 0.95;
          ctx!.strokeStyle = rgba(
            color,
            touchesLead ? (palette.isDark ? 0.58 : 0.48) : 0.28,
          );
          ctx!.stroke();
        }
      }

      // 4. Curved Bezier attention beams from Query (Q) to top-weighted nodes.
      if (activeMode === "attention" || activeMode === "geodesics") {
        const beamCount = Math.min(8, topCount);
        for (let k = beamCount - 1; k >= 0; k--) {
          const n = nodes[topIndices[k]];
          const w = n.weight;
          if (w < 0.015) continue;
          const color = palette.parts[n.part];
          const dx = n.x - qx;
          const dy = n.y - qy;
          const dist = Math.hypot(dx, dy) || 1;
          const perp = (k % 2 === 0 ? 1 : -1) * Math.min(44, dist * 0.22);
          const cx = (qx + n.x) * 0.5 - (dy / dist) * perp;
          const cy = (qy + n.y) * 0.5 + (dx / dist) * perp;

          ctx!.beginPath();
          ctx!.moveTo(qx, qy);
          ctx!.quadraticCurveTo(cx, cy, n.x, n.y);
          ctx!.lineWidth = 0.8 + w * 4.4;
          ctx!.strokeStyle = rgba(
            color,
            Math.min(0.78, 0.18 + w * (palette.isDark ? 1.7 : 1.5)),
          );
          ctx!.stroke();
        }
      }

      // 5. All 237 real chapter particles colored by --part-0..--part-8.
      for (let i = 0; i < nodes.length; i++) {
        const n = nodes[i];
        const color = palette.parts[n.part] ?? palette.ink;
        const w = n.weight;
        const isHovered = i === hoveredNodeIdx;
        const isLead = i === leadIdx;
        const r = n.radius + w * 4.2 + (isHovered ? 2.2 : 0);

        if (w > 0.04 || isHovered) {
          ctx!.beginPath();
          ctx!.arc(n.x, n.y, r + 5 + w * 7, 0, Math.PI * 2);
          ctx!.fillStyle = rgba(
            color,
            (palette.isDark ? 0.19 : 0.13) + w * 0.28,
          );
          ctx!.fill();
        }

        ctx!.beginPath();
        ctx!.arc(n.x, n.y, r, 0, Math.PI * 2);
        const alpha = isLead || isHovered
          ? 1
          : Math.min(0.95, (palette.isDark ? 0.62 : 0.58) + w * 1.1);
        ctx!.fillStyle = rgba(color, alpha);
        ctx!.fill();

        if (isLead || isHovered) {
          ctx!.beginPath();
          ctx!.arc(n.x, n.y, r + 3.2, 0, Math.PI * 2);
          ctx!.lineWidth = 1.25;
          ctx!.strokeStyle = rgba(palette.ink, 0.85);
          ctx!.stroke();
        }
      }

      // 6. Subtle floating Query vector reticle (Q).
      const leadColor = leadIdx !== -1 ? palette.parts[nodes[leadIdx].part] : palette.link;
      ctx!.save();
      ctx!.beginPath();
      ctx!.arc(qx, qy, 11, 0, Math.PI * 2);
      ctx!.lineWidth = 1;
      ctx!.strokeStyle = rgba(leadColor, palette.isDark ? 0.65 : 0.55);
      ctx!.stroke();

      ctx!.beginPath();
      ctx!.arc(qx, qy, 2.5, 0, Math.PI * 2);
      ctx!.fillStyle = palette.ink;
      ctx!.fill();

      ctx!.font = '500 10px "IBM Plex Sans", sans-serif';
      ctx!.fillStyle = rgba(palette.ink, 0.72);
      ctx!.fillText("Q", qx + 14, qy + 3.5);
      ctx!.restore();

      // 7. Subtle part labels (full contrast, positioned quietly at desktop cluster rims).
      if (width >= 900) {
        ctx!.save();
        ctx!.font = '500 11px "IBM Plex Sans", sans-serif';
        ctx!.textAlign = "center";
        ctx!.fillStyle = palette.muted;
        for (let p = 0; p < clusterCenters.length; p++) {
          const [cx, cy] = clusterCenters[p];
          const labelY = cy - (p === 3 ? 62 : p <= 2 ? 48 : -58);
          if (labelY < 56 || labelY > height - 102) continue;
          // Keep left hero zone clear of floating canvas labels.
          if (cx < 0.44 * width) continue;
          const label = parts[p] ?? "";
          ctx!.lineWidth = 4;
          ctx!.lineJoin = "round";
          ctx!.strokeStyle = palette.paper;
          ctx!.strokeText(label, cx, labelY);
          ctx!.fillText(label, cx, labelY);
        }
        ctx!.restore();
      }

      updateReadout(topCount, now, !stepPhysics);
    }

    // Initial synchronous paint.
    drawFrame(performance.now(), false);

    let rafId = 0;
    const loop = (now: number) => {
      drawFrame(now, true);
      rafId = window.requestAnimationFrame(loop);
    };

    const startLoop = () => {
      if (reducedMotion || rafId !== 0) return;
      rafId = window.requestAnimationFrame(loop);
    };

    const stopLoop = () => {
      if (rafId !== 0) {
        window.cancelAnimationFrame(rafId);
        rafId = 0;
      }
    };

    triggerDrawRef.current = () => {
      palette = readPalette();
      drawFrame(performance.now(), false);
    };

    if (!reducedMotion) {
      startLoop();
    }

    // ResizeObserver keeps DPR and layout crisp.
    const ro = new ResizeObserver(() => {
      applySize();
      drawFrame(performance.now(), false);
    });
    ro.observe(root);

    // Watch theme changes (<html data-theme="dark">).
    const mo = new MutationObserver(() => {
      palette = readPalette();
      drawFrame(performance.now(), false);
    });
    mo.observe(document.documentElement, {
      attributes: true,
      attributeFilter: ["data-theme"],
    });

    const onMotionChange = (e: MediaQueryListEvent) => {
      reducedMotion = e.matches;
      if (reducedMotion) {
        stopLoop();
        drawFrame(performance.now(), false);
      } else {
        startLoop();
      }
    };
    motionQuery.addEventListener("change", onMotionChange);

    // Pointer interaction on the root container (works cleanly around pointer-events: none hero text).
    const onPointerMove = (e: PointerEvent) => {
      const rect = canvas.getBoundingClientRect();
      targetQx = e.clientX - rect.left;
      targetQy = e.clientY - rect.top;
      pointerActive = true;
      if (reducedMotion) {
        qx = targetQx;
        qy = targetQy;
        drawFrame(performance.now(), false);
      }
    };

    const onPointerLeave = () => {
      pointerActive = false;
      hoveredNodeIdx = -1;
      canvas.style.cursor = "default";
    };

    const onCanvasClick = (e: MouseEvent) => {
      const rect = canvas.getBoundingClientRect();
      const cx = e.clientX - rect.left;
      const cy = e.clientY - rect.top;
      let hit = -1;
      let best = 24 * 24;
      for (let i = 0; i < nodes.length; i++) {
        const dx = nodes[i].x - cx;
        const dy = nodes[i].y - cy;
        const d2 = dx * dx + dy * dy;
        if (d2 < best) {
          best = d2;
          hit = i;
        }
      }
      if (hit !== -1) {
        window.location.hash = `#/${nodes[hit].chapter.id}`;
      }
    };

    root.addEventListener("pointermove", onPointerMove);
    root.addEventListener("pointerleave", onPointerLeave);
    canvas.addEventListener("click", onCanvasClick);

    return () => {
      stopLoop();
      triggerDrawRef.current = null;
      ro.disconnect();
      mo.disconnect();
      motionQuery.removeEventListener("change", onMotionChange);
      root.removeEventListener("pointermove", onPointerMove);
      root.removeEventListener("pointerleave", onPointerLeave);
      canvas.removeEventListener("click", onCanvasClick);
    };
  }, []);

  const isMac =
    typeof navigator !== "undefined" &&
    /mac/i.test(navigator.platform || navigator.userAgent);

  return (
    <div ref={rootRef} className="welcome-root">
      <canvas
        ref={canvasRef}
        className="welcome-canvas"
        aria-label="Interactive constellation of ML Atlas chapters responding to pointer attention"
      />
      <div className="welcome-scrim" aria-hidden="true" />

      <header className="welcome-topbar">
        <a href="#/map" className="welcome-brand">
          <span className="welcome-brand-mark" aria-hidden="true">
            <span />
            <span />
            <span />
            <span />
            <span />
            <span />
          </span>
          ML Atlas
        </a>

        <div
          className="welcome-mode-pill"
          role="group"
          aria-label="Canvas field mode"
        >
          {MODE_LABELS.map((item) => (
            <button
              key={item.id}
              type="button"
              className="welcome-mode-btn"
              aria-pressed={mode === item.id}
              onClick={() => setMode(item.id)}
            >
              {item.label}
            </button>
          ))}
        </div>
      </header>

      <main className="welcome-main">
        <section className="welcome-hero" aria-labelledby="welcome-heading">
          <p className="welcome-kicker">
            ML Atlas · {graph.length} chapters · {parts.length} parts
          </p>
          <h1 id="welcome-heading" className="welcome-title">
            From dot products to frontier models.
          </h1>
          <p className="welcome-lede">
            A calm, interactive map of machine learning ideas, prerequisites, and
            working mental models—from linear algebra through modern transformers
            and vision-language compression.
          </p>
          <div className="welcome-actions">
            <a href="#/map" className="welcome-cta-primary">
              Explore the map
              <IconArrowRight width={14} height={14} />
            </a>
            <a href="#/tokens" className="welcome-cta-secondary">
              Continue LLM path
            </a>
            <a href="#/tour" className="welcome-tour-link">
              Open TinyCLIP tour
            </a>
          </div>
        </section>
      </main>

      <a
        ref={readoutLinkRef}
        href={`#/${defaultChapter.id}`}
        className="welcome-readout"
        aria-live="polite"
      >
        <div className="welcome-readout-row">
          <span
            ref={readoutDotRef}
            className="welcome-readout-dot"
            aria-hidden="true"
          />
          <span className="welcome-readout-meta">
            <span ref={readoutTitleRef} className="welcome-readout-title">
              {defaultChapter.title}
            </span>
            <span ref={readoutPartRef} className="welcome-readout-part">
              {parts[defaultChapter.part]}
            </span>
          </span>
        </div>

        <span className="welcome-readout-weights" aria-label="Top softmax attention weights">
          <span className="welcome-readout-label">Top-3 softmax</span>
          <span className="welcome-readout-bars">
            {[0, 1, 2].map((k) => (
              <span key={k} className="welcome-weight-chip">
                <span className="welcome-weight-bar" aria-hidden="true">
                  <span
                    ref={(el) => {
                      weightFillRefs.current[k] = el;
                    }}
                    className="welcome-weight-fill"
                  />
                </span>
                <span
                  ref={(el) => {
                    weightTextRefs.current[k] = el;
                  }}
                >
                  {k === 0 ? "0.24" : k === 1 ? "0.17" : "0.14"}
                </span>
              </span>
            ))}
          </span>
        </span>
      </a>

      <footer className="welcome-footer">
        <div className="welcome-hints">
          <span className="welcome-hint">
            <IconSearch width={13} height={13} />
            <kbd>{isMac ? "Cmd" : "Ctrl"}</kbd>
            <kbd>K</kbd>
            <span>Palette</span>
          </span>
          {onOpenShortcuts ? (
            <button
              type="button"
              className="welcome-kbd-btn"
              onClick={onOpenShortcuts}
            >
              <IconInfo width={13} height={13} />
              <kbd>?</kbd>
              <span>Shortcuts</span>
            </button>
          ) : (
            <span className="welcome-hint">
              <IconInfo width={13} height={13} />
              <kbd>?</kbd>
              <span>Shortcuts</span>
            </span>
          )}
        </div>
        <span className="welcome-canvas-tip">
          Move cursor to query attention · Click any node to open
        </span>
      </footer>
    </div>
  );
}

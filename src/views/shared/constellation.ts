import { graph, relations, type Chapter, type Relation } from "../../core/graph";
import { chapterStatus, type ChapterStatus } from "../../core/status";

export type FieldMode = "attention" | "flow" | "geodesics";

export interface CanvasPalette {
  paper: string;
  panel: string;
  ink: string;
  muted: string;
  line: string;
  link: string;
  draftBd: string;
  planBd: string;
  parts: string[];
  isDark: boolean;
}

export interface ConstellationNode {
  index: number;
  chapter: Chapter;
  part: number;
  degree: number;
  status: ChapterStatus;
  /** Normalized rest offsets in cluster space */
  nx: number;
  ny: number;
  /** Normalized absolute coords in [0, 1] space */
  wx: number;
  wy: number;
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

export interface ConstellationEdge {
  a: number;
  b: number;
  samePart: boolean;
  isSameIdea: boolean;
  relation: Relation;
}

export interface IncidentRelation {
  edge: ConstellationEdge;
  out: boolean;
  other: number;
}

export function readCanvasPalette(): CanvasPalette {
  const cs = getComputedStyle(document.documentElement);
  const get = (name: string, fallback: string) =>
    cs.getPropertyValue(name).trim() || fallback;
  const isDark = document.documentElement.dataset.theme === "dark";
  return {
    paper: get("--paper", isDark ? "#1c2227" : "#f6f3ec"),
    panel: get("--panel", isDark ? "#252d34" : "#eeebe2"),
    ink: get("--ink", isDark ? "#ddd9cf" : "#2d363c"),
    muted: get("--muted", isDark ? "#a6b0b6" : "#565f65"),
    line: get("--line", isDark ? "#374149" : "#ddd9ce"),
    link: get("--link", isDark ? "#92b4db" : "#41607e"),
    draftBd: get("--status-drafted-bd", isDark ? "#7c643b" : "#d5b47c"),
    planBd: get("--status-planned-bd", isDark ? "#515e69" : "#b8b8ae"),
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

export function hexToRgb(hex: string): [number, number, number] {
  const clean = hex.replace("#", "").trim();
  if (clean.length === 3) {
    return [
      parseInt(clean[0] + clean[0], 16),
      parseInt(clean[1] + clean[1], 16),
      parseInt(clean[2] + clean[2], 16),
    ];
  }
  const n = parseInt(clean.slice(0, 6), 16);
  if (Number.isNaN(n)) return [45, 54, 60];
  return [(n >> 16) & 255, (n >> 8) & 255, n & 255];
}

export function rgba(hex: string, alpha: number): string {
  const [r, g, b] = hexToRgb(hex);
  return `rgba(${r}, ${g}, ${b}, ${alpha.toFixed(3)})`;
}

export function hash01(seed: number): number {
  const x = Math.sin(seed * 127.1 + 311.7) * 43758.5453123;
  return x - Math.floor(x);
}

/** Semantic constellation centers for parts 0..8 in normalized [0,1] space. */
export const CLUSTER_CENTERS_WIDE: ReadonlyArray<[number, number]> = [
  [0.52, 0.24], // 0: Mathematics
  [0.64, 0.19], // 1: Classical ML
  [0.77, 0.27], // 2: Deep networks
  [0.69, 0.45], // 3: Attention and transformers
  [0.85, 0.48], // 4: Contrastive learning
  [0.82, 0.69], // 5: Model compression
  [0.65, 0.69], // 6: GPUs and memory
  [0.51, 0.61], // 7: Scale and frontier models
  [0.91, 0.60], // 8: TinyCLIP
];

export const CLUSTER_CENTERS_COMPACT: ReadonlyArray<[number, number]> = [
  [0.18, 0.25], // 0: Mathematics
  [0.46, 0.20], // 1: Classical ML
  [0.76, 0.26], // 2: Deep networks
  [0.52, 0.49], // 3: Attention and transformers
  [0.82, 0.50], // 4: Contrastive learning
  [0.75, 0.77], // 5: Model compression
  [0.46, 0.78], // 6: GPUs and memory
  [0.18, 0.67], // 7: Scale and frontier models
  [0.88, 0.70], // 8: TinyCLIP
];

export function buildConstellation(): {
  nodes: ConstellationNode[];
  edges: ConstellationEdge[];
  incident: IncidentRelation[][];
  idToIndex: Map<string, number>;
} {
  const idToIndex = new Map<string, number>();
  graph.forEach((ch, i) => idToIndex.set(ch.id, i));

  const degrees = new Array<number>(graph.length).fill(0);
  const edges: ConstellationEdge[] = [];
  const incident: IncidentRelation[][] = Array.from(
    { length: graph.length },
    () => [],
  );

  for (const rel of relations) {
    const a = idToIndex.get(rel.from);
    const b = idToIndex.get(rel.to);
    if (a === undefined || b === undefined || a === b) continue;
    degrees[a] += 1;
    degrees[b] += 1;
    const edge: ConstellationEdge = {
      a,
      b,
      samePart: graph[a].part === graph[b].part,
      isSameIdea: rel.kind === "sameIdea",
      relation: rel,
    };
    edges.push(edge);
    incident[a].push({ edge, out: true, other: b });
    incident[b].push({ edge, out: false, other: a });
  }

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

  const nodes: ConstellationNode[] = new Array(graph.length);
  const goldenAngle = Math.PI * (3 - Math.sqrt(5));

  byPart.forEach((indices, part) => {
    const sorted = [...indices].sort((ia, ib) => degrees[ib] - degrees[ia]);
    const n = sorted.length;
    const spread = n > 28 ? 0.118 : n > 14 ? 0.09 : 0.064;
    const [cx, cy] = CLUSTER_CENTERS_COMPACT[part] ?? [0.5, 0.5];

    sorted.forEach((idx, rank) => {
      const ch = graph[idx];
      const deg = degrees[idx];
      const t = n <= 1 ? 0 : Math.sqrt((rank + 0.65) / n);
      const jitterR = 0.86 + 0.28 * hash01(idx * 3.1 + 1);
      const angle =
        rank * goldenAngle + part * 0.9 + (hash01(idx * 7.3) - 0.5) * 0.28;
      const nx = Math.cos(angle) * t * spread * jitterR;
      const ny = Math.sin(angle) * t * spread * jitterR * 1.12;
      const baseRadius =
        deg >= 14 ? 4.6 : deg >= 8 ? 3.7 : deg >= 4 ? 3.0 : 2.35;

      nodes[idx] = {
        index: idx,
        chapter: ch,
        part,
        degree: deg,
        status: chapterStatus(ch.id),
        nx,
        ny,
        wx: cx + nx,
        wy: cy + ny,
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

  return { nodes, edges, incident, idToIndex };
}

export function computeAttentionWeights(
  nodes: ReadonlyArray<ConstellationNode>,
  qx: number,
  qy: number,
  tau: number,
  scores: Float64Array,
  topIndices: Int32Array,
  kMax: number,
): number {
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

  const used = new Uint8Array(nodes.length);
  let topCount = 0;
  let sumExp = 0;
  const limit = Math.min(kMax, topIndices.length, nodes.length);
  for (let k = 0; k < limit; k++) {
    let bestIdx = -1;
    let bestS = -Infinity;
    for (let i = 0; i < nodes.length; i++) {
      if (used[i]) continue;
      if (scores[i] > bestS) {
        bestS = scores[i];
        bestIdx = i;
      }
    }
    if (bestIdx === -1) break;
    used[bestIdx] = 1;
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
  return topCount;
}

export function drawVectorFieldTicks(
  ctx: CanvasRenderingContext2D,
  width: number,
  height: number,
  qx: number,
  qy: number,
  palette: CanvasPalette,
  options: {
    mode?: FieldMode;
    t?: number;
    step?: number;
    maxRadius?: number;
    alpha?: number;
  } = {},
): void {
  const {
    mode = "attention",
    t = 0,
    step = width < 560 ? 44 : 50,
    maxRadius = 240,
    alpha = palette.isDark ? 0.1 : 0.085,
  } = options;
  ctx.lineWidth = 1;
  ctx.lineCap = "round";
  ctx.beginPath();
  for (let gx = step * 0.5; gx < width; gx += step) {
    for (let gy = step * 0.5; gy < height; gy += step) {
      const dx = qx - gx;
      const dy = qy - gy;
      const dist = Math.hypot(dx, dy) || 1;
      const prox = Math.exp(-(dist * dist) / (2 * maxRadius * maxRadius));
      let angle: number;
      if (mode === "attention") {
        angle = Math.atan2(dy, dx);
      } else if (mode === "flow") {
        const swirl =
          Math.sin(gx * 0.008 + t * 0.25) * 0.45 +
          Math.cos(gy * 0.009 - t * 0.2) * 0.35;
        angle = Math.atan2(dy, dx) + swirl + (1 - prox) * 0.65;
      } else {
        angle = Math.atan2(dy, dx) + Math.PI * 0.5;
      }
      const len = 5 + prox * 6.5;
      const hx = Math.cos(angle) * len * 0.5;
      const hy = Math.sin(angle) * len * 0.5;
      ctx.moveTo(gx - hx, gy - hy);
      ctx.lineTo(gx + hx, gy + hy);
    }
  }
  ctx.strokeStyle = rgba(palette.ink, alpha);
  ctx.stroke();
}

export function drawCurvedEdge(
  ctx: CanvasRenderingContext2D,
  ax: number,
  ay: number,
  bx: number,
  by: number,
  bend: number,
  color: string,
  lineWidth: number,
  dash?: number[],
): void {
  const dx = bx - ax;
  const dy = by - ay;
  const mx = (ax + bx) * 0.5;
  const my = (ay + by) * 0.5;
  const cx = mx - dy * bend;
  const cy = my + dx * bend;
  ctx.save();
  ctx.beginPath();
  if (dash && dash.length) ctx.setLineDash(dash);
  ctx.moveTo(ax, ay);
  ctx.quadraticCurveTo(cx, cy, bx, by);
  ctx.lineWidth = lineWidth;
  ctx.strokeStyle = color;
  ctx.stroke();
  ctx.restore();
}

export function drawHaloAndNode(
  ctx: CanvasRenderingContext2D,
  x: number,
  y: number,
  r: number,
  color: string,
  palette: CanvasPalette,
  options: {
    weight?: number;
    isLead?: boolean;
    isHovered?: boolean;
    isDone?: boolean;
    status?: ChapterStatus;
    alpha?: number;
  } = {},
): void {
  const {
    weight = 0,
    isLead = false,
    isHovered = false,
    isDone = true,
    status,
    alpha = 0.72,
  } = options;
  const isWip = status === "drafted" || status === "planned";

  if (weight > 0.04 || isHovered || isLead) {
    ctx.beginPath();
    ctx.arc(x, y, r + 5 + weight * 7, 0, Math.PI * 2);
    ctx.fillStyle = rgba(
      color,
      (palette.isDark ? 0.19 : 0.13) + weight * 0.25,
    );
    ctx.fill();
  }

  ctx.save();
  ctx.beginPath();
  ctx.arc(x, y, r, 0, Math.PI * 2);
  ctx.fillStyle = isDone
    ? rgba(color, isLead || isHovered ? 1 : Math.min(0.96, alpha + weight))
    : palette.paper;
  ctx.fill();
  if (isWip) {
    ctx.setLineDash(status === "planned" ? [1.8, 1.8] : [3, 2]);
    ctx.lineWidth = isLead || isHovered ? 2.1 : 1.5;
    ctx.strokeStyle = isDone
      ? palette.ink
      : rgba(color, isLead || isHovered ? 1 : Math.max(alpha, 0.78));
    ctx.stroke();
  } else if (!isDone) {
    ctx.lineWidth = isLead || isHovered ? 2 : 1.35;
    ctx.strokeStyle = rgba(color, isLead || isHovered ? 1 : Math.max(alpha, 0.78));
    ctx.stroke();
  }
  ctx.restore();

  if (isLead || isHovered) {
    ctx.beginPath();
    ctx.arc(x, y, r + 3.2, 0, Math.PI * 2);
    ctx.lineWidth = 1.3;
    ctx.strokeStyle = rgba(palette.ink, 0.88);
    ctx.stroke();
  }
}

export function drawClusterLabels(
  ctx: CanvasRenderingContext2D,
  centers: ReadonlyArray<[number, number]>,
  labels: ReadonlyArray<string>,
  palette: CanvasPalette,
  options: {
    font?: string;
    minX?: number;
    maxX?: number;
    minY?: number;
    maxY?: number;
    offsetFn?: (part: number) => number;
  } = {},
): void {
  const {
    font = '500 13px "IBM Plex Sans", sans-serif',
    minX = 0,
    maxX = Infinity,
    minY = 0,
    maxY = Infinity,
    offsetFn = () => -46,
  } = options;
  ctx.save();
  ctx.font = font;
  ctx.textAlign = "center";
  ctx.fillStyle = palette.muted;
  for (let p = 0; p < centers.length; p++) {
    const [cx, cy] = centers[p];
    const ly = cy + offsetFn(p);
    if (cx < minX || cx > maxX || ly < minY || ly > maxY) continue;
    const label = labels[p] ?? "";
    ctx.lineWidth = 4;
    ctx.lineJoin = "round";
    ctx.strokeStyle = palette.paper;
    ctx.strokeText(label, cx, ly);
    ctx.fillText(label, cx, ly);
  }
  ctx.restore();
}

// The prerequisite graph of one chapter, and how it is drawn.
import { byId, type Chapter } from "../../core/graph";
import { chapterStatus } from "../../core/status";
import { readCanvasPalette, withAlpha } from "../../theme/canvas";

export type LayoutNode = {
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
export function buildPrereqGraph(targetId: string) {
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

// Draws the graph to fit `wrap`, and returns where each chapter landed.
export function drawDag(
  wrap: HTMLDivElement,
  canvas: HTMLCanvasElement,
  ctx: CanvasRenderingContext2D,
  {
    dag,
    targetId,
    done,
    selectedId,
    expanded,
    hoveredId,
  }: {
    dag: ReturnType<typeof buildPrereqGraph>;
    targetId: string;
    done: ReadonlySet<string>;
    selectedId: string;
    expanded: boolean;
    hoveredId: string | undefined;
  },
) {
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
      ctx.font = (isBold ? "600 " : "500 ") + "13px " + pal.sans;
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
  ctx.fillStyle = withAlpha(pal.ink, pal.isDark ? 0.09 : 0.07);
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
      aId === hoveredId ||
      bId === hoveredId;
    const col = pal.parts[pb.chapter.part] ?? pal.ink;
    const cx = (pa.x + pb.x) * 0.5;
    ctx.save();
    ctx.beginPath();
    if (dstStatus === "planned") ctx.setLineDash([2, 3]);
    else if (dstStatus === "drafted") ctx.setLineDash([5, 3]);
    ctx.moveTo(pa.x, pa.y);
    ctx.bezierCurveTo(cx, pa.y, cx, pb.y, pb.x, pb.y);
    ctx.lineWidth = touchesSel ? 2.2 : bothDone ? 1.8 : 1.05;
    ctx.strokeStyle = withAlpha(
      col,
      touchesSel ? 0.92 : bothDone ? 0.72 : 0.36,
    );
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
    const isHov = n.chapter.id === hoveredId;

    if (isTarget || isSel || isHov) {
      ctx.beginPath();
      ctx.arc(n.x, n.y, n.r + 5, 0, Math.PI * 2);
      ctx.fillStyle = withAlpha(col, isTarget ? 0.2 : 0.14);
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
      ctx.font = (isTarget || isSel ? "600 " : "500 ") + "13px " + pal.sans;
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
  return layout;
}

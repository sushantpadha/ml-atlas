// Parent and child links between chapters, and where each one sits on the map.
import { byId, graph, type Chapter } from "../../core/graph";

const childrenById = new Map<string, Chapter[]>();
for (const n of graph) {
  if (!n.parent) continue;
  const list = childrenById.get(n.parent);
  if (list) list.push(n);
  else childrenById.set(n.parent, [n]);
}
const descendantsById = new Map<string, Chapter[]>();
function buildDescendants(n: Chapter): Chapter[] {
  const cached = descendantsById.get(n.id);
  if (cached) return cached;
  const list = [n, ...(childrenById.get(n.id) ?? []).flatMap(buildDescendants)];
  descendantsById.set(n.id, list);
  return list;
}
for (const n of graph) buildDescendants(n);

export function children(n: Chapter) {
  return childrenById.get(n.id) ?? [];
}
export function descendants(n: Chapter): Chapter[] {
  return descendantsById.get(n.id) ?? [n];
}
// Where each chapter of a part goes on the canvas: one column per level.
export function layoutPart(part: number) {
  const roots = graph.filter((n) => n.part === part && !n.parent);
  const local = graph.filter((n) => n.part === part);
  const width = 248;
  const height = 88;
  const positions = new Map<Chapter, { x: number; y: number }>();
  let row = 0,
    columns = 0;
  function layout(n: Chapter, col: number): number {
    const ys = children(n).map((k) => layout(k, col + 1));
    const y = ys.length ? (ys[0] + ys.at(-1)!) / 2 : row++ * height + 52;
    positions.set(n, { x: col * width + 30, y });
    columns = Math.max(columns, col + 1);
    return y;
  }
  roots.forEach((n) => layout(n, 0));
  return { roots, local, width, height, positions, columns, row };
}

export function visible(n: Chapter, closed: string[]): boolean {
  return (
    !n.parent ||
    (!closed.includes(n.parent) && visible(byId.get(n.parent)!, closed))
  );
}

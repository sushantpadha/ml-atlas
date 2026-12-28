import { useState, useEffect } from "react";
import { byId, type Chapter } from "./graph";
import sources from "./sources.json";
export type Progress = Record<string, string[]>;
export function useStored<T>(key: string, initial: T) {
  const [value, set] = useState<T>(
    () => JSON.parse(localStorage.getItem(key) ?? "null") ?? initial,
  );
  useEffect(
    () => localStorage.setItem(key, JSON.stringify(value)),
    [value, key],
  );
  return [value, set] as const;
}
export const prose = import.meta.glob("./chapters/*.mdx", {
  query: "?raw",
  import: "default",
  eager: true,
}) as Record<string, string>;
export const written = (id: string) => prose["./chapters/" + id + ".mdx"];
export function Link({ id }: { id: string }) {
  const n = byId.get(id)!;
  return (
    <a href={"#/" + id} title={n.question + " " + n.idea}>
      {n.title}
    </a>
  );
}
export function Readings({ node }: { node: Chapter }) {
  return (
    <div className="readings">
      <h3>{written(node.id) ? "Sources" : "Starting points"}</h3>
      {node.sources.map((id) => (
        <p key={id}>
          <a href={sources[id].url}>{sources[id].title}</a>
          <br />
          {sources[id].bestFor}
        </p>
      ))}
    </div>
  );
}

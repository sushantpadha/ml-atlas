import {
  useState,
  useEffect,
  useId,
  type Dispatch,
  type ReactNode,
  type SetStateAction,
} from "react";
import { byId, type Chapter } from "./graph";
import { IconInfo } from "./icons";
import sources from "./sources.json";
export type Progress = Record<string, string[]>;
export type SetProgress = Dispatch<SetStateAction<Progress>>;
export function useStored<T>(key: string, initial: T | (() => T)) {
  const [value, set] = useState<T>(
    () =>
      JSON.parse(localStorage.getItem(key) ?? "null") ??
      (initial instanceof Function ? initial() : initial),
  );
  useEffect(
    () => localStorage.setItem(key, JSON.stringify(value)),
    [value, key],
  );
  return [value, set] as const;
}
import outlines from "virtual:outlines";
// The section list of a written chapter, or undefined for a planned one.
export const written = (id: string) => outlines[id];
export function Link({ id, children }: { id: string; children?: ReactNode }) {
  const n = byId.get(id)!;
  const hint = useId();
  const [open, setOpen] = useState(false);
  return (
    <span
      className="xref"
      onPointerEnter={(e) => {
        // A tap also enters. Opening here would let its click close the hint.
        if (e.pointerType === "mouse") setOpen(true);
      }}
      onPointerLeave={(e) => {
        if (e.pointerType === "mouse") setOpen(false);
      }}
      onBlur={(e) => {
        if (!e.currentTarget.contains(e.relatedTarget)) setOpen(false);
      }}
      onKeyDown={(e) => {
        if (e.key === "Escape") setOpen(false);
      }}
    >
      <a href={"#/" + id} onFocus={() => setOpen(true)} aria-describedby={hint}>
        {children ?? n.title}
      </a>
      <button
        type="button"
        className="hint-toggle"
        aria-expanded={open}
        aria-label={"Preview " + n.title}
        onClick={(e) => {
          e.stopPropagation();
          setOpen(!open);
        }}
      >
        <IconInfo width={13} height={13} />
      </button>
      <span id={hint} className="hint" hidden={!open} role="tooltip">
        <strong>{n.question}</strong> {n.idea}
      </span>
    </span>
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

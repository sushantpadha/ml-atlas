import {
  useState,
  useEffect,
  useId,
  type Dispatch,
  type ReactNode,
  type SetStateAction,
} from "react";
import { book } from "./book";
import { byId, type Chapter } from "./graph";
import { IconInfo } from "./icons";
import sources from "../book/sources.json";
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
export type ChapterStatus = "planned" | "drafted" | "reviewed" | "done";
export const statusOrder: ChapterStatus[] = [
  "planned",
  "drafted",
  "reviewed",
  "done",
];
export const statusInfo: Record<
  ChapterStatus,
  { label: string; summary: string }
> = {
  planned: {
    label: "Planned",
    summary: "Not written yet — outline, question, and starting sources only",
  },
  drafted: {
    label: "Drafted",
    summary: "Written chapter awaiting verification and technical review",
  },
  reviewed: {
    label: "Reviewed",
    summary: "Checks passed in book/reviews/; awaiting final sign-off",
  },
  done: {
    label: "Done",
    summary: "Reviewed, verified, and signed off",
  },
};
const statuses = new Map(book.chapters.map((c) => [c.id, c.status]));
export const chapterStatus = (id: string): ChapterStatus =>
  statuses.get(id) ?? "planned";
export function StatusBadge({
  status,
  compact = false,
}: {
  status: ChapterStatus;
  compact?: boolean;
}) {
  if (status === "done") return null;
  const info = statusInfo[status];
  return (
    <span
      className={`status-badge status-${status}${compact ? " is-compact" : ""}`}
      title={info.summary}
      aria-label={`Status: ${info.label}. ${info.summary}`}
    >
      <span className="status-dot" aria-hidden="true" />
      {info.label}
    </span>
  );
}
export function StatusDot({ status }: { status: ChapterStatus }) {
  const info = statusInfo[status];
  return (
    <span
      className={`status-dot status-dot-${status}`}
      title={`${info.label} — ${info.summary}`}
      aria-label={`Status: ${info.label}`}
    />
  );
}
export function Link({ id, children }: { id: string; children?: ReactNode }) {
  const n = byId.get(id)!;
  const hint = useId();
  const [open, setOpen] = useState(false);
  const status = chapterStatus(id);
  return (
    <span
      className="xref"
      data-status={status === "drafted" || status === "planned" ? status : undefined}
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

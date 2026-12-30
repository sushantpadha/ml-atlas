import { useId, useState, type ReactNode } from "react";
import { book } from "../../core/book";
import { byId, type Chapter } from "../../core/graph";
import { chapterStatus, statusInfo, written, type ChapterStatus } from "../../core/status";
import { IconInfo } from "./icons";
export function StatusBadge({
  status,
  compact = false,
}: {
  status: ChapterStatus;
  compact?: boolean;
}) {
  const info = statusInfo[status];
  const detail = info.summary !== info.label ? info.summary : "";
  return (
    <span
      className={`status-badge status-${status}${compact ? " is-compact" : ""}`}
      title={detail ? `${info.label} — ${detail}` : info.label}
      aria-label={
        detail
          ? `Chapter status: ${info.label}. ${detail}`
          : `Chapter status: ${info.label}`
      }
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
      title={info.summary !== info.label ? `${info.label} — ${info.summary}` : info.label}
      aria-label={`Chapter status: ${info.label}`}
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
      data-status={status}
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
          <a href={book.sources[id].url}>{book.sources[id].title}</a>
          <br />
          {book.sources[id].bestFor}
        </p>
      ))}
    </div>
  );
}

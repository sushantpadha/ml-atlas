import { useEffect, useId, useMemo, useRef, useState } from "react";
import { written } from "../../core/status";
import type { Note } from "../../core/storage";
import { IconChevronDown, IconDone, IconNote } from "../shared/icons";

export function ChapterMinimap({
  id,
  ticks,
  notes,
}: {
  id: string;
  ticks: string[];
  notes: Note[];
}) {
  const sections = written(id);
  const [active, setActive] = useState(sections[0]?.[0] ?? "");
  const [open, setOpen] = useState(false);
  const listId = useId();
  const barRef = useRef<HTMLButtonElement>(null);

  const noted = useMemo(
    () =>
      new Set(
        notes.filter((k) => k.chapter === id && k.block).map((k) => k.block),
      ),
    [id, notes],
  );
  const doneCount = useMemo(
    () => sections.filter(([sec]) => ticks.includes(sec)).length,
    [sections, ticks],
  );

  useEffect(() => {
    setActive(sections[0]?.[0] ?? "");
    setOpen(false);
    let raf = 0;
    const compute = () => {
      raf = 0;
      const els = sections
        .map(([sec]) => ({ sec, el: document.getElementById(sec) }))
        .filter((item): item is { sec: string; el: HTMLElement } => !!item.el);
      if (!els.length) return;
      const atBottom =
        window.scrollY > 0 &&
        window.innerHeight + window.scrollY >=
          document.documentElement.scrollHeight - 24;
      if (atBottom) {
        setActive(els[els.length - 1].sec);
        return;
      }
      const line = Math.min(160, window.innerHeight * 0.25);
      let current = els[0].sec;
      for (const item of els) {
        if (item.el.getBoundingClientRect().top <= line) current = item.sec;
        else break;
      }
      setActive(current);
    };
    const schedule = () => {
      if (!raf) raf = requestAnimationFrame(compute);
    };
    compute();
    window.addEventListener("scroll", schedule, { passive: true });
    window.addEventListener("resize", schedule, { passive: true });
    const article = document.querySelector(".reader > article");
    const onToggle = () => schedule();
    article?.addEventListener("toggle", onToggle, true);
    return () => {
      if (raf) cancelAnimationFrame(raf);
      window.removeEventListener("scroll", schedule);
      window.removeEventListener("resize", schedule);
      article?.removeEventListener("toggle", onToggle, true);
    };
  }, [id, sections]);

  useEffect(() => {
    if (!open) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === "Escape") {
        e.preventDefault();
        setOpen(false);
        barRef.current?.focus();
      }
    };
    const onPointerDown = (e: PointerEvent) => {
      const target = e.target as Node | null;
      if (target && !barRef.current?.closest("nav")?.contains(target)) {
        setOpen(false);
      }
    };
    window.addEventListener("keydown", onKey);
    window.addEventListener("pointerdown", onPointerDown);
    return () => {
      window.removeEventListener("keydown", onKey);
      window.removeEventListener("pointerdown", onPointerDown);
    };
  }, [open]);

  const activeIdx = Math.max(
    0,
    sections.findIndex(([sec]) => sec === active),
  );
  const activeEntry = sections[activeIdx];
  const pad = (i: number) => String(i + 1).padStart(2, "0");

  const jumpTo = (e: React.MouseEvent<HTMLAnchorElement>, section: string) => {
    e.preventDefault();
    const target = document.getElementById(section);
    history.replaceState(null, "", "#/" + id + "/" + section);
    if (target) {
      const details = target.querySelector("details");
      if (details) details.open = true;
      const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;
      target.scrollIntoView({
        behavior: reduced ? "auto" : "smooth",
        block: "start",
      });
    }
    setActive(section);
    setOpen(false);
  };

  if (!sections.length) return null;

  return (
    <nav
      className={open ? "chapter-minimap is-open" : "chapter-minimap"}
      aria-label="Chapter sections"
      onKeyDown={(e) => {
        if (e.key === "Escape" && open) {
          e.preventDefault();
          setOpen(false);
          barRef.current?.focus();
        }
      }}
    >
      <div className="minimap-head">
        <span>Sections</span>
        <span className="minimap-count">
          {doneCount}/{sections.length}
        </span>
      </div>
      <button
        ref={barRef}
        type="button"
        className="minimap-bar"
        aria-expanded={open}
        aria-controls={listId}
        onClick={() => setOpen((v) => !v)}
      >
        <span className="minimap-num">{pad(activeIdx)}</span>
        <span className="minimap-bar-title">{activeEntry?.[1] ?? ""}</span>
        <span className="minimap-marks">
          {activeEntry && noted.has(activeEntry[0]) && (
            <IconNote width={12} height={12} />
          )}
          {activeEntry && ticks.includes(activeEntry[0]) && (
            <IconDone width={13} height={13} />
          )}
        </span>
        <IconChevronDown width={14} height={14} className="minimap-chevron" />
      </button>
      <ol id={listId} className="minimap-list">
        {sections.map(([section, title], idx) => {
          const isCurrent = active === section;
          const isDone = ticks.includes(section);
          const hasNote = noted.has(section);
          return (
            <li key={section}>
              <a
                className="minimap-link"
                href={"#/" + id + "/" + section}
                aria-current={isCurrent ? "location" : undefined}
                onClick={(e) => jumpTo(e, section)}
              >
                <span className="minimap-num">{pad(idx)}</span>
                <span className="minimap-title">{title}</span>
                {(hasNote || isDone) && (
                  <span className="minimap-marks">
                    {hasNote && (
                      <span className="minimap-mark" title="Has notes">
                        <IconNote width={12} height={12} />
                        <span className="sr">Has notes</span>
                      </span>
                    )}
                    {isDone && (
                      <span className="minimap-mark" title="Completed">
                        <IconDone width={13} height={13} />
                        <span className="sr">Completed</span>
                      </span>
                    )}
                  </span>
                )}
              </a>
            </li>
          );
        })}
      </ol>
    </nav>
  );
}

// The notes beside a chapter, and the highlights in its text.
import { useEffect, useRef, useState } from "react";
import type { Note, Progress } from "../../core/storage";
import { IconExternal } from "../shared/icons";
import { locate, selectionAnchor, type SelectionAnchor } from "./anchors";
import { NoteCard, NoteEditor } from "./NoteParts";

const highlightName = "atlas-note-quotes";

type Props = {
  chapter: string;
  notes: Note[];
  setNotes: (notes: Note[]) => void;
  progress: Progress;
};

const searches = [
  ["Google", "https://www.google.com/search?q="],
  ["Wikipedia", "https://en.wikipedia.org/w/index.php?search="],
  ["YouTube", "https://www.youtube.com/results?search_query="],
];

// Links that search for the selected words.
function Lookup({ quote }: { quote: string }) {
  const term = quote.replace(/\s+/g, " ").trim().slice(0, 160);
  return (
    <div
      className="atlas-selection-lookup"
      role="group"
      aria-label="Look up selection"
    >
      {searches.map(([name, url]) => (
        <a
          key={name}
          href={url + encodeURIComponent(term)}
          target="_blank"
          rel="noopener noreferrer"
          aria-label={`Search ${name} for ${term}`}
        >
          {name} <IconExternal width={11} height={11} />
        </a>
      ))}
    </div>
  );
}

export function InlineNotes({ chapter, notes, setNotes, progress }: Props) {
  const [anchor, setAnchor] = useState<SelectionAnchor | null>(null);
  const [editing, setEditing] = useState<string | null>(() => {
    try {
      const target = sessionStorage.getItem("atlas-open-note");
      if (target === chapter) {
        sessionStorage.removeItem("atlas-open-note");
        return "new";
      }
    } catch {
      /* ignore */
    }
    return null;
  });
  const [lost, setLost] = useState<string[]>([]);
  const root = useRef<HTMLElement>(null);
  const lastTrigger = useRef<HTMLButtonElement | null>(null);
  const ownNotes = notes.filter((note) => note.chapter === chapter);
  const isSheet = editing === "new" && !!anchor;

  function closeEditor(restoreFocus = false) {
    setEditing(null);
    if (restoreFocus) {
      requestAnimationFrame(() =>
        lastTrigger.current?.focus({ preventScroll: true }),
      );
    }
  }

  useEffect(() => {
    if (!isSheet) return;
    const onKey = (event: KeyboardEvent) => {
      if (event.key === "Escape") {
        event.preventDefault();
        closeEditor(true);
      }
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [isSheet]);

  useEffect(() => {
    const article = root.current?.closest(".reader")?.querySelector("article");
    if (!article) return;
    const capture = () => setAnchor(selectionAnchor(article));
    article.addEventListener("mouseup", capture);
    article.addEventListener("keyup", capture);
    // Selecting text by touch fires no mouseup. A cleared selection is ignored
    // here, because tapping the note button clears it before the click arrives.
    const select = () => {
      const next = selectionAnchor(article);
      if (next) setAnchor(next);
    };
    document.addEventListener("selectionchange", select);
    return () => {
      document.removeEventListener("selectionchange", select);
      article.removeEventListener("mouseup", capture);
      article.removeEventListener("keyup", capture);
    };
  }, [chapter]);

  useEffect(() => {
    const article = root.current?.closest(".reader")?.querySelector("article");
    const highlights = CSS.highlights;
    if (!article || !highlights || typeof Highlight === "undefined") return;
    const ranges: Range[] = [];
    const missing: string[] = [];
    for (const note of ownNotes) {
      if (!note.block || !note.quote) continue;
      const section = Array.from(article.querySelectorAll("section[id]")).find(
        (node) => node.id === note.block,
      );
      const range = section && locate(note, section);
      if (range) ranges.push(range);
      else missing.push(note.id);
    }
    highlights.set(highlightName, new Highlight(...ranges));
    setLost(missing);
    return () => {
      highlights.delete(highlightName);
    };
  }, [chapter, notes, progress]);

  function saveNew(text: string) {
    setNotes([
      ...notes,
      {
        id: crypto.randomUUID(),
        chapter,
        block: anchor?.block ?? "",
        quote: anchor?.quote ?? "",
        prefix: anchor?.prefix,
        suffix: anchor?.suffix,
        text,
      },
    ]);
    setAnchor(null);
    setEditing(null);
    window.getSelection()?.removeAllRanges();
  }

  return (
    <aside
      className="atlas-notes atlas-inline-notes"
      ref={root}
      aria-label="Chapter notes"
    >
      <h2>Notes</h2>
      {anchor && editing === null && (
        <>
          <button
            ref={lastTrigger}
            type="button"
            className="atlas-note-selection"
            onClick={(e) => {
              lastTrigger.current = e.currentTarget;
              setEditing("new");
            }}
          >
            Note on selection
          </button>
          <Lookup quote={anchor.quote} />
        </>
      )}
      {editing === null && (
        <button
          type="button"
          onClick={(e) => {
            lastTrigger.current = e.currentTarget;
            setAnchor(null);
            setEditing("new");
          }}
        >
          Chapter note
        </button>
      )}
      {editing === "new" && (
        <>
          {anchor && (
            <div
              className="atlas-note-backdrop"
              aria-hidden="true"
              onClick={() => closeEditor(true)}
            />
          )}
          <div className={anchor ? "atlas-note-sheet" : ""}>
            <NoteEditor
              quote={anchor?.quote}
              onSave={saveNew}
              onCancel={() => closeEditor(true)}
            />
          </div>
        </>
      )}
      {lost.length > 0 && (
        <p role="status" className="atlas-note-lost">
          {lost.length} {lost.length === 1 ? "quote needs" : "quotes need"} a
          new place. The notes are still saved below.
        </p>
      )}
      {ownNotes.length === 0 && editing === null && (
        <p className="atlas-notes-empty">
          Select a passage or add a chapter note.
        </p>
      )}
      <ul className="atlas-note-list">
        {ownNotes.map((note) =>
          editing === note.id ? (
            <li key={note.id}>
              <NoteEditor
                initial={note.text}
                quote={note.quote}
                onSave={(text) => {
                  setNotes(
                    notes.map((item) =>
                      item.id === note.id ? { ...item, text } : item,
                    ),
                  );
                  setEditing(null);
                }}
                onCancel={() => setEditing(null)}
              />
            </li>
          ) : (
            <NoteCard
              key={note.id}
              note={note}
              recovered={lost.includes(note.id) ? false : undefined}
              onJump={() => {
                const section = document.getElementById(note.block);
                if (!section) return;
                const details = section.querySelector("details");
                if (details) details.open = true;
                section.scrollIntoView({ behavior: "smooth", block: "start" });
                section.classList.remove("atlas-passage-flash");
                void section.offsetWidth;
                section.classList.add("atlas-passage-flash");
                window.setTimeout(
                  () => section.classList.remove("atlas-passage-flash"),
                  1400,
                );
              }}
              onEdit={() => setEditing(note.id)}
              onDelete={() =>
                setNotes(notes.filter((item) => item.id !== note.id))
              }
            />
          ),
        )}
      </ul>
    </aside>
  );
}

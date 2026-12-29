import {
  Component,
  lazy,
  Suspense,
  useEffect,
  useRef,
  useState,
  type ReactNode,
} from "react";
import { byId } from "./graph";
import { IconExternal } from "./icons";
import type { SetProgress } from "./shared";
import "./notes.css";

const MarkdownView = lazy(() => import("./MarkdownView"));

class RenderBoundary extends Component<
  { fallback: ReactNode; children: ReactNode },
  { failed: boolean }
> {
  state = { failed: false };
  static getDerivedStateFromError() {
    return { failed: true };
  }
  componentDidUpdate(prev: { children: ReactNode }) {
    if (this.state.failed && prev.children !== this.props.children)
      this.setState({ failed: false });
  }
  render() {
    return this.state.failed ? this.props.fallback : this.props.children;
  }
}

export type Note = {
  id: string;
  chapter: string;
  block: string;
  quote: string;
  text: string;
  prefix?: string;
  suffix?: string;
};

type Props = {
  chapter: string;
  notes: Note[];
  setNotes: (notes: Note[]) => void;
  progress: Record<string, string[]>;
  setProgress: SetProgress;
};

type SelectionAnchor = Pick<Note, "block" | "quote" | "prefix" | "suffix">;
const highlightName = "atlas-note-quotes";

function chapterName(id: string) {
  return byId.get(id)?.title ?? id;
}

function textNodes(section: Element): Text[] {
  const walker = document.createTreeWalker(section, NodeFilter.SHOW_TEXT, {
    acceptNode(node) {
      const parent = node.parentElement;
      return parent?.closest(
        "script, style, button, textarea, input, .atlas-notes",
      )
        ? NodeFilter.FILTER_REJECT
        : NodeFilter.FILTER_ACCEPT;
    },
  });
  const nodes: Text[] = [];
  while (walker.nextNode()) nodes.push(walker.currentNode as Text);
  return nodes;
}

function sectionText(section: Element) {
  const nodes = textNodes(section);
  return { nodes, text: nodes.map((node) => node.data).join("") };
}

function offsetIn(
  nodes: Text[],
  container: Node,
  offset: number,
): number | null {
  let total = 0;
  for (const node of nodes) {
    if (node === container) return total + offset;
    if (node.parentNode === container) {
      const children = Array.from(container.childNodes);
      const before = children.slice(0, offset);
      if (before.includes(node)) return total + node.length;
    }
    total += node.length;
  }
  return null;
}

function rangeAt(nodes: Text[], start: number, length: number): Range | null {
  const range = document.createRange();
  let cursor = 0;
  let began = false;
  for (const node of nodes) {
    const end = cursor + node.length;
    if (!began && start < end) {
      range.setStart(node, start - cursor);
      began = true;
    }
    if (began && start + length <= end) {
      range.setEnd(node, start + length - cursor);
      return range;
    }
    cursor = end;
  }
  return null;
}

function locate(note: Note, section: Element): Range | null {
  if (!note.quote) return null;
  const { nodes, text } = sectionText(section);
  const candidates: number[] = [];
  let at = text.indexOf(note.quote);
  while (at !== -1) {
    candidates.push(at);
    at = text.indexOf(note.quote, at + 1);
  }
  if (candidates.length === 0) return null;
  let matches = candidates;
  if (note.prefix || note.suffix) {
    matches = candidates.filter(
      (start) =>
        (!note.prefix ||
          text.slice(Math.max(0, start - note.prefix.length), start) ===
            note.prefix) &&
        (!note.suffix ||
          text.slice(
            start + note.quote.length,
            start + note.quote.length + note.suffix.length,
          ) === note.suffix),
    );
  }
  // Never attach a note to an arbitrary copy of an ambiguous quote.
  if (matches.length === 1)
    return rangeAt(nodes, matches[0], note.quote.length);
  if (matches.length === 0 && candidates.length === 1)
    return rangeAt(nodes, candidates[0], note.quote.length);
  return null;
}

function selectionAnchor(article: HTMLElement): SelectionAnchor | null {
  const selection = window.getSelection();
  if (!selection || selection.isCollapsed || selection.rangeCount === 0)
    return null;
  const range = selection.getRangeAt(0);
  const start = (
    range.startContainer.nodeType === Node.ELEMENT_NODE
      ? (range.startContainer as Element)
      : range.startContainer.parentElement
  )?.closest("section[id]");
  const end = (
    range.endContainer.nodeType === Node.ELEMENT_NODE
      ? (range.endContainer as Element)
      : range.endContainer.parentElement
  )?.closest("section[id]");
  if (!start || start !== end || !article.contains(start)) return null;
  const { nodes, text } = sectionText(start);
  const from = offsetIn(nodes, range.startContainer, range.startOffset);
  const to = offsetIn(nodes, range.endContainer, range.endOffset);
  if (from === null || to === null || from >= to) return null;
  const raw = text.slice(from, to);
  const quote = raw.trim();
  if (!quote) return null;
  const begin = from + raw.indexOf(quote);
  return {
    block: start.id,
    quote,
    prefix: text.slice(Math.max(0, begin - 40), begin),
    suffix: text.slice(begin + quote.length, begin + quote.length + 40),
  };
}

function NoteBody({ text }: { text: string }) {
  const plain = (
    <>
      <p>{text}</p>
      <small className="atlas-note-fallback">
        Math formatting unavailable right now.
      </small>
    </>
  );
  return (
    <div className="atlas-note-body">
      <RenderBoundary fallback={plain}>
        <Suspense fallback={<p>{text}</p>}>
          <MarkdownView text={text} />
        </Suspense>
      </RenderBoundary>
    </div>
  );
}

function NoteEditor({
  initial = "",
  quote,
  onSave,
  onCancel,
}: {
  initial?: string;
  quote?: string;
  onSave: (text: string) => void;
  onCancel: () => void;
}) {
  const [text, setText] = useState(initial);
  return (
    <div className="atlas-note-editor">
      {quote && (
        <blockquote className="atlas-editor-quote">{quote}</blockquote>
      )}
      <label>
        Note in Markdown and LaTeX
        <textarea
          value={text}
          onChange={(event) => setText(event.target.value)}
          rows={5}
          autoFocus
        />
      </label>
      <div className="atlas-note-actions">
        <button
          type="button"
          className="atlas-note-primary"
          onClick={() => onSave(text.trim())}
          disabled={!text.trim()}
        >
          Save note
        </button>
        <button type="button" onClick={onCancel}>
          Cancel
        </button>
      </div>
      {text.trim() && (
        <div className="atlas-note-preview">
          <span>Preview</span>
          <NoteBody text={text} />
        </div>
      )}
    </div>
  );
}

function NoteCard({
  note,
  onEdit,
  onDelete,
  onJump,
  recovered,
}: {
  note: Note;
  onEdit: () => void;
  onDelete: () => void;
  onJump?: () => void;
  recovered?: boolean;
}) {
  return (
    <li className="atlas-note-card">
      {note.quote && <blockquote>{note.quote}</blockquote>}
      {recovered === false && (
        <p className="atlas-note-lost">
          Quote needs a new place in this section.
        </p>
      )}
      <NoteBody text={note.text} />
      <div className="atlas-note-actions">
        {note.block && onJump && (
          <button type="button" onClick={onJump}>
            Jump to passage
          </button>
        )}
        <button type="button" onClick={onEdit}>
          Edit
        </button>
        <button type="button" onClick={onDelete}>
          Delete
        </button>
      </div>
    </li>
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
          {(() => {
            const term = anchor.quote.replace(/\s+/g, " ").trim().slice(0, 160);
            const q = encodeURIComponent(term);
            return (
              <div className="atlas-selection-lookup" role="group" aria-label="Look up selection">
                <a
                  href={`https://www.google.com/search?q=${q}`}
                  target="_blank"
                  rel="noopener noreferrer"
                  aria-label={`Search Google for ${term}`}
                >
                  Google <IconExternal width={11} height={11} />
                </a>
                <a
                  href={`https://en.wikipedia.org/w/index.php?search=${q}`}
                  target="_blank"
                  rel="noopener noreferrer"
                  aria-label={`Search Wikipedia for ${term}`}
                >
                  Wikipedia <IconExternal width={11} height={11} />
                </a>
                <a
                  href={`https://www.youtube.com/results?search_query=${q}`}
                  target="_blank"
                  rel="noopener noreferrer"
                  aria-label={`Search YouTube for ${term}`}
                >
                  YouTube <IconExternal width={11} height={11} />
                </a>
              </div>
            );
          })()}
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

function download(name: string, content: string, type: string) {
  const url = URL.createObjectURL(new Blob([content], { type }));
  const link = document.createElement("a");
  link.href = url;
  link.download = name;
  link.click();
  window.setTimeout(() => URL.revokeObjectURL(url), 60_000);
}

function markdown(notes: Note[], chapter: string) {
  const lines = [`# ${chapterName(chapter)}`, ""];
  for (const note of notes.filter((item) => item.chapter === chapter)) {
    if (note.block) lines.push(`## ${note.block}`, "");
    if (note.quote) lines.push(`> ${note.quote.replace(/\n/g, "\n> ")}`, "");
    lines.push(note.text, "");
  }
  return lines.join("\n");
}

function isProgress(value: unknown): value is Record<string, string[]> {
  return (
    !!value &&
    typeof value === "object" &&
    !Array.isArray(value) &&
    Object.entries(value).every(
      ([key, list]) =>
        typeof key === "string" &&
        Array.isArray(list) &&
        list.every((id) => typeof id === "string"),
    )
  );
}

function isNote(value: unknown): value is Note {
  if (!value || typeof value !== "object") return false;
  const item = value as Record<string, unknown>;
  return (
    ["id", "chapter", "block", "quote", "text"].every(
      (key) => typeof item[key] === "string",
    ) &&
    (item.prefix === undefined || typeof item.prefix === "string") &&
    (item.suffix === undefined || typeof item.suffix === "string")
  );
}

export function Notebook({ notes, setNotes, progress, setProgress }: Props) {
  const [query, setQuery] = useState("");
  const [message, setMessage] = useState("");
  const file = useRef<HTMLInputElement>(null);
  const chapters = Array.from(new Set(notes.map((note) => note.chapter)));
  const filtered = notes.filter((note) =>
    [chapterName(note.chapter), note.block, note.quote, note.text]
      .join(" ")
      .toLocaleLowerCase()
      .includes(query.toLocaleLowerCase()),
  );

  async function importJson(input: File) {
    try {
      const data: unknown = JSON.parse(await input.text());
      if (!data || typeof data !== "object") throw new Error("Invalid backup.");
      const backup = data as Record<string, unknown>;
      if (
        !Array.isArray(backup.notes) ||
        !backup.notes.every(isNote) ||
        !isProgress(backup.progress)
      )
        throw new Error("Invalid backup.");
      setNotes(backup.notes);
      setProgress(backup.progress);
      setMessage(`Restored ${backup.notes.length} notes and reading progress.`);
    } catch {
      setMessage(
        "Could not read this backup. Notes and progress were not changed.",
      );
    }
  }

  return (
    <main className="atlas-notes atlas-notebook">
      <header>
        <h1>Notebook</h1>
        <p>Search your notes and keep a copy of your reading progress.</p>
      </header>
      <label className="atlas-notebook-search">
        Search notes
        <input
          type="search"
          value={query}
          onChange={(event) => setQuery(event.target.value)}
          placeholder="Chapter, quote or note"
        />
      </label>
      <div className="atlas-note-actions atlas-notebook-tools">
        <button
          type="button"
          onClick={() =>
            download(
              "ml-atlas-backup.json",
              JSON.stringify({ version: 1, notes, progress }, null, 2),
              "application/json",
            )
          }
        >
          Export JSON backup
        </button>
        <button type="button" onClick={() => file.current?.click()}>
          Import JSON backup
        </button>
        <input
          ref={file}
          type="file"
          accept="application/json,.json"
          hidden
          onChange={(event) => {
            const input = event.target.files?.[0];
            if (input) void importJson(input);
            event.target.value = "";
          }}
        />
      </div>
      {message && <p role="status">{message}</p>}
      {chapters.length > 0 && (
        <section
          className="atlas-notebook-exports"
          aria-label="Markdown exports"
        >
          <h2>Markdown for your vault</h2>
          <ul>
            {chapters.map((id) => (
              <li key={id}>
                <button
                  type="button"
                  onClick={() =>
                    download(`${id}.md`, markdown(notes, id), "text/markdown")
                  }
                >
                  Export {chapterName(id)}
                </button>
              </li>
            ))}
          </ul>
        </section>
      )}
      <p>
        {filtered.length} {filtered.length === 1 ? "note" : "notes"}
      </p>
      <ul className="atlas-note-list">
        {filtered.map((note) => (
          <li className="atlas-note-card" key={note.id}>
            <a
              href={`#/${encodeURIComponent(note.chapter)}${note.block ? `/${encodeURIComponent(note.block)}` : ""}`}
            >
              {chapterName(note.chapter)}
              {note.block ? ` / ${note.block}` : ""}
            </a>
            {note.quote && <blockquote>{note.quote}</blockquote>}
            <NoteBody text={note.text} />
          </li>
        ))}
      </ul>
    </main>
  );
}

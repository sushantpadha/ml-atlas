// The notes page: search, backup and import, and Markdown export.
import { useRef, useState } from "react";
import { byId } from "../../core/graph";
import type { Note, Progress, SetProgress } from "../../core/storage";
import { NoteBody } from "./NoteParts";

type Props = {
  notes: Note[];
  setNotes: (notes: Note[]) => void;
  progress: Progress;
  setProgress: SetProgress;
};

function chapterName(id: string) {
  return byId.get(id)?.title ?? id;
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

function isProgress(value: unknown): value is Progress {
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

// One note: its rendered text, its editor and its card.
import { Component, lazy, Suspense, useState, type ReactNode } from "react";
import type { Note } from "../../core/storage";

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

export function NoteBody({ text }: { text: string }) {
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

export function NoteEditor({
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
      {quote && <blockquote className="atlas-editor-quote">{quote}</blockquote>}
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

export function NoteCard({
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

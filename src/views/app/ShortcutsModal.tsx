import { useEffect, useRef } from "react";

const groups: {
  heading: string;
  items: { keys: string[]; sep?: string; action: string }[];
}[] = [
  {
    heading: "Global",
    items: [
      {
        keys: ["Cmd / Ctrl", "K"],
        sep: " + ",
        action: "Open command & notation palette",
      },
      { keys: ["/"], action: "Focus search" },
      { keys: ["?"], action: "Toggle keyboard shortcuts" },
      { keys: ["Esc"], action: "Close palette, modal, or phone minimap" },
    ],
  },
  {
    heading: "Map & Mega Map",
    items: [
      { keys: ["↑", "↓", "←", "→"], action: "Move between chapter nodes" },
      { keys: ["Home", "End"], action: "Jump to first or last visible node" },
      { keys: ["Enter"], action: "Open the selected chapter" },
      { keys: ["Drag"], action: "Pan the map canvas" },
      { keys: ["+ / −"], action: "Zoom the mega map in or out" },
    ],
  },
  {
    heading: "Reader",
    items: [
      { keys: ["Tab"], action: "Move through minimap, notes, and controls" },
      { keys: ["Enter"], action: "Jump to focused minimap section" },
    ],
  },
];

export function ShortcutsModal({
  open,
  onClose,
}: {
  open: boolean;
  onClose: () => void;
}) {
  const closeRef = useRef<HTMLButtonElement>(null);

  useEffect(() => {
    if (!open) return;
    const prevFocus = document.activeElement as HTMLElement | null;
    closeRef.current?.focus();
    const onKey = (e: KeyboardEvent) => {
      if (e.key === "Escape") {
        e.preventDefault();
        e.stopPropagation();
        onClose();
      }
    };
    window.addEventListener("keydown", onKey, true);
    return () => {
      window.removeEventListener("keydown", onKey, true);
      prevFocus?.focus?.();
    };
  }, [open, onClose]);

  if (!open) return null;

  return (
    <div
      className="shortcuts-backdrop"
      role="dialog"
      aria-modal="true"
      aria-label="Keyboard shortcuts"
      onClick={(e) => {
        if (e.target === e.currentTarget) onClose();
      }}
    >
      <div className="shortcuts-dialog">
        <div className="shortcuts-head">
          <h2>Keyboard shortcuts</h2>
          <button
            ref={closeRef}
            type="button"
            className="shortcuts-close"
            onClick={onClose}
            aria-label="Close keyboard shortcuts"
          >
            Close
          </button>
        </div>
        <div className="shortcuts-body">
          {groups.map((g) => (
            <section key={g.heading} className="shortcuts-group">
              <h3>{g.heading}</h3>
              <dl>
                {g.items.map((item) => (
                  <div className="shortcuts-row" key={item.action}>
                    <dt>
                      {item.keys.map((k, i) => (
                        <span key={k}>
                          {i > 0 && (
                            <span className="shortcuts-sep">
                              {item.sep ?? " / "}
                            </span>
                          )}
                          <kbd>{k}</kbd>
                        </span>
                      ))}
                    </dt>
                    <dd>{item.action}</dd>
                  </div>
                ))}
              </dl>
            </section>
          ))}
        </div>
      </div>
    </div>
  );
}

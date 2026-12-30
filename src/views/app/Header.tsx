import type { ReactNode } from "react";
import { IconKeyboard, IconMoon, IconSun } from "../shared/icons";

const tabs = ["glossary", "notation", "bibliography", "notes"];

export function Header({
  page,
  inChapter,
  lastChapter,
  search,
  dark,
  toggleDark,
  shortcutsOpen,
  toggleShortcuts,
}: {
  page: string;
  inChapter: boolean;
  lastChapter: string;
  search: ReactNode;
  dark: boolean;
  toggleDark: () => void;
  shortcutsOpen: boolean;
  toggleShortcuts: () => void;
}) {
  // One tab is current on every page except welcome.
  const tab = inChapter
    ? "reading"
    : tabs.includes(page) || page === "welcome"
      ? page
      : "map";
  const current = (name: string) => (tab === name ? "page" : undefined);
  return (
    <header>
      <a className="brand" href="#/welcome">
        ML Atlas
      </a>
      <nav aria-label="Primary">
        <a href="#/map" aria-current={current("map")}>
          Map
        </a>
        <a href={"#/" + lastChapter} aria-current={current("reading")}>
          Reading
        </a>
        <a href="#/glossary" aria-current={current("glossary")}>
          Glossary
        </a>
        <a href="#/notation" aria-current={current("notation")}>
          Notation
        </a>
        <a href="#/bibliography" aria-current={current("bibliography")}>
          Bibliography
        </a>
        <a href="#/notes" aria-current={current("notes")}>
          Notes
        </a>
      </nav>
      {search}
      <div className="header-actions">
        <button
          type="button"
          className="theme-btn"
          aria-label="Keyboard shortcuts"
          title="Keyboard shortcuts (?)"
          aria-expanded={shortcutsOpen}
          onClick={toggleShortcuts}
        >
          <IconKeyboard width={15} height={15} />
        </button>
        <button
          type="button"
          className="theme-btn"
          aria-label={dark ? "Switch to light theme" : "Switch to dark theme"}
          onClick={toggleDark}
        >
          {dark ? (
            <IconSun width={15} height={15} />
          ) : (
            <IconMoon width={15} height={15} />
          )}
        </button>
      </div>
    </header>
  );
}

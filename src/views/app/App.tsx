// The page shell: the address, the header, the keys, and which page shows.
import {
  Component,
  lazy,
  Suspense,
  useEffect,
  useLayoutEffect,
  useMemo,
  useState,
  type ReactNode,
} from "react";
import { address, parseAddress } from "../../core/address";
import { load, pending } from "../../core/chapters";
import { byId, parts } from "../../core/graph";
import { firstView, isView, type View } from "../../core/paths";
import { written } from "../../core/status";
import { useStored, type Note, type Progress } from "../../core/storage";
import { Atlas } from "../map/Atlas";
import { Notebook } from "../notes/Notebook";
import { ReaderPage } from "../reader/Reader";
import { Header } from "./Header";
import { useSearch } from "./search";
import { ShortcutsModal } from "./ShortcutsModal";
import { useScrollMemory } from "./useScrollMemory";

const WelcomeView = lazy(() => import("../welcome/WelcomeView"));
// The reference pages share one layout and load on demand.
const references: Record<
  string,
  { View: ReturnType<typeof lazy>; loading: string; className: string }
> = {
  notation: {
    View: lazy(() => import("../notation/NotationView")),
    loading: "Loading notation guide…",
    className: "page",
  },
  glossary: {
    View: lazy(() => import("../glossary/GlossaryView")),
    loading: "Loading glossary…",
    className: "page",
  },
  bibliography: {
    View: lazy(() => import("../bibliography/BibliographyView")),
    loading: "Loading bibliography…",
    className: "page page-bib",
  },
};

class PageBoundary extends Component<
  { children: ReactNode },
  { failed: boolean }
> {
  state = { failed: false };
  static getDerivedStateFromError() {
    return { failed: true };
  }
  render() {
    return this.state.failed ? (
      <p role="alert">The notation guide did not load. Reload to try again.</p>
    ) : (
      this.props.children
    );
  }
}

export function App() {
  const [url, navigate] = useState(address);
  const {
    path: pagePath,
    id,
    anchor,
    params,
  } = useMemo(() => parseAddress(url), [url]);
  const n = byId.get(id);
  const [lastChapter, setLastChapter] = useStored<string>(
    "lastChapter",
    "scaling",
  );
  const [shortcutsOpen, setShortcutsOpen] = useState(false);
  const [notes, setNotes] = useStored<Note[]>("notes", []);
  const [progress, setProgress] = useStored<Progress>("progress", {});
  const [storedView, setStoredView] = useStored<View>("view", firstView);
  const urlView = params.get("view");
  const view: View = isView(urlView) ? urlView : storedView;
  const setView = setStoredView;
  const [dark, theme] = useStored(
    "dark",
    matchMedia("(prefers-color-scheme: dark)").matches,
  );
  const search = useSearch(notes, progress);
  useEffect(() => {
    const change = async () => {
      search.reset();
      const target = address();
      const targetId = target.split("?")[0].split("/")[0];
      if (!pending(targetId)) {
        navigate(target);
        return;
      }
      await load(target);
      if (target === address()) navigate(target);
    };
    const keys = (e: KeyboardEvent) => {
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") {
        e.preventDefault();
        search.openPalette();
        return;
      }
      if (e.key === "Escape") {
        search.escape();
        setShortcutsOpen(false);
      }
      const target = e.target as HTMLElement | null;
      const typing =
        !!target &&
        (/INPUT|TEXTAREA|SELECT/.test(target.tagName) ||
          target.isContentEditable);
      if (e.key === "?" && !typing) {
        e.preventDefault();
        setShortcutsOpen((v) => !v);
        return;
      }
      if (e.key === "/" && !typing) {
        e.preventDefault();
        search.focus();
      }
    };
    window.addEventListener("hashchange", change);
    window.addEventListener("keydown", keys);
    return () => {
      window.removeEventListener("hashchange", change);
      window.removeEventListener("keydown", keys);
    };
  }, []);
  // Records the visit.
  useLayoutEffect(() => {
    localStorage.setItem("last", location.hash);
    if (n) {
      localStorage.setItem("focus", JSON.stringify(id));
      setLastChapter(id);
    }
    if (id === "map" && isView(urlView) && urlView !== storedView) {
      setStoredView(urlView);
    }
    document.title = (n?.title ?? "ML Atlas") + " • " + parts.length + " parts";
    if (n && written(id))
      setProgress((now) => (now[id] ? now : { ...now, [id]: ["reading"] }));
  }, [pagePath]);
  useScrollMemory(pagePath, anchor);
  useEffect(() => {
    document.documentElement.dataset.theme = dark ? "dark" : "light";
  }, [dark]);
  const reference = Object.hasOwn(references, id) ? references[id] : undefined;
  return (
    <>
      <Header
        page={id}
        inChapter={!!n}
        lastChapter={byId.has(lastChapter) ? lastChapter : "scaling"}
        search={search.box}
        dark={dark}
        toggleDark={() => theme(!dark)}
        shortcutsOpen={shortcutsOpen}
        toggleShortcuts={() => setShortcutsOpen((v) => !v)}
      />
      {search.panel}
      {id === "welcome" ? (
        <PageBoundary>
          <Suspense fallback={<p className="page">Loading…</p>}>
            <WelcomeView />
          </Suspense>
        </PageBoundary>
      ) : id === "notes" ? (
        <div className="page">
          <Notebook
            notes={notes}
            setNotes={setNotes}
            progress={progress}
            setProgress={setProgress}
          />
        </div>
      ) : reference ? (
        <article className={reference.className}>
          <PageBoundary>
            <Suspense fallback={<p>{reference.loading}</p>}>
              <reference.View />
            </Suspense>
          </PageBoundary>
        </article>
      ) : n ? (
        <ReaderPage
          n={n}
          view={view}
          notes={notes}
          setNotes={setNotes}
          progress={progress}
          setProgress={setProgress}
        />
      ) : (
        <Atlas
          view={view}
          setView={setView}
          params={params}
          progress={progress}
          noted={new Set(notes.map((k) => k.chapter))}
        />
      )}
      <ShortcutsModal
        open={shortcutsOpen}
        onClose={() => setShortcutsOpen(false)}
      />
    </>
  );
}

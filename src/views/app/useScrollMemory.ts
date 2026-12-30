// Returns each page to where the reader left it, or to the section in its address.
import { useLayoutEffect } from "react";

export function useScrollMemory(pagePath: string, anchor: string | undefined) {
  // A layout effect drops the old scroll listener before the shorter or longer
  // new page can move the scroll position and save it for the wrong chapter.
  useLayoutEffect(() => {
    const key = "scroll:" + pagePath;
    window.scrollTo(0, Number(sessionStorage.getItem(key) ?? 0));
    let cancelled = false;
    if (anchor) {
      document.getElementById(anchor)?.scrollIntoView();
      document.fonts?.ready.then(() => {
        if (!cancelled) document.getElementById(anchor)?.scrollIntoView();
      });
    }
    let raf = 0;
    let timer: number | undefined;
    let pending: number | null = null;
    const write = () => {
      if (pending !== null) {
        sessionStorage.setItem(key, String(pending));
        pending = null;
      }
    };
    const flush = () => {
      if (raf) {
        cancelAnimationFrame(raf);
        raf = 0;
      }
      if (timer !== undefined) {
        clearTimeout(timer);
        timer = undefined;
      }
      write();
    };
    const save = () => {
      pending = scrollY;
      if (!raf && timer === undefined) {
        raf = requestAnimationFrame(() => {
          raf = 0;
          timer = window.setTimeout(() => {
            timer = undefined;
            write();
          }, 150);
        });
      }
    };
    window.addEventListener("scroll", save, { passive: true });
    window.addEventListener("pagehide", flush);
    return () => {
      cancelled = true;
      window.removeEventListener("scroll", save);
      window.removeEventListener("pagehide", flush);
      flush();
    };
  }, [pagePath]);
}

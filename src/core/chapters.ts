// The text of each chapter, fetched the first time a page needs it.
import type { ComponentType } from "react";

type Content = ComponentType<{ components: Record<string, unknown> }>;
const files = import.meta.glob<Content>("../../book/chapters/*.mdx", {
  import: "default",
});
const loaded = new Map<string, Content>();
// A page appears only after its chapter has loaded, so scrolling, section links
// and note anchors always run against the full text.
export function load(url: string) {
  const id = url.split("?")[0].split("/")[0];
  const file = files["../../book/chapters/" + id + ".mdx"];
  if (!file || loaded.has(id)) return Promise.resolve();
  return (async () => {
    try {
      loaded.set(id, await file());
      sessionStorage.removeItem("reloaded");
    } catch {
      // An update replaces the cached files of a page that is still open.
      // One reload moves that page to the new files.
      if (!sessionStorage.getItem("reloaded")) {
        sessionStorage.setItem("reloaded", id);
        location.reload();
        await new Promise(() => {});
      }
    }
  })();
}
// Silent background prefetch — never reloads the page if a future chunk fails.
export function prefetch(id: string) {
  const file = files["../../book/chapters/" + id + ".mdx"];
  if (!file || loaded.has(id)) return;
  file().then(
    (mod) => loaded.set(id, mod),
    () => {},
  );
}

// The text of a chapter that has loaded, and whether one still has to.
export const contentOf = (id: string) => loaded.get(id);
export const pending = (id: string) =>
  !!files["../../book/chapters/" + id + ".mdx"] && !loaded.has(id);

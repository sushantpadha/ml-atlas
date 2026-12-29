import { readdirSync, readFileSync } from "node:fs";
import { offline } from "./offline.ts";
import { defineConfig } from "vite";
import mdx from "@mdx-js/rollup";
import math from "remark-math";
import gfm from "remark-gfm";
import katex from "rehype-katex";
import highlight from "rehype-highlight";
// MDX puts "<summary>question</summary> answer" in one paragraph, and a browser
// only accepts a summary that is a direct child of its details.
function unwrapSummary() {
  return function visit(node: any) {
    if (node.name === "details")
      node.children = node.children.flatMap((child: any) => {
        const [first, ...rest] = child.children ?? [];
        return child.tagName === "p" && first?.name === "summary"
          ? [first, { ...child, children: rest }]
          : [child];
      });
    node.children?.forEach(visit);
  };
}

export default defineConfig({
  base: "./",
  plugins: [
    offline(),
    {
      name: "atlas-prose",
      resolveId(id) {
        if (id === "virtual:outlines" || id === "virtual:prose")
          return "\0" + id;
      },
      load(id) {
        const outlines = id === "\0virtual:outlines";
        if (!outlines && id !== "\0virtual:prose") return;
        const files = readdirSync("src/chapters").filter((file) =>
          file.endsWith(".mdx"),
        );
        const chapters = files.map((file) => {
          const path = "src/chapters/" + file;
          this.addWatchFile(path);
          const text = readFileSync(path, "utf8");
          return [
            file.slice(0, -4),
            outlines
              ? Array.from(
                  text.matchAll(/<Section id="([^"]+)" title="([^"]+)"/g),
                  (m) => [m[1], m[2]],
                )
              : text,
          ];
        });
        return "export default " + JSON.stringify(Object.fromEntries(chapters));
      },
    },
    mdx({
      // Leave .md files alone, because notation.md is imported as raw text.
      mdExtensions: [],
      remarkPlugins: [math, gfm],
      rehypePlugins: [unwrapSummary, [katex, { strict: "error" }], highlight],
    }),
  ],
});

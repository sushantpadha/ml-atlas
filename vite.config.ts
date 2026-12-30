import { readdirSync, readFileSync } from "node:fs";
import { resolve } from "node:path";
import { offline } from "./offline.ts";
import { collectOccurrences } from "./tools/glossary-hits.ts";
import {
  bibtex,
  bookFiles,
  citeSources,
  citingFolders,
} from "./tools/citations.ts";
import {
  exercisesDir,
  orderFile,
  plansDir,
  readBook,
  sourcesFile,
} from "./src/core/book.ts";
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

// Prose words of one chapter. Code blocks, drawings, tags and link addresses
// are left out, and each math expression counts as one word.
function countWords(text: string) {
  const prose = text
    .replace(/^[ \t]*(```|~~~)[\s\S]*?^[ \t]*\1/gm, " ")
    .replace(/<svg\b[\s\S]*?<\/svg>/g, " ")
    // Inline code may hold "$" or "<", which must not read as math or a tag.
    .replace(/`([^`\n]*)`/g, (_, code) => code.replace(/[$<>{}]/g, ""))
    .replace(/\$\$[\s\S]*?\$\$/g, " x ")
    .replace(/(?<!\\)\$(?:\\[\s\S]|[^$\\])+\$/g, "x")
    .replace(/\{\/\*[\s\S]*?\*\/\}/g, " ")
    .replace(/<\/?[A-Za-z](?:"[^"]*"|'[^']*'|\{[^{}]*\}|[^<>"'{}])*>/g, " ")
    .replace(/\]\([^()\s]*(?:\([^()\s]*\)[^()\s]*)*\)/g, "]");
  return prose.split(/\s+/).filter((word) => /[\p{L}\p{N}]/u.test(word)).length;
}

// Add lazy loading and async decoding to both HTML and MDX JSX chapter images.
function lazyImages() {
  return function visit(node: any) {
    if (node.tagName === "img") {
      node.properties ??= {};
      node.properties.loading ??= "lazy";
      node.properties.decoding ??= "async";
    } else if (
      (node.type === "mdxJsxFlowElement" ||
        node.type === "mdxJsxTextElement") &&
      node.name === "img"
    ) {
      node.attributes ??= [];
      const has = (name: string) =>
        node.attributes.some((a: any) => a?.name === name);
      if (!has("loading"))
        node.attributes.push({
          type: "mdxJsxAttribute",
          name: "loading",
          value: "lazy",
        });
      if (!has("decoding"))
        node.attributes.push({
          type: "mdxJsxAttribute",
          name: "decoding",
          value: "async",
        });
    }
    node.children?.forEach(visit);
  };
}

export default defineConfig({
  base: "./",
  plugins: [
    offline(),
    {
      // The browser gets the data of src/core/book.ts instead of the code that reads it.
      name: "atlas-book",
      enforce: "pre",
      load(id) {
        if (id !== resolve("src/core/book.ts")) return;
        const book = readBook();
        // The pages outside the bibliography show only what a plan or an edge names.
        const named = new Set([
          ...book.chapters.flatMap((c) => c.sources),
          ...book.edges.flatMap((e) => e.source ?? []),
        ]);
        book.sources = Object.fromEntries(
          Object.entries(book.sources).filter(([id]) => named.has(id)),
        );
        return "export const book = " + JSON.stringify(book);
      },
      // Reload when a plan or exercise file is added, changed or removed.
      hotUpdate({ file }) {
        if (
          ![orderFile, sourcesFile, plansDir, exercisesDir].some((path) =>
            file.startsWith(resolve(path)),
          )
        )
          return;
        const module = this.environment.moduleGraph.getModuleById(
          resolve("src/core/book.ts"),
        );
        return module && [module];
      },
    },
    {
      // The bibliography page's list and its BibTeX, both made from the book's files.
      name: "atlas-bibliography",
      resolveId(id) {
        if (/^virtual:(bibliography|bibtex)$/.test(id)) return "\0" + id;
      },
      load(id) {
        if (!/^\0virtual:(bibliography|bibtex)$/.test(id)) return;
        const book = readBook();
        const plans = book.chapters.map((c) => `${plansDir}/${c.id}.md`);
        for (const file of [sourcesFile, ...plans, ...bookFiles()])
          this.addWatchFile(resolve(file));
        if (id.endsWith("bibtex")) {
          const entries = Object.keys(book.sources)
            .sort()
            .map((key) => [key, bibtex(key, book.sources[key])]);
          return (
            "export default " + JSON.stringify(Object.fromEntries(entries))
          );
        }
        return "export default " + JSON.stringify(citeSources(book).list);
      },
      // Also reload for a file that did not exist at the last load, or is gone.
      hotUpdate({ file, modules }) {
        const inputs = [orderFile, sourcesFile, plansDir].concat(
          citingFolders.map(([folder]) => folder),
        );
        const read = inputs.some(
          (path) =>
            file === resolve(path) || file.startsWith(resolve(path) + "/"),
        );
        if (!read) return;
        const own = ["bibliography", "bibtex"].flatMap(
          (name) =>
            this.environment.moduleGraph.getModuleById("\0virtual:" + name) ??
            [],
        );
        return [...modules, ...own];
      },
    },
    {
      name: "atlas-prose",
      resolveId(id) {
        if (/^virtual:(outlines|words|prose|glossary)$/.test(id))
          return "\0" + id;
      },
      load(id) {
        const kind = /^\0virtual:(outlines|words|prose|glossary)$/.exec(
          id,
        )?.[1];
        if (!kind) return;
        const chaptersDir = resolve("book/chapters");
        const files = readdirSync(chaptersDir).filter((file) =>
          file.endsWith(".mdx"),
        );
        if (kind === "glossary") {
          const glossaryPath = resolve("book/glossary.json");
          this.addWatchFile(glossaryPath);
          const chapters = files.map((file): [string, string] => {
            const path = resolve(chaptersDir, file);
            this.addWatchFile(path);
            return [file.slice(0, -4), readFileSync(path, "utf8")];
          });
          const entries = JSON.parse(readFileSync(glossaryPath, "utf8"));
          return (
            "export default " +
            JSON.stringify(collectOccurrences(entries, chapters))
          );
        }
        const chapters = files.map((file) => {
          const path = resolve(chaptersDir, file);
          this.addWatchFile(path);
          const text = readFileSync(path, "utf8");
          return [
            file.slice(0, -4),
            kind === "outlines"
              ? Array.from(
                  text.matchAll(/<Section id="([^"]+)" title="([^"]+)"/g),
                  (m) => [m[1], m[2]],
                )
              : kind === "words"
                ? countWords(text)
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
      rehypePlugins: [
        unwrapSummary,
        lazyImages,
        [katex, { strict: "error" }],
        highlight,
      ],
    }),
  ],
});

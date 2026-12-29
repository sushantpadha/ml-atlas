import { readdirSync, readFileSync } from "node:fs";
import { resolve } from "node:path";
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

// Collect build-time section occurrences for every glossary entry and alias.
function escapeRegex(s: string) {
  return s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
}
function collectGlossary(
  files: string[],
  chaptersDir: string,
  addWatchFile: (p: string) => void,
) {
  const glossaryPath = resolve("src/glossary.json");
  addWatchFile(glossaryPath);
  const entries = JSON.parse(readFileSync(glossaryPath, "utf8")) as {
    id: string;
    term: string;
    aliases: string[];
  }[];
  const matchers = entries.map((e) => {
    const terms = [e.term, ...e.aliases]
      .filter(Boolean)
      .sort((a, b) => b.length - a.length)
      .map(escapeRegex);
    return {
      id: e.id,
      re: new RegExp(`\\b(?:${terms.join("|")})\\b`, "gi"),
    };
  });
  const result: Record<
    string,
    { chapter: string; section: string; title: string; count: number }[]
  > = Object.fromEntries(entries.map((e) => [e.id, []]));
  for (const file of files) {
    const chapter = file.slice(0, -4);
    const raw = readFileSync(resolve(chaptersDir, file), "utf8");
    const sections = Array.from(
      raw.matchAll(/<Section id="([^"]+)" title="([^"]+)"[^>]*>([\s\S]*?)<\/Section>/g),
    );
    for (const [, section, title, body] of sections) {
      const cleaned = body
        .replace(/^[ \t]*(```|~~~)[\s\S]*?^[ \t]*\1/gm, " ")
        .replace(/<svg\b[\s\S]*?<\/svg>/g, " ")
        .replace(/<\/?[A-Za-z][^>]*>/g, " ");
      for (const m of matchers) {
        const hits = cleaned.match(m.re);
        if (hits && hits.length > 0) {
          result[m.id].push({ chapter, section, title, count: hits.length });
        }
      }
    }
  }
  return result;
}

export default defineConfig({
  base: "./",
  plugins: [
    offline(),
    {
      name: "atlas-prose",
      resolveId(id) {
        if (/^virtual:(outlines|words|prose|glossary|status)$/.test(id))
          return "\0" + id;
      },
      load(id) {
        const kind = /^\0virtual:(outlines|words|prose|glossary|status)$/.exec(
          id,
        )?.[1];
        if (!kind) return;
        if (kind === "status") {
          const statusPath = resolve("docs/status.json");
          this.addWatchFile(statusPath);
          const raw = JSON.parse(readFileSync(statusPath, "utf8")) as Record<
            string,
            { status: "drafted" | "reviewed" | "done" }
          >;
          const statuses = Object.fromEntries(
            Object.entries(raw).map(([k, v]) => [k, v.status]),
          );
          return "export default " + JSON.stringify(statuses);
        }
        const chaptersDir = resolve("src/chapters");
        const files = readdirSync(chaptersDir).filter((file) =>
          file.endsWith(".mdx"),
        );
        if (kind === "glossary") {
          for (const file of files) this.addWatchFile(resolve(chaptersDir, file));
          return (
            "export default " +
            JSON.stringify(
              collectGlossary(files, chaptersDir, (p) => this.addWatchFile(p)),
            )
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

import { readdirSync, readFileSync } from "node:fs";
import { offline } from "./offline.ts";
import { defineConfig } from "vite";
import mdx from "@mdx-js/rollup";
import math from "remark-math";
import katex from "rehype-katex";
import highlight from "rehype-highlight";
export default defineConfig({
  base: "./",
  plugins: [
    offline(),
    {
      name: "atlas-prose",
      resolveId(id) {
        if (id === "virtual:chapters") return "\0" + id;
      },
      load(id) {
        if (id !== "\0virtual:chapters") return;
        const files = readdirSync("src/chapters").filter((file) =>
          file.endsWith(".mdx"),
        );
        const chapters = files.map((file) => {
          const path = "src/chapters/" + file;
          this.addWatchFile(path);
          return [file.slice(0, -4), readFileSync(path, "utf8")];
        });
        return "export default " + JSON.stringify(Object.fromEntries(chapters));
      },
    },
    mdx({
      remarkPlugins: [math],
      rehypePlugins: [[katex, { strict: "error" }], highlight],
    }),
  ],
});

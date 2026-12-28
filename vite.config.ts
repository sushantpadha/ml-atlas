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
    mdx({
      remarkPlugins: [math],
      rehypePlugins: [[katex, { strict: "error" }], highlight],
    }),
  ],
});

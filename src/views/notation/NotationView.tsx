import Markdown from "react-markdown";
import math from "remark-math";
import gfm from "remark-gfm";
import katex from "rehype-katex";
import notation from "../../../book/notation.md?raw";

export default function NotationView() {
  return (
    <Markdown remarkPlugins={[math, gfm]} rehypePlugins={[katex]}>
      {notation}
    </Markdown>
  );
}

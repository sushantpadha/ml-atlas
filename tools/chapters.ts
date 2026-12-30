import { book } from "../src/book";
import { strict as assert } from "node:assert";
import { existsSync, readFileSync, readdirSync } from "node:fs";
import { spawn } from "node:child_process";
import { byId } from "../src/graph";
import katex from "katex";
import ledger from "../book/sources.json";
const python = process.env.AIML_VENV_PATH
  ? process.env.AIML_VENV_PATH + "/bin/python"
  : existsSync(".venv/bin/python")
    ? ".venv/bin/python"
    : "python3";
const examples: { script: string; samples: string[] }[] = [];
const ids = new Set<string>();
for (const file of readdirSync("book/chapters").filter((name) =>
  name.endsWith(".mdx"),
)) {
  const id = file.slice(0, -4),
    node = byId.get(id);
  assert(node, id);
  const text = readFileSync("book/chapters/" + file, "utf8");
  const sections = [...text.matchAll(/<Section id="([^"]+)" title="([^"]+)"/g)];
  assert(
    sections.length &&
      new Set(sections.map((m) => m[1])).size === sections.length,
    id,
  );
  const review = book.exercises[id];
  if (review)
    for (const key of [
      ...review.prediction.map((p) => p.after),
      ...review.recall.map((r) => r.section),
    ]) {
      assert(
        sections.some((m) => m[1] === key),
        id + " invalid exercise target " + key,
      );
    }
  const withoutMath = text.replace(/(\$\$?)([\s\S]*?)(?<!\\)\1/g, "");
  assert(
    !withoutMath.replaceAll("\\$", "").includes("$"),
    id + " unmatched math delimiter",
  );
  for (const [, target, anchor] of text.matchAll(
    /#\/([\w-]+)(?:\/([\w-]+))?/g,
  )) {
    assert(
      byId.has(target) || ["map", "notation", "notes"].includes(target),
      "Unknown link " + target,
    );
    if (anchor)
      assert(
        readFileSync("book/chapters/" + target + ".mdx", "utf8").includes(
          '<Section id="' + anchor + '"',
        ),
        anchor,
      );
  }
  assert(
    !/\]\((?:#(?!\/)|\/)/.test(text),
    id + " links need #/ before the chapter id",
  );
  assert(
    !/[\x00-\x09\x0b-\x1f]/.test(text),
    id + " has a control character, often a LaTeX backslash lost to an escape",
  );
  for (const [, key] of text.matchAll(/<Ref id="([^"]+)"/g))
    assert(
      sections.some((m) => m[1] === key),
      id + " unknown section " + key,
    );
  for (const m of text.matchAll(/<Link id="([^"]+)"/g))
    assert(byId.has(m[1]), m[1]);
  for (const m of text.matchAll(/<Cite id="([^"]+)"/g))
    assert(Object.hasOwn(ledger, m[1]), m[1]);
  for (const m of text.matchAll(/(\$\$?)([\s\S]*?)(?<!\\)\1/g))
    katex.renderToString(m[2], {
      throwOnError: true,
      displayMode: m[1] === "$$",
    });
  assert(
    node.sources.length && text.includes("$") && text.includes("?"),
    id,
  );
  for (const m of text.matchAll(/~~~text\n([\s\S]*?)\n~~~/g))
    assert(m[1].split("\n").length < 20, id);
  for (const [, path] of text.matchAll(/<img[^>]*\ssrc="([^"]+)"/g))
    assert(existsSync("public/" + path), id + " missing image " + path);
  if (node.tier !== "short") assert(text.includes("<details>"), id);
  if (node.tier === "full")
    assert(text.split("<details>").length >= 4, id);
  const script = "checks/" + id + ".py";
  assert(existsSync(script), id);
  const samples: string[] = [];
  for (const m of text.matchAll(/~~~python\n([\s\S]*?)\n~~~/g)) {
    assert(
      readFileSync(script, "utf8").includes(m[1]),
      id + " sample differs from script",
    );
    samples.push(m[1]);
  }
  examples.push({ script, samples });
  ids.add(id);
}
for (const id of Object.keys(book.exercises))
  assert(ids.has(id), id + " has exercises but no text");
// Four at a time, since each process loads its own numpy or torch.
const workers = 4;
await Promise.all(
  Array.from({ length: workers }, (_, w) => {
    const share = examples.filter((_, i) => i % workers === w);
    return new Promise<void>((resolve, reject) => {
      const child = spawn(python, ["checks/examples.py"], {
        stdio: ["pipe", "ignore", "pipe"],
      });
      let stderr = "";
      child.stderr.on("data", (chunk) => (stderr += chunk));
      child.on("error", reject);
      child.on("close", (code) =>
        code === 0
          ? resolve()
          : reject(new Error(stderr || `examples.py exited with ${code}`)),
      );
      child.stdin.on("error", () => {}); // close reports a child that died early
      child.stdin.end(JSON.stringify(share));
    });
  }),
);
console.log(ids.size, "chapter scripts and samples passed");

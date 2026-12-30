// Where a note belongs in the text: its section, the quoted words and the text
// around them. A note moves with its passage when the chapter is edited.
import type { Note } from "../../core/storage";

export type SelectionAnchor = Pick<
  Note,
  "block" | "quote" | "prefix" | "suffix"
>;

function textNodes(section: Element): Text[] {
  const walker = document.createTreeWalker(section, NodeFilter.SHOW_TEXT, {
    acceptNode(node) {
      const parent = node.parentElement;
      return parent?.closest(
        "script, style, button, textarea, input, .atlas-notes",
      )
        ? NodeFilter.FILTER_REJECT
        : NodeFilter.FILTER_ACCEPT;
    },
  });
  const nodes: Text[] = [];
  while (walker.nextNode()) nodes.push(walker.currentNode as Text);
  return nodes;
}

function sectionText(section: Element) {
  const nodes = textNodes(section);
  return { nodes, text: nodes.map((node) => node.data).join("") };
}

function offsetIn(
  nodes: Text[],
  container: Node,
  offset: number,
): number | null {
  let total = 0;
  for (const node of nodes) {
    if (node === container) return total + offset;
    if (node.parentNode === container) {
      const children = Array.from(container.childNodes);
      const before = children.slice(0, offset);
      if (before.includes(node)) return total + node.length;
    }
    total += node.length;
  }
  return null;
}

function rangeAt(nodes: Text[], start: number, length: number): Range | null {
  const range = document.createRange();
  let cursor = 0;
  let began = false;
  for (const node of nodes) {
    const end = cursor + node.length;
    if (!began && start < end) {
      range.setStart(node, start - cursor);
      began = true;
    }
    if (began && start + length <= end) {
      range.setEnd(node, start + length - cursor);
      return range;
    }
    cursor = end;
  }
  return null;
}

export function locate(note: Note, section: Element): Range | null {
  if (!note.quote) return null;
  const { nodes, text } = sectionText(section);
  const candidates: number[] = [];
  let at = text.indexOf(note.quote);
  while (at !== -1) {
    candidates.push(at);
    at = text.indexOf(note.quote, at + 1);
  }
  if (candidates.length === 0) return null;
  let matches = candidates;
  if (note.prefix || note.suffix) {
    matches = candidates.filter(
      (start) =>
        (!note.prefix ||
          text.slice(Math.max(0, start - note.prefix.length), start) ===
            note.prefix) &&
        (!note.suffix ||
          text.slice(
            start + note.quote.length,
            start + note.quote.length + note.suffix.length,
          ) === note.suffix),
    );
  }
  // Never attach a note to an arbitrary copy of an ambiguous quote.
  if (matches.length === 1)
    return rangeAt(nodes, matches[0], note.quote.length);
  if (matches.length === 0 && candidates.length === 1)
    return rangeAt(nodes, candidates[0], note.quote.length);
  return null;
}

export function selectionAnchor(article: HTMLElement): SelectionAnchor | null {
  const selection = window.getSelection();
  if (!selection || selection.isCollapsed || selection.rangeCount === 0)
    return null;
  const range = selection.getRangeAt(0);
  const start = (
    range.startContainer.nodeType === Node.ELEMENT_NODE
      ? (range.startContainer as Element)
      : range.startContainer.parentElement
  )?.closest("section[id]");
  const end = (
    range.endContainer.nodeType === Node.ELEMENT_NODE
      ? (range.endContainer as Element)
      : range.endContainer.parentElement
  )?.closest("section[id]");
  if (!start || start !== end || !article.contains(start)) return null;
  const { nodes, text } = sectionText(start);
  const from = offsetIn(nodes, range.startContainer, range.startOffset);
  const to = offsetIn(nodes, range.endContainer, range.endOffset);
  if (from === null || to === null || from >= to) return null;
  const raw = text.slice(from, to);
  const quote = raw.trim();
  if (!quote) return null;
  const begin = from + raw.indexOf(quote);
  return {
    block: start.id,
    quote,
    prefix: text.slice(Math.max(0, begin - 40), begin),
    suffix: text.slice(begin + quote.length, begin + quote.length + 40),
  };
}

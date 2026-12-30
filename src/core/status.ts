import { book } from "./book";
import outlines from "virtual:outlines";
// The section list of a written chapter, or undefined for a planned one.
export const written = (id: string) => outlines[id];
export type ChapterStatus = "planned" | "drafted" | "reviewed" | "done";
export const statusOrder: ChapterStatus[] = [
  "planned",
  "drafted",
  "reviewed",
  "done",
];
export const statusInfo: Record<
  ChapterStatus,
  { label: string; summary: string }
> = {
  planned: {
    label: "Planned",
    summary: "Not written yet — outline, question, and starting sources only",
  },
  drafted: {
    label: "Drafted",
    summary: "Written chapter awaiting verification and technical review",
  },
  reviewed: {
    label: "Reviewed",
    summary: "Checks passed in book/reviews/; awaiting final sign-off",
  },
  done: {
    label: "Done",
    summary: "Reviewed, verified, and signed off",
  },
};
const statuses = new Map(book.chapters.map((c) => [c.id, c.status]));
export const chapterStatus = (id: string): ChapterStatus =>
  statuses.get(id) ?? "planned";

import { book } from "./book";
import {
  statusInfo,
  statusOrder,
  type ChapterStatus,
} from "./workflow";
import outlines from "virtual:outlines";
export { statusInfo, statusOrder, type ChapterStatus };
// The section list of a written chapter, or undefined for an unwritten one.
export const written = (id: string) => outlines[id];
const statuses = new Map(book.chapters.map((c) => [c.id, c.status]));
export const chapterStatus = (id: string): ChapterStatus =>
  statuses.get(id) ?? "planned";

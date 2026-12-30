export const statusOrder = [
  "planned",
  "researched",
  "drafted",
  "checked",
  "connected",
  "reviewed",
  "published",
  "done",
] as const;

export type ChapterStatus = (typeof statusOrder)[number];

export type ReviewVerdict = "CHECKED" | "PASS";

export const statusInfo: Record<
  ChapterStatus,
  { label: string; summary: string }
> = {
  planned: {
    label: "Planned",
    summary: "The outline is ready. Writing has yet to start.",
  },
  researched: {
    label: "Researched",
    summary: "Research is ready for drafting.",
  },
  drafted: {
    label: "Drafted",
    summary: "Written draft awaiting fact and code checks",
  },
  checked: {
    label: "Checked",
    summary: "Checks passed. Links and exercises come next.",
  },
  connected: {
    label: "Connected",
    summary: "Links and exercises considered. Ready for review.",
  },
  reviewed: {
    label: "Reviewed",
    summary: "Review passed. Ready to join the book.",
  },
  published: {
    label: "Published",
    summary: "Included in the book. Awaiting owner sign-off.",
  },
  done: {
    label: "Owner approved",
    summary: "Owner approved",
  },
};

export const isChapterStatus = (value: string): value is ChapterStatus =>
  (statusOrder as readonly string[]).includes(value);

// Only planned and researched chapters lack text in book/chapters/.
export const statusHasText = (status: ChapterStatus): boolean =>
  status !== "planned" && status !== "researched";

export const requiredReviewVerdict = (
  status: ChapterStatus,
): ReviewVerdict | undefined => {
  if (status === "checked" || status === "connected") return "CHECKED";
  if (status === "reviewed" || status === "published" || status === "done")
    return "PASS";
  return undefined;
};

export const reviewMatchesStatus = (
  status: ChapterStatus,
  reviewText: string,
): boolean => {
  const verdict = requiredReviewVerdict(status);
  if (!verdict) return true;
  return new RegExp(`^${verdict}\\b`).test(reviewText);
};

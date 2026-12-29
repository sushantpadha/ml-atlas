declare module "virtual:outlines" {
  const outlines: Record<string, [id: string, title: string][]>;
  export default outlines;
}
declare module "virtual:words" {
  const words: Record<string, number>;
  export default words;
}
declare module "virtual:prose" {
  const prose: Record<string, string>;
  export default prose;
}
declare module "virtual:glossary" {
  export type GlossaryHit = {
    chapter: string;
    section: string;
    title: string;
    count: number;
  };
  const glossary: Record<string, GlossaryHit[]>;
  export default glossary;
}
declare module "virtual:status" {
  const status: Record<string, "drafted" | "reviewed" | "done">;
  export default status;
}

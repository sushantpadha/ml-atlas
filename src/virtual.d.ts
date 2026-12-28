declare module "virtual:outlines" {
  const outlines: Record<string, [id: string, title: string][]>;
  export default outlines;
}
declare module "virtual:prose" {
  const prose: Record<string, string>;
  export default prose;
}

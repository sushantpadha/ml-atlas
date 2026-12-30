// Canonical symbol table matching book/notation.md, with plain-ASCII search aliases.
export type SymbolEntry = {
  symbol: string;
  aliases: string[];
  meaning: string;
  chapterId?: string;
};

export const symbols: SymbolEntry[] = [
  { symbol: "B", aliases: ["batch", "b"], meaning: "Examples in the physical batch", chapterId: "shapes" },
  { symbol: "N", aliases: ["tokens", "seq", "n"], meaning: "Tokens in one sequence", chapterId: "tokens" },
  { symbol: "d", aliases: ["width", "d_model", "dmodel"], meaning: "Model width", chapterId: "embeddings" },
  { symbol: "h", aliases: ["heads", "n_heads"], meaning: "Number of attention heads", chapterId: "heads" },
  { symbol: "d_h", aliases: ["dh", "d_h", "head dim"], meaning: "Width of a query or key in one head (d / h)", chapterId: "scaling" },
  { symbol: "Q, K, V", aliases: ["qkv", "query", "key", "value", "q", "k", "v"], meaning: "Queries, keys, and values", chapterId: "attention" },
  { symbol: "τ", aliases: ["tau", "τ", "temp", "temperature", "logit scale"], meaning: "CLIP temperature. The logit scale is 1/τ.", chapterId: "temperature" },
  { symbol: "T", aliases: ["temp", "temperature", "distillation"], meaning: "Distillation temperature", chapterId: "soft-labels" },
  { symbol: "log", aliases: ["ln", "log", "natural log"], meaning: "Natural logarithm", chapterId: "infonce" },
];

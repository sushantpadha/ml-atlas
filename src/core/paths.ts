import { byId, route, type Chapter } from "./graph";

export type View = "llm" | "tour" | "all";
export const isView = (v: string | null): v is View =>
  v === "llm" || v === "tour" || v === "all";

// Chapters in reading order. Every prerequisite in Parts 3 and 7 comes before the chapter that needs it.
const llm: [stage: string, ids: string[]][] = [
  [
    "Attention and the block",
    [
      "tokens",
      "embeddings",
      "attention",
      "scaling",
      "heads",
      "masks",
      "positions",
      "transformer-mlp",
      "block",
    ],
  ],
  [
    "Language models",
    ["gpt", "tokenisers", "bpe", "decoding", "decoder-sampling"],
  ],
  [
    "Changes to the block",
    ["rope", "rmsnorm", "swiglu", "kv-cache", "mqa", "gqa", "mla", "moe"],
  ],
  [
    "Pretraining at scale",
    [
      "pretraining-data",
      "kaplan-scaling",
      "chinchilla",
      "scaling-after-chinchilla",
    ],
  ],
  [
    "Evaluation and scaling claims",
    ["evaluation", "contamination", "emergence"],
  ],
  [
    "Training on feedback",
    ["sft", "lora", "reward-models", "policy-gradients", "ppo", "rlhf", "dpo"],
  ],
  [
    "Reasoning",
    [
      "chain-of-thought",
      "self-consistency",
      "verifiers",
      "process-rewards",
      "search",
      "test-time-compute",
      "rlvr",
      "grpo",
      "o1-generation",
      "r1-generation",
      "reasoning-after-r1",
    ],
  ],
  [
    "Serving and use",
    [
      "prefill-decode",
      "continuous-batching",
      "paged-attention",
      "speculative-decoding",
      "long-context",
      "rag",
      "agents-tools",
      "frontier-today",
    ],
  ],
];

type Path = {
  title: string;
  short: string;
  stages: [title: string, chapters: Chapter[]][];
  stops: Chapter[];
};
const stages = llm.map(([title, ids]): [string, Chapter[]] => [
  title,
  ids.map((id) => byId.get(id)!),
]);
const tourMilestones: [title: string, start: number, end: number][] = [
  ["Start & Foundations", 0, 18],
  ["Attention & ViT", 18, 37],
  ["Contrastive & CLIP", 37, 48],
  ["Compression & Distillation", 48, 60],
  ["TinyCLIP Paper & Code", 60, 62],
  ["GPUs & Optimisers", 62, 79],
  ["Experiment & Results", 79, route.length],
];
const tourStages: [string, Chapter[]][] = tourMilestones.map(
  ([title, start, end]) => [title, route.slice(start, end)],
);
const tour: Path = {
  title: "TinyCLIP tour",
  short: "Tour",
  stages: tourStages,
  stops: route,
};
// "All chapters" keeps the tour numbers, because teal marks the tour in every view.
export const paths: Record<View, Path> = {
  llm: {
    title: "Attention → Modern LLMs",
    short: "Modern LLMs",
    stages,
    stops: stages.flatMap(([, chapters]) => chapters),
  },
  tour,
  all: tour,
};

// Before this view existed, "tour" held true or false for anyone who had opened the map.
export function firstView(): View {
  const saved = localStorage.getItem("tour");
  return saved === "true" ? "tour" : saved === "false" ? "all" : "llm";
}

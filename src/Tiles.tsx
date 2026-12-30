import { useState } from "react";
export default function Tiles() {
  const [step, set] = useState(0);
  const [fix, correct] = useState(true);
  const scores = [2, 1, 4],
    values = [3, 0, 6];
  const m = step ? 4 : 2;
  const masses = scores
    .slice(0, step ? 3 : 2)
    .map((s, i) => Math.exp(s - (i < 2 && !fix ? 2 : m)));
  const z = masses.reduce((a, b) => a + b);
  const u = masses.reduce((sum, w, i) => sum + w * values[i], 0);
  return (
    <figure>
      <div className="steps">
        <button aria-pressed={!step} onClick={() => set(0)}>
          First tile
        </button>
        <button aria-pressed={!!step} onClick={() => set(1)}>
          Add score 4
        </button>
      </div>
      <svg
        viewBox="0 0 420 156"
        role="img"
        aria-label="Mass and probability of each score"
      >
        <text x="0" y="20">
          Score
        </text>
        <text x="75" y="20">
          Mass at maximum {m}
        </text>
        <text x="420" y="20" textAnchor="end">
          Probability
        </text>
        {masses.map((w, i) => (
          <g key={i} transform={"translate(0," + (50 + 40 * i) + ")"}>
            <text x="12">{scores[i]}</text>
            <rect
              x="75"
              y="-14"
              width={150 * w}
              height="16"
              rx="2"
              fill="var(--link)"
            />
            <text x="240">{w.toFixed(4)}</text>
            <text x="420" textAnchor="end">
              {((100 * w) / z).toFixed(2)}%
            </text>
          </g>
        ))}
      </svg>
      <div aria-live="polite">
        Values 3, 0, 6 · Total mass {z.toFixed(4)} · Weighted sum {u.toFixed(4)} · Output{" "}
        {(u / z).toFixed(4)}
      </div>
      <label>
        <input
          type="checkbox"
          checked={fix}
          onChange={(e) => correct(e.target.checked)}
        />{" "}
        Rescale the old tile
      </label>
      <figcaption>
        {!step
          ? "Both scores use 2 as their reference."
          : fix
            ? "The old bars shrink together. Their ratio stays fixed."
            : "Incorrect result. The first two bars still use 2, while the new bar uses 4."}
      </figcaption>
    </figure>
  );
}

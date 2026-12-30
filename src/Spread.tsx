import { useState } from "react";
export default function Spread() {
  const [power, set] = useState(6);
  const d = 2 ** power;
  return (
    <figure>
      <label>
        Head width <b>{d}</b>
        <input
          min="0"
          max="8"
          type="range"
          aria-valuetext={d + " coordinates"}
          value={power}
          onChange={(e) => set(+e.target.value)}
        />
      </label>
      <output className="sr" aria-live="polite">
        {[Math.sqrt(d), 1].map((a, i) => {
          const mass = [1, Math.exp(-a), Math.exp(-2 * a)];
          return (
            (i ? "Scaled" : "Unscaled") +
            " probabilities for A, B and C " +
            mass
              .map(
                (x) =>
                  ((100 * x) / mass.reduce((x, y) => x + y)).toFixed(2) + "%",
              )
              .join(", ") +
            ". "
          );
        })}
      </output>
      <svg
        viewBox="0 0 420 224"
        role="img"
        aria-label="Probabilities before and after scaling"
      >
        {[Math.sqrt(d), 1].map((a, i) => {
          const mass = [1, Math.exp(-a), Math.exp(-2 * a)];
          return (
            <g key={i} transform={"translate(0," + i * 112 + ")"}>
              <text x="0" y="16" fontWeight="600">
                {i ? "Scaled" : "Unscaled"} · scores {a.toFixed(2)}, 0, −
                {a.toFixed(2)}
              </text>
              {mass.map((m, j) => {
                const p = m / mass.reduce((x, y) => x + y);
                return (
                  <g key={j} transform={"translate(0," + (33 + 25 * j) + ")"}>
                    <text y="10">{"ABC"[j]}</text>
                    <rect
                      x="25"
                      width="305"
                      height="11"
                      rx="3"
                      fill="color-mix(in srgb, var(--ink) 12%, transparent)"
                    />
                    <rect
                      x="25"
                      width={305 * p}
                      height="11"
                      rx="3"
                      fill="var(--link)"
                    />
                    <text x="415" textAnchor="end" y="11">
                      {(100 * p).toFixed(2)}%
                    </text>
                  </g>
                );
              })}
            </g>
          );
        })}
      </svg>
      <figcaption>
        Three illustrative scores sit one standard deviation above the mean, at
        the mean and one below. The bars show computed probabilities. The score
        positions are chosen, not sampled.
      </figcaption>
    </figure>
  );
}

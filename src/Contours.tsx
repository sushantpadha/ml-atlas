import { useState } from "react";
export default function Contours() {
  const [quarter, set] = useState(1);
  const a = quarter / 4;
  const value = (2 - a) ** 2 + 2 * (1 - a) ** 2;
  return (
    <figure className="contours">
      <svg
        viewBox="0 0 360 260"
        aria-label={
          "Loss contours. The step ends at " +
          (2 - a) +
          ", " +
          (1 - a) +
          " with loss " +
          value
        }
        role="img"
      >
        <path d="M8 131H350 M180 10V250" stroke="var(--line)" />
        {[1, 3, 6, 9].map((level) => (
          <g key={level}>
            <ellipse
              cx="180"
              cy="131"
              rx={48 * Math.sqrt(level)}
              ry={48 * Math.sqrt(level / 2)}
              fill="none"
              stroke={level === 6 ? "var(--ink)" : "var(--muted)"}
              strokeWidth={level === 6 ? 1.8 : 1}
            />
            <text x={180 - 48 * Math.sqrt(level) - 12} y="127">
              {level}
            </text>
          </g>
        ))}
        <path d="M276 83L132 227" stroke="var(--muted)" strokeDasharray="3 4" />
        <path
          d={"M276 83L" + (276 - 48 * a) + " " + (83 + 48 * a)}
          stroke="var(--link)"
          strokeWidth="3"
        />
        <circle cx="276" cy="83" r="4" />
        <path d="M280 80L304 52" stroke="var(--ink)" fill="none" />
        <text x="295" y="47">
          Start
        </text>
        <circle
          cx={276 - 48 * a}
          cy={83 + 48 * a}
          r="6"
          fill="var(--link)"
          stroke="var(--paper)"
          strokeWidth="2"
        />
        <circle cx="180" cy="131" r="3" />
        <text x="180" y="119" fontSize="12" textAnchor="middle">
          Minimum
        </text>
      </svg>
      <label>
        Subtract {a} from each coordinate
        <input
          type="range"
          min="0"
          max="12"
          value={quarter}
          aria-valuetext={String(a)}
          onChange={(e) => set(+e.target.value)}
        />
      </label>
      <output aria-live="polite">
        Predicted loss {6 - 8 * a} · Actual loss {value}
      </output>
      <figcaption>
        Every point on one ellipse has the same loss. The straight line follows
        the downhill direction at the starting point. We keep that direction
        fixed throughout the experiment.
      </figcaption>
    </figure>
  );
}

import { useState } from "react";
export default function Projection() {
  const [size, stretch] = useState(20);
  const length = size / 10;
  const x = 110 + 90 * 0.6 * length,
    y = 221 - 90 * 0.8 * length;
  const score = length * 0.6;
  return (
    <figure>
      <svg
        viewBox="0 0 360 322"
        role="img"
        aria-label={
          "The query points right. B projects to " +
          score.toFixed(2) +
          " along the query. A projects to 1. C projects to negative 0.6."
        }
      >
        <defs>
          <marker
            id="arrow"
            viewBox="0 0 10 10"
            refX="8"
            refY="5"
            markerWidth="5"
            markerHeight="5"
            orient="auto"
          >
            <path d="M0 0L10 5L0 10Z" fill="context-stroke" />
          </marker>
        </defs>
        <path d="M15 221H336 M110 14V234" stroke="var(--line)" />
        <circle
          cx="110"
          cy="221"
          r="90"
          stroke="var(--line)"
          fill="none"
          strokeDasharray="3 4"
        />
        <path
          d="M110 221L56 149"
          stroke="var(--ink)"
          strokeWidth="2.5"
          markerEnd="url(#arrow)"
        />
        <path
          d="M110 221L200 221"
          stroke="var(--ink)"
          strokeWidth="2.5"
          markerEnd="url(#arrow)"
        />
        <path d="M56 149V221" stroke="var(--muted)" strokeDasharray="4 3" />
        <path
          d={"M110 221L" + x + " " + y}
          stroke="var(--link)"
          strokeWidth="3"
          markerEnd="url(#arrow)"
        />
        <path
          d={"M" + x + " " + y + "V221"}
          stroke="var(--link)"
          strokeDasharray="4 3"
        />
        <circle cx={x} cy="221" r="4" fill="var(--link)" />
        <text x="40" y="140">
          C
        </text>
        <text x="200" y="244" textAnchor="middle">
          A = q
        </text>
        <text x="40" y="244">
          −0.6
        </text>
        <text x="103" y="244">
          0
        </text>
        <text x={x + 8} y={y - 6}>
          B
        </text>
        <text x={x} y="265" textAnchor="middle" fill="var(--link)">
          {score.toFixed(2)}
        </text>
      </svg>
      <label>
        Length of B · {length.toFixed(1)}
        <input
          type="range"
          min="5"
          max="25"
          value={size}
          aria-valuetext={length.toFixed(1)}
          onChange={(e) => stretch(+e.target.value)}
        />
      </label>
      <output aria-live="polite">
        B scores {score.toFixed(2)} before normalisation and 0.60 after it.{" "}
        {score > 1 ? "B wins on length." : "A wins both comparisons."}
      </output>
      <figcaption>
        The dotted circle marks unit length. Drop B straight down to the query
        axis. The moving dot gives its signed projection.
      </figcaption>
    </figure>
  );
}

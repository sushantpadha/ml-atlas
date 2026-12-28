import { useState } from "react";
const names = ["Ferry", "Pier", "Gull"];
const images = [
  [1, 0],
  [0.8, 0.6],
  [0, 1],
];
const middle = [
  [0.6, 0.8],
  [0.8, 0.6],
  [1, 0],
];
export default function Pairs() {
  const [position, move] = useState(0);
  const [down, flip] = useState(false);
  const texts = [[1, 0], middle[position], [0, 1]];
  const grid = images.map(([x, y]) => texts.map(([u, v]) => x * u + y * v));
  const weights = (down ? grid.map((row) => row[0]) : grid[0]).map((s) =>
    Math.exp(2 * s),
  );
  const total = weights.reduce((a, b) => a + b);
  return (
    <figure className="pairs">
      <div className="steps">
        <button aria-pressed={!down} onClick={() => flip(false)}>
          Read row
        </button>
        <button aria-pressed={down} onClick={() => flip(true)}>
          Read column
        </button>
      </div>
      <svg
        viewBox="0 0 360 237"
        role="img"
        aria-label={
          "Image rows and caption columns. " +
          grid
            .map(
              (row, i) =>
                names[i] + ": " + row.map((s) => s.toFixed(2)).join(", "),
            )
            .join(". ")
        }
      >
        <text x="208" y="17" textAnchor="middle">
          Captions
        </text>
        <text x="0" y="43">
          Images
        </text>
        {names.map((name, i) => (
          <g key={i}>
            <text textAnchor="middle" x={116 + i * 94} y="43">
              {name}
            </text>
            <text x="0" y={85 + i * 60}>
              {name}
            </text>
            {grid[i].map((score, j) => (
              <g
                key={j}
                transform={
                  "translate(" + (72 + 94 * j) + "," + (53 + 60 * i) + ")"
                }
              >
                <rect
                  width="88"
                  height="54"
                  fill="var(--link)"
                  opacity={0.04 + 0.2 * score}
                />
                {(down ? j : i) === 0 && (
                  <rect
                    width="88"
                    height="54"
                    fill="none"
                    stroke="var(--ink)"
                    strokeWidth="2"
                  />
                )}
                <text
                  x="44"
                  y="32"
                  textAnchor="middle"
                  fontWeight={i === j ? 600 : 400}
                >
                  {score.toFixed(2)}
                </text>
              </g>
            ))}
          </g>
        ))}
      </svg>
      <div aria-live="polite">
        {down ? "Images for the ferry caption" : "Captions for the ferry image"}
        <br />
        {weights
          .map((w, i) => names[i] + " " + ((100 * w) / total).toFixed(1) + "%")
          .join(" · ")}
      </div>
      <label>
        Move the pier caption{" "}
        <select value={position} onChange={(e) => move(+e.target.value)}>
          <option value="0">Original</option>
          <option value="1">Closer to ferry</option>
          <option value="2">Same as ferry</option>
        </select>
      </label>
      <figcaption>
        Bold entries are the supplied pairs. The outline marks the scores that
        compete. These are invented examples with a logit scale of two.
      </figcaption>
    </figure>
  );
}

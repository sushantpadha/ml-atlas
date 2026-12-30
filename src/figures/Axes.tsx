import { useState } from "react";
const ids = [0, 1, 2];
export default function Axes() {
  const [example, choose] = useState(true);
  const [cell, select] = useState(3);
  const b = Math.floor(cell / 3),
    n = cell % 3;
  const index = example ? b : n;
  const start = 2 * cell,
    delta = 10 + 20 * index;
  return (
    <figure className="axes">
      <div className="steps">
        <button aria-pressed={example} onClick={() => choose(true)}>
          Per example
        </button>
        <button aria-pressed={!example} onClick={() => choose(false)}>
          Per token
        </button>
      </div>
      <div className="cells">
        <span />
        {ids.map((i) => (
          <span key={"token" + i}>Token {i}</span>
        ))}
        {ids.flatMap((i) => [
          <span key={"b" + i}>Example {i}</span>,
          ...ids.map((j) => (
            <button
              key={i * 3 + j}
              aria-label={"Example " + i + " token " + j}
              aria-pressed={cell === i * 3 + j}
              className={(example ? i : j) === index ? "shared" : ""}
              onClick={() => select(i * 3 + j)}
            >
              {2 * (i * 3 + j)}, {2 * (i * 3 + j) + 1}
            </button>
          )),
        ])}
      </div>
      <output aria-live="polite">
        [{start}, {start + 1}] + [{delta}, {delta + 10}] = [{start + delta},{" "}
        {start + 1 + delta + 10}]
      </output>
      <figcaption>
        Each cell holds two features. The outlined cell and its shaded
        neighbours use offset {index}. Select another cell to trace the same
        lookup.
      </figcaption>
    </figure>
  );
}

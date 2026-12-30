import { useState } from "react";
const x = [
  [1, 2],
  [3, 1],
  [-1, 2],
];
const w = [
  [2, -1],
  [1, 3],
];
export default function Product() {
  const [scores, mode] = useState(false);
  const [[i, j], pick] = useState([1, 1]);
  const right = scores ? x[0].map((_, k) => x.map((row) => row[k])) : w;
  const y = x.map((row) =>
    right[0].map((_, c) => row.reduce((s, v, k) => s + v * right[k][c], 0)),
  );
  function grid(matrix: number[][], role: "row" | "column" | "output") {
    return (
      <div
        className="numbers"
        style={{ gridTemplateColumns: "repeat(" + matrix[0].length + ",1fr)" }}
      >
        {matrix.flatMap((row, r) =>
          row.map((v, c) =>
            role === "output" ? (
              <button
                key={r + "-" + c}
                aria-pressed={r === i && c === j}
                aria-label={"Row " + r + " column " + c + " equals " + v}
                onClick={() => pick([r, c])}
              >
                {v}
              </button>
            ) : (
              <span
                key={r + "-" + c}
                className={(role === "row" ? r === i : c === j) ? "chosen" : ""}
              >
                {v}
              </span>
            ),
          ),
        )}
      </div>
    );
  }
  return (
    <figure className="product">
      <div className="steps">
        {["Change features", "Compare tokens"].map((label, k) => (
          <button
            key={k}
            aria-pressed={scores === !!k}
            onClick={() => {
              mode(!!k);
              pick([1, 1]);
            }}
          >
            {label}
          </button>
        ))}
      </div>
      <div className="arrays">
        <div>Input X{grid(x, "row")}</div>
        <div>
          {scores ? "Transpose of X" : "Weights W"}
          {grid(right, "column")}
        </div>
        <div>Result{grid(y, "output")}</div>
      </div>
      <output aria-live="polite">
        {x[i].map((a, k) => "(" + a + ") × (" + right[k][j] + ")").join(" + ")}{" "}
        = {y[i][j]}
      </output>
      <figcaption>
        Select a result. Read the highlighted row across and the highlighted
        column down. The two positions in each list are the two input features.
      </figcaption>
    </figure>
  );
}

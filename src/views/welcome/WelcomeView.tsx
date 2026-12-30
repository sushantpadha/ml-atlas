import { useEffect, useRef, useState } from "react";
import { graph } from "../../core/graph";
import type { FieldMode } from "../shared/constellation";
import { IconArrowRight } from "../shared/icons";
import { startWelcomeCanvas } from "./welcomeCanvas";
import "./welcome.css";

const MODE_LABELS: ReadonlyArray<{ id: FieldMode; label: string }> = [
  { id: "attention", label: "Attention" },
  { id: "flow", label: "Gradient flow" },
  { id: "geodesics", label: "Geodesics" },
];

export default function WelcomeView() {
  const [mode, setMode] = useState<FieldMode>("attention");
  const modeRef = useRef<FieldMode>(mode);
  modeRef.current = mode;

  const rootRef = useRef<HTMLDivElement>(null);
  const canvasRef = useRef<HTMLCanvasElement>(null);

  const readoutLinkRef = useRef<HTMLAnchorElement>(null);
  const readoutDotRef = useRef<HTMLSpanElement>(null);
  const readoutTitleRef = useRef<HTMLSpanElement>(null);

  const defaultChapter = graph.find((c) => c.id === "attention") ?? graph[0];

  const triggerDrawRef = useRef<(() => void) | null>(null);

  useEffect(() => {
    triggerDrawRef.current?.();
  }, [mode]);

  useEffect(() => {
    const canvas = canvasRef.current;
    const root = rootRef.current;
    if (!canvas || !root) return;
    const ctx = canvas.getContext("2d");
    if (!ctx) return;

    return startWelcomeCanvas(canvas, root, ctx, {
      modeRef,
      readoutLinkRef,
      readoutDotRef,
      readoutTitleRef,
      triggerDrawRef,
    });
  }, []);

  return (
    <div ref={rootRef} className="welcome-root">
      <canvas
        ref={canvasRef}
        className="welcome-canvas"
        aria-label="Interactive constellation of ML Atlas chapters responding to pointer attention"
      />
      <div className="welcome-scrim" aria-hidden="true" />

      <div
        className="welcome-mode-pill"
        role="group"
        aria-label="Canvas field mode"
      >
        {MODE_LABELS.map((item) => (
          <button
            key={item.id}
            type="button"
            className="welcome-mode-btn"
            aria-pressed={mode === item.id}
            onClick={() => setMode(item.id)}
          >
            {item.label}
          </button>
        ))}
      </div>

      <main className="welcome-main">
        <section className="welcome-hero" aria-labelledby="welcome-heading">
          <h1 id="welcome-heading" className="welcome-title">
            From dot products to frontier models.
          </h1>
          <div className="welcome-actions">
            <a href="#/map" className="welcome-cta-primary">
              Explore the map
              <IconArrowRight width={14} height={14} />
            </a>
            <a href="#/map?view=tour" className="welcome-tour-link">
              TinyCLIP tour
            </a>
          </div>
        </section>
      </main>

      <a
        ref={readoutLinkRef}
        href={`#/${defaultChapter.id}`}
        className="welcome-readout"
        aria-live="polite"
      >
        <span
          ref={readoutDotRef}
          className="welcome-readout-dot"
          aria-hidden="true"
        />
        <span ref={readoutTitleRef} className="welcome-readout-title">
          {defaultChapter.title}
        </span>
      </a>
    </div>
  );
}

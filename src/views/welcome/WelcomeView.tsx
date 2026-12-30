import { useEffect, useRef, useState } from "react";
import { graph, parts } from "../../core/graph";
import {
  buildConstellation,
  CLUSTER_CENTERS_COMPACT,
  CLUSTER_CENTERS_WIDE,
  computeAttentionWeights,
  drawClusterLabels,
  drawCurvedEdge,
  drawHaloAndNode,
  drawVectorFieldTicks,
  readCanvasPalette,
  rgba,
  type ConstellationNode,
  type FieldMode,
} from "../shared/constellation";
import { IconArrowRight } from "../shared/icons";
import "./welcome.css";

function layoutRestPositions(
  nodes: ConstellationNode[],
  width: number,
  height: number,
): [number, number][] {
  const isWide = width >= 900;
  const centers = isWide ? CLUSTER_CENTERS_WIDE : CLUSTER_CENTERS_COMPACT;
  const scaleX = isWide ? width * 1.02 : width * 0.92;
  const scaleY = isWide ? height * 0.96 : height * 0.78;
  const offX = isWide ? -width * 0.03 : width * 0.04;
  const offY = isWide ? height * 0.02 : height * 0.14;

  const worldCenters: [number, number][] = centers.map(([cx, cy]) => [
    Math.max(28, Math.min(width - 28, cx * width)),
    Math.max(66, Math.min(height - 96, offY + cy * scaleY)),
  ]);

  for (const node of nodes) {
    const [cx, cy] = centers[node.part] ?? [0.5, 0.5];
    const rx = offX + (cx + node.nx) * scaleX;
    const ry = offY + (cy + node.ny) * scaleY;
    node.rx = Math.max(18, Math.min(width - 18, rx));
    node.ry = Math.max(58, Math.min(height - 84, ry));
    if (node.x === 0 && node.y === 0) {
      node.x = node.rx;
      node.y = node.ry;
    }
  }

  return worldCenters;
}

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

  const defaultChapter =
    graph.find((c) => c.id === "attention") ?? graph[0];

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

    const motionQuery = window.matchMedia("(prefers-reduced-motion: reduce)");
    let reducedMotion = motionQuery.matches;

    let palette = readCanvasPalette();
    const { nodes, edges } = buildConstellation();
    const topIndices = new Int32Array(12);
    const scores = new Float64Array(nodes.length);

    let width = root.clientWidth || window.innerWidth;
    let height = root.clientHeight || window.innerHeight;
    let dpr = Math.min(window.devicePixelRatio || 1, 2);
    let clusterCenters = layoutRestPositions(nodes, width, height);

    const seedNode =
      nodes.find((n) => n.chapter.id === "attention") ??
      nodes[Math.floor(nodes.length / 2)];
    let qx = seedNode.rx;
    let qy = seedNode.ry;
    let targetQx = seedNode.rx;
    let targetQy = seedNode.ry;
    let pointerActive = false;
    let hoveredNodeIdx = -1;
    let lastReadoutId = "";
    let lastReadoutTick = 0;

    function applySize() {
      const rect = root!.getBoundingClientRect();
      width = Math.max(320, Math.round(rect.width));
      height = Math.max(420, Math.round(rect.height));
      dpr = Math.min(window.devicePixelRatio || 1, 2);
      canvas!.width = Math.round(width * dpr);
      canvas!.height = Math.round(height * dpr);
      ctx!.setTransform(dpr, 0, 0, dpr, 0, 0);
      clusterCenters = layoutRestPositions(nodes, width, height);
      if (!pointerActive) {
        qx = seedNode.rx;
        qy = seedNode.ry;
        targetQx = seedNode.rx;
        targetQy = seedNode.ry;
      }
    }

    applySize();

    function updateReadout(topCount: number, now: number, force = false) {
      if (topCount <= 0) return;
      const lead = nodes[topIndices[0]];
      if (!lead) return;
      const idChanged = lead.chapter.id !== lastReadoutId;
      if (!force && !idChanged && now - lastReadoutTick < 110) return;
      lastReadoutTick = now;
      lastReadoutId = lead.chapter.id;

      const partColor = palette.parts[lead.part] ?? palette.ink;
      if (readoutLinkRef.current) {
        readoutLinkRef.current.href = `#/${lead.chapter.id}`;
      }
      if (readoutDotRef.current) {
        readoutDotRef.current.style.background = partColor;
      }
      if (readoutTitleRef.current) {
        readoutTitleRef.current.textContent = lead.chapter.title;
      }
    }

    function drawFrame(now: number, stepPhysics: boolean) {
      const t = now * 0.001;
      const activeMode = modeRef.current;

      if (!pointerActive && !reducedMotion && stepPhysics) {
        const anchorX = width >= 900 ? width * 0.69 : width * 0.52;
        const anchorY = width >= 900 ? height * 0.46 : height * 0.5;
        const ampX = width >= 900 ? width * 0.14 : width * 0.24;
        const ampY = width >= 900 ? height * 0.18 : height * 0.16;
        targetQx =
          anchorX + Math.sin(t * 0.21) * ampX + Math.sin(t * 0.09) * (ampX * 0.25);
        targetQy = anchorY + Math.cos(t * 0.17) * ampY;
      }

      if (stepPhysics) {
        const ease = pointerActive ? 0.14 : 0.04;
        qx += (targetQx - qx) * ease;
        qy += (targetQy - qy) * ease;
      }

      const tau = Math.max(92, Math.min(185, Math.min(width, height) * 0.22));
      const topCount = computeAttentionWeights(
        nodes,
        qx,
        qy,
        tau,
        scores,
        topIndices,
        10,
      );

      let nextHover = -1;
      let hoverDistSq = 22 * 22;
      for (let i = 0; i < nodes.length; i++) {
        const n = nodes[i];
        const driftX = reducedMotion ? 0 : Math.sin(t * n.speed + n.phase) * 3.8;
        const driftY = reducedMotion
          ? 0
          : Math.cos(t * n.speed * 0.85 + n.phase) * 3.2;

        let tx = n.rx + driftX;
        let ty = n.ry + driftY;

        if (n.weight > 0.005) {
          const pullStrength =
            activeMode === "attention" ? 18 : activeMode === "flow" ? 26 : 10;
          const dx = qx - tx;
          const dy = qy - ty;
          const dist = Math.hypot(dx, dy) || 1;
          const pull = Math.min(dist * 0.24, n.weight * pullStrength * 2.2);
          tx += (dx / dist) * pull;
          ty += (dy / dist) * pull;
        }

        if (stepPhysics) {
          n.vx = (n.vx + (tx - n.x) * 0.085) * 0.78;
          n.vy = (n.vy + (ty - n.y) * 0.085) * 0.78;
          n.x += n.vx;
          n.y += n.vy;
        } else {
          n.x = tx;
          n.y = ty;
        }

        if (pointerActive) {
          const hdx = n.x - targetQx;
          const hdy = n.y - targetQy;
          const d2 = hdx * hdx + hdy * hdy;
          if (d2 < hoverDistSq) {
            hoverDistSq = d2;
            nextHover = i;
          }
        }
      }

      hoveredNodeIdx = nextHover;
      canvas!.style.cursor = hoveredNodeIdx !== -1 ? "pointer" : "default";

      ctx!.clearRect(0, 0, width, height);
      ctx!.fillStyle = palette.paper;
      ctx!.fillRect(0, 0, width, height);

      drawVectorFieldTicks(ctx!, width, height, qx, qy, palette, {
        mode: activeMode,
        t,
      });

      if (activeMode === "geodesics") {
        ctx!.save();
        ctx!.strokeStyle = rgba(palette.line, palette.isDark ? 0.28 : 0.42);
        ctx!.setLineDash([3, 6]);
        ctx!.lineWidth = 1;
        for (let r = 64; r <= 256; r += 64) {
          ctx!.beginPath();
          ctx!.arc(qx, qy, r, 0, Math.PI * 2);
          ctx!.stroke();
        }
        ctx!.setLineDash([]);
        for (let p = 0; p < clusterCenters.length - 1; p++) {
          const [x1, y1] = clusterCenters[p];
          const [x2, y2] = clusterCenters[p + 1];
          drawCurvedEdge(
            ctx!,
            x1,
            y1,
            x2,
            y2,
            0.14,
            rgba(palette.ink, palette.isDark ? 0.09 : 0.065),
            1,
          );
        }
        ctx!.restore();
      } else if (activeMode === "flow") {
        ctx!.save();
        ctx!.lineWidth = 1;
        for (let s = 0; s < 14; s++) {
          const baseAngle =
            (s / 14) * Math.PI * 2 + (reducedMotion ? 0 : t * 0.05);
          let sx = qx + Math.cos(baseAngle) * Math.min(width, height) * 0.42;
          let sy = qy + Math.sin(baseAngle) * Math.min(width, height) * 0.36;
          ctx!.beginPath();
          ctx!.moveTo(sx, sy);
          for (let step = 0; step < 18; step++) {
            const dx = qx - sx;
            const dy = qy - sy;
            const d = Math.hypot(dx, dy);
            if (d < 18) break;
            const swirl =
              Math.sin(sx * 0.009 + t * 0.25) * 0.42 +
              Math.cos(sy * 0.009) * 0.32;
            const a = Math.atan2(dy, dx) + swirl * Math.min(1, d / 160);
            sx += Math.cos(a) * 16;
            sy += Math.sin(a) * 16;
            ctx!.lineTo(sx, sy);
          }
          ctx!.strokeStyle = rgba(palette.link, palette.isDark ? 0.17 : 0.14);
          ctx!.stroke();
        }
        ctx!.restore();
      }

      const leadIdx = topCount > 0 ? topIndices[0] : -1;
      ctx!.lineWidth = 0.85;
      ctx!.beginPath();
      for (let i = 0; i < edges.length; i++) {
        const e = edges[i];
        if (!e.samePart && !e.isSameIdea) continue;
        const na = nodes[e.a];
        const nb = nodes[e.b];
        if (na.weight > 0.04 || nb.weight > 0.04) continue;
        ctx!.moveTo(na.x, na.y);
        ctx!.lineTo(nb.x, nb.y);
      }
      ctx!.strokeStyle = rgba(
        palette.line,
        activeMode === "geodesics"
          ? palette.isDark
            ? 0.34
            : 0.44
          : palette.isDark
            ? 0.24
            : 0.32,
      );
      ctx!.stroke();

      if (leadIdx !== -1) {
        for (let i = 0; i < edges.length; i++) {
          const e = edges[i];
          const na = nodes[e.a];
          const nb = nodes[e.b];
          const touchesLead = e.a === leadIdx || e.b === leadIdx;
          const touchesTop = na.weight > 0.055 && nb.weight > 0.055;
          if (!touchesLead && !(activeMode === "geodesics" && touchesTop)) continue;
          const color =
            palette.parts[touchesLead ? nodes[leadIdx].part : na.part];
          drawCurvedEdge(
            ctx!,
            na.x,
            na.y,
            nb.x,
            nb.y,
            activeMode === "geodesics" ? 0.18 : 0,
            rgba(
              color,
              touchesLead ? (palette.isDark ? 0.58 : 0.48) : 0.28,
            ),
            touchesLead ? 1.35 : 0.95,
          );
        }
      }

      if (activeMode === "attention" || activeMode === "geodesics") {
        const beamCount = Math.min(8, topCount);
        for (let k = beamCount - 1; k >= 0; k--) {
          const n = nodes[topIndices[k]];
          const w = n.weight;
          if (w < 0.015) continue;
          const bend = (k % 2 === 0 ? 1 : -1) * 0.2;
          drawCurvedEdge(
            ctx!,
            qx,
            qy,
            n.x,
            n.y,
            bend,
            rgba(
              palette.parts[n.part],
              Math.min(0.78, 0.18 + w * (palette.isDark ? 1.7 : 1.5)),
            ),
            0.8 + w * 4.4,
          );
        }
      }

      for (let i = 0; i < nodes.length; i++) {
        const n = nodes[i];
        const color = palette.parts[n.part] ?? palette.ink;
        const r = n.radius + n.weight * 4.2 + (i === hoveredNodeIdx ? 2.2 : 0);
        drawHaloAndNode(ctx!, n.x, n.y, r, color, palette, {
          weight: n.weight,
          isLead: i === leadIdx,
          isHovered: i === hoveredNodeIdx,
          alpha: palette.isDark ? 0.65 : 0.62,
        });
      }

      const leadColor =
        leadIdx !== -1 ? palette.parts[nodes[leadIdx].part] : palette.link;
      ctx!.save();
      ctx!.beginPath();
      ctx!.arc(qx, qy, 11, 0, Math.PI * 2);
      ctx!.lineWidth = 1;
      ctx!.strokeStyle = rgba(leadColor, palette.isDark ? 0.65 : 0.55);
      ctx!.stroke();
      ctx!.beginPath();
      ctx!.arc(qx, qy, 2.5, 0, Math.PI * 2);
      ctx!.fillStyle = palette.ink;
      ctx!.fill();
      ctx!.font = '500 13px "IBM Plex Sans", sans-serif';
      ctx!.fillStyle = rgba(palette.ink, 0.78);
      ctx!.fillText("Q", qx + 15, qy + 4);
      ctx!.restore();

      if (width >= 900) {
        drawClusterLabels(ctx!, clusterCenters, parts, palette, {
          minX: 0.44 * width,
          minY: 56,
          maxY: height - 102,
          offsetFn: (p) => (p === 3 ? -62 : p <= 2 ? -48 : 58),
        });
      }

      updateReadout(topCount, now, !stepPhysics);
    }

    drawFrame(performance.now(), false);

    let rafId = 0;
    const loop = (now: number) => {
      drawFrame(now, true);
      rafId = window.requestAnimationFrame(loop);
    };
    const startLoop = () => {
      if (reducedMotion || rafId !== 0) return;
      rafId = window.requestAnimationFrame(loop);
    };
    const stopLoop = () => {
      if (rafId !== 0) {
        window.cancelAnimationFrame(rafId);
        rafId = 0;
      }
    };

    triggerDrawRef.current = () => {
      palette = readCanvasPalette();
      drawFrame(performance.now(), false);
    };

    if (!reducedMotion) startLoop();

    const ro = new ResizeObserver(() => {
      applySize();
      drawFrame(performance.now(), false);
    });
    ro.observe(root);

    const mo = new MutationObserver(() => {
      palette = readCanvasPalette();
      drawFrame(performance.now(), false);
    });
    mo.observe(document.documentElement, {
      attributes: true,
      attributeFilter: ["data-theme"],
    });

    const onMotionChange = (e: MediaQueryListEvent) => {
      reducedMotion = e.matches;
      if (reducedMotion) {
        stopLoop();
        drawFrame(performance.now(), false);
      } else {
        startLoop();
      }
    };
    motionQuery.addEventListener("change", onMotionChange);

    const onPointerMove = (e: PointerEvent) => {
      const rect = canvas.getBoundingClientRect();
      targetQx = e.clientX - rect.left;
      targetQy = e.clientY - rect.top;
      pointerActive = true;
      if (reducedMotion) {
        qx = targetQx;
        qy = targetQy;
        drawFrame(performance.now(), false);
      }
    };

    const onPointerLeave = () => {
      pointerActive = false;
      hoveredNodeIdx = -1;
      canvas.style.cursor = "default";
    };

    const onCanvasClick = (e: MouseEvent) => {
      const rect = canvas.getBoundingClientRect();
      const cx = e.clientX - rect.left;
      const cy = e.clientY - rect.top;
      let hit = -1;
      let best = 24 * 24;
      for (let i = 0; i < nodes.length; i++) {
        const dx = nodes[i].x - cx;
        const dy = nodes[i].y - cy;
        const d2 = dx * dx + dy * dy;
        if (d2 < best) {
          best = d2;
          hit = i;
        }
      }
      if (hit !== -1) {
        window.location.hash = `#/${nodes[hit].chapter.id}`;
      }
    };

    root.addEventListener("pointermove", onPointerMove);
    root.addEventListener("pointerleave", onPointerLeave);
    canvas.addEventListener("click", onCanvasClick);

    return () => {
      stopLoop();
      triggerDrawRef.current = null;
      ro.disconnect();
      mo.disconnect();
      motionQuery.removeEventListener("change", onMotionChange);
      root.removeEventListener("pointermove", onPointerMove);
      root.removeEventListener("pointerleave", onPointerLeave);
      canvas.removeEventListener("click", onCanvasClick);
    };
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

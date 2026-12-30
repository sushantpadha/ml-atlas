// A canvas cannot use CSS variables, so drawing code reads the tokens here.
// The tokens it mixes with an opacity must stay six-digit or three-digit hex.

export function readCanvasPalette() {
  const root = document.documentElement;
  const style = getComputedStyle(root);
  const token = (name: string) => style.getPropertyValue(name).trim();
  return {
    paper: token("--paper"),
    ink: token("--ink"),
    muted: token("--muted"),
    line: token("--line"),
    link: token("--link"),
    // The font family, for `ctx.font`.
    sans: token("--sans"),
    parts: Array.from({ length: 9 }, (_, part) => token("--part-" + part)),
    isDark: root.dataset.theme === "dark",
  };
}
export type CanvasPalette = ReturnType<typeof readCanvasPalette>;

export function withAlpha(hex: string, alpha: number): string {
  let digits = hex.replace("#", "");
  if (digits.length === 3) digits = digits.replace(/./g, "$&$&");
  const n = parseInt(digits, 16);
  return `rgba(${(n >> 16) & 255}, ${(n >> 8) & 255}, ${n & 255}, ${alpha.toFixed(3)})`;
}

// Calls `redraw` when the reader switches between light and dark.
export function onThemeChange(redraw: () => void) {
  const observer = new MutationObserver(redraw);
  observer.observe(document.documentElement, {
    attributes: true,
    attributeFilter: ["data-theme"],
  });
  return () => observer.disconnect();
}

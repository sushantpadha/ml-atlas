// The way back after a refresher. The session keeps a stack of the places the
// reader left from a prediction box, under "atlas-detour".
import { useState } from "react";
import { IconArrowLeft } from "../shared/icons";

type Detour = { chapter: string; section: string; title: string };
const key = "atlas-detour";

function read(): Detour[] {
  const raw = sessionStorage.getItem(key);
  const parsed = raw ? JSON.parse(raw) : [];
  return Array.isArray(parsed) ? parsed : parsed ? [parsed] : [];
}

export function pushDetour(from: Detour) {
  try {
    sessionStorage.setItem(key, JSON.stringify([...read(), from]));
  } catch {
    sessionStorage.setItem(key, JSON.stringify([from]));
  }
}

export function DetourBar({ chapter }: { chapter: string }) {
  const [stack, setStack] = useState<Detour[]>(() => {
    try {
      return read().filter((d) => d && d.chapter !== chapter);
    } catch {
      return [];
    }
  });
  const detour = stack.at(-1);
  if (!detour) return null;
  const pop = () => {
    const rest = stack.slice(0, -1);
    if (rest.length) sessionStorage.setItem(key, JSON.stringify(rest));
    else sessionStorage.removeItem(key);
    setStack(rest);
  };
  return (
    <div
      className="detour-return-bar"
      role="region"
      aria-label="Return to previous chapter"
    >
      <a href={"#/" + detour.chapter + "/" + detour.section} onClick={pop}>
        <IconArrowLeft /> Return to {detour.title}
        {stack.length > 1 ? ` (${stack.length} deep)` : ""}
      </a>
      <button
        type="button"
        onClick={() => {
          sessionStorage.removeItem(key);
          setStack([]);
        }}
      >
        Dismiss
      </button>
    </div>
  );
}

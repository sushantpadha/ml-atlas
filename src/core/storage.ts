// What the app keeps in the browser. Keep these formats, or readers lose data.
import { useEffect, useState, type Dispatch, type SetStateAction } from "react";

export type Progress = Record<string, string[]>;
export type SetProgress = Dispatch<SetStateAction<Progress>>;
export type Note = {
  id: string;
  chapter: string;
  block: string;
  quote: string;
  text: string;
  prefix?: string;
  suffix?: string;
};

export function useStored<T>(key: string, initial: T | (() => T)) {
  const [value, set] = useState<T>(
    () =>
      JSON.parse(localStorage.getItem(key) ?? "null") ??
      (initial instanceof Function ? initial() : initial),
  );
  useEffect(
    () => localStorage.setItem(key, JSON.stringify(value)),
    [value, key],
  );
  return [value, set] as const;
}

// The address after "#/": a path, an optional section and optional parameters.
export const address = () => {
  const raw = location.hash.slice(2);
  return raw || "welcome";
};
export const parseAddress = (raw: string) => {
  const qIdx = raw.indexOf("?");
  const path = qIdx >= 0 ? raw.slice(0, qIdx) : raw;
  const search = qIdx >= 0 ? raw.slice(qIdx + 1) : "";
  const [id, anchor] = (path || "welcome").split("/");
  return {
    raw,
    path: path || "welcome",
    id,
    anchor,
    params: new URLSearchParams(search),
  };
};

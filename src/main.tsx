// Starts the app once the first page's chapter has loaded.
import { createRoot } from "react-dom/client";
import { address } from "./core/address";
import { load } from "./core/chapters";
import { App } from "./views/app/App";
// Stylesheets apply in this order, and a later one wins over an earlier one.
import "./views/notes/notes.css";
import "katex/dist/katex.min.css";
import "./theme/theme.css";
import "./views/shared/base.css";
import "./views/shared/shared.css";
import "./views/app/app.css";
import "./views/map/map.css";
import "./views/map/tour.css";
import "./views/map/mega.css";
import "./views/map/dag.css";
import "./views/reader/reader.css";
import "./views/reader/banners.css";
import "./figures/figures.css";
import "./views/glossary/glossary.css";
import "./views/bibliography/bibliography.css";
import "./views/shared/status.css";

if (!location.hash || location.hash === "#" || location.hash === "#/")
  history.replaceState(null, "", "#/welcome");
// The app restores scroll positions itself, after the chapter is on the page.
history.scrollRestoration = "manual";
const first = address();
load(first).then(async () => {
  // The address can change while the first chapter is loading.
  if (address() !== first) await load(address());
  createRoot(document.getElementById("root")!).render(<App />);
});

# ML Atlas

Run `npm ci` with Node 22. Set `AIML_VENV_PATH` to a Python environment with PyTorch and NumPy, or put it at `.venv`. The checks use `python3` if neither exists.

Run `npm run dev` to read locally. The map opens on attention scaling. Search for a chapter or choose a part and select a node. Switch on the TinyCLIP tour to follow its numbered stops.

Run `npm run check` for the graph, examples and production build. Run `npm run browser` with Chrome installed to test the build at phone and desktop widths. Production builds cache the book after the first visit over localhost or HTTPS. Keep the same browser and origin for saved notes. Export a JSON backup before clearing site data.

See [the book-plan](book/book-plan.md) for the chapters written so far.

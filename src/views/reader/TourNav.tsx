// The TinyCLIP tour on a chapter: the progress strip on top and the cards below.
import type { paths } from "../../core/paths";
import type { Progress } from "../../core/storage";
import { IconArrowLeft, IconArrowRight } from "../shared/icons";

type Path = (typeof paths)["tour"];

function around(path: Path, stop: number) {
  return {
    prev: stop > 0 ? path.stops[stop - 1] : undefined,
    next: path.stops[stop + 1],
    isTourStart: stop === 0,
    isTourEnd: stop === path.stops.length - 1,
  };
}

export function TourStrip({
  path,
  stop,
  progress,
}: {
  path: Path;
  stop: number;
  progress: Progress;
}) {
  const { prev, next, isTourStart, isTourEnd } = around(path, stop);
  const tourDone = path.stops.filter((c) =>
    (progress[c.id] ?? []).includes("done"),
  ).length;
  const tourPct = Math.round((tourDone / path.stops.length) * 100);
  return (
    <nav className="tour-strip" aria-label="TinyCLIP tour progress">
      <div className="tour-strip-head">
        <span className="tour-strip-label">
          {isTourStart && <span className="tour-badge start">Start</span>}
          {isTourEnd && <span className="tour-badge end">Finish</span>}
          TinyCLIP tour · Stop {stop + 1} of {path.stops.length} · {tourDone} /{" "}
          {path.stops.length} read
        </span>
        <span className="tour-strip-nav">
          {prev && (
            <a href={"#/" + prev.id} aria-label={"Previous: " + prev.title}>
              <IconArrowLeft width={12} height={12} /> Prev
            </a>
          )}
          {next && (
            <a href={"#/" + next.id} aria-label={"Next: " + next.title}>
              Next <IconArrowRight width={12} height={12} />
            </a>
          )}
        </span>
      </div>
      <div
        className="tour-progress-track"
        role="progressbar"
        aria-valuenow={tourDone}
        aria-valuemin={0}
        aria-valuemax={path.stops.length}
        aria-label="TinyCLIP tour completion"
      >
        <div className="tour-progress-fill" style={{ width: tourPct + "%" }} />
      </div>
    </nav>
  );
}

export function TourStepper({ path, stop }: { path: Path; stop: number }) {
  const { prev, next, isTourEnd } = around(path, stop);
  return (
    <nav className="tour-stepper" aria-label="Tour navigation">
      {isTourEnd && (
        <div className="tour-finish-banner">
          <span className="tour-badge end">Finish</span>
          <strong>End of the TinyCLIP tour.</strong>{" "}
          <a href="#/map">Return to the map</a>
        </div>
      )}
      <div className="tour-stepper-grid">
        {prev ? (
          <a className="tour-step-card prev" href={"#/" + prev.id}>
            <small>
              <span className="arrow">
                <IconArrowLeft width={12} height={12} />
              </span>
              {/* One text node, so the letters keep their place. */}
              {" Previous · Stop "}
              {stop}
            </small>
            <strong>{prev.title}</strong>
          </a>
        ) : (
          <div className="tour-step-card edge">
            <span className="tour-badge start">Start</span>
            <small>Beginning of the tour</small>
          </div>
        )}
        {next ? (
          <a className="tour-step-card next" href={"#/" + next.id}>
            <small>
              Next on the tour · Stop {stop + 2}{" "}
              <span className="arrow">
                <IconArrowRight width={12} height={12} />
              </span>
            </small>
            <strong>{next.title}</strong>
          </a>
        ) : (
          <a className="tour-step-card next" href="#/map">
            <small>
              Tour complete{" "}
              <span className="arrow">
                <IconArrowRight width={12} height={12} />
              </span>
            </small>
            <strong>Back to the atlas map</strong>
          </a>
        )}
      </div>
    </nav>
  );
}

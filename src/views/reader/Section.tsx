// The blocks a chapter's text uses: <Section>, <Link>, <Ref> and <CodeOnly>.
import { createContext, useContext, type ReactNode } from "react";
import { book } from "../../core/book";
import { byId } from "../../core/graph";
import { written } from "../../core/status";
import { Link } from "../shared/components";
import { IconArrowRight, IconHash, IconTick } from "../shared/icons";
import { pushDetour } from "./detour";

export const Reading = createContext({
  id: "",
  ticks: [] as string[],
  toggle: (_: string) => {},
});
export function Tick({ id, label }: { id: string; label: string }) {
  const { ticks, toggle } = useContext(Reading);
  const checked = ticks.includes(id);
  return (
    <label className={checked ? "tick-toggle is-checked" : "tick-toggle"}>
      <input
        className="sr"
        type="checkbox"
        checked={checked}
        onChange={() => toggle(id)}
      />
      <IconTick done={checked} width={15} height={15} />
      <span>{label}</span>
    </label>
  );
}
function Section({
  id,
  title,
  children,
}: {
  id: string;
  title: string;
  children: ReactNode;
}) {
  const chapter = useContext(Reading).id;
  const prediction = book.exercises[chapter]?.prediction.find(
    (p) => p.after === id,
  );
  return (
    <section id={id}>
      <details open>
        <summary className="section-title">
          <h2>{title}</h2>
        </summary>
        <a
          className="permalink"
          href={"#/" + chapter + "/" + id}
          aria-label={"Link to " + title}
        >
          <IconHash width={13} height={13} />
        </a>
        {children}
        {prediction && (
          <div className="prediction">
            <div className="kicker">Predict what comes next</div>
            <p>{prediction.question}</p>
            <details>
              <summary>Check your prediction</summary>
              <p>{prediction.answer}</p>
              {(byId.get(chapter)?.needs.length ?? 0) > 0 && (
                <div className="pred-prereqs">
                  Need a refresher?{" "}
                  {byId
                    .get(chapter)!
                    .needs.slice(0, 2)
                    .map((needId) => (
                      <a
                        key={needId}
                        href={"#/" + needId}
                        onClick={() =>
                          pushDetour({
                            chapter,
                            section: id,
                            title: byId.get(chapter)?.title ?? chapter,
                          })
                        }
                      >
                        Review {byId.get(needId)?.title ?? needId}{" "}
                        <IconArrowRight />
                      </a>
                    ))}
                </div>
              )}
            </details>
          </div>
        )}
      </details>
      <Tick id={id} label="Section complete" />
    </section>
  );
}
// Prints "Section 2" for a section of the same chapter. The numbers beside the
// headings come from CSS counters, which follow the same order.
function Ref({ id }: { id: string }) {
  const chapter = useContext(Reading).id;
  const at = written(chapter).findIndex(([section]) => section === id);
  return <a href={"#/" + chapter + "/" + id}>Section {at + 1}</a>;
}
// Keep these at module level. A component created inside Reader is a new type on
// every render, so each tick would rebuild the chapter and reset its figures.
export const components = {
  Section,
  Link,
  Ref,
  CodeOnly: ({ children }: { children: ReactNode }) => (
    <details open>
      <summary>Code</summary>
      {children}
    </details>
  ),
};

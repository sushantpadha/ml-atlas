# Coordinator

**Goal.** Keep one Astra thread at a time moving through spine, build and review without the owner. Astra is capable, so step in only when something is going wrong.

The scheduled task "Atlas coordinator" runs one short check at a time, each in a fresh session. The state is in the threads and in git, so read those, act once, and end the turn.

| Step | Thread title | Effort | Brief |
|---|---|---|---|
| 1 | Atlas: spine | medium | `docs/briefs/spine.md` |
| 2 | Atlas: build | medium | `docs/briefs/build.md` |
| 3 | Atlas: review | high | `docs/briefs/review.md` |

## Each check

Find the newest of these threads with `t3_thread_list`. Run `git fetch atlas`, then read the thread's last 15 activity items, `git log -5 atlas/main` and `git status`.

- **No thread yet, or the step is complete.** Confirm the brief's "Done when" line yourself, with commits on `atlas/main` and a clean tree. Then launch the next step with `t3_thread_launch`: `instanceId` `codex`, model `gpt-6.3-astra`, `reasoningEffort` from the table, workspace `root`, `clientRequestId` `atlas-<step>`. Message: "Read docs/briefs/<step>.md and carry it out. Work autonomously and settle open questions with your own judgement."
- **Running well.** End the turn.
- **Going wrong.** Send one short message with `t3_thread_send`, mode `steer`. Name what you saw and what to do. Signs are: work outside the brief, sources reread that a worker already read, Codex subagents, more than 3 workers, the same failure three times, or drafts that miss the motivation or the approved voice.
- **Stopped at a usage limit.** If the reset time in the error has passed, send "Continue from the repo state." Otherwise end the turn.
- **Stopped with work left.** Send "Continue from the repo state. Left: ..." with the missing items.
- **Stuck.** After two messages with no new commit, or for a decision only the owner can make, delete the scheduled task and report the problem here.
- **Review complete.** Delete the scheduled task, and report the commits, what is `done`, and what is blocked.

Example of a good steer: "Two workers are rereading the CLIP paper. Reuse .sources/clip and the table you already have."

Leave book files, the owner's other threads and the `practice` brief alone.

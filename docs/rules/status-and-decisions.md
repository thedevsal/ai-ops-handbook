# D. Status and decisions

## 24. Done is not passed

**Rule.** Every status on a test, exam or run states two things: whether it ran, and its result
against its mark, with numbers. If it ran but has not been graded, say "ran, not graded yet".

**Incident.** The agent reported a model's blind exams as "done". They had run; nobody had
graded them. I read "done" as success and planned around it.

**Apply it.**

- Format: `name: ran yes/no, result X/Y against bar Z: PASS/FAIL`.
- When several failures come from fewer causes, show the map from each failure to its cause
  with the numbers. "6 failures from 2 causes" without the map reads as hiding.

## 25. Bad news arrives with the fix running

**Rule.** Any bad news (something off, broken, failed or late) arrives with the fix already
being applied, never as a bare problem. If the agent knows the fix and the decision is not the
pilot's, it starts building it in the same hour.

**Incident.** The agent diagnosed a routing problem in the morning (13 to 19 correct out of 69
cases, 58 out of 69 with a new protocol it had already tested) and then parked the fix "after the
current package" and kept measuring. The package started only when I asked, in the evening, whether
anything had improved. A diagnosis has no value until it ships.

**Apply it.**

- Format: what broke → what is already running to fix it → when it will be verified (a clock
  time) → what the pilot must do (usually nothing).
- Never send a list of known issues without the fixes in progress.
- A promised time that is about to pass gets a message **before** it passes.
- "After X" only when X truly blocks the fix (same files, an install in progress), with X's end time.

## 26. Check the clock before giving a time

**Rule.** Read the machine clock in the same step as any message that names a time or an ETA.
Compute ETAs from measured durations of the same kind of run, plus a margin, and give one time.

**Incident.** The agent told me it was about 16:40 and moved an ETA to 20:00. The clock said
15:22. Its sense of elapsed time had drifted by more than an hour, so every promise it made
that afternoon was wrong.

**Apply it.**

- `date` in the same step as the status.
- Commit to when the pilot will hear from you, not to an outcome you do not control.
- Runs longer than the agent's background limit (two hours for us) are started detached from
  the beginning and waited on by PID ([rule 16](running-things.md#16-wait-and-stop-by-recorded-pid-only)).

## 27. Pending is not blocked, and research comes before deferring

**Rule.** Separate "must fix before it can run" (data loss, security holes) from "pending
improvement". Before calling something missing, read the project notes. Before deferring a
legal or technical question to an expert, search official sources and cite them.

**Incident.** Three versions of the same mistake. The agent listed two items as "still pending
before launch" that had been done a week earlier. It listed a payment provider and a password
rotation as blockers to charging clients; neither blocked anything. And it parked four tax
questions "for the accountant" that official published texts answered within minutes, one of
which showed that a design it had already built was wrong.

**Apply it.**

- A pending list is written after reading the notes and the latest evidence, never from memory.
- A question goes to an expert only after the search, stated with what was searched and what
  remains open.
- When official sources settle a point, apply them and keep building; say what changed, with sources.

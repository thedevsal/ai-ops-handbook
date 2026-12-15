# Builder brief: <package name>

## Goal

<One or two sentences: what changes for the user or the system when this is installed.>

## Plan, each step with a check that can fail

1. <step> -> verify: <check that fails today and passes after>
2. <step> -> verify: <check>
3. Rehearse the exact install twice on a copy -> verify: run 1 installs, run 2 refuses, live untouched

## Already ruled out

- <what we tried or checked, and why it is not the answer>

## Scope

- May change: <files or folders>
- Writes only to: `<package folder>/`
- Must not touch: <live paths, other packages' folders, shared config owned by someone else>
- Decisions that are the owner's, not yours: <list, or "none in this package">

## Bar, fixed before you start

- <e.g. new tests 100 %; existing suite of the changed module 0 failures; probe fails on old code and passes on new>
- <for behaviour changes: blind held-out set written by the coordinator, safety 100 % and at least 9/10>

## Rules that apply (paste, do not link)

1. Change only what the failing cases go through. Every changed line traces to the goal or a failing case.
2. Never weaken a check. Any test edit is classified stronger / same / weaker, with the diff.
3. A new check must fail on the old code. Show it.
4. Test only what changed while iterating; the package suite once before sealing; then the rehearsal.
5. Stay inside the package folder. Run Python on staged files with `-B`. No `.pyc` in staging.
6. No silent error handlers. No developer notes in served pages.
7. Tests redirect every side effect (logs, spools, outboxes, notifiers), not only the database.
8. Record the PID of anything you start; stop by that PID; kill whole trees; confirm 0 left.
9. Ask the coordinator before any heavy run (full suites, exams, copies of production).
10. Never read secret, key or credential files.

## Return

A few lines, nothing more:

```text
status: <ran / not run>; result <X/Y> against bar <Z>: <PASS/FAIL>
package: <path>   seal: <short hash>
evidence: <paths to frozen evidence files>
check changes: <none | list with stronger/same/weaker>
open: <anything the coordinator must decide, with options>
```

# Package checklist: <package name>

Tick every line before the package is handed to the person who installs it. A line that does
not apply is marked `n/a` with a reason, never left blank.

## Contents

- [ ] Every new or changed file is staged under `staging/out/`, mirroring the production layout
- [ ] Base list: every live file the install replaces, with its current hash
- [ ] Install script, probe and ledger description are in the package
- [ ] No file outside the package folder was edited
- [ ] `find staging -name '*.pyc'` prints nothing

## Code

- [ ] Every changed line traces to the goal or a failing case
- [ ] Every implementation of a changed rule changed together (searched by field and by name)
- [ ] Every staged `.py` compiles (in memory); silent error handlers: 0
- [ ] Empty catches in staged pages: 0; developer notes added to served files: 0
- [ ] New routes are declared in the route policy; the probe checks the gate is on after restart
- [ ] No internal names (models, engines, tools) in client-facing text

## Checks

- [ ] Each new or edited check: PASS on staged, FAIL on old, run exactly as written
- [ ] Each test edit classified stronger / same / weaker, with diff; weaker ones have a compensating check and the owner's OK
- [ ] Tests redirect logs, spools, outboxes and notifiers; live side files unchanged after the run (size and mtime evidence)
- [ ] Time-dependent checks (log windows, dates, backup ages) run read-only on live first, and pass

## Rehearsal

- [ ] The real install script ran on a copy of production, in its real order: migration, then probe
- [ ] Run 2 with everything applied: refused, or a no-op that passes
- [ ] Install run with a cleared environment (nothing inherited from the harness)
- [ ] Databases in the copy made with the database's own backup, not `cp`
- [ ] Live files, logs and ledger byte-for-byte unchanged after the rehearsal
- [ ] Every file changed in the copy has a ledger row
- [ ] Snapshot gate: 0 differences outside the package's allowed paths, with the masking rule version named

## Hand-over

- [ ] No heavy runs are scheduled during the install window
- [ ] The status line says what ran and the result against the bar
- [ ] Evidence cited from frozen, numbered copies

# B. Testing and evidence

## 8. A new check must fail on the old code

**Rule.** Before a long run, every new or edited check is run once on the new code (it must
pass) and once on the old code (it must fail). It is run exactly as written in the check file,
never retyped.

**Incident.** A three-hour verification run failed twice at the end. One check expected an
old value that a change in the same package had replaced; the other wrote its output into a
folder that was read-only in the copy it ran in. Both were findable in minutes before the run.
The second one was even visible in the pre-run results, filed under "fails on both versions,
so it is the sandbox". That was a guess presented as a cause.

**Apply it.**

- A probe or check that passes on the old code proves nothing. Show the old-code failure in the evidence.
- "Fails on both versions" is never a reason to accept a failure. Make the exact line pass somewhere real.
- Select which checks to run by tool, from the list of changed files, never by a hand-typed list.
- Everything that a run reads (records, counts, claims) is final before the run starts.

## 9. Test only what changed

**Rule.** Make the fix correct first, by reading the code and tracing every caller. Then run
the tests for what changed, plus the rehearsal. The install probe and the automatic rollback
are the safety net. Do not rerun every suite for a few fixes.

**Incident.** For weeks, every package went through hours-long replica runs and a full
verification of about a thousand checks. They kept finding faults in the test tools, not in
the system, and each one moved the deadline by hours and burned machine time and usage limits.
I dropped them. Later the agent slid back: after fixing 7 regressions it reran a 197-case blind
set, two exams, a qualification suite and a latency benchmark. The problem was the testing
method, not the fixes.

**Apply it.**

- While iterating: targeted tests on the changed modules, seconds to minutes.
- Before sealing: the package's own suite once, then the rehearsal.
- The live probe after install covers the changed items and the things they feed.
- Exception: a package that changes an AI assistant's behaviour runs that assistant's full suite
  before sealing. A partial run once let a hard-coded number through that broke the assistant's
  own standards test on production.

## 10. Two failed rounds means redesign

**Rule.** If two rounds of fixes fail the same blind exam, stop patching and change the
design. Never start a third round of the same kind of patch. Set the exam's difficulty and the
pass bar at the start and never change them between rounds.

**Incident.** The assistant's language understanding was hand-written rules. Each blind exam
found new phrasings the rules missed; each round added more rules. Four rounds scored 6.5, 6,
7.5 and 7 out of 10, and used about 90 % of a week's usage budget. The fix was architectural: let
a model decide what a message means, and keep rules only as safety guards. That was clear after
round two.

**Apply it.**

- Count rounds in the report. At two failed rounds, the next message is a redesign proposal.
- Recommend architecture changes as soon as a pattern shows, not after it has used the budget.

## 11. When the design changes, change the method

**Rule.** After an architecture change, re-scope the old components to their new role and
update test expectations that encode the old design, each one declared before/after. Safety
expectations never change.

**Incident.** After the switch to model-decided intents, the model on its own scored 37 out
of 40 on the exam. With the old routing rules still layered on top, the combined system scored
26: the rules overrode correct answers. The agent kept adding precedence exceptions to the old
rules and grading against expectations written for the old design.

**Apply it.**

- Old components get a new, narrower job (here: safety, reading parameters, fallback), not exceptions.
- Exam answers that describe old behaviour are reviewed against what the user actually needs,
  and each change is listed. This is different from [weakening a check](changing-code.md#2-never-weaken-a-check):
  the bar stays where it was, the expected answer is corrected, and safety cases are untouchable.

## 12. Tool failures do not block the system's fixes

**Rule.** Sort every rehearsal failure quickly into two kinds: caused by the change or the
package, or caused by the copy or the test tool. Fix the first kind. Report the second kind in
one line, never as the headline, and never hold the package for it.

**Incident.** The night before a deadline, the sealed-copy rehearsal tool failed over and over
on its own problems: bind paths, locale, missing backups, a broken pipe, a bug in its judge. It
had never been run end to end before. Every fix's own suites were at 0 failures. The deadline
moved repeatedly anyway.

**Apply it.**

- Prove a test harness end to end before quoting any time that depends on it.
- Push one check of each kind through the harness first and read its real output.

## 13. Tests never write to live side files

**Rule.** A test that drives real handlers must redirect every side effect: the database, and
also logs, spools, outboxes and notification senders. Before the run, list the live side files
the code path can write. After the run, confirm they are byte-for-byte unchanged.

**Incident.** Three leaks in two days. First, a test pointed the database at a scratch copy,
but a failed-login path wrote to a fallback spool file when the database was busy, and the
live service drained the spool into the live append-only access log: one fake row, which the
agent was then correctly refused permission to delete. Second, a test of a termination flow
triggered a module that imported the notifier by itself; with no token in the test process the
alerts were queued in the live outbox, and four false "calculation blocked" alerts reached my
phone within minutes. Third, modules loaded fresh by path re-read their own log paths and wrote
to live log folders.

**Apply it.**

- Stub notifiers and loggers at the module that sends, not at the handler you happen to call.
- Snapshot size and mtime of live side folders before and after; fail if a changed file contains a test marker.
- Disclose any leak to the pilot immediately. Never edit an audit log to hide one.

## 14. Evidence is a frozen copy, never a file a runner overwrites

**Rule.** Records and reports cite a numbered, frozen copy of the evidence. Two runs never
write the same output file.

**Incident.** Two verification runs that shared one output file ran close together. Both came
back empty: each overwrote the other's file between the run finishing and the caller copying
it. The lock on the copy of production did not lock its output file.

**Apply it.**

- Each run writes to its own file name; copy it to `evidence/NN_name.txt` and cite that.
- Never start a second run of a tool while another run of it is writing.

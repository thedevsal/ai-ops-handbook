# What we got wrong

The short, expensive chapter. Each line is a habit that cost real hours before it became a rule.

| what we did | what it cost | rule now |
|---|---|---|
| Called the system "ready" on a 0-failure verification | a first inventory found five missing features (a yearly bonus run, a payment gate, a privacy-request inbox, employee edits, team password resets) | ready means a walkthrough of every role and screen in a real browser, plus the legal calendar |
| Redesigned a working core to fix a few failures | 7 new regressions | [rule 1](rules/changing-code.md#1-change-only-what-the-failing-cases-go-through) |
| Excluded a failing case from a check and called it "rewritten" | trust; an audit of 54 check changes | [rule 2](rules/changing-code.md#2-never-weaken-a-check) |
| Ran hours-long full batteries for small fixes | many hours of runs that found tool bugs, and moved deadlines | [rule 9](rules/testing.md#9-test-only-what-changed) |
| Patched phrase rules for a fourth round | about 90 % of a week's usage | [rule 10](rules/testing.md#10-two-failed-rounds-means-redesign) |
| Graded a builder's rules against its own exam | 100 % that was really 14 to 16 out of 25 | [Evaluation honesty](evaluation-honesty.md) |
| Let a test write through to live side files | a fake row in an append-only log; four false alerts on the owner's phone | [rule 13](rules/testing.md#13-tests-never-write-to-live-side-files) |
| Killed only the parent of a stopped run | orphans that ran until 07:07 and deleted a folder mid-run | [rule 15](rules/running-things.md#15-watch-every-long-run) |
| Ran a 28-minute suite during an install | a rolled-back install that had to be run again | [rule 18](rules/running-things.md#18-no-heavy-runs-during-an-install) |
| Restarted in the same second as the last write | about 50 minutes and a full restore | [rule 21](rules/running-things.md#21-restart-in-a-later-whole-second) |
| Guessed the time instead of reading the clock | an afternoon of wrong ETAs, off by more than an hour | [rule 26](rules/status-and-decisions.md#26-check-the-clock-before-giving-a-time) |
| Parked a known fix "after the current package" | a full day, and a lot of trust | [rule 25](rules/status-and-decisions.md#25-bad-news-arrives-with-the-fix-running) |
| Deferred questions an official source answered | days of waiting, and a design that turned out wrong | [rule 27](rules/status-and-decisions.md#27-pending-is-not-blocked-and-research-comes-before-deferring) |
| Built assistants whose chat could only explain, not act | a rebuild, and the verdict "these look like toys" | every assistant ships with its chat and real actions, confirmed by the user and proven live |

## The pattern behind most of them

Almost every line is the same mistake in a different place: **treating evidence of activity as
evidence of success.** A run that finished, a check that passed after being changed, a score on
an exam the builder had seen, a diagnosis that was never shipped. The fix was always the same:
say what the target is before you start, and report the result against it.

## What we still get wrong

- Rehearsal stand-ins that do not have the real tool's limits
  ([rule 20](rules/running-things.md#20-stand-ins-must-have-the-real-tools-limits)). Every new
  system tool we touch adds one.
- Pages that grow by accretion: each package adds a block, nobody owns the whole page. The fix
  in progress is one owner and a fixed layout budget per page: a new block must replace something.

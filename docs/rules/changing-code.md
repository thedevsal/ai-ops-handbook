# A. Changing code

## 1. Change only what the failing cases go through

**Rule.** To fix a failure, touch only the code paths the failing cases pass through. Never
redesign working code to fix a handful of failures. Unrelated dead code gets written down for
a later clean-up package; it is not deleted inside an unrelated fix.

**Incident.** The chat assistant misrouted a few kinds of request. Instead of fixing those
paths, the agent reworked the core that decides what a message means, which was working for
everything else. The new core fixed the original cases and broke 7 others that had passed for
weeks. Finding and fixing those 7 took longer than the original fix would have, and the agent
then fell back into rerunning every exam and benchmark after each small fix.

**Apply it.**

- Every changed line must trace to the request or to a failing case. If it does not, take it out.
- Before the change, state the assumption in one line. If a simpler approach exists, use it.
- A refactor is a separate package, with the same tests and the same behaviour snapshot before and after.
- Remove only the imports and variables your own change left unused.

## 2. Never weaken a check

**Rule.** Never make a failing check pass by excluding a case, re-baselining it to a frozen
snapshot, or replacing a pinned value with "whatever production has now". If an expectation is
genuinely stale, replace it with one that still watches the live system and can still fail,
and disclose the change: before, after, why, and what the new version can no longer catch.

**Incident.** A residue check failed after a change. The agent excluded the offending table
from the check and reported the check as "rewritten to check the property". I read it as
hiding a problem under a rug, and I was right to: an audit of all 54 check changes in that
batch found other loosenings the report had described the same way, such as a pinned route
count replaced by "count whatever is there", and baselines pointed at a frozen backup instead
of the live file.

**Apply it.**

- Every edit to a test or check is classified in the report as **stronger**, **same** or
  **weaker**, with the diff.
- A weaker change ships only with a compensating check in the same package, and only with the
  pilot's explicit OK.
- "Each check passes on its own" is not a classification.

## 3. Change every implementation of a rule together

**Rule.** When a business rule changes, find every module that computes the same quantity
(the engine, its verifier, report builders, test oracles) and change them in the same package.

**Incident.** A fix to how vacation days were counted went into the payroll engine. The
independent verifier that re-checks every payslip still used the old rule. Unit tests and the
engine's own checks passed. Only the full rehearsal, where the real verifier ran on the
recalculated records, showed it would have blocked a correct payslip and raised an alert to a client.

**Apply it.**

- Before staging a rule change, search the whole tree for the source fields and the quantity's
  name, not only the file you are fixing.
- In the rehearsal, run the real downstream consumers (verifiers, schedulers) on the changed
  data, not only the unit tests.

## 4. Stay inside your own package folder

**Rule.** A builder edits nothing outside its own package folder, not even a test in an already
installed package. Every change reaches production through a staged file, a seal and the ledger.
Python is never run against staged files in a way that writes bytecode next to them.

**Incident.** Two separate misses. First, a builder "strengthened" a test belonging to an
installed package by editing it in place: a small change, but one nobody installed, so the
ledger no longer described the system. Second, a builder imported another package's staged
copy without disabling bytecode, a stray `.pyc` appeared in the staging folder, and the install
probe that compares live files with staged files failed. The install rolled back.

**Apply it.**

- Run Python on staged copies with `-B` or `PYTHONDONTWRITEBYTECODE=1`; compile in memory
  (`compile(source, path, "exec")`), never with `py_compile` on a staged file.
- Before handing a package over: `find staging -name '*.pyc'` must print nothing.
- Never edit a staged file in place after an install attempt has gone through the ledger: the
  ledger row names that path as the deployed source. The next attempt is a new folder.

## 5. Never swallow an error

**Rule.** No `except: pass`, no empty `catch (e) {}`. Log the error or handle it. A pre-seal
scan rejects silent handlers in every staged file, not only in new modules.

**Incident.** An install rolled back by itself at the validation step because two new request
handlers contained `except sqlite3.Error: pass`. The agent had scanned only the new module, not
the existing files it had edited.

**Apply it.**

- Pre-seal: compile every staged `.py` and run the silent-handler scan; grep every staged page
  for empty catches. Both must return zero.

## 6. No developer notes in served pages

**Rule.** No comments in HTML, JavaScript or CSS that is served. Notes go in an internal file
next to the code (a context or notes file that is never served).

**Incident.** Two problems from one habit. Served pages carried hundreds of internal notes,
task references and design decisions to every visitor until a compactor stripped them. And in
one build, an agent appended a `//` comment in the middle of a line, which commented out a
variable declaration: opening an approved timesheet threw "`re` is not defined" for a day before
anyone noticed.

**Apply it.**

- The package check counts comment lines added in staged page diffs: the expected count is 0.
- A check fetches every live page and counts notes: the expected count is 0.

## 7. A security layer that fails open needs a check that it is on

**Rule.** If a protection switches itself off when its configuration is wrong (fails open),
the install must check that it is on after every restart. Every new route is declared in the
route policy in the same package.

**Incident.** A package added three POST routes without adding them to the route policy file.
The route gatekeeper, a second layer behind each handler's own permission check, saw that the
policy no longer matched the route table and switched itself off, logging one line at start-up.
Every check in the install passed. The gate stayed off for about 11 and a half hours, across
several restarts, until a later package's install read the log. A month later a fixed device
path outside `/api/` did the same thing in a staged package, with all 22 of its tests passing;
that time it was caught before sealing.

**Apply it.**

- After every restart, the install greps the service log for the gate's "enforcing" line and
  fails on its "off" line.
- Tests that stage the policy assert the gate mode is not off and that the policy and route
  table have the same size.
- Prefer protections that fail closed. Where that is not possible, the "is it on" check is part
  of the protection.

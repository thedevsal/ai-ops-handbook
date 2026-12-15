# The rulebook

27 rules in four groups. Each one has three parts:

- **Rule**: one or two sentences the agent can follow without interpretation.
- **Incident**: what happened the time we did not have it, with what it cost.
- **Apply it**: the concrete checks or habits that make the rule real.

A rule without an incident is an opinion, and agents treat opinions as negotiable. A rule with
an incident attached is a precedent, and they treat it as one.

## A. Changing code

- **1.** [Change only what the failing cases go through](changing-code.md#1-change-only-what-the-failing-cases-go-through)
- **2.** [Never weaken a check](changing-code.md#2-never-weaken-a-check)
- **3.** [Change every implementation of a rule together](changing-code.md#3-change-every-implementation-of-a-rule-together)
- **4.** [Stay inside your own package folder](changing-code.md#4-stay-inside-your-own-package-folder)
- **5.** [Never swallow an error](changing-code.md#5-never-swallow-an-error)
- **6.** [No developer notes in served pages](changing-code.md#6-no-developer-notes-in-served-pages)
- **7.** [A security layer that fails open needs a check that it is on](changing-code.md#7-a-security-layer-that-fails-open-needs-a-check-that-it-is-on)

## B. Testing and evidence

- **8.** [A new check must fail on the old code](testing.md#8-a-new-check-must-fail-on-the-old-code)
- **9.** [Test only what changed](testing.md#9-test-only-what-changed)
- **10.** [Two failed rounds means redesign](testing.md#10-two-failed-rounds-means-redesign)
- **11.** [When the design changes, change the method](testing.md#11-when-the-design-changes-change-the-method)
- **12.** [Tool failures do not block the system's fixes](testing.md#12-tool-failures-do-not-block-the-systems-fixes)
- **13.** [Tests never write to live side files](testing.md#13-tests-never-write-to-live-side-files)
- **14.** [Evidence is a frozen copy, never a file a runner overwrites](testing.md#14-evidence-is-a-frozen-copy-never-a-file-a-runner-overwrites)

## C. Running things

- **15.** [Watch every long run](running-things.md#15-watch-every-long-run)
- **16.** [Wait and stop by recorded PID only](running-things.md#16-wait-and-stop-by-recorded-pid-only)
- **17.** [Never edit a script while it runs](running-things.md#17-never-edit-a-script-while-it-runs)
- **18.** [No heavy runs during an install](running-things.md#18-no-heavy-runs-during-an-install)
- **19.** [Rehearse the exact install order, then run it again](running-things.md#19-rehearse-the-exact-install-order-then-run-it-again)
- **20.** [Stand-ins must have the real tool's limits](running-things.md#20-stand-ins-must-have-the-real-tools-limits)
- **21.** [Restart in a later whole second](running-things.md#21-restart-in-a-later-whole-second)
- **22.** [Group and permission changes need a real new session](running-things.md#22-group-and-permission-changes-need-a-real-new-session)
- **23.** [Know your power budget](running-things.md#23-know-your-power-budget)

## D. Status and decisions

- **24.** [Done is not passed](status-and-decisions.md#24-done-is-not-passed)
- **25.** [Bad news arrives with the fix running](status-and-decisions.md#25-bad-news-arrives-with-the-fix-running)
- **26.** [Check the clock before giving a time](status-and-decisions.md#26-check-the-clock-before-giving-a-time)
- **27.** [Pending is not blocked, and research comes before deferring](status-and-decisions.md#27-pending-is-not-blocked-and-research-comes-before-deferring)

The numbering is continuous across pages so a rule can be cited as "rule 16" in a brief.

# C. Running things

## 15. Watch every long run

**Rule.** Every long run gets a watcher on a short cycle (about 5 seconds) that compares each
new failure line against the last known-good baseline and alerts on the first one that is not
a known, reviewed cause. To stop a run, kill the whole process tree, children first, and
confirm with `ps` that none survive before starting another.

**Incident.** Failures were being found one full run at a time, so each fix cost another one
to three hours. Worse, "stopped" runs had only had their parent killed. Their children were
reparented and kept going: one battery started before midnight ran until 07:07, overlapping
the next runs, and an orphan deleted a staging folder in the middle of a later run.

**Apply it.**

- Start the watcher in the same step as the run.
- Before the run, update every expectation for the rules that changed: search all checks for
  the old rule first, instead of discovering them one run at a time.
- Never two long runs at once.

## 16. Wait and stop by recorded PID only

**Rule.** Record the PID when you start something and wait on it (`kill -0 $PID`). Never use
`pgrep -f` or `pkill -f` with a pattern that also appears in your own command line.

**Incident.** `pgrep -f pattern` matched the shell that was running it. It hung a wait loop
once and killed the agent's own shell three times in one day. Later, `nohup setsid bash run.sh &`
gave a `$!` that was setsid's own short-lived PID: the "finished" watcher fired after 5 seconds
while the real run continued, and a second copy of the run was started on top of it.

**Apply it.**

- `cmd & PID=$!` with no `setsid` wrapper, or `setsid -w`, or a supervisor that reports the real exit.
- To stop: `ps -eo pid,args | grep -F 'exact command'`, read the number, kill that number.
- Inside a sandbox, mount a private `/proc`, or process listings show the host's processes.

## 17. Never edit a script while it runs

**Rule.** Before editing any shell script, check that nothing is executing it. Put edits in a
scratch file and apply them after the run ends.

**Incident.** Bash reads a running script from the file at a byte offset. A 278-byte insertion
earlier in a script, made while a long run was inside a loop further down, would have made bash
resume in the middle of a line after the loop and execute a bare `> $out 2>&1`, emptying the
evidence file of the part that was running. It was caught and the exact bytes restored before
the loop ended.

**Apply it.**

- `ps -eo pid,args | grep -F script-name` before every edit to a `.sh` file.
- Install scripts are written to a new file and moved into place, never edited in place.

## 18. No heavy runs during an install

**Rule.** While the pilot runs an install, nothing else heavy runs on the machine: no full test
suites, no exams, no model benchmarks, no copies of production. Builders ask the coordinator
before any heavy run.

**Incident.** A builder started a 28-minute test suite while I was installing a different
package. Load rose to about 4.5. The install's timing-sensitive screen probe failed 4 checks and
the install rolled back. It had passed its rehearsal 30 minutes earlier on a quiet machine. I
had to run it again.

**Apply it.**

- Before saying "you can install", check `ps` for test runners, exam scripts and model servers
  under load, not only for copies and sandboxes.

## 19. Rehearse the exact install order, then run it again

**Rule.** Rehearse the install on a copy of production that is in the state the install will
create: migration first, then the probe, in that order. Then run the whole install a second
time with everything already applied. Each test setup must work before and after the migration.

**Incident.** A package's probe unconditionally added a database column that the package's own
migration had just created. The probe failed at my install and everything rolled back cleanly,
but it was an install failure that the right rehearsal would have made impossible. Earlier the
same day, a copy test wrote about 10 lines into a live log file.

**Apply it.**

- Rehearsal evidence shows the in-order run and the re-run.
- Every copy test records size and mtime of live logs, spools and databases before and after,
  and blocks launching any live script.

See [The delivery pipeline](../delivery-pipeline.md#3-rehearse-on-a-copy) for how the copy is made.

## 20. Stand-ins must have the real tool's limits

**Rule.** When a rehearsal uses a stand-in for a system tool, the stand-in must enforce the
real tool's limits. Lines pasted into system files are copied byte-exact.

**Incident.** An install that changed root's crontab was refused twice by its own pre-checks.
First, the new lines had three leading spaces, so they did not match the expected lines
exactly. Second, the real `crontab` cut a long file path at 99 characters when the file was
passed as an argument; the rehearsal's stand-in had no such limit. The fix was to pipe the new
crontab through standard input. Both refusals happened before anything changed, which is the
point of pre-checks, but both were rehearsal gaps.

**Apply it.**

- Compare pasted lines with `cmp` or a hash, not by eye.
- When a stand-in replaces a real command, write down the real command's limits (length, encoding,
  permissions) and test the stand-in against them.

## 21. Restart in a later whole second

**Rule.** After deploying files, wait until the clock is past the newest file's modification
second before restarting services. Check start times against file times in whole seconds, the
strictest rule any verifier uses.

**Incident.** An install wrote a file at 19:42:41.2 and the service manager restarted the
services at 19:42:41.4. One verifier compared process start time with file mtime in whole
seconds using "greater than", so it reported that the services had not restarted after the
change. The install's own check used fractions of a second and said yes. The whole install was
restored after about 50 minutes.

**Apply it.**

- `while [ "$(date +%s)" -le "$newest_mtime" ]; do sleep 0.2; done` before the restart.
- When verifiers disagree, the strictest one sets the rule for the install.

## 22. Group and permission changes need a real new session

**Rule.** After removing a user from a group, verify with the processes, not with the group
file. Logging out may not be enough.

**Incident.** A hardening package removed the main user from the `docker` group, which is
equivalent to root. After logout and login the group was still active: the per-user service
manager had kept running with the old groups, and new sessions inherited from it. Only a reboot
cleared it.

**Apply it.**

- Check `/proc/<pid>/status` (the `Groups:` line) of the user's running processes after the
  change. The install reports "applies after reboot" if any still carry the group.

## 23. Know your power budget

**Rule.** Write down what the power supply and the UPS can carry, and make the machine respect
it at boot, before any heavy service starts.

**Incident.** The server's UPS is rated 510 W. Both GPUs at full load, plus the rest of the
machine, can exceed that. Power caps had been set by hand and were lost on a reboot; the GPU
watchdog caught both cards running at their default limits (300 W and 240 W). The fix was a boot
unit that applies the caps (250 W and 160 W) before the model server starts, and a watchdog
alert when the caps are missing.

**Apply it.**

- Settings that protect hardware are applied by the boot sequence, not by a person once.
- A watchdog checks the setting, not only the temperature.
- The UPS has no data port, so a long power cut still means a manual, clean shutdown; that is
  in the runbook, with times.

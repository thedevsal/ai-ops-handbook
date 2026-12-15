# The delivery pipeline

Every change reaches production the same way. Each step can fail on its own, and a failed step
stops everything after it.

```mermaid
flowchart LR
    S[1 stage<br/>files in the package folder] --> SE[2 seal<br/>hashes of staged files<br/>and of the live base]
    SE --> R[3 rehearse<br/>the real install, twice,<br/>on a copy of production]
    R --> G[4 snapshot gate<br/>behaviour before vs after]
    G --> I[5 install<br/>started by the human]
    I --> P[6 probe<br/>the changed items, live]
    P -->|fail| RB[7 automatic rollback]
    P -->|pass| L[(8 ledger<br/>append-only, hash-chained)]
    RB --> L
```

A small open-source version of this pipeline, with a runnable demo, is in
[safe-deploy](https://github.com/thedevsal/safe-deploy).

## 1. Stage

The builder writes every new or changed file into its own package folder, mirroring the
production layout (`staging/out/<path>`). Nothing outside the folder changes
([rule 4](rules/changing-code.md#4-stay-inside-your-own-package-folder)).

The package also holds:

- the install script and its probe;
- a list of every live file the install will replace, with its current hash (the **base**);
- the tests for what changed, and evidence that each new check fails on the old code
  ([rule 8](rules/testing.md#8-a-new-check-must-fail-on-the-old-code));
- a short description for the ledger.

Pre-seal scans run here: compile every staged `.py` in memory, zero silent error handlers, zero
empty catches in pages, zero developer notes added to served files, zero bytecode files in staging.

## 2. Seal

Sealing records the hash of every staged file and of every live file it replaces. From then on:

- if a staged file changes, the seal is broken and the install refuses;
- if production changed since the seal (a hand fix, another install), the base no longer
  matches and the install refuses instead of silently overwriting it.

A fix after a failed attempt is a **new** package folder. The ledger row of the failed attempt
names the old folder as its source, and the ledger check requires that source to still hold the
bytes it deployed. Editing it in place once broke 55 checks at the next install.

## 3. Rehearse on a copy

The rehearsal runs the **real** install script, not a description of it, against a copy of
production, and runs it twice: the first run must install, the second must refuse because the
package is already installed.

How we make the copy:

- An overlay filesystem mounted over the production path itself, inside an unprivileged user,
  mount, network and PID namespace. Every path is the real one, every write lands in a
  scratch layer, the copy of the service cannot collide with the live one on its port, and
  anything the rehearsal starts dies with it.
- Before entering, the rehearsal refuses if live files differ from the seal. After leaving, it
  checks that live files, logs and the live ledger are byte-for-byte unchanged.
- A fingerprint of the whole copy is taken before and after. A file that changed without a
  ledger row fails the rehearsal.
- The order is the install's order: migration, then probe
  ([rule 19](rules/running-things.md#19-rehearse-the-exact-install-order-then-run-it-again)).

Two lessons from real failures:

**The environment is part of the install.** An install rolled back at my terminal because its
probe imported a module from the package's own tree. The rehearsal harness exported
`PYTHONPATH`; the install, started from a plain shell, did not. Rehearsals now run the install
with a cleared environment (`env -i` plus only the variables the install script sets itself),
so anything it needs must be set by the script.

**Copy databases with the database, not with `cp`.** A rehearsal reported a corrupt database
in its copy. The live service was running in SQLite's WAL mode: recent writes lived in the
`-wal` file next to the main file, and the copy combined a main file and a `-wal` file taken at
different moments. Nothing was wrong with the package. Now copies of live databases are made
with SQLite's online backup (`sqlite3 live.db ".backup copy.db"` or `VACUUM INTO`), which gives
one consistent file, and the live file is only ever opened read-only (`mode=ro`).

## 4. Snapshot gate

Before and after the change, the gate captures what the system answers: routes, pages, numbers
for fixed test accounts. It compares the two captures after masking volatile fields (clock
times, generated IDs). The package lists which paths are allowed to change. Any other
difference fails the gate.

The masking rule is written down, versioned and dated, because "this difference is fine" decided
case by case is how a gate stops meaning anything. When the rule had to change (clock times are
now "the day the snapshot runs, plus the next day", instead of two fixed dates), it changed as a
new version, with the old one kept, and only when no rehearsal was capturing.

For larger restructures the gate is the definition of done: a reorganisation of about 675 files
closed only when the before and after snapshots showed 0 differences.

## 5. Install, by the human

I run the install. The agent prepares the command; it never runs it on production.

The install checks, in order: the seal, the base, that a passing rehearsal exists for this
exact seal, and that the package is not already in the ledger. Any failure is a refusal: exit
code 2, nothing changed, and a ledger row saying why.

Then: back up every file it will replace, deploy atomically, wait for a later whole second
([rule 21](rules/running-things.md#21-restart-in-a-later-whole-second)), restart, probe.

## 6. Probe

The probe checks the changed items on the live system, and the things they feed. It must have
failed on the old code during staging, or it proves nothing. Probes of security layers that
fail open check that the layer is on after the restart
([rule 7](rules/changing-code.md#7-a-security-layer-that-fails-open-needs-a-check-that-it-is-on)).

## 7. Automatic rollback

If the probe or the gate fails, the install restores the sealed base, restarts, and confirms the
restore by hash. I do not have to do anything except read the reason. Because of this, a bad
package costs minutes. Because the reason is precise, the next package usually fixes it the
same hour.

## 8. Ledger

Every outcome is a row in an append-only, hash-chained ledger: installed, refused, rolled back.
Each row names the package, its seal, its source paths and the reason. Editing, removing or
inserting a row breaks the chain. The ledger is how I know what is on production without asking
anyone, and the audit log of the system is protected the same way: when a test leaked a fake
row into it, the agent asked to delete the row and was refused, correctly.

# Security habits

The agent has shell access to the machine that runs production. These habits are what make
that acceptable.

## What the agent never reads

- Secret, key, credential and session files are never opened, not even to "check the format".
  Every scanner and inventory tool the agent writes skips them by file name before opening anything.
- When a key must change, the agent writes the steps; the person rotates the key.
- A periodic scan looks for keys outside the vault (old notes, logs, downloads). After one scan,
  loose key files were shredded, the matching lines in old notes replaced with a placeholder, and
  every exposed service's key rotated.

## Root must never run what a user can edit

The most serious finding of our own audit was not an exploit. A watchdog service ran as root
from a directory the normal user could write to. Anyone with the user's password, or any code
running as the user, could edit that script and become root at the next restart. A root cleanup
job in cron had the same shape, and it had deleted nothing in weeks, so it was retired instead
of fixed.

The other one: the main user was in the `docker` group, which is root by another name. It was
removed, and verified on running processes
([rule 22](rules/running-things.md#22-group-and-permission-changes-need-a-real-new-session)).

A tool that finds this whole class of problem is in
[linux-hardening-audit](https://github.com/thedevsal/linux-hardening-audit).

## Layers that fail open

A protection that switches itself off when its configuration is wrong needs a check that it is
on, after every restart. Our route gatekeeper was off for about 11 and a half hours, with every
check passing ([rule 7](rules/changing-code.md#7-a-security-layer-that-fails-open-needs-a-check-that-it-is-on)).

## Enforce on the server, not on the page

- A team member must never see the account owner's plan, price or invoices. Hiding a section on
  the page is not enough; the server refuses to send it to that role.
- The emergency control page (start, stop, total purge) is the operator's alone. It is not
  served at all through the public address, with or without a session: it answers "not found".
  It opens only on the machine itself or over a private network, and still asks for the
  operator's password. A check tries it from the public address as every role.
- Operator login: lockout after repeated failures, TOTP, single-use backup codes, a login-only page.

## Nothing internal in client-facing output

- No model or engine names in client pages, assistant replies, error texts or exports. A test in
  every assistant package scans client-facing output for them.
- No developer notes in served pages ([rule 6](rules/changing-code.md#6-no-developer-notes-in-served-pages)).
- No internal exception class names in messages to clients.

## Third-party code

- Read it in full before installing. Run an offline static scanner on it. Check the license of
  every component, including models and data files, not only the code: one wake-word library had
  Apache-2.0 code but non-commercial pretrained models.
- Keep downloaded tools outside the production tree. A scanner placed inside the tree was
  picked up by the production validator and broke it.
- Prefer tools you can run offline, without network, inside a namespace.

## Tests and audit logs

- Tests redirect every side effect, not only the database
  ([rule 13](rules/testing.md#13-tests-never-write-to-live-side-files)).
- The audit log is append-only. When a test leaked a fake row into it, the right outcome was
  disclosure, not deletion.

## Backups

Backups are encrypted and leave the machine. What a backup actually contains is checked, not
assumed: an audit of backups found that an old service was backing up a stale copy of a
database, from a path the system no longer used. It looked like a backup and was cited as one until someone checked.

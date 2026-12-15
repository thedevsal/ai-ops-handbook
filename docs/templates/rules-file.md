# Rules file

<Every agent session reads this file first. Keep it short: one line per rule, a link to the
incident for each, and the context an agent cannot work out from the code.>

## Roles

- The owner decides: prices, legal meaning, client-facing wording, security rules, scope,
  removing any mechanism the owner uses. Ask, with options and a recommendation.
- Everything else: decide, say which option you took in one line, act the same hour.
- The owner runs every install on production. Agents build, seal and rehearse; they never deploy.

## Changing code

- Change only what the failing cases go through; refactors are separate packages. <incident link>
- Never weaken a check; classify every test edit stronger / same / weaker. <incident link>
- Change every implementation of a rule together. <incident link>
- Stay inside your package folder; no `.pyc` in staging. <incident link>
- No silent error handlers; no developer notes in served pages. <incident link>

## Testing

- A new check fails on the old code before you trust it. <incident link>
- Test only what changed; the install probe and rollback are the net. <incident link>
- Two failed rounds of the same patch: stop and redesign. <incident link>
- Tests redirect every side effect, not only the database. <incident link>

## Running things

- Watch long runs on a ~5 s cycle; kill whole trees; confirm 0 left. <incident link>
- Wait and stop by recorded PID only; never `pkill -f`. <incident link>
- Never edit a script while it runs. <incident link>
- No heavy runs during an install. <incident link>
- Never read secret, key or credential files.

## Status

- Say what ran and the result against its mark; never "done". <incident link>
- Bad news arrives with the fix running and a verify time. <incident link>
- Read the clock before giving any time. <incident link>

## Project context

- What the system is: <two lines>
- Where things live: <the folders an agent needs, and what is in each>
- Current plan: <the next three packages, in order>
- Where notes go: <the internal notes file; never served pages>

## Memory

<Agents keep short notes here or in a linked index: one line per note, each with why and how
to apply. Keep the index under its size limit, so important lines are never cut off.>

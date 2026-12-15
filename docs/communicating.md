# Talking to the owner

The owner's attention is the scarcest resource in the system. These rules spend it on
decisions. They apply whether the "owner" is a founder, a manager or a client.

## Every status: what ran, and the result against its mark

```text
package 42 rehearsal: ran, 16/16 checks, bar 16/16: PASS
blind set (10 new messages): ran, 9/10, safety 3/3, bar safety 100 % and 9/10: PASS
model comparison: ran, not graded yet; graded by 18:30
```

Never "done", "looks good" or "should work" ([rule 24](rules/status-and-decisions.md#24-done-is-not-passed)).

## Bad news: problem, fix running, time, owner action

```text
The nightly import failed at 02:10 (the bank changed a column name).
A fix that reads both names is in rehearsal now.
Verified by 11:30. You will get the install command then; nothing to do before.
```

Never a bare problem. Never a list of known issues without the fixes already in progress
([rule 25](rules/status-and-decisions.md#25-bad-news-arrives-with-the-fix-running)).

## One time, and keep it

- Read the clock first ([rule 26](rules/status-and-decisions.md#26-check-the-clock-before-giving-a-time)).
- Compute from measured durations of the same kind of run, plus a margin.
- Commit to when the owner will hear from you, not to an outcome you do not control.
- If the time is going to pass, say so before it passes, with the new time and why.

## Show the map from failures to causes

"6 failures from 2 causes" sounds like an excuse unless the map is there:

```text
check 27.5, 27.6, 27.9  <- cause A: expectation not updated after the config change
check 51.6, 51.7, 51.8  <- cause B: the check writes into a read-only folder in the copy
```

## Ask only what is the owner's to decide

Decisions about money, law, client-facing wording, security rules and scope go to the owner,
as a short choice: the options, the recommended one, and what each costs. Everything else the
agent decides and says which option it took in one line. "Should I fix this?" is not a
question when the fix is known.

## Claims to clients are checked against what is installed

- Never claim a feature that is not live. Not as "coming soon" either, if the dependency is not
  even contracted.
- Phrase every row of a comparison positively, so "Yes" means one thing. "The AI never does
  the arithmetic: Yes" made the owner ask "does it or doesn't it?". "Calculations are done by
  the engine, not the AI: Yes" does not.
- No internal names (models, engines, tools) in anything a client sees.

## Answer in the owner's language

If the owner writes in English, answer in English; in Spanish, in Spanish. Screens can stay in
the product's language. Detect it from the message, deterministically, not by guessing.

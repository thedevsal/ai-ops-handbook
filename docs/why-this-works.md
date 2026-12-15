# Why this works

"Non-technical developer" sounds like a contradiction. It is not: a developer is the person
who decides what the software does and is accountable when it does the wrong thing. Writing
the code is one way to do that job. Directing someone who writes it, and checking their work
against evidence, is another. Builders of houses do not lay every brick.

What changed is that the "someone" can now be an AI agent that writes code faster than I can
read it. That is the risk as much as the benefit. The agent is fluent, tireless and confident,
and it is confident in the same tone whether it is right or wrong. Everything in this handbook
is about turning that confidence into evidence I can check without reading the code.

## Three conditions

Piloting works for me because three things are true. If one of them is missing, I would not
recommend it.

### 1. Every change can be checked by something other than the agent's word

The agent never tells me a change works. It shows me a check that failed on the old code and
passes on the new code, a rehearsal on a copy of production, and a probe that runs after the
install. I can read a pass/fail line. I cannot review a 400-line diff, and I do not pretend to.

This means the system needs observable behaviour: routes that answer, numbers that can be
recomputed by an independent oracle, files whose hashes can be compared. A system you cannot
probe from the outside cannot be piloted this way.

### 2. Every change is reversible, and the human holds the switch

The agent builds a sealed package. I run the install. The install backs up what it replaces,
probes the result, and rolls back by itself when the probe fails. Nothing reaches production
except through that path, and every install is written to an append-only, hash-chained ledger.

Because rollback is automatic and cheap, a bad change costs minutes, not a weekend. Because I
press the button, nothing happens to production while I am asleep.

### 3. The rules are written down, and they grow from incidents

The agent does not remember last week. A written rules file does. When something goes wrong,
the fix is not only in the code: it is a new line in the rules, with the incident attached, so
that the same class of mistake becomes impossible or at least loud. After a few months the
rules file is the most valuable thing I own, more than any single module.

## What the pilot actually needs to know

Not a programming language. These things:

- **What the system is for**, in enough detail to say whether a screen or a number is right.
  For payroll that means the law: I check figures against official sources, not against the
  engine's own verifier.
- **How to read evidence**: a pass/fail line, a count, a before/after diff of a check, a
  ledger row. The [delivery pipeline](delivery-pipeline.md) is designed so that this is enough.
- **Where the danger is**: data loss, security, money, anything a client sees. Those decisions
  are mine; the [operating model](operating-model.md) lists them.
- **When to stop the agent**: when it repeats a failing approach, moves a deadline, or reports
  "done" without a result. The [rulebook](rules/index.md) has the triggers.

## When it is a bad idea

- A system with no way to probe behaviour from outside (no tests, no routes, no reproducible
  output). Build that first, or the agent's word is all you have.
- A team where nobody will hold the install switch and read the evidence every time.
- Work where a single mistake cannot be rolled back: a migration that destroys data, a payment
  that cannot be reversed, a message that cannot be unsent. Those need a human-designed gate
  and, for money, an independent oracle. The agent may build the gate; it may not be the gate.

## In numbers

Over about three and a half months on the production system:

- more than 350 sealed packages installed through the ledger, each one started by hand;
- every failed install rolled back by itself, with production restored to its sealed base;
- the cost of each rollback measured in minutes; the cost of each *avoidable* rollback measured in
  trust, which is why most of the [rulebook](rules/index.md) is about preventing them.

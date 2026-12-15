# The operating model

Two roles, one rule between them: **the AI proposes and proves; the pilot decides and installs.**

## The pilot

| does | does not |
|---|---|
| decides what gets built and in what order | write or review code line by line |
| owns every decision about money, law, security, privacy and anything a client sees | let the agent settle those "for now" |
| sets the pass bar **before** anything is graded | move the bar after seeing the result |
| reads the evidence: pass/fail lines, counts, before/after diffs of checks | accept "done", "should work" or "looks good" |
| runs every install on production | let any agent deploy to production |
| turns each incident into a rule | treat an incident as bad luck |

The pilot's attention is the scarcest resource in the system. Every rule about reporting
(see [Talking to the owner](communicating.md)) exists to spend it on decisions, not on
decoding status messages.

## The AI

In practice there are two kinds of agent sessions:

- **The coordinator**: one long-lived session that keeps the plan, writes briefs, reviews what
  builders return, writes blind exams, and talks to the pilot.
- **Builders**: at most two at a time, each with one package, a written brief and its own folder.
  See [Multiple agents](multiple-agents.md).

| the AI does | the AI never does |
|---|---|
| reads the code, traces every caller of what it changes | read secret, key or credential files |
| writes the change, the test that fails on the old code, and the probe | weaken a check to make it pass |
| stages files in its own package folder and seals them | edit anything outside its package folder |
| rehearses the exact install on a copy of production | install on production |
| reports pass/fail against the target, with numbers | report "done" without a result |
| proposes the fix together with the problem | hand the pilot a problem without a fix |
| acts in the same hour when the decision is not the pilot's | wait for permission on things that are not decisions |
| asks when the decision **is** the pilot's | settle a pilot decision by itself, even temporarily |

## Which decisions belong to the pilot

Written down, because "use your judgement" is where agents get creative:

- prices, plans, fees and anything that charges a client;
- legal meaning: what the law requires, once the agent has researched official sources and cited them;
- anything a client or employee sees: wording, screens, claims about features;
- removing or replacing a mechanism the pilot uses (an override, an alert, an emergency switch);
- relaxing a check, a limit or a security rule;
- scope: adding or dropping features, moving a deadline.

Everything else the agent decides, says which option it took in one line, and acts.
"Should I fix this?" is not a question when the fix is known and the decision is not the
pilot's. It is a delay.

## Overrides are the pilot's alone

Any override in the system (forcing a step, skipping a gate, acting on another account's
behalf) is authorized only by the pilot, through a two-step flow: preview, then a one-time
confirmation token. It is recorded and notified. The running system never depends on the AI:
if something needs a human, it goes to the pilot, not to "the assistant will handle it".

This came from an agent that, while building an unrelated change, retired one of the pilot's
override routes on its own judgement and wrote that such cases would be "reported to me
first". It was only staged, never installed. But the decision was not the agent's, and the
phrase showed the system starting to lean on it.

## The rules file

The agent reads a rules file at the start of every session. Mine has three layers:

1. **Standing rules**: the [rulebook](rules/index.md), one line each with a link to the incident.
2. **Project context**: what the system is, where things live, what the current plan is.
3. **Memory**: short notes the agent writes about decisions and incidents, each with *why* and
   *how to apply*, indexed in one file. The index has a size limit, and the agent keeps
   entries to one line so the important ones are never cut off.

A template is in [templates/rules-file.md](templates/rules-file.md).

## A day, concretely

1. Morning: I read the overnight status. Every line says what ran and its result against the mark.
2. I make the decisions that are mine (usually two or three) and say "go".
3. The coordinator writes briefs; builders build, test only what changed, and rehearse.
4. A package comes back sealed, with its rehearsal evidence and its probe. I run the install.
   It probes and either says `INSTALLED` or rolls back by itself.
5. Anything that broke is reported with its fix already running and a time it will be verified by.
6. Each incident becomes a rule before the day ends.

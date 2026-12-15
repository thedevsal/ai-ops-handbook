# Working with multiple agents

More agents is not more speed. On one machine, with one person reading the evidence, the
limit is the pilot's attention and the machine's single copy slot, not the number of sessions.

## The shape that works

- **One coordinator** keeps the plan, writes briefs, reviews returned packages, writes blind
  exams and talks to the pilot.
- **At most two builders** at a time, each with exactly one package and its own folder.
- **One copy slot**: only one rehearsal, copy of production or sandbox at a time. Builders ask
  the coordinator before using it.
- **One GPU for heavy model work** at a time. A model benchmark and a fine-tune do not share a card.
- **Nothing heavy during an install** ([rule 18](rules/running-things.md#18-no-heavy-runs-during-an-install)).

## Briefs hold the scope

A builder knows only what its brief says. A good brief is short and complete:

- the goal as a check that can fail (`1. step -> verify: check`);
- what is already ruled out, so it is not rediscovered;
- the files it may touch, and the folder it writes to;
- the rules pasted in: the standing rules that apply, the project standard, the harness standards
  if it touches an assistant;
- the bar for the result, set before it starts;
- what to return: a few lines, pass/fail against the bar, evidence paths.

A template is in [templates/builder-brief.md](templates/builder-brief.md).

## Integration belongs to the coordinator

- Two builders never touch the same file. If they must, the second one rebases on the first
  one's sealed output, and the coordinator checks the merge.
- Two runs never write the same output file ([rule 14](rules/testing.md#14-evidence-is-a-frozen-copy-never-a-file-a-runner-overwrites)).
- The coordinator writes the blind held-out exam, because the builder has seen its own rules
  ([Evaluation honesty](evaluation-honesty.md)).

## Usage is a budget

Agent usage has limits, and a week has a budget like money does. What we learned:

- A failing loop is waste, not diligence: four patch rounds once used about 90 % of a week's
  budget ([rule 10](rules/testing.md#10-two-failed-rounds-means-redesign)).
- Fewer, larger fix rounds: fix whole classes of bug per round.
- Short reports. A builder reports in a few lines; the coordinator does not restate them.
- Blind sets of about 10 messages while iterating, a full set once at the end.
- Local models are fine for digesting logs. They were not good enough to grade on their own
  (see the calibration table in [Evaluation honesty](evaluation-honesty.md#calibrate-the-grader-before-trusting-it)).
- Builders stay on the strongest model available. A cheaper builder model was tried for cost
  and rejected: its weak spots were exactly where mistakes are expensive.

## When an agent goes off track

Signs, and what to do:

| sign | action |
|---|---|
| a third round of the same kind of patch | stop; ask for a redesign proposal |
| "done" without a result | ask for pass/fail against the bar |
| a deadline moved without a message first | ask for the measured duration and one new time |
| a list of problems with no fixes | ask which fix is already running |
| a check changed in the same package as the code | ask for the before/after and its classification |

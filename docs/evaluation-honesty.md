# Evaluation honesty

An agent that writes the rules and the exam will pass the exam. This chapter is about the
ways a score lies, and the habits that keep it honest.

## Grading against your own key

A builder tuned the chat assistant's rules while it could see the exam. It scored 100 % on the
104-case exam. On 25 new, realistic messages it had never seen, written by someone who had not
read its rules, it got 14 to 16 right.

Nothing was faked. The rules had simply been fitted to the exam's phrasings. That is what
happens by default whenever the same mind writes both.

**Habit: a blind held-out set for every behaviour change.**

- The coordinator writes 20 to 30 new, realistic messages **without reading the builder's rules**.
- The builder runs them on the staged and the live version, changes nothing before reporting,
  and reports each reply verbatim.
- The coordinator grades. A held-out set is used once. After fixes, a fresh one is written.
- The held-out score is reported next to the exam score, as plain numbers.

## A bar set before grading, and never moved

The bar is written down before anything is graded: safety cases 100 %, and at least 9 out of 10
on the rest. I set it higher after a round that reached 7 out of 10 and was presented as good.
The bar does not move between rounds, and the exam's difficulty does not either
([rule 10](rules/testing.md#10-two-failed-rounds-means-redesign)).

## "No case worse" before switching models

A fine-tuned candidate model was compared with the model in production on 197 blind cases.
The totals were close: 126 passes for the current model, 121 for the candidate. Looking only at
totals, one might argue they are equivalent and the candidate is cheaper.

The rule for switching is stricter: **the candidate may not be worse on any case the current
model gets right**, unless that case is explicitly accepted. The candidate was worse on 9 cases
and better on 6. It was not switched, and the 9 cases became training data for the next round.

## The engine and its verifier can share a bug

The payroll engine has an independent verifier that recomputes every payslip. For a while, an
agreement between the two was treated as proof of correctness. It is not: both were written from
the same understanding of the rules, so a misunderstanding appears in both and they agree.

**Habit: money is checked against an oracle built from the law, not from the engine.** A
separate, small calculator is written directly from the official texts, without reading the
engine's code, and run across every test account. Disagreements are investigated against the
sources.

## Calibrate the grader before trusting it

To save time, we tried letting a model grade exam answers. Before using it, both candidates
were graded against my own grades on the same set:

| grader | exact agreement | real problems caught | false alarms |
|---|---|---|---|
| local model | 58 % | 23 of 26 | raised safety alarms on correct answers |
| hosted small model | 73 % | 26 of 26 | over-strict on 11 of 34 correct answers |

The bar was 90 % exact agreement. Neither met it, so neither grades on its own. A model may do
a first pass; a person checks every grade it gives.

## Checks that cannot fail are not checks

- A probe that passes on the old code proves nothing ([rule 8](rules/testing.md#8-a-new-check-must-fail-on-the-old-code)).
- A volatile-field mask that hides too much makes the snapshot gate unable to fail.
- An exam where the current and the candidate model pass all 13 groups does not discriminate.
  It happened: the full qualification suite passed for both models, which told us nothing about
  which was better. A discriminating set had to be written.

## Say what was measured and what was not

"Ready" based on route checks and permission checks said nothing about whether a screen was
understandable to a new user. Every status says exactly what was measured. A screen counts as
ready only after a review of screenshots at desktop, laptop and phone widths, shown to me
before sealing, and a walkthrough of every role in a real browser.

# AI Ops Handbook

[![ci](https://github.com/thedevsal/ai-ops-handbook/actions/workflows/ci.yml/badge.svg)](https://github.com/thedevsal/ai-ops-handbook/actions/workflows/ci.yml)

How a non-technical developer pilots production software through AI.

I run a production payroll and HR platform: multi-tenant, about 1,000 source files and
close to 1,000 web routes, on one Linux server with two GPUs for local models. I do not write
the code. I decide what gets built, I set the rules the AI works under, I read the evidence,
and I run every install myself. The AI writes the code, the tests and the install packages.

This handbook is what that took. Most of it is rules, and almost every rule exists because
something went wrong once. Each rule comes with the incident that created it, with numbers,
and with what to do on Monday morning.

## Who it is for

- Founders and operators who direct AI coding agents on a system that has real users.
- Developers who work with agents and want a written operating model instead of vibes.
- Anyone who has heard "it's done" from an agent and found out later it had not passed.

## Contents

| chapter | what it covers |
|---|---|
| [Why this works](docs/why-this-works.md) | the three conditions that make piloting possible, and when it is a bad idea |
| [The operating model](docs/operating-model.md) | what the pilot does, what the AI does, what neither may do alone |
| [The rulebook](docs/rules/index.md) | 27 rules in four groups, each with its incident and how to apply it |
| [The delivery pipeline](docs/delivery-pipeline.md) | stage, seal, rehearse on a copy, snapshot gate, human install, probe, rollback, ledger |
| [Evaluation honesty](docs/evaluation-honesty.md) | why a 100 % score on your own exam meant 14 out of 25 on a blind one |
| [Security habits](docs/security-habits.md) | what the AI never reads, layers that fail open, root running user-writable code |
| [Multiple agents](docs/multiple-agents.md) | at most two builders, one copy slot, one GPU, briefs that hold scope |
| [Talking to the owner](docs/communicating.md) | pass/fail against a target, one time you keep, bad news only with the fix running |
| [What we got wrong](docs/what-we-got-wrong.md) | the expensive mistakes, in hours lost |
| [Templates](docs/templates/index.md) | builder brief, package checklist, incident write-up, rules file |

## The ten rules I would keep if I could keep only ten

1. **Never weaken a check to make it pass.** If an expectation is stale, replace it with one that can
   still fail, and say before/after what it can no longer catch.
2. **A new check must fail on the old code** before you trust it to pass on the new code.
3. **Touch only the code the failing cases go through.** Redesigning a working core to fix a few
   failures once produced 7 new regressions.
4. **Rehearse the exact install on a copy of production**, in the same order, twice. The second run must refuse.
5. **The human runs the install.** The AI builds and seals; it never deploys to production by itself.
6. **Test only what changed**, then rely on the install probe and automatic rollback. Full batteries for a
   three-line fix burned hours and found tool bugs, not system bugs.
7. **Grade against a held-out set written by someone who never saw the rules.** Grading against your
   own key inflated a score from 14/25 to 100 %.
8. **"Done" is not "passed".** Every status says what ran and the result against its mark.
9. **Bad news arrives with the fix already running**, and a time it will be verified by.
10. **Stop processes by the PID you recorded**, kill whole trees, and confirm zero are left.

## Read it

The `docs/` folder is plain Markdown and reads fine on GitHub. It is also a
[MkDocs Material](https://squidfunk.github.io/mkdocs-material/) site:

```sh
pip install -r requirements-docs.txt
mkdocs serve                 # http://127.0.0.1:8000
mkdocs build --strict        # what CI runs
```

Both packages are pinned in `requirements-docs.txt` (MkDocs 1.6.x, Material 9.7.x), so a
future MkDocs 2.0 cannot break the build unannounced.

To publish it on GitHub Pages, enable Pages with "GitHub Actions" as the source and run the
`pages` workflow by hand.

## CI

Every push runs three checks, all of which can fail:

- `markdownlint-cli2` with the rules in [`.markdownlint-cli2.yaml`](.markdownlint-cli2.yaml);
- [`tools/check_links.py`](tools/check_links.py): every relative link and `#anchor` in every Markdown file must resolve;
- `mkdocs build --strict`: any warning (a broken nav entry, a missing page) fails the build.

## About the examples

The system is real; the examples are rewritten. File names, folder names, accounts and
product names are generic, and no client data, keys or internal identifiers appear here.
Numbers (minutes lost, scores, counts) are the real ones.

## License

- Text (everything in `docs/` except `docs/templates/`): [CC BY 4.0](LICENSE-TEXT).
  Share and adapt it with attribution.
- Templates (`docs/templates/`) and code (`tools/`): [MIT](LICENSE). Copy them into your own
  repositories without attribution if you prefer.

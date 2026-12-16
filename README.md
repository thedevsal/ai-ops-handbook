# AI Ops Handbook

[![ci](https://github.com/thedevsal/ai-ops-handbook/actions/workflows/ci.yml/badge.svg)](https://github.com/thedevsal/ai-ops-handbook/actions/workflows/ci.yml)

A handbook on running production software through AI coding agents, for founders, operators and
developers who direct agents on a system with real users.

## Why it matters

I run a production payroll and HR platform (multi-tenant, about 1,000 source files, one Linux
server) without writing the code myself. I decide what gets built, set the rules the AI works
under, read the evidence and run every install. This is the operating model that took.

## Quick start

The `docs/` folder is plain Markdown and reads on GitHub; start at
[the rulebook](docs/rules/index.md). It also builds as a
[MkDocs Material](https://squidfunk.github.io/mkdocs-material/) site:

```sh
pip install -r requirements-docs.txt   # MkDocs 1.6.x and Material 9.7.x, pinned
mkdocs serve                           # http://127.0.0.1:8000
mkdocs build --strict                  # what CI runs
```

## How it works

Each rule states the rule, the incident that created it, and how to apply it on Monday morning.

| chapter | what it covers |
|---|---|
| [Why this works](docs/why-this-works.md) | the three conditions that make piloting possible, and when it is a bad idea |
| [The operating model](docs/operating-model.md) | what the pilot does, what the AI does, what neither may do alone |
| [The rulebook](docs/rules/index.md) | 27 rules in four groups |
| [The delivery pipeline](docs/delivery-pipeline.md) | stage, seal, rehearse on a copy, snapshot gate, human install, probe, rollback, ledger |
| [Evaluation honesty](docs/evaluation-honesty.md) | why a 100 % score on your own exam meant 14 out of 25 on a blind one |
| [Security habits](docs/security-habits.md) | what the AI never reads, layers that fail open, root running user-writable code |
| [Multiple agents](docs/multiple-agents.md) | at most two builders, one copy slot, one GPU, briefs that hold scope |
| [Talking to the owner](docs/communicating.md) | pass/fail against a target, one time you keep, bad news only with the fix running |
| [What we got wrong](docs/what-we-got-wrong.md) | the expensive mistakes, in hours lost |
| [Templates](docs/templates/index.md) | builder brief, package checklist, incident write-up, rules file |

The ten rules I would keep if I could keep only ten:

1. Never weaken a check to make it pass. Replace a stale expectation with one that can still fail.
2. A new check must fail on the old code before you trust it to pass on the new code.
3. Touch only the code the failing cases go through.
4. Rehearse the exact install on a copy of production, twice. The second run must refuse.
5. The human runs the install. The AI builds and seals; it never deploys to production.
6. Test only what changed, then rely on the install probe and automatic rollback.
7. Grade against a held-out set written by someone who never saw the rules.
8. "Done" is not "passed". Every status says what ran and the result against its mark.
9. Bad news arrives with the fix already running, and a time it will be verified by.
10. Stop processes by the PID you recorded, kill whole trees, and confirm none are left.

## Results

The handbook's own checks, all able to fail, run on every push:

| check | result |
|---|---|
| `markdownlint-cli2` with [`.markdownlint-cli2.yaml`](.markdownlint-cli2.yaml) | 0 errors |
| [`tools/check_links.py`](tools/check_links.py): relative links and `#anchors` | 21 Markdown files, 0 broken links |
| the link checker's own tests | 5 pass |
| `mkdocs build --strict`: any warning fails | builds clean |

The system is real; the examples are rewritten. File names, accounts and product names are
generic, and no client data, keys or internal identifiers appear. The numbers (minutes lost,
scores, counts) are the real ones.

## Limits

It describes one operator's practice on one production system: one server and at most two
agents working at once. It has not been tried by a larger team.

## License

- Text (everything in `docs/` except `docs/templates/`): [CC BY 4.0](LICENSE-TEXT).
- Templates (`docs/templates/`) and code (`tools/`): [MIT](LICENSE).

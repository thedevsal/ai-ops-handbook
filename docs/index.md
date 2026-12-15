# AI Ops Handbook

How a non-technical developer pilots production software through AI.

I run a production payroll and HR platform: multi-tenant, about 1,000 source files and close
to 1,000 web routes, on one Linux server with two GPUs for local models. I do not write the
code. I decide what gets built, I set the rules the AI works under, I read the evidence, and I
run every install myself. The AI writes the code, the tests and the install packages.

Most of this handbook is rules. Almost every rule exists because something went wrong once,
so each comes with the incident that created it, the numbers, and what to do about it.

## Start here

1. [Why this works](why-this-works.md): the conditions that make it possible.
2. [The operating model](operating-model.md): who does what.
3. [The rulebook](rules/index.md): 27 rules, each with its incident.
4. [The delivery pipeline](delivery-pipeline.md): how a change reaches production.
5. [What we got wrong](what-we-got-wrong.md): the short, expensive chapter.

Then take what you need from the [templates](templates/index.md).

## A note on the examples

The system is real; the examples are rewritten. Names of files, folders, accounts and products
are generic, and nothing here comes from client data. The numbers are the real ones.

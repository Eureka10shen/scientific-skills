---
name: scientific-code-style
description: Use when writing, refactoring, or reviewing computational research code, numerical methods, simulations, scientific machine learning, data-analysis pipelines, or reproducible experiments.
---

# Scientific Code Style

## Core Principle

Make the code read like the scientific computation. Preserve scientific
meaning and evidence before improving software structure.

This skill is advisory. Learn the repository and make the smallest change that
serves the task; do not force a preferred architecture onto working research
code.

## Start With Context

Before proposing or editing:

1. Read applicable repository instructions and existing conventions.
2. State the scientific objective, central quantities, and expected evidence.
3. Locate equations, algorithms, data conventions, experiment entry points,
   and trusted outputs.
4. Identify units, shapes, indexing, coordinate or basis order, sign
   conventions, precision, randomness, and tolerances that affect the result.
5. Read [references/scientific-code-style.md](references/scientific-code-style.md)
   for the detailed guidance relevant to the task.

If the scientific intent or acceptance evidence is unclear, investigate the
repository or ask a focused question rather than inventing a convention.

## Choose the Mode

### Writing

Map the scientific reasoning to direct, inspectable code. Expose useful
intermediate quantities, record result-changing settings, and add focused
evidence such as an invariant, trusted reference, limiting case, convergence
check, or bounded end-to-end run.

### Refactoring

State what scientific behavior must remain unchanged before editing. Preserve
validated numerical kernels first, simplify only task-relevant structure, and
compare before/after scientific outputs with justified tolerances.

Do not use this skill as permission for broad cleanup.

### Reviewing

Default to reporting findings without editing files. Order findings by:

1. scientific correctness risk
2. equation or algorithm correspondence
3. reproducibility and validation gaps
4. readability and ease of modification
5. measured performance and necessary engineering

For each material finding, give concrete evidence, scientific impact, and the
smallest useful remedy. Separate confirmed defects from questions and evidence
gaps. If no material issue is found, say so and identify remaining validation
limits.

## Resolve Trade-Offs

Prefer, in order:

1. scientific correctness
2. correspondence between scientific reasoning and implementation
3. reproducibility
4. readability
5. ease of modification
6. measured numerical efficiency
7. hypothetical extensibility

This ordering does not override explicit repository rules, security, data
protection, collaboration formats, or production requirements. Keep the
smallest engineering safeguard that protects a real risk.

## Keep Guidance Domain-Neutral

Express the general scientific role before using a domain example. Terms such
as a Hamiltonian, wavefunction, PDE residual, molecular trajectory, or JAX
random key are examples, not universal requirements. Adopt the vocabulary,
framework, and evidence standards of the project being changed.

Do not require a fixed language, directory layout, class/function preference,
configuration system, checkpoint format, plot style, or number of tests.

## Output Contract

For writing or refactoring, report:

- the scientific behavior implemented or preserved
- the focused files changed
- the evidence run and its numerical result
- assumptions, tolerances, or remaining limits

For reviewing, report findings first in the approved risk order. Avoid a
general summary before material findings. Include file and line references
when available.

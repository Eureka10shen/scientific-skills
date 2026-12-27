# Scientific Code Style Reference

## Contents

- Scientific Intent and Evidence
- Equation and Algorithm Correspondence
- Repository and Experiment Flow
- Configuration and Reproducibility
- Validation and Numerical Evidence
- Numerical Efficiency
- Results and Research Artifacts
- Writing Checklist
- Refactoring Checklist
- Review Checklist

## Scientific Intent and Evidence

Begin with the research question, not a preferred software architecture.
Identify:

- the scientific claim or quantity being computed
- the assumptions and domain conventions
- the inputs that change the result
- the expected outputs and intermediate quantities
- the evidence that would make the result credible

Use project vocabulary. Prefer `temperature_gradient`, `pressure_residual`,
`species_concentration`, or `posterior_mean` over `data`, `item`, `processor`,
or `output` when those names express the science more clearly.

Scientific evidence depends on the domain. It may include:

- an analytic or exact solution
- a manufactured solution
- a conservation law or symmetry
- dimensional consistency
- a limiting case
- convergence under mesh, time-step, sample, or basis refinement
- agreement with a trusted implementation or published table
- statistical calibration or coverage
- a short seeded end-to-end experiment

Do not assume that a domain-specific check is universal. For example,
Hamiltonian Hermiticity in quantum mechanics, mass conservation in fluid
dynamics, probability normalization in statistics, and a vanishing PDE
residual each instantiate the broader idea of checking a scientific invariant.

## Equation and Algorithm Correspondence

Order code in the same sequence as the derivation or algorithm when practical.
A researcher should be able to move between the source and implementation
without reconstructing the method through unrelated software layers.

Prefer a visible computation:

```text
load result-changing settings
  -> construct the scientific problem
  -> initialize state or parameters
  -> evaluate the model or operator
  -> compute the estimator, residual, or objective
  -> update the state or parameters
  -> record scientific outputs
```

Keep short equations recognizable. Use intermediate names from the paper,
derivation, or domain. Expose intermediate scientific functions when they help
debugging, notebooks, ablations, or comparison against a reference.

Document:

- units and nondimensionalization
- array shapes and axis meaning
- index, coordinate, component, or basis order
- boundary and initial conditions
- sign and normalization conventions
- dtype and precision where numerically relevant
- stabilization or approximation choices

Comments should explain scientific provenance or non-obvious choices rather
than narrate ordinary syntax. When code intentionally differs from a source,
state the source expression, implemented expression, reason, and validating
limit or test.

Examples:

- For a finite-difference PDE solver, keep the discrete update traceable to the
  stencil and state the stability condition.
- For a molecular simulation, state coordinate units, periodic boundaries,
  force conventions, and integration step.
- For statistical analysis, state the estimand, sampling assumptions,
  weighting, missing-data treatment, and uncertainty definition.
- For scientific machine learning, state the physical variables, scaling,
  train/evaluation split, rollout protocol, and meaning of each loss term.

## Repository and Experiment Flow

Prefer the repository's established structure when it remains scientifically
legible. Recommend structural change only when it directly improves the
requested work or removes a demonstrated obstacle.

Useful properties include:

- entry points that reveal the experiment flow
- modules named by scientific roles
- a short path from experiment command to central computation
- inspectable intermediate arrays or records
- one implementation of reusable scientific calculations
- notebooks that call shared modules rather than duplicate the method

Direct scripts are often effective for research experiments, but they are not
mandatory. A workflow engine, package API, service, registry, or plugin system
may be justified by real collaboration, deployment, scale, or variant needs.
Judge it by current use, not by its label.

Before adding an abstraction, ask:

- Does it remove repeated scientific logic?
- Does it make a real experiment easier to change?
- Does it clarify the method-to-code mapping?
- Do at least two current uses share the interface?
- Does it protect a real collaboration or operational constraint?

If not, prefer direct code. Do not restructure unrelated modules while solving
a focused task.

## Configuration and Reproducibility

Keep result-changing settings explicit and easy to inspect. These commonly
include:

- dataset, physical system, domain, or geometry
- discretization, basis, resolution, or preprocessing
- model and objective
- optimizer, solver, and schedules
- sample count, integration length, or training steps
- random seed or random-state lineage
- precision and relevant numerical tolerances
- hardware-sensitive options when they materially affect results

Use the simplest configuration form that fits the repository. Plain mappings,
dataclasses, command-line options, structured configuration, or workflow
manifests can all be appropriate. Avoid deep schemas and indirection when
researchers mainly need to edit a few settings, but do not replace a working
collaboration format without a task-specific reason.

Distinguish:

- code reproducibility
- statistical variability
- numerical sensitivity
- hardware or parallel-execution variability

Do not claim bitwise reproducibility when the supported claim is statistical
or tolerance-based reproducibility.

## Validation and Numerical Evidence

Test scientific claims rather than maximizing test count. Choose the strongest
small evidence available for the task:

1. exact or analytic reference
2. scientific invariant or identity
3. limiting or degenerate case
4. agreement with a simple trusted implementation
5. refinement or convergence behavior
6. deterministic seeded calculation
7. bounded end-to-end experiment
8. output or plotting smoke test

Validate inputs when silent failure would invalidate a result, the source is
untrusted, the error is expensive to diagnose, or the mistake has happened in
practice. Avoid exhaustive checks for impossible internal misuse when they
obscure the computation.

Numerical comparisons require justified tolerances. State whether a tolerance
comes from truncation error, solver convergence, floating-point precision,
sampling uncertainty, or an empirical reference. Avoid unexplained
`allclose` thresholds.

Examples:

- PDE: compare with an analytic or manufactured solution and check refinement.
- Simulation: check conserved or bounded quantities over an appropriate
  interval, accounting for the integrator.
- Data analysis: test units, filtering, weighting, and uncertainty against a
  hand-computed fixture.
- Scientific ML: compare the optimized computation with a direct small-case
  reference and evaluate on a scientifically independent split.
- Quantum example only: check Hermiticity or compare a variational result with
  an exact small-system solution when those properties apply.

Record actual numerical evidence, not only that a command exited successfully.

## Numerical Efficiency

Optimize demonstrated bottlenecks after scientific behavior is evidenced.
Useful optimizations include:

- vectorizing a formula
- compiling a stable numerical kernel
- batching expensive operators
- reusing scientific structure
- deduplicating repeated states or observations
- chunking memory-heavy calculations
- selecting a better established numerical algorithm

Keep or construct a simple small-case implementation when it provides an
independent reference. Compare optimized and reference results before relying
on speed measurements.

Report the measured workload, numerical agreement, runtime or memory change,
and hardware when making a performance claim. Do not trade inspectability or
scientific correctness for hypothetical scaling.

## Results and Research Artifacts

Store the information needed to interpret and reproduce the scientific result.
Use project conventions unless they lose essential evidence.

### Results

Use names tied to scientific quantities and include units or conventions.
Protect irreplaceable results from accidental overwrite. A simple explicit
overwrite guard may be enough; a run database may be justified in a larger
workflow.

### Checkpoints

Support resume when calculations are long or expensive. Save the state needed
to continue consistently, including random state when applicable. State trust
requirements for unsafe serialization formats. Do not add compatibility or
manifest infrastructure without a current workflow need.

### Notebooks

Use notebooks for exploration, derivation checks, inspection, ablations, and
figures. Put reusable scientific computation in modules or shared functions so
scripts and notebooks exercise the same implementation.

### Plots

Show scientific comparisons rather than software telemetry. Include units,
trusted references, error or residual views, and uncertainty when applicable.
Use readable, deterministic outputs and avoid visual clutter.

### Documentation

Make it possible to answer:

1. What scientific question is studied?
2. Which method or source is implemented?
3. Where is the central computation?
4. How can a small example be run?
5. How can a reported experiment be reproduced?
6. What artifacts are produced?
7. Which assumptions, conventions, and limitations matter?

## Writing Checklist

- State the scientific objective and acceptance evidence.
- Follow repository instructions and existing useful conventions.
- Map central equations or algorithm steps to direct code.
- Use domain names and expose useful intermediate quantities.
- Record result-changing settings and randomness.
- Preserve units, shapes, indexing, precision, and conventions.
- Add the smallest high-value scientific validation.
- Run a bounded end-to-end path when feasible.
- Report numerical evidence and remaining limits.

## Refactoring Checklist

- State the scientific behavior and outputs that must remain invariant.
- Capture a trusted before-result or reference calculation.
- Move or preserve validated numerical kernels before rewriting them.
- Simplify only structure that blocks the task or scientific understanding.
- Avoid unrelated cleanup and speculative generalization.
- Compare before/after quantities with justified tolerances.
- Retain safeguards for results, expensive runs, and active collaboration.
- Remove stale code or documentation only when its lack of use is evidenced.

Do not measure success only by fewer lines, modules, classes, or tests. The
scientific method and its evidence must remain visible.

## Review Checklist

Report material findings in this order.

### 1. Scientific correctness

- Do units, signs, normalization, coordinates, indexing, and shapes agree?
- Are assumptions and physical or statistical conventions consistent?
- Are approximations, boundary conditions, and data transformations valid?
- Can NaNs, infinities, aliasing, leakage, or silent clipping invalidate the
  claim?

### 2. Equation or algorithm correspondence

- Can central scientific steps be mapped to code?
- Are deviations from sources explicit and validated?
- Are intermediate quantities available for inspection?
- Does indirection hide a short or important computation?

### 3. Reproducibility and validation

- Are result-changing settings and random states recorded?
- Do references use matching conventions?
- Are tolerances scientifically justified?
- Is there a small credible validation or end-to-end path?

### 4. Readability and modification

- Does the execution flow follow the research computation?
- Are names domain-specific and interfaces small?
- Are current abstractions justified by real uses?
- Can a researcher change the intended experiment without unrelated edits?

### 5. Performance and necessary engineering

- Is a measured bottleneck addressed without changing scientific meaning?
- Is optimized code compared with a trusted reference?
- Do safeguards protect actual results, data, checkpoints, or collaboration?
- Is complexity serving a current requirement rather than hypothetical reuse?

For every finding, include:

- location and evidence
- scientific consequence
- confidence or missing evidence
- smallest useful remedy

Do not edit in review mode unless the user explicitly asks for fixes.

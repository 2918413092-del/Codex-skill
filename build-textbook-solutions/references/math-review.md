# Mathematical Review Standard

## Verdict rule

Assign `verified` only when the statement is well-posed, every material step is justified, all imported results have matching hypotheses, and no adversarial test finds a counterexample. Compilation and visual plausibility do not affect this verdict.

## Pass A: constructive reconstruction

For every exercise:

1. Record all explicit and implicit hypotheses.
2. Record the scalar field, topology, regularity, dimension, non-emptiness, finiteness, and boundary assumptions.
3. Identify the exact conclusion and its quantifiers.
4. Split the proof into atomic claims.
5. Reconstruct each implication independently.
6. Check domains, codomains, types, indices, signs, constants, norms, conjugations, and normalization conventions.
7. Check limiting arguments, interchange of limits, sums, integrals, and derivatives.
8. Check that every invoked theorem has all required hypotheses.
9. Check zero, empty, one-dimensional, finite-dimensional, infinite-dimensional, real, and complex edge cases where relevant.
10. Record every dependency on another exercise or external result.

Do not accept a step merely because it resembles a known proof.

## Pass B: adversarial attack

Review from a fresh perspective:

- Try the zero object, empty set, singleton, constant function, identity operator, projection, shift, diagonal operator, nilpotent operator, and rotation when applicable.
- Test real versus complex scalar fields.
- Test finite versus infinite dimension.
- Test endpoints and excluded parameter values.
- Reverse quantifiers and inspect uniformity.
- Search for hidden closedness, completeness, compactness, separability, measurability, or boundedness assumptions.
- Search for circular use of the target theorem.
- Recalculate signs, Fourier constants, normalization factors, adjoints, and conjugates.
- Check whether “similarly” changes the hypotheses.
- Check whether a cited theorem is stronger than the result currently being proved.

Record a concrete counterexample whenever a claim fails.

## Dependency gate

- Represent cross-exercise use as directed edges.
- Verify every upstream exercise before closing a dependent exercise.
- Check that the dependency graph is acyclic.
- Register external theorems with exact hypotheses and a source.
- Distinguish imported results from reference-only results to avoid circularity.

## Repair rule

When an issue is found:

1. Mark the target `broken`.
2. Preserve the printed statement.
3. Add a visible and traceable erratum or interpretation.
4. Apply the smallest mathematically sufficient repair.
5. Reopen both review passes for the changed target.
6. Reopen downstream targets affected by the change.
7. Update the manifest, errata list, proof note, and changelog.

Do not silently strengthen a hypothesis or replace the theorem.

## Per-exercise note

Store a compact record under `docs/proof-review/` containing:

- stable ID and source PDF page;
- statement and interpretation;
- assumption ledger;
- dependency ledger;
- step ledger;
- constant and convention ledger;
- Pass A findings;
- Pass B attacks;
- repairs;
- final verdict.

## Formalization boundary

Describe this workflow as documented expert review. Do not call it machine verification. If the user requires kernel-level assurance, select Lean, Isabelle, or Coq, formalize definitions and imported results, and report only the theorems accepted by the kernel.

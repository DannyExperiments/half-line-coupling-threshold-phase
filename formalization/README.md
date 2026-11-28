# Partial Lean check

Lean 4.30.0 verifies the integer uniqueness of a multiple of π inside the sum of two open phase strips, after division by π. The analytic angle identities, threshold correspondence and asymptotic limit are proved in the manuscript. They are outside the formalization.

From this directory run

    lean -DwarningAsError=true PhaseIndex.lean

The printed axiom sets are in ../receipts/lean-axioms.txt. The Lake package has no external dependencies.

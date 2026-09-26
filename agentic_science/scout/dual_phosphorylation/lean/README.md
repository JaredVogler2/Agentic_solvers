# Lean formalization

Goal: machine-check the exact algebraic core of DP-003.

Current obligations:
1. eliminate_y_lower_bound — AM-GM lower bound.
2. eliminate_y_attained — equality at sqrt(A/C).
3. lift pointwise elimination to infimum equivalence.
4. formalize strict convexity/coercivity in log coordinates or isolate that as a conventional analytic lemma.

A file existing in this directory is NOT evidence of Lean verification. Only a recorded successful `lake build` counts.

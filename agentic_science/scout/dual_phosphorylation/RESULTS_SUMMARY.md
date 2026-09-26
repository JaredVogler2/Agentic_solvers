# Results summary — current paper candidate

1. Exact reduction: p_H>=0 iff d<=min_x [B+2sqrt(AC)].
2. For a>0,b<0, cited prior work gives network monostationary iff p_H>=0; therefore the reduction is necessary-and-sufficient for that remaining case.
3. Log-transformed positive polynomial is strictly convex/coercive; minimizer unique.
4. Stationary candidates satisfy a degree-at-most-12 polynomial after squaring; the unsquared equation filters spurious roots.
5. Retained witness: best pure ratio 0.9889358637; exact ratio 1.0273141794; recomputed at 80 digits.
6. Exact rational stationary polynomial for that witness has two positive squared-equation roots; one extraneous and one true minimizer.
7. Adversarial test: 3000 random coefficient vectors, zero discrepancies above 1e-7 vs independent 2-D minimization.
8. Kinetic benchmark: 30,000 samples in a>0,b<0; exact 29,603; union all pure covers 29,574; exact-only 29; pure false positives 0.
9. Lean source exists; CI has not yet passed. Do not label Lean-verified.
10. Generic SONC convex optimization is known; support-specific novelty audit remains open.

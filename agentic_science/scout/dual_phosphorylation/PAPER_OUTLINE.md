# Manuscript outline

Working title: **Exact Reduction of a Hexagonal Nonnegativity Problem in Dual Phosphorylation**

## Abstract
State the unresolved symbolic weighted-cover/nonnegativity task from Cai et al.; present exact y-elimination and one-variable criterion; give certified algorithm and benchmarks; state CRN consequence conservatively.

## 1 Introduction
- biological/network context;
- distinguish full kinetic multistationarity results of Feliu et al. from the face-polynomial certificate problem;
- Cai et al. pure/weighted-cover program and stated computational barrier;
- contributions.

## 2 Background
- dual phosphorylation and eta,K_i,a,b;
- p_eta and face H;
- circuit polynomials/SONC;
- prior sufficient conditions.

## 3 Exact reduction theorem
- support coordinates;
- divide by x^2 y;
- A/y+B+Cy-d;
- exact minimization over y;
- strict log-convexity/coercivity;
- unique minimizer;
- degree-12 stationary polynomial.

## 4 Certified algorithm
- positive root isolation;
- unsquared sign filter;
- interval evaluation;
- complexity/practical runtime;
- implementation details.

## 5 Comparison with circuit covers
- all 16 pure covers;
- published weighted homotopies;
- complete 21-circuit optimization;
- equality with direct threshold where appropriate;
- retained witnesses.

## 6 Computational study
- reproduce Cai tables/conditions where feasible;
- large kinetic sample;
- fraction additionally certified by exact criterion;
- runtime and robustness.

## 7 CRN interpretation
Precisely state what face nonnegativity implies and what it does not.

## 8 Discussion
- symbolic coefficients;
- why support geometry permits elimination;
- generalization to other supports with three adjacent y-levels;
- limitations.

## Appendices
- coefficient formulas;
- stationary polynomial;
- Lean-verified elementary lemma(s);
- interval certificates;
- reproducibility manifest.

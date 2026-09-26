# Publication pivot: Three-Level Elimination (TLE)

Date: 2026-09-26
Status: active primary theorem program.

## Why the pivot is necessary
Two candidate novelty claims are prior art:
1. Feliu et al. already eliminate x3 and parameterize the exact DP boundary by one remaining variable.
2. One-negative-term nonnegativity and optimal AGE/SONC certification are already characterized in the SAGE/SONC literature (including Wang and Papp).

The paper therefore needs a structural/algorithmic theorem beyond these facts.

## TLE theorem program
Consider a signomial after translating the unique negative exponent to zero:
F(z)=sum_{alpha in S+} c_alpha exp(<alpha,z>)-d, c_alpha>0.

Suppose there is a primitive direction v and, after an affine integer/unimodular coordinate change where applicable, every positive exponent has v-level in {-1,0,+1}. Write z=(u,t). Then
F(u,t)=A(u)e^{-t}+B(u)+C(u)e^t-d.

### TLE-1: exact partial elimination
inf_t F(u,t)=B(u)+2 sqrt(A(u)C(u))-d,
t*(u)=0.5 log(A/C).

This is elementary and Lean-core verified after y=e^t.

### TLE-2: support-level detection algorithm
Given rational/integer exponent support and negative exponent beta:
- translate beta to 0;
- find primitive integer directions v for which <alpha,v> takes at most three equally spaced values centered at 0;
- output an exact coordinate/elimination certificate.
Need polynomial-time complexity in fixed dimension / explicit lattice algorithm.

### TLE-3: algebraic complexity bound
When A,B,C are Laurent polynomials in one surviving positive variable x with exponent ranges [aA,bA], etc., derive an explicit bound on the degree of the squared stationary equation
4 A C (B')^2 - (A'C+AC')^2 = 0
after clearing Laurent denominators.
For the DP support this specializes to degree <=12.

### TLE-4: iterated elimination
Define a support as TLE-reducible if, after one exact elimination, the reduced expression remains in a representable class permitting another exact elimination. Because sqrt(A C) generally destroys finite signomial support, iterability is NOT automatic. Characterize sufficient conditions (e.g. A*C is a perfect square signomial/Laurent polynomial or structured factorization) and prove exact dimension reduction under those conditions.

### TLE-5: relation to AGE/SONC
For one-negative-term inputs, generic AGE/SONC exactness is prior art. New value must be:
- closed-form elimination of one coordinate before conic/relative-entropy optimization;
- provable reduction in optimization dimension/support;
- algebraic certificate recovery/degree bounds;
- structural detection from support alone.
Benchmark against generic AGE/SONC solvers.

## Publication threshold
A methods paper becomes credible if we obtain:
- TLE-1 + TLE-2 + TLE-3 rigorously;
- a nontrivial TLE-4 sufficient class OR strong complexity theorem;
- DP as a worked application with exact certificates;
- at least one additional application;
- benchmarks versus generic relative-entropy/SONC and Feliu DP boundary machinery;
- Lean verification of the elementary theorem and exact machine-checkable certificates.

## Kill criteria
Do not claim TLE novelty until literature searches cover:
- partial minimization of signomials/geometric programs;
- variable elimination in geometric programming;
- sparse resultant/discriminant elimination;
- AGE/SAGE conditional minimization;
- Newton polytope/lattice-width methods.

# TLE support detection theorem — manuscript form

Date: 2026-09-26
Status: proof draft; exact implementation exists for full rank.

Let S={alpha_1,...,alpha_m} subset Q^n be the positive exponent support and beta in Q^n the distinguished negative exponent. Put d_i=alpha_i-beta and let V=span_Q{d_i}, r=dim V.

## Definition
A centered three-layer covector is a nonzero linear functional ell in V* for which there exists h>0 such that
ell(d_i) in {-h,0,h} for every i,
with both -h and +h attained.

Covectors differing only by a positive scalar define the same layer direction. For integer support, a rational covector can be denominator-cleared and primitive-normalized.

## Theorem (finite complete detection)
All centered three-layer covectors up to positive scaling can be enumerated by:
1. choose any r linearly independent support differences d_{i1},...,d_{ir};
2. assign sigma_j in {-1,0,1}, not all zero;
3. solve ell(d_{ij})=sigma_j for ell in V*;
4. retain the solution iff ell(d_i) in {-1,0,1} for every support difference and both signs occur;
5. quotient duplicate proportional/canonical covectors.

The union over all independent r-subsets is complete.

### Proof
Let ell be any admissible covector and scale it so h=1. Since the d_i span V, some r of them form a basis. On that basis ell takes values sigma_j in {-1,0,1}; not all are zero because both extreme layers occur. A linear functional on V is uniquely determined by its values on a basis, so the enumeration step for this basis and assignment reconstructs ell exactly. The global check retains it because ell is admissible. Conversely, every retained solution satisfies the definition by construction.

## Complexity
For fixed rank r, there are at most C(m,r)*3^r linear systems before filtering. Rational Gaussian elimination is polynomial in the input bit size per system. Thus the enumeration is polynomial in support size m for fixed r, with arithmetic bit-complexity governed by the rational input sizes.

This is an enumeration bound, not a claim of optimality; lattice-width algorithms may be asymptotically preferable.

## Rank-deficient ambient supports
No special mathematical case is required: perform the algorithm in V=span_Q(D). Any ambient covector restricts to V, and only that restriction affects support levels. If an ambient integer coordinate transformation is desired, lift the rational functional from V to Q^n and clear denominators. Primitive integer covectors can be completed to a unimodular basis by standard lattice algorithms when primitive in the ambient dual lattice.

## TLE consequence
If ell is centered three-layer, choose a coordinate t representing ell. The normalized signomial has levels -h,0,+h:
F(u,t)=A(u)e^{-h t}+B(u)+C(u)e^{h t}-d.
With Y=e^{h t}>0 this becomes A/Y+B+CY-d and the exact elimination theorem applies.

## Novelty discipline
The finite basis-enumeration proof is elementary linear algebra. Publication novelty must come from its integration with exact partial minimization/certificate complexity and applications, unless the literature audit establishes the centered distinguished-middle formulation itself is new.

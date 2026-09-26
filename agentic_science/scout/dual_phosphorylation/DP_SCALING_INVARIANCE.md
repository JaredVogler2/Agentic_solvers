# DP scaling invariance proposition

Date: 2026-09-26
Status: PROVED by homogeneity; prior-art novelty audit pending.

## Proposition
Let lambda>0 and scale every elementary rate constant by the same factor:
kappa_i -> lambda*kappa_i, i=1,...,12.

Then:
1. every Michaelis-Menten quantity K_i=(kappa_j+kappa_k)/kappa_l is invariant;
2. a(eta) and b(eta) scale by lambda^2, hence their signs and the case-4 condition a>0,b<0 are invariant;
3. every positive coefficient c_1,...,c_10 of the projected hexagonal face and the magnitude d of its unique negative coefficient scale by lambda^5;
4. therefore p_(eta,H) itself is multiplied by lambda^5 and its nonnegativity classification is invariant;
5. every circuit number scales by lambda^5 because its barycentric exponents sum to one, so every pure or weighted SONC-cover decision is invariant;
6. the TLE threshold T(c)=min_x[B+2sqrt(AC)] scales by lambda^5, so d<=T is invariant.

## Sampling consequence
If U is uniform on [0,1]^12, then N*U is uniform on [0,N]^12. Since both the conditioning event a>0,b<0 and all classification events above are invariant under positive common scaling, their conditional probabilities are IDENTICAL for every N>0.

Thus experiments at N=0.1,1,10,100 sample the same projective distribution; differences among estimated percentages are sampling/numerical variation, not a change from being 'near' or 'far' from the origin under this common-scale experiment.

## Relation to Cai et al.
Cai et al. explicitly sample the four boxes N=0.1,1,10,100 to compare behavior close to and far from the origin and empirically note substantial cover-quality patterns independent of box size. The proposition gives an exact explanation and implies that, for scale-invariant classifications, one N suffices.

This is potentially useful as:
- a correction/simplification of experimental design;
- a way to pool samples across N;
- a dimensional reduction from absolute scale to projective rate ratios.

Do not claim novelty until the Feliu/Cai text, supplementary code, and related CRN scaling literature are checked for an equivalent observation.

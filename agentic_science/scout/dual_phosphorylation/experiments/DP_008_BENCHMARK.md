# DP-008 — exact criterion vs union of all 16 pure covers

Date: 2026-09-26
Seed: 260926
Sampling: kappa_i iid Uniform(0,1), retain only a(eta)>0,b(eta)<0.
Valid retained samples: 30,000.

For each retained point:
- construct the ten positive face coefficients and d=-c_m;
- compute every one of the 16 published pure-cover circuit-number sums from the released cover configurations;
- PURE certifies iff max_i Theta_i >= d;
- EXACT certifies/classifies via T=min_x [B(x)+2sqrt(A(x)C(x))] >= d.

Results:
- EXACT monostationary: 29,603 / 30,000 = 98.6766667%
- union/best of all pure covers: 29,574 / 30,000 = 98.58%
- EXACT but no pure cover: 29 / 30,000 = 0.0966667% of all retained samples
- among exact-monostationary samples, missed by all pure covers: 29 / 29,603 = 0.0979630%
- neither/exact multistationary side: 397
- pure-cover certificate when EXACT failed: 0

Interpretation:
The exact criterion strictly enlarges the empirically captured region beyond the union of all 16 pure covers while preserving the required containment. The gain is small because the pure-cover union is already strong, consistent with Cai et al.'s empirical conclusions. Exactness is the main contribution, not a claim of a huge volume increase.

Caveats:
- this is one sampling distribution, not a measure-invariant volume statement;
- the exact criterion uses numerical 1-D minimization here; formal equivalence is analytic, and selected examples require interval certification;
- reproduce the paper's exact sampling protocol separately before comparing percentages directly to its tables.

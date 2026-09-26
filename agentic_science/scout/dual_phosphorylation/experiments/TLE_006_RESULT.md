# TLE-006 proof-based SAGE comparison

Date: 2026-09-26
Status: initial CI benchmark PASS; 100-instance replication pending.

Environment: GitHub Actions Ubuntu 24.04, Python 3.11, sageopt 0.6.1, ECOS 2.0.14.

For 10 arbitrary positive coefficient vectors on the DP shifted support, seed 260928:
- TLE vs primal SAGE level-0 maximum relative threshold disagreement: 3.7644610419636353e-08;
- TLE time: 0.00314908 s;
- SAGE/ECOS time: 0.0306509 s;
- SAGE/TLE wall-time ratio: 9.73x.

The same CI run independently passed:
- support-direction detection;
- 1000-sample common-rate scaling regression;
- exact weighted-cover Example 3.3 identity;
- 1000-instance direct minimization benchmark;
- second CRN symbolic/numerical regression.

Important caveat: sageopt explicitly warns that MOSEK is preferred for SAGE and ECOS can return unknown on harder instances. This tiny benchmark is therefore evidence that TLE removes generic conic overhead on this support, NOT a definitive performance comparison against state-of-the-art commercial conic solving.

A 100-instance replication is queued.


## 100-instance CI replication (main)
GitHub Actions run 36256470057, Python 3.11.16, sageopt 0.6.1, ECOS 2.0.14:
- n=100, seed=260928;
- max relative TLE vs SAGE level-0 threshold disagreement: 5.8518688640303164e-08;
- TLE wall time: 0.031180603 s;
- SAGE/ECOS wall time: 0.279948499 s;
- SAGE/TLE ratio: 8.9783x.

The workflow also reproduced in the same clean runner:
- unique DP support direction (0,1);
- common-rate scaling regression, worst floating relative error 2.24e-13;
- exact weighted-cover bridge (z*,w*,c*);
- 1000-instance direct 2-D benchmark, max relative error 3.99e-15 and 14.91x timing ratio;
- Pantea CRN Example 1 threshold 42.979211284995266.

Interpretation remains conservative: ECOS is an open-source SAGE backend and sageopt warns MOSEK is preferred. The result demonstrates reproducible removal of generic conic-model overhead for this tiny support, not a universal solver-performance claim.

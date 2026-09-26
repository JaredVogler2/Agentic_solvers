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

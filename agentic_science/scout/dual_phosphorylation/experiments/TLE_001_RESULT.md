# TLE-001 result — the DP support selects a unique elimination direction

Date: 2026-09-26
Status: PROVED for the finite DP support.

Translate the negative exponent beta=(2,1) to the origin. The positive shifted support contains
(-2,0), (-1,0), (1,0), (2,0)
as well as points with second coordinate -1 and +1.

Let v=(p,q) be a primitive integer direction whose levels on the positive support are contained in {-h,0,+h}, h>0.

From the four horizontal shifted points, the level set contains {-2p,-p,p,2p}. If p != 0, then |p| and |2p| are two distinct nonzero magnitudes, impossible because every nonzero level must have magnitude h. Therefore p=0.

Primitivity then forces q=+/-1. Both signs describe the same elimination axis. Hence, up to sign, v=(0,1) is the UNIQUE primitive centered three-level integer direction for this support. The actual levels are {-1,0,+1}, so h=1.

## Computational cross-check
The tle_001_detect.py script exhaustively searches primitive directions in a configurable box. A local run through infinity norm <= 8 returned only (0,1) under canonical sign normalization. The proof above removes the search bound entirely.

## Significance
The y/x3 elimination is support-selected rather than an arbitrary coordinate trick. This does not by itself establish publication novelty, but it supports a Newton-support formulation of the method and supplies a crisp theorem/certificate for the DP application.

## Next
Generalize detection via finite lattice feasibility; determine whether centered lattice width 2 is the correct invariant; audit lattice-width/Newton-polytope literature before naming the concept.

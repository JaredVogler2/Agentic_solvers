# DP-006 — 80-digit witness recomputation

Date: 2026-09-26.
Method: mpmath, 80 decimal digits. The stored decimal kappa values were parsed as exact decimal inputs to arbitrary precision, the K_i,a,b,c_i,d map recomputed, and Q'(x)=0 solved near the independently known minimizer.

Results:
- a(eta) = 0.16723675989774294719099774921588
- b(eta) = -40.9074320245667880980141839271080094144002685986173080256748
- d = 469.705662009485414691180923144102139694930980712286064672971
- x* = 0.0635550985730423866399328581325684834192394690104737711672476
- y* = 37.3341749815474068163208420158886101107201123856846029226844
- T = 482.535286724531087783145146608925311879723732811486616596638
- T/d = 1.02731417939515190850190751647896411787956131755107220855343
- T-d = 12.829624715045673091964223464823172184792752099200551923667

Interpretation: the positive margin is numerically enormous relative to 80-digit arithmetic error. This strongly excludes ordinary floating-point roundoff as the explanation.

Status: HIGH-PRECISION NUMERICAL EVIDENCE, not interval certification.

Next exact gate: rationalize the finite-decimal kappa vector, construct the stationary polynomial over Q, isolate its unique positive root with exact rational intervals, and bound Q(x*)-d away from zero using interval algebra.

# DP-002 reproduction checkpoint

Date: 2026-09-26.

Paper Example 3.3 was independently evaluated with a scalar optimizer.

Objective:
Theta(w) = (3w)^(1/3) * 3^(2/3) + sqrt(2(1-w))*sqrt(2), 0<=w<=1.

Result:
- w* = 0.5497005012073239
- Theta(w*) = 3.7996047535960713
- endpoints: Theta(0)=2, Theta(1)=3

Paper reports w≈0.5497 and threshold ≈3.7996. Agreement is to displayed precision.

Status: REPRODUCED. This validates the basic allocation interpretation, not the full dual-phosphorylation model.

Next: reproduce Eq. (13) numerically from released coefficients/configurations and solve it with independent convex and generic optimizers.

# DP-003 candidate parameter point — pure covers fail, complete optimum succeeds

Date: 2026-09-26
Status: OBSERVED / independently cross-checked by two formulations / not yet externally certified.

Kinetic parameters kappa_1,...,kappa_12:
[0.4566349601899569,
 0.23816654463123968,
 32.94619028803702,
 76.93793953352375,
 21.818077135079932,
 0.0993958132753757,
 0.9310309888761248,
 0.026510491086231932,
 6.42241294893851,
 19.60004312346495,
 9.995833281527828,
 0.024451923305994744]

Derived:
a(eta)=0.16723675989774311 > 0
b(eta)=-40.907432024566795 < 0
K=[72.67152041723614,0.28487210706761035,6.926647466170196,0.5112379162491562]

Required threshold d=-c_m=469.70566200948554.

Best of all 16 pure covers: CC(10)
Theta_pure=464.5087745627445
Theta_pure/d=0.9889358637396284
margin=-5.196887446741016 (FAIL)

Complete 21-circuit coefficient-allocation optimization:
Theta*=482.5352867245311
Theta*/d=1.027314179395152
margin=+12.8296247150456 (PASS)

Ten independent random allocation starts converged to Theta*/d in
[1.0273141793951512, 1.0273141793951521].

Independent direct log-space minimization of the positive polynomial divided by x^2*y:
T=482.53528672453126
minimizer log(x),log(y)=(-2.75584806,3.61990913)
x≈0.06355509857304592
y≈37.33417498154529
gradient norm at solution approximately 4.11e-11 in first component and 1.42e-13 in second.
Hessian eigenvalues approximately 132.87 and 950.52, positive.

The direct and 21-circuit formulations agree to floating-point precision.

## Interpretation
This point lies outside the union of all 16 pure-cover certificates but inside the complete numerical SONC/nonnegativity certificate.

This by itself is NOT necessarily novel: the 2024 paper already demonstrates that weighted covers can improve pure covers. The potentially new content is the unrestricted optimum and the one-dimensional exact reduction used to compute it.

Next:
- high-precision/interval certificate for this point;
- compare against every weighted homotopy actually tested in the paper;
- reproduce with power-cone/relative-entropy solver;
- prior-art collision search.

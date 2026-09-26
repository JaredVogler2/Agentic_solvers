# Environment

Every result in this repository was computed in the environment below unless the experiment record says otherwise. `shared/utilities/setup_env.sh` rebuilds it on Ubuntu 24.04.

## Hardware

| Item | Value |
|---|---|
| CPU | 4 × Intel Xeon @ 2.10 GHz |
| RAM | 15 GB, no swap |
| Disk | ~30 GB free |
| OS | Ubuntu 24.04 (Linux 6.18) |
| Persistence | Ephemeral container. Anything not committed is lost. |

## Toolchain

| Tool | Version | Source |
|---|---|---|
| Python | 3.11.15 | system |
| numpy / scipy / sympy | 2.4.6 / 1.17.1 / 1.14.0 | pip |
| networkx | 3.6.1 | pip |
| python-sat (pysat) | 1.9.dev15 | pip |
| OR-Tools (CP-SAT) | 9.15.6755 | pip |
| mpmath / gmpy2 / python-flint | 1.3.0 / 2.3.1 / 0.9.0 | pip |
| numba | 0.67.0 | pip |
| scikit-learn | 1.9.1 | pip |
| REBOUND | 5.2.0 | pip |
| z3 | 5.1.0 | pip + apt |
| nauty (`nauty-geng`, `nauty-gentreeg`, …) | 2.8.8 | apt |
| CaDiCaL | 1.7.4 | apt |
| Kissat | 4.0.4 (git 8af8e56) | built from source, `/opt/tools/kissat/build/kissat` |
| drat-trim, lrat-check | git 2e3b2dc | built from source, `/opt/tools/drat-trim/` |
| PARI/GP | 2.15.4 | apt |
| gcc / rustc | 13.3.0 / 1.94.1 | system |

## Not available

Lean 4 (installable on demand), Mathematica, Maple, SageMath, MathSciNet. No result here depends on them.

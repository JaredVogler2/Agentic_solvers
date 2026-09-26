#!/usr/bin/env bash
# Reproduce the research toolchain on Ubuntu 24.04 (see ../../ENVIRONMENT.md for pinned versions).
set -euo pipefail
apt-get update -qq
apt-get install -y -qq nauty cadical z3 pari-gp
pip install -q numpy scipy sympy networkx python-sat ortools mpmath gmpy2 python-flint \
  pandas matplotlib scikit-learn rebound z3-solver numba
mkdir -p /opt/tools && cd /opt/tools
[ -d drat-trim ] || git clone -q https://github.com/marijnheule/drat-trim.git
(cd drat-trim && git checkout -q 2e3b2dc && make -s)
[ -d kissat ] || git clone -q https://github.com/arminbiere/kissat.git
(cd kissat && git checkout -q 8af8e56 && ./configure >/dev/null && make -s -j"$(nproc)")

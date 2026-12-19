#!/bin/sh
# Bounded exhaustive searches quoted in Remark 18(b) (about 15 CPU-minutes) and a consistency search for N = 8.
set -e
gcc -O3 -march=native -o percoord percoord.c
echo "== N = 8: no spectrum with 6 or 8 fermions, |charges| <= 10 (consistent with Theorem 17(a))"
python3 genpat.py 4 6 19 | ./percoord 4 6 10
python3 genpat.py 4 8 19 | ./percoord 4 8 10
echo "== N = 9: no spectrum with 7 fermions, |charges| <= 20"
python3 genpat.py 5 7 49 | ./percoord 5 7 20
echo "== N = 9: no spectrum with 9 fermions, |charges| <= 8"
python3 genpat.py 5 9 19 | ./percoord 5 9 8
echo "== control: the 11-fermion spectrum at N = 9 is found"
echo "-5 1 1 1 1 1 3 3 3 3 3" | ./percoord 5 11 2 v | tail -2

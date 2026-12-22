#!/bin/sh
# Rerun the checks, one process at a time, in a temporary copy, and compare the output with the logs.
#   sh check/run.sh        the main runs
#   sh check/run.sh all    also the largest ranges
# Needs Python 3.10 or later and a C++20 compiler. No packages, no network.
set -eu
mode=${1:-}
here=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -R "$here/." "$tmp"
cd "$tmp"
run() { log=$1; shift; nice "$@" > new.log; diff "$log" new.log; echo "$log: output matches"; }
for name in verify classification examples; do run $name.log python3 -B $name.py; done
g++ -O2 -std=c++20 classes.cpp -o classes
run classes.log ./classes 9
cd referee
g++ -O2 -std=c++20 joint.cpp -o joint
g++ -O2 -std=c++20 sequences.cpp -o sequences
run slots.log python3 -B slots.py 8 9
run fillings.log python3 -B fillings.py 10 8
run witness.log python3 -B witness.py
run algebra.log python3 -B algebra.py 10 7 10
run sequences.log ./sequences 20
run joint.log ./joint 11
run boards.log python3 -B boards.py 6
run classification.log python3 -B classification.py
run klazar.log python3 -B klazar.py
if [ "$mode" = all ]; then
    run slots-all.log python3 -B slots.py 9 12
    run fillings-all.log python3 -B fillings.py 12 9
    run algebra-all.log python3 -B algebra.py 11 8 11
    run joint-all.log ./joint 13
fi
echo "ALL CHECKS PASS"

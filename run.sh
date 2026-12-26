#!/bin/sh
set -eu
cd "$(dirname "$0")"
for t in algebra small check controls direct
do
    python3 -B "$t.py"
done

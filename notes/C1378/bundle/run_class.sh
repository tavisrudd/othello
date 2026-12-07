#!/usr/bin/env bash
# usage: run_class.sh P T REP NEG OUTFILE   (gp must be on PATH)
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
rm -f "$5"
(echo "P=$1;T=$2;REP=\"$3\";NEG=$4;OUT=\"$5\";"; cat "$here/conjcert.gp") | gp -q -s 2G

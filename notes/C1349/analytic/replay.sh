#!/usr/bin/env bash
set -euo pipefail

"${GP:-gp}" -fq notes/C1349/analytic/costs.gp </dev/null 2>&1 |
  awk '/^[[:space:]]*\*\*\*/ { print > "/dev/stderr"; failed = 1; next }
       { print }
       END { if (failed || NR != 10) exit 1 }'
"${SYMPOW:-sympow}" -verbose -curve '[0,0,0,-3024,-26136]' \
  -bound 1000000 -maxtable 1000000 -sp 5w1p8d2 2>&1 |
  awk '/^(5th sym power conductor|NT 5d[012]:|Ignoring 5w1p8d2|Nothing to do!)/ {
    print
    matched++
  }
  END { if (matched != 6) exit 1 }'

# Wall SMT-LIB2 batch frontend

Build from the Othello root against the sibling Ergodis checkout.

```sh
nix develop "path:$(realpath ../ergodis/nix)#default" -c cargo build \
  --locked --release --manifest-path notes/C1339/wall-smt/frontend/Cargo.toml \
  --target-dir "$HOME/.cache/ergodis/target/othello-c1339"
```

Run `$HOME/.cache/ergodis/target/othello-c1339/release/wall-smt-frontend`.
Supply one JSON object per line on standard input. Each request supplies a
string identifier and a complete SMT-LIB2 script.

```json
{"id":"example","smt":"(set-logic QF_LIA) (declare-const x Int) (declare-const y Int) (assert (<= (+ x y) 0)) (push 1) (assert (>= x 1)) (assert (>= y 1)) (check-sat) (pop 1) (check-sat)"}
```

The process flushes one response per request. Each response echoes the
identifier and has a `checks` array in the order of the executed
`check-sat` commands. Each check has `status` (`sat`, `unsat` or `unknown`),
`verified`, `model` (a name-to-integer map for SAT, null otherwise),
`farkas_count` (the number of Farkas nodes in the proof), and solver
`stats`. With `--certificates`, each decided check also includes
`certificate.vc` and `certificate.result` for direct replay through
`ergodis_ufidl::verify_result`.

The runner starts a fresh frontend session per request. A script may use
`push` and `pop` to reuse common assertions. The frontend creates a fresh
solver invocation per check, with default Ergodis limits. Use integer
linear arithmetic. Ergodis treats declarations as integer terms and
ignores `set-logic`, so specifying `QF_LRA` or declaring `Real` will
still produce integer semantics. Supply nonnegative scope counts.

Both SAT and UNSAT are checked against the exact frontend-lowered
verification condition using Ergodis's independent verifier. UNSAT proofs
can use Boolean reasoning, difference-logic cycles and other proof nodes
as well as Farkas certificates. An unknown result has no certificate and
has `verified: false`. Parse, solver and verifier errors terminate the
process with a nonzero status.

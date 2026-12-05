//! Stream SMT-LIB2 scripts through the Ergodis frontend and independently
//! verify their evidence. See README.md for the line protocol.

use ergodis_ufidl::{contract, solver, verify, CheckResult, RefinementVc, UnsatProof};
use serde::{Deserialize, Serialize};
use std::cell::RefCell;
use std::collections::BTreeMap;
use std::error::Error;
use std::io::{self, BufRead, Write};

#[path = "../../../../../ergodis/crates/ufidl/src/smtlib.rs"]
mod smtlib;

// Use the frontend as written and observe its solver call. The session itself
// verifies SAT models, but its public API only exposes text and drops proofs.
mod cdcl {
    use super::{verify, CheckResult, RefinementVc, CAPTURED};
    use ergodis_ufidl::{SolveLimits, UfidlError};

    pub fn check_vc_cdcl(
        vc: &RefinementVc,
        limits: SolveLimits,
    ) -> Result<CheckResult, UfidlError> {
        let result = ergodis_ufidl::check_vc_cdcl(vc, limits)?;
        if let CheckResult::Valid { .. } = &result {
            verify::verify_result(vc, &result)?;
        }
        CAPTURED.with(|captured| captured.borrow_mut().push((vc.clone(), result.clone())));
        Ok(result)
    }
}

thread_local! {
    static CAPTURED: RefCell<Vec<(RefinementVc, CheckResult)>> = const { RefCell::new(Vec::new()) };
}

#[derive(Deserialize)]
struct Request {
    id: String,
    smt: String,
}

#[derive(Serialize)]
struct Response {
    id: String,
    checks: Vec<Check>,
}

#[derive(Serialize)]
struct Check {
    status: &'static str,
    verified: bool,
    model: Option<BTreeMap<String, i64>>,
    farkas_count: usize,
    stats: contract::CheckStats,
    #[serde(skip_serializing_if = "Option::is_none")]
    certificate: Option<Certificate>,
}

#[derive(Serialize)]
struct Certificate {
    vc: RefinementVc,
    result: CheckResult,
}

fn count_farkas(proof: &UnsatProof) -> usize {
    match proof {
        UnsatProof::Farkas { .. } => 1,
        UnsatProof::CaseSplit { branches, .. } => branches.iter().map(count_farkas).sum(),
        UnsatProof::CdclTheory { lemmas, .. } => {
            lemmas.iter().map(|lemma| count_farkas(&lemma.proof)).sum()
        }
        UnsatProof::DirectFalse | UnsatProof::NegativeCycle { .. } => 0,
    }
}

fn summarize(vc: RefinementVc, result: CheckResult, certificates: bool) -> Check {
    let (status, model, farkas_count, stats) = match &result {
        CheckResult::Valid { proof, stats } => ("unsat", None, count_farkas(proof), *stats),
        CheckResult::Invalid { model, stats } => {
            let values = vc
                .terms
                .iter()
                .zip(&model.values)
                .filter_map(|(term, &value)| match term {
                    contract::TermDef::Var { name } => Some((name.clone(), value)),
                    _ => None,
                })
                .collect();
            ("sat", Some(values), 0, *stats)
        }
        CheckResult::BudgetExceeded { stats } => ("unknown", None, 0, *stats),
    };
    Check {
        status,
        verified: status != "unknown",
        model,
        farkas_count,
        stats,
        certificate: (certificates && status != "unknown").then_some(Certificate { vc, result }),
    }
}

fn run(certificates: bool) -> Result<(), Box<dyn Error>> {
    let stdin = io::stdin().lock();
    let mut stdout = io::BufWriter::new(io::stdout().lock());
    for (index, line) in stdin.lines().enumerate() {
        let line = line?;
        let request: Request =
            serde_json::from_str(&line).map_err(|e| format!("request line {}: {e}", index + 1))?;
        let outputs = smtlib::SmtSession::default()
            .run_script(&request.smt)
            .map_err(|e| format!("request {:?}: {e}", request.id))?;
        let captured = CAPTURED.with(|captured| captured.take());
        if captured.is_empty() {
            return Err(format!("request {:?}: no check-sat command executed", request.id).into());
        }
        let checks: Vec<_> = captured
            .into_iter()
            .map(|(vc, result)| summarize(vc, result, certificates))
            .collect();
        let statuses = outputs
            .iter()
            .map(String::as_str)
            .filter(|output| matches!(*output, "sat" | "unsat" | "unknown"));
        if !statuses.eq(checks.iter().map(|check| check.status)) {
            return Err(format!("request {:?}: inconsistent frontend statuses", request.id).into());
        }
        serde_json::to_writer(
            &mut stdout,
            &Response {
                id: request.id,
                checks,
            },
        )?;
        writeln!(stdout)?;
        stdout.flush()?;
    }
    Ok(())
}

fn main() -> Result<(), Box<dyn Error>> {
    match std::env::args().skip(1).collect::<Vec<_>>().as_slice() {
        [] => run(false),
        [option] if option == "--certificates" => run(true),
        _ => Err("usage: wall-smt-frontend [--certificates]".into()),
    }
}

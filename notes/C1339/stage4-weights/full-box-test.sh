#!/usr/bin/env bash
# From Othello: nix develop ~/src/ergodis/nix -c bash notes/C1339/stage4-weights/full-box-test.sh
set -euo pipefail
cd "$(dirname "$0")"
lib=${ERGODIS_RLIB:-"$HOME/.cache/ergodis/target/ergodis/debug/deps/libergodis-d084198c99ed27c7.rlib"}
target="${CARGO_TARGET_DIR:-"$HOME/.cache/ergodis/target/othello-c1339"}"
mkdir -p "$target"
work=$(mktemp -d "$target/full-box-regression.XXXXXXXX")
trap 'rm -rf -- "$work"' EXIT
ln -s "$PWD/full_box.rs" "$work/full_box.rs"
awk -f squares.awk certificate.txt > "$work/squares"

# Reuse the pilot's scalar reference and its witnessed square reader.
{
    sed '/^    let mut calls = 0u64;/,$d; /^use std::time::Instant;$/d' anchor_cost.rs
    cat <<'RUST'
    let profile = std::env::args().nth(1).map(|arg| arg.parse::<usize>().unwrap());
    let mut boxes = Vec::with_capacity(150);
    for kind in 0..3 {
        let l = if kind == 2 { &w } else { &z };
        let r = if kind == 0 { &z } else { &w };
        for sample in 0..50 {
            let p = l[(sample * 7 + kind * 3) % l.len()];
            let q = r[(sample * 13 + kind * 7) % r.len()];
            let sign: V =
                std::array::from_fn(|i| 1 - 2 * (((sample * 19) >> i) & 1) as i64);
            let perm: [usize; 5] = if sample % 2 == 0 {
                std::array::from_fn(|i| (i + sample) % 5)
            } else {
                std::array::from_fn(|i| (sample + 5 - i) % 5)
            };
            let transform = |x: V| std::array::from_fn(|i| sign[i] * x[perm[i]]);
            let block = [p.a, p.b, transform(q.a), transform(q.b)];
            let origin = std::array::from_fn(|i| p.o[i] + transform(q.o)[i]);
            boxes.push((kind, sample, block, origin));
        }
    }

    if let Some(repeats) = profile {
        let before = ALLOCS.load(Ordering::Relaxed);
        for _ in 0..repeats {
            for &(_, _, block, origin) in &boxes {
                std::hint::black_box(full_box::measure(std::hint::black_box(&block), origin));
            }
        }
        assert_eq!(before, ALLOCS.load(Ordering::Relaxed));
        return Ok(());
    }

    let mut checked = 0;
    for (kind, sample, block, origin) in boxes {
        let before = ALLOCS.load(Ordering::Relaxed);
        let (batched, minors, index_square) = full_box::measure(&block, origin);
        assert_eq!(before, ALLOCS.load(Ordering::Relaxed));
        let expected = std::array::from_fn(|i| {
            let e = std::array::from_fn(|j| i64::from(j == i));
            let d = det(matrix([block[0], block[1], block[2], block[3], e])) as i64;
            d * d
        });
        assert_eq!(minors, expected, "minors for box {kind}/{sample}");
        let gcd = |mut a, mut b| {
            while b != 0 {
                (a, b) = (b, a % b);
            }
            a
        };
        assert_eq!(index_square, expected.into_iter().fold(0, gcd));
        for support in 1..32 {
            let mut scalar = 0;
            for mask in 0..32 {
                let h0 = [1, 257, 66049, 16974593, 4362470401];
                let deck: V = std::array::from_fn(|i| 1 - 2 * ((mask >> i) & 1) as i64);
                let v = std::array::from_fn(|i| deck[i] * ((support >> i) & 1) as i64);
                let h = std::array::from_fn(|i| deck[i] * h0[i]);
                scalar += count(block, origin, v, h)?.1 as i64;
            }
            assert_eq!(batched[support - 1], scalar, "box {kind}/{sample}, support {support}");
            checked += 1;
        }
    }

    println!("checked {checked} support weights, 150 minor vectors and lattice indices");
    Ok(())
}

mod full_box;
RUST
    sed -n '/^fn main()/,$p' anchor_cost.rs
} > "$work/full_box_regression.rs"
rustc --edition 2024 -O -g --extern "ergodis=$lib" -L "dependency=$(dirname "$lib")" \
    "$work/full_box_regression.rs" -o "$work/full_box_regression"
"$work/full_box_regression" < "$work/squares"

# Check the complete scan symbol on x86-64. The only allowed call is the
# cold assertion for an invalid displacement on a boundary.
objdump -Cd "$work/full_box_regression" |
    sed -n '/^[0-9a-f]* <full_box_regression::full_box::scan>:/,/^$/p' > "$work/scan"
test -s "$work/scan"
if awk '/[[:space:]]call[q]?[[:space:]]/ && !/core::panicking::assert_failed/ { print; found=1 }
        END { exit !found }' "$work/scan"; then
    exit 1
fi
echo "scan calls only the cold nongeneric-displacement assertion"

# Optional kernel-only sampling. The profile loop invokes the batched
# kernel after preparing inputs, without running the scalar control.
if [[ ${ANCHOR_PROFILE_REPS:-0} != 0 ]]; then
    profile_dir="$HOME/.cache/ergodis/perf-c1339"
    mkdir -p "$profile_dir"
    profile=$(mktemp "$profile_dir/anchor-scan.XXXXXXXX")
    perf record -q -e instructions:u -F 4000 -o "$profile" \
        -- "$work/full_box_regression" "$ANCHOR_PROFILE_REPS" < "$work/squares"
    perf report -i "$profile" --stdio --no-children --percent-limit 0.1
fi

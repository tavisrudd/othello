#!/usr/bin/env bash
# Use the pinned Rust toolchain: nix develop ~/src/ergodis/nix.
# Supply PARI/GP 2.17.3 on PATH or set GP; ERGODIS_RLIB is the matching rlib.
set -euo pipefail
cd "$(dirname "$0")/../.."
for bundle in bounds intermediate census; do
    sha256sum --strict -c "notes/C1347/$bundle/SHA256SUMS"
done
(cd notes/C1347/class48 && sha256sum --strict -c SHA256SUMS)
python3 notes/C1347/bounds/check_bach_bound.py | cmp - notes/C1347/bounds/bach_bound.txt
python3 notes/C1347/class48/check-model.py
bash notes/C1347/class48/replay-model.sh
bash notes/C1347/intermediate/replay.sh
bash notes/C1347/census/replay.sh
bash notes/C1347/factor-base/replay.sh
bash notes/C1347/relations/replay.sh

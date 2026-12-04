#!/usr/bin/env bash
set -eu
# -A also ignores the ancestors of pgrep, including command wrappers.
while true; do
    if pgrep -Af -- '[l]ake[[:space:]]+build' > /dev/null; then
        sleep 30
    else
        rc=$?
        [[ "$rc" == 1 ]] || exit "$rc"
        break
    fi
done
exec choom -n 1000 -- "$@"

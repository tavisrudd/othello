#!/usr/bin/env bash
# Worker status, terse by default: one line per worker.
# Usage: status.sh [-v]   (-v adds recent activity)
set -uo pipefail
run=$HOME/.cache/othello/supervisor
verbose=${1:-}
mailbox=$run/mailbox.log
panes=${OTHELLO_SUPERVISOR_PANES:-$run/panes.txt}

[[ -r $panes ]] || { echo "no $panes"; exit 1; }

for entry in $(tr ' ' '\n' < "$panes"); do
  worker=${entry%%=*}
  pane=${entry#*=}
  if ! tmux list-panes -a -F '#{pane_id}' 2>/dev/null | grep -qxF "$pane"; then
    echo "$worker MISSING-PANE"
    continue
  fi
  pane_pid=$(tmux display -p -t "$pane" '#{pane_pid}')
  screen=$(tmux capture-pane -p -t "$pane" -S -60 | grep -v '^\s*$')
  if grep -qE 'Working \(|Waiting for background terminal|esc to interrupt' <<<"$(tail -8 <<<"$screen")"; then
    state=BUSY
  elif ! pstree -p "$pane_pid" | grep -q 'codex'; then
    state=NO-CODEX
  else
    state=IDLE
  fi
  # Codex footer: model, effort, context and weekly budget.
  footer=$(grep -oE 'Context [0-9]+% used · weekly [0-9]+% left' <<<"$screen" | tail -1)
  line=$(grep "worker=$worker " "$mailbox" 2>/dev/null | tail -1)
  mail=""
  if [[ -n $line ]]; then
    mail=" last=$(grep -oE 'card=C[0-9]+' <<<"$line" | cut -d= -f2)/$(grep -oE 'state=[a-z-]+' <<<"$line" | cut -d= -f2)@$(cut -c12-16 <<<"$line")"
  fi
  echo "$worker $pane $state${footer:+ [$footer]}$mail"
  if [[ $verbose == -v ]]; then
    grep -E '^(• |  └ )' <<<"$screen" | grep -vE 'Working|Waiting' | tail -4 | cut -c1-110 | sed 's/^/    /'
  fi
done
echo "load $(cut -d' ' -f1 /proc/loadavg)"

#!/usr/bin/env bash
# Paste a message file into a worker's Codex pane and submit it.
# Usage: send.sh PANE_ID MESSAGE_FILE
# Codex submits with Enter when idle; while it works, Tab queues the message.
set -euo pipefail
pane=$1
file=$2
buffer="supervisor-$$"
busy() {
  tmux capture-pane -p -t "$pane" | grep -v '^\s*$' | tail -8 |
    grep -qE 'Working \(|Waiting for background terminal|esc to interrupt|tab to queue'
}
tmux load-buffer -b "$buffer" "$file"
tmux paste-buffer -d -p -b "$buffer" -t "$pane"
sleep 0.7
if busy; then key=Tab; else key=Enter; fi
tmux send-keys -t "$pane" "$key"
sleep 1.5
# Confirm the input box no longer holds the pasted message.
if tmux capture-pane -p -t "$pane" | grep -v '^\s*$' | tail -6 | grep -q '\[Pasted Content'; then
  tmux send-keys -t "$pane" "$key"
  sleep 1.5
fi
if tmux capture-pane -p -t "$pane" | grep -v '^\s*$' | tail -6 | grep -q '\[Pasted Content'; then
  echo "send.sh: message still in the input box of $pane" >&2
  exit 1
fi
echo "sent ($key) to $pane"

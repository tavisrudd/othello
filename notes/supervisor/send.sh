#!/usr/bin/env bash
# Paste a message file into a worker's Codex pane and submit it.
# Usage: send.sh [--queue] PANE_ID MESSAGE_FILE
# Default: Enter, which delivers immediately, even while Codex works (Tavis,
# 2026-12-04: send immediately and let the worker manage its own queue).
# --queue: Tab, which queues the message behind the current turn.
set -euo pipefail
key=Enter
if [[ ${1:-} == --queue ]]; then key=Tab; shift; fi
pane=$1
file=$2
buffer="supervisor-$$"
tmux load-buffer -b "$buffer" "$file"
tmux paste-buffer -d -p -b "$buffer" -t "$pane"
sleep 0.7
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

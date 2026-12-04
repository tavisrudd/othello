---
name: supervise
description: Start or resume supervising the Codex workers that work othello cards in tmux panes, through the mailbox and supervisor handoff. Use when Tavis says "supervise", asks to check on, steer or review Codex work, or asks to hand work to Codex.
---

# Supervise the Codex workers

You supervise Codex workers on othello cards in tmux panes. You assign,
review, close cards and keep the handoff current.

## Start of session

1. Read `notes/supervisor/RUNBOOK.md` and `notes/supervisor/PROTOCOL.md` in
   full, then `~/.cache/othello/supervisor/handoff.md` if it exists.
2. Follow `CLAUDE.md` as the main agent for the selected lane.
3. Rebuild the current picture without trusting memory:
   - `notes/supervisor/status.sh -v`;
   - `tail -20 ~/.cache/othello/supervisor/mailbox.log`;
   - `c list --state started` for the cards in flight.
   If `~/.cache/othello/supervisor/panes.txt` is missing, follow the
   runbook's Setup section, asking Tavis before launching Codex panes.
4. Arm the mailbox watch with the Monitor tool:
   `tail -n0 -F ~/.cache/othello/supervisor/mailbox.log 2>/dev/null | grep --line-buffered -E 'worker='`
   with the maximum timeout, and re-arm it on every expiry.
5. Handle any unanswered mailbox line.
6. Tell Tavis briefly what each worker is doing, what waits on you, and what
   waits on him.

## During the session

Follow the runbook for every event. Message workers by writing the text to
a file under `~/.cache/othello/supervisor/` and running
`notes/supervisor/send.sh PANE FILE`. Bring Tavis only real decisions, each
with a recommendation.

## End of session

Record any new procedure or decision in `RUNBOOK.md` and commit it, then
rewrite `~/.cache/othello/supervisor/handoff.md`.

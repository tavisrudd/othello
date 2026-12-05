# Betti reality and Chen replays

From the Othello root:

    bash notes/C1341/stage-b-periods/replay.sh
    bash notes/C1341/stage-b-periods/replay.sh mixed
    bash notes/C1341/stage-b-periods/replay.sh chen
    bash notes/C1341/stage-b-periods/replay.sh chen-control

The scripts use pinned python-flint and mpmath through uv. The first replay
certifies the Betti reality fit and the smooth AA source. The second adds the
signed reciprocal transfer and the other two smooth entries. The third
bounds the canonical mixed potential along a straight path. The fourth
repeats that calculation in midpoint arithmetic using a detour and a
reflected continuation.

The midpoint singular value is a diagnostic. The period balls, least-squares
coefficient bounds, cocycle residual, smooth matrix and certified Chen
interval all use Arb. The geometric branch values and local residue are
inputs. The canonical mixed frame is separate from the C1339 frame.

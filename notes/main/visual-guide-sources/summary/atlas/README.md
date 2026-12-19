# Portfolio Atlas (`Our map of mathematics`) — Maintenance Guide

Authoritative generator and data for `papers/summary/atlas/` and `papers/summary/docs/`.

## Routine update when adding a paper to an existing area

1. Add the paper to `papers/repositories.toml`, `papers/summary/README.md` (table + Mermaid graph), `papers/summary/ABSTRACTS.md`, and `papers/summary/GUIDES.md`.
2. Run one command from repo root:
   ```sh
   make -C notes/main/visual-guide-sources/summary/atlas sync
   ```
   This automatically:
   - discovers any paper in `ABSTRACTS.md` absent from `sites.txt` / `headlines.json`,
   - assigns the next append-only site number (never renumbering existing sites),
   - auto-places a non-overlapping `(x, y)` inside the paper's region land polygon near its Mermaid neighbors,
   - seeds a clean headline in `headlines.json` (keyed by stable `node_id`) from `README.md`,
   - updates `sync_state.json` and flags any existing paper whose abstract changed,
   - rebuilds `papers/summary/atlas/{atlas.pdf,map.png}`, `papers/summary/docs/art/*.png`, and `papers/summary/docs/data.js`, running full PDF/link/overlap verification.
3. Optional polish: edit the auto-seeded headline in `headlines.json` or nudge `(x, y)` (or add `@l`/`@r` to pin label side) in `sites.txt`, then run `make -C notes/main/visual-guide-sources/summary/atlas update`.

## Fast drift check (pure Python, <0.1s, no Nix needed)

```sh
make -C notes/main/visual-guide-sources/summary/atlas drift
```

Checks `sites.txt`, `headlines.json`, `areas.json`, and built `papers/summary/docs/data.js` against `ABSTRACTS.md` and `README.md`, and reports any existing paper whose abstract hash changed since `sync_state.json`.

## Adding a brand-new research area

1. Add an entry to `areas.json` (code, exact `ABSTRACTS.md` heading, display label, map label, color, label position, window, island name, and placement bounds).
2. Add its regional question to `questions.json` (one entry with `"area": "<CODE>"`). A region may do without one, which keeps the plate count. Its plate then shows the first `secondary` question in `areas.json`.
3. If the new area needs a new island polygon or custom architectural silhouette, add it to `ISLAND_SEEDS` / `town()` in `atlas.py`. Optional `pages` in `areas.json` fixes the number of regional plates when the default split would change the plate count.
4. Run `make -C notes/main/visual-guide-sources/summary/atlas sync`, update the region count in `papers/summary/README.md`, and visually inspect `papers/summary/atlas/map.png`.

## Cross-listed papers

`papers/summary/cross-listings.json` names the further fields of a paper. The generator draws each as a ring with the
paper's own number in its home colour, on free ground near the home sites of that region, and lists it apart in the
key. After editing the file run `python3 papers/scripts/check_summary.py --refresh` and then `update` here, in either
order. Both that script and the drift check compare the built map with the file.

## Key design invariants

- **Zero per-paper Python boilerplate**: area membership comes from `ABSTRACTS.md`, dotted roads come from `README.md`'s Mermaid intra-area edges, label offsets are auto-placed with collision avoidance, regional pagination auto-splits into balanced pages of ≤ 6 papers, and the web Map Key sprite height/step come dynamically from `data.js` (`keySprite`).
- **Stable IDs**: `headlines.json`, `routes.json`, `questions.json`, `sync_state.json`, and `SUBJECTS` are keyed by `check_summary.py`'s `node_id`, never by site number.

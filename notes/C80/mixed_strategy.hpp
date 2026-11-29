// Single-move normal play with one reply recorded for every legal tenth point.
struct NormalPlay {
    const Plane &plane;
    std::vector<Position> scratch = std::vector<Position>(q);

    int winning_move(const Position &state, int depth) {
        std::pair<int, int> order[n];
        int count = 0;
        for (int x : Members{state.live}) {
            const Mask &options = state.compatible[x];
            int size = static_cast<int>(options.count());
            if (size == 0)
                return x;
            if (size == 2) {
                int a = options._Find_first(), b = options._Find_next(a);
                if (state.compatible[a][b] && !plane.chord(a, b)[x])
                    return x;
            }
            if (size == 3 && depth > 0) {
                // Below the recorded move only the value matters. A game on
                // three vertices is losing precisely for a two-edge path or
                // a triangle whose three vertices cannot all be selected.
                int a = options._Find_first(), b = options._Find_next(a);
                int c = options._Find_next(b);
                auto pair = [&](int u, int v) {
                    return state.compatible[u][v] && !plane.chord(u, v)[x];
                };
                int edges = pair(a, b) + pair(a, c) + pair(b, c);
                if (edges == 2 || (edges == 3 && plane.chord(a, b)[c]))
                    return x;
                continue;
            }
            if (size > 2)
                order[count++] = {size, x};
        }
        std::sort(order, order + count);
        for (int i = 0; i < count; ++i) {
            const int x = order[i].second;
            auto &child = scratch.at(depth);
            child.live = state.compatible[x];
            bool terminal_reply = false;
            for (int y : Members{child.live}) {
                child.compatible[y] = state.compatible[y] & child.live & ~plane.chord(x, y);
                if (child.compatible[y].none()) {
                    terminal_reply = true;
                    break;
                }
            }
            if (!terminal_reply && winning_move(child, depth + 1) < 0)
                return x;
        }
        return -1;
    }

    int strategy(std::ostream &out) {
        std::vector<std::pair<size_t, int>> candidates;
        for (int x : Members{plane.root.live})
            candidates.emplace_back(plane.root.compatible[x].count(), x);
        std::sort(candidates.begin(), candidates.end());
        Position nine, ten;
        for (auto [size, x] : candidates) {
            plane.advance_one(plane.root, x, nine);
            std::vector<int> replies;
            for (int y : Members{nine.live}) {
                plane.advance_one(nine, y, ten);
                int r = winning_move(ten, 0);
                if (r < 0)
                    break;
                Point move = plane.points[r];
                replies.push_back(q * move.x + move.y);
            }
            if (replies.size() == size) {
                for (int r : replies) {
                    out.put(static_cast<char>(r & 255));
                    out.put(static_cast<char>(r >> 8));
                }
                return x;
            }
        }
        return -1;
    }
};

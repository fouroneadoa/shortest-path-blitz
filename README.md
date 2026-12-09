# Shortest Path Blitz — Fastest Solver

[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/fouroneadoa/shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/fouroneadoa/shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Exact single-source shortest paths on large sparse directed graphs with
non-negative integer weights (up to 10^12, path totals past 2^53 — exact
Python ints, never floats). Entry for the make.fun bounty
[Shortest Path Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6).

## How it works

`main.py` (stdlib only) reads one case from `/input/<id>.in` and writes
`/output/<id>.out`:

1. **One fast parse** — the whole file is read and split once, then
   `map(int, ...)` converts every token in C.
2. **Queries grouped by source** — one Dijkstra run per distinct source
   instead of one per query (50,000 queries over 25 pairs collapse to 6 runs).
3. **Early termination** — each run stops the moment its source's last
   asked target settles; nothing past the last target is searched.
4. **Version-stamped distance arrays** — no O(N) re-allocation per source,
   which matters on the many-sources test (291 sources). Unreached targets
   stay `-1`; `s == t` answers `0` without any search; the no-edge case
   skips search entirely.

## Run locally

```sh
cp <case>.in /input/
python3 main.py
cat /output/<case>.out
```

## License

MIT

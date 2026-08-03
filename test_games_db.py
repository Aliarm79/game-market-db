#!/usr/bin/env python3
"""Self-check: run any command twice, verify counts, ensure idempotent seed."""
import os, sys, sqlite3

sys.path.insert(0, '/root/game-market-db')
import games_db as g

# fresh db
if os.path.exists(g.DB):
    os.remove(g.DB)
g.init()

# seed returns 225 on first run
n1 = g.seed()
assert n1 == 225, f"expected 225 on first seed, got {n1}"

# idempotent: second seed returns 0
n2 = g.seed()
assert n2 == 0, f"expected 0 on re-seed, got {n2}"

# stats
s = g.stats()
assert s['c'] == 225, f"expected 225 rows, got {s['c']}"
assert s['avg'] > 75.0, f"avg score suspicious: {s['avg']}"

# top / search / above / longest
t = g.top(5)
assert len(t) == 5 and t[0]['metacritic'] == 97, f"top5 wrong: {[r['metacritic'] for r in t]}"
w = g.search('witcher')
assert len(w) >= 1, "search 'witcher' should match"
ab = g.above(90)
assert all(r['metacritic'] >= 90 for r in ab), "above 90 must all be >= 90"
lo = g.longest(1)
assert lo and lo[0]['all_styles'] > 100, f"longest should be >100h, got {lo}"

print("ALL TESTS PASSED ✓ (seed=225, idempotent, queries correct)")
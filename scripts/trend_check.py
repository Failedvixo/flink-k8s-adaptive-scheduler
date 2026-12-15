#!/usr/bin/env python3
"""Within-block drift check (2026-11-24/27): slope of delivery against pass order, per arm, and a
permutation p for the mean slope (pass labels shuffled inside each arm). Read-only.
Usage: scripts/trend_check.py [BLOCK ...]   (default: the blocks the thesis' Flink arms come from)"""
import random
import statistics as st
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import report_session as rs                                          # noqa: E402

SPAN = {"A": 600, "AX": 600, "A2": 600, "S": 600, "SB": 600, "V": 1200, "VX": 1200, "V2": 1200,
        "R": 1200, "R2": 1200, "R3": 1200, "R4": 1200, "SV": 1200, "SR": 1200, "SVB": 1200, "SRB": 1200}
BLOCKS = sys.argv[1:] or ["A", "AX", "A2", "V", "VX", "V2", "R3", "R2"]


def slope(xs, ys):
    mx, my = st.mean(xs), st.mean(ys)
    d = sum((x - mx) ** 2 for x in xs)
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / d if d else 0.0


rng = random.Random(1)
n_blocks, n_sig = 0, 0
for q in ["q3", "q8", "q5", "q6", "q11"]:
    for b in BLOCKS:
        m = Path(f"results/sessions/{q}/block-{b}.done")
        if not m.exists():
            continue
        os_ = __import__("os"); os_.environ["THESIS_LAMBDA"] = "0"
        runs = rs.load_campaign(Path(m.read_text().strip()), SPAN[b])
        arms = {}
        for r in runs:
            if r["w"] is not None:
                arms.setdefault(r["arm"], []).append((r["pass"], 100 * r["w"]))
        arms = {a: sorted(v) for a, v in arms.items() if len(v) >= 4}
        if not arms:
            continue
        obs = st.mean(slope([p for p, _ in v], [w for _, w in v]) for v in arms.values())
        hit = sum(abs(st.mean(slope(rng.sample([p for p, _ in v], len(v)), [w for _, w in v])
                              for v in arms.values())) >= abs(obs) for _ in range(4000))
        p = hit / 4000
        n_blocks += 1; n_sig += p < 0.05
        print(f"{q:4} {b:3} brazos={','.join(arms):40} pendiente {obs:+5.1f} pt/pasada  p={p:.3f}{'  <--' if p < 0.05 else ''}")
print(f"{n_sig} de {n_blocks} bloques con p<0,05 (dos colas)")

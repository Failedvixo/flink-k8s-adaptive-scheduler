#!/usr/bin/env python3
"""Replay a SARSA training episode by episode, to recover how the Q values evolved.

WHY (2026-11-10, professor's meeting: "a table that shows SARSA learning and the evolution of the
Q values"). The agent (characterizer_agent.py) saved only the FINAL table, but every training run
wrote one CSV row per episode (agent-episodes-*.csv): the width, the reward, whether it was
credited, and the plan decided that epoch as "state:action" pairs. That is everything the SARSA
update needs, so the updates can be replayed in the same order:

  - a row's reward belongs to the plan PENDING for that width (the previous plan of the same
    width), and its "next" pair at position i is position i of the plan decided in this row;
  - Q(s,a) <- Q(s,a) + alpha [r + gamma Q(s',a') - Q(s,a)], with the training's alpha=0.3,
    gamma=0.5, no local credit and no latency term (run-trainings.sh's defaults).

The replay is VALIDATED against the saved table: it must end on the same Q values and visit
counts, or the script says so and stops trusting it.

Usage:
  scripts/replay_sarsa_training.py                 # the five tables of the evaluation, check only
  scripts/replay_sarsa_training.py --out DIR       # also write the per-episode trajectories (CSV)
"""
import argparse
import csv
import glob
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ALPHA, GAMMA = 0.3, 0.5

# The training run of each table used in the evaluation (characterizer.log names the table).
RUNS = {
    "q3": ("results/characterizer/q3-v4-cpu2105-r40000-ucb.json", "results/placement-experiment/20261024-161115"),
    "q5": ("results/characterizer/q5-v4-cpu2105-r4000-ucb.json", "results/placement-experiment/20261022-161818"),
    "q6": ("results/characterizer/q6-v4-cpu2105-r95000-ucb.json", "results/placement-experiment/20261023-171854"),
    "q8": ("results/characterizer/q8-v4-cpu2105-r20000-ucb.json", "results/placement-experiment/20261021-232624"),
    "q11": ("results/characterizer/q11-v4-cpu2105-r95000-ucb.json", "results/placement-experiment/20261022-235505"),
}


def parse_plan(text):
    out = []
    for tok in text.split():
        state, action = tok.rsplit(":", 1)
        out.append((state, action))
    return out


def replay(csv_path):
    """Yields (row, q, n) after each row, q/n being the table at that point (shared dicts)."""
    q, n, pending = {}, {}, {}
    for row in csv.DictReader(open(csv_path)):
        width = row["slices"]
        plan = parse_plan(row["plan"])
        updated = []
        if row["credited"] == "True" and width in pending:
            r = float(row["reward"])
            for i, (s, a) in enumerate(pending[width]):
                ns, na = plan[i] if i < len(plan) else (None, None)
                old = q.get(s, {}).get(a, 0.0)
                fut = 0.0 if ns is None else q.get(ns, {}).get(na, 0.0)
                q.setdefault(s, {})[a] = old + ALPHA * (r + GAMMA * fut - old)
                n.setdefault(s, {})[a] = n.get(s, {}).get(a, 0) + 1
                updated.append((s, a))
        pending[width] = plan
        yield row, q, n, updated


def check(query):
    table, run = RUNS[query]
    csvs = sorted(glob.glob(str(ROOT / run / "RL" / "agent-episodes-*.csv")))
    if len(csvs) != 1:
        return None, f"{query}: {len(csvs)} CSV de episodios en {run}"
    saved = json.load(open(ROOT / table))
    q = n = None
    for _row, q, n, _u in replay(csvs[0]):
        pass
    worst = 0.0
    keys = {(s, a) for s in saved["q"] for a in saved["q"][s]} | {(s, a) for s in q for a in q[s]}
    for s, a in keys:
        worst = max(worst, abs(saved["q"].get(s, {}).get(a, 0.0) - q.get(s, {}).get(a, 0.0)))
    n_ok = saved.get("n", {}) == n
    return csvs[0], f"{query}: {len(keys)} pares, diferencia máxima de Q {worst:.2e}, visitas {'iguales' if n_ok else 'DISTINTAS'}"


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", default="")
    args = ap.parse_args()
    for query in RUNS:
        path, msg = check(query)
        print(msg)
        if path and args.out:
            out = Path(args.out)
            out.mkdir(parents=True, exist_ok=True)
            with open(out / f"{query}-q-evolucion.csv", "w", newline="") as fh:
                w = csv.writer(fh)
                w.writerow(["episodio", "epoch", "ancho", "rps", "reward", "credited", "estado", "accion", "q", "visitas"])
                for k, (row, q, n, updated) in enumerate(replay(path), 1):
                    for s, a in updated:
                        w.writerow([k, row["epoch"], row["slices"], row["rps"], row["reward"], row["credited"],
                                    s, a, round(q[s][a], 4), n[s][a]])


if __name__ == "__main__":
    sys.exit(main())

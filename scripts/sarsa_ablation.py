#!/usr/bin/env python3
"""Ablation of the plan agent's update rule, replayed on the five evaluated trainings.

WHY (2026-11-19, review forwarded by the professor). The agent (characterizer_agent.py) is not the
SARSA of the decision process the thesis describes: the "next" pair of decision i is decision i
of the NEXT plan of the same width, and every decision of a plan gets that plan's reward. The
reviewer asked what that continuation term contributes. The trainings logged every episode's plan
and reward (agent-episodes-*.csv), so the same experience can be replayed under other rules:

  implemented  Q += a [r + g Q(s'_i, a'_i) - Q], (s'_i, a'_i) = position i of the next plan, g=0.5
  no_bootstrap the same with g=0: each decision learns only from its own plan's reward
  episodic     standard episodic SARSA inside each plan: the successor of decision i is decision
               i+1 of the SAME plan, the reward arrives only at the last decision, g=1

CAVEAT. Under another rule the agent would have explored differently and produced other data;
this measures what each term contributes WITH the experience the training actually had.

Reported: the machine each table would choose for the dominant operator in the decisive state
(evaluation rule: highest Q among actions tried at least 3 times), its Q values, and how many of
the states with evidence choose the same action as the implemented rule.

Usage: scripts/sarsa_ablation.py
"""
import csv
import glob
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import plot_sarsa_learning as ps                                  # noqa: E402
import replay_sarsa_training as rp                                # noqa: E402

ALPHA = 0.3
MIN_VISITS = 3
MACHINE = {"0": "rápida", "1": "intermedia", "2": "lenta", None: "ninguna (Q = 0)"}
RULES = {"implemented": ("cross", 0.5), "no_bootstrap": ("cross", 0.0), "episodic": ("within", 1.0)}


def train(path, mode, gamma):
    q, n, pending = {}, {}, {}
    for row in csv.DictReader(open(path)):
        width, plan = row["slices"], rp.parse_plan(row["plan"])
        if row["credited"] == "True" and width in pending:
            r, prev = float(row["reward"]), pending[width]
            for i, (s, a) in enumerate(prev):
                old = q.get(s, {}).get(a, 0.0)
                if mode == "cross":
                    ns, na = plan[i] if i < len(plan) else (None, None)
                    target = r + gamma * (0.0 if ns is None else q.get(ns, {}).get(na, 0.0))
                elif i + 1 < len(prev):
                    ns, na = prev[i + 1]
                    target = gamma * q.get(ns, {}).get(na, 0.0)
                else:
                    target = r
                q.setdefault(s, {})[a] = old + ALPHA * (target - old)
                n.setdefault(s, {})[a] = n.get(s, {}).get(a, 0) + 1
        pending[width] = plan
    return q, n


def greedy(q, n, s):
    tried = [a for a in "012" if n.get(s, {}).get(a, 0) >= MIN_VISITS]
    if not tried or all(abs(q[s][a]) < 1e-12 for a in tried):
        return None
    return max(tried, key=lambda a: (q[s][a], -int(a)))


def main():
    for query in ps.QUERIES:
        _table, run = rp.RUNS[query]
        run_dir = ROOT / run / "RL"
        path = sorted(glob.glob(str(run_dir / "agent-episodes-*.csv")))[0]
        state = ps.decisive_state(run_dir, query, list(csv.DictReader(open(path))))
        res = {k: train(path, *v) for k, v in RULES.items()}
        q0, n0 = res["implemented"]
        line = [query.upper()]
        for k in RULES:
            qk, nk = res[k]
            vals = " ".join(f"{qk.get(state, {}).get(a, 0.0):+.2f}" for a in "012")
            same = tot = 0
            for s in n0:
                g = greedy(q0, n0, s)
                if g is not None:
                    tot += 1
                    same += g == greedy(qk, nk, s)
            line.append(f"{k}: {MACHINE[greedy(qk, nk, state)]} ({vals}), acuerdo {same}/{tot}")
        print(" | ".join(line))


if __name__ == "__main__":
    main()

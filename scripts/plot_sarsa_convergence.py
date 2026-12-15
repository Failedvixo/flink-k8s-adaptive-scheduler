#!/usr/bin/env python3
"""Convergence of the SARSA(lambda) training (2026-11-22), drawn from its episode log.

Replays the training exactly (same plans, same throughput -> the same table; checked against the
saved table) and draws, per credited episode:
  A  Q of the decisive state for a heavy operator WITHOUT disk, all machines free (fast/medium/slow)
  B  the same for a heavy operator WITH disk (the joins)
  C  the stability counter of the corrected criterion (greedy plan unchanged and |dQ| < tol),
     with the threshold and the episode where it was met
  D  learning curve: delivery (throughput / requested rate) of each episode, and its moving
     average over the episodes WITHOUT the join pinned to one subtask (the pinned ones are bounded
     by that single subtask whatever the plan, so they say nothing about learning)
Read-only: never touches the cluster.

Usage:
  scripts/plot_sarsa_convergence.py [RUN] [RATE] [OUT.png] [STOP_EPISODE] [TRAINING_LOG]
"""
import csv
import glob
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt                                      # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
import characterizer_agent as ca                                     # noqa: E402

RUN = sys.argv[1] if len(sys.argv) > 1 else "results/placement-experiment/20261121-173950"
RATE = float(sys.argv[2]) if len(sys.argv) > 2 else 40000.0
OUT = sys.argv[3] if len(sys.argv) > 3 else "results/sessions/plots/sarsa-lambda-convergencia.png"
STOP = int(sys.argv[4]) if len(sys.argv) > 4 else 68
LOG = sys.argv[5] if len(sys.argv) > 5 else str(Path.home() / "thesis-logs/entrena-v4-q3-cpu2105-ucb-sarsalam.log")
K, TOL, LAM, CAP, WIN = 8, 0.02, 0.9, [2, 4, 6], 10
COLORS = {"0": "#2a78d6", "1": "#eb6834", "2": "#1baf7a"}            # validated categorical 1-3
NAMES = {"0": "fast", "1": "medium", "2": "slow"}
INK, INK2, GRID = "#0b0b0b", "#52514e", "#e4e3df"
DECISIVE = {"A": "load=HIGH|disk=N|free=222|heavy=000", "B": "load=HIGH|disk=Y|free=222|heavy=000"}

# Which reps had the join pinned: "[repN] geometria sorteada: ... fijado a 1" in the training log.
# Rep N is measured in epoch 2N (epoch 2N-1 is the transition width, skipped by the agent).
import re                                                            # noqa: E402
PINNED = {int(m.group(1)) for m in re.finditer(r"\[rep(\d+)\] geometria sorteada: \S+ fijado", open(LOG).read())}
rows = [r for f in sorted(glob.glob(f"{RUN}/RL/agent-episodes-*.csv")) for r in csv.DictReader(open(f))]


def tags(r):
    return tuple((t.split("|")[0][5:], t.split("|")[1][5:])
                 for t in (x.rsplit(":", 1)[0] for x in r["plan"].split()))


def greedy_plan(agent, order):
    room, hv, out = list(CAP), [0, 0, 0], []
    for L, D in order:
        al = [i for i in range(3) if room[i] > 0]
        s = (f"load={L}|disk={D}|free=" + "".join(ca.room_bucket(room[i], CAP[i]) for i in range(3))
             + "|heavy=" + "".join(str(min(2, h)) for h in hv))
        a = agent.choose(s, al, 0)
        out.append((s, str(a)))
        room[a] -= 1
        if L == "HIGH":
            hv[a] += 1
    return tuple(out)


agent = ca.SliceSarsa(0, 1.0, None, 0, alpha_visits=True)
greedy = ca.SliceSarsa(0, 0, None, 3)
greedy.q, greedy.n = agent.q, agent.n
pending, orders, last, streak = {}, [], None, 0
ep_x, qv, streaks, deliv, pinned = [], {k: {a: [] for a in NAMES} for k in DECISIVE}, [], [], []
for r in rows:
    w = r["slices"]
    plan = [(x.rsplit(":", 1)[0], x.rsplit(":", 1)[1]) for x in r["plan"].split()]
    if tags(r) not in orders:
        orders.append(tags(r))
    if r["credited"] == "True" and w in pending:
        agent.update_plan(pending[w], float(r["rps"]) / RATE - 1, LAM)
        now = {o: greedy_plan(greedy, o) for o in orders}
        vals = {p: agent.value(*p) for o in now for p in now[o]}
        moved = max((abs(v - last[1].get(p, 9)) for p, v in vals.items()), default=9) if last else 9
        same = last is not None and all(last[0].get(o) == now[o] for o in last[0])
        streak = streak + 1 if same and moved < TOL else 0
        last = (now, vals)
        ep_x.append(len(ep_x) + 1)
        streaks.append(streak)
        deliv.append(float(r["rps"]) / RATE)
        pinned.append(int(r["epoch"]) // 2 in PINNED)
        for k, s in DECISIVE.items():
            for a in NAMES:
                qv[k][a].append(agent.value(s, a) if agent.visits(s, a) else None)
    pending[w] = plan

plt.rcParams.update({"font.size": 8, "axes.edgecolor": INK2, "axes.labelcolor": INK2,
                     "xtick.color": INK2, "ytick.color": INK2, "axes.titlesize": 8.5,
                     "axes.titleweight": "bold", "axes.titlecolor": INK, "axes.titlelocation": "left"})
fig, ax = plt.subplots(4, 1, figsize=(5, 7.2), sharex=True,
                       gridspec_kw={"height_ratios": [1.25, 1.25, 0.8, 1.1], "hspace": 0.45})
titles = {"A": "(a) Operador pesado sin disco, máquinas libres: valor Q por acción",
          "B": "(b) Operador pesado con disco (joins), máquinas libres: valor Q por acción"}
for i, k in enumerate(DECISIVE):
    a_ = ax[i]
    ends = []
    for a, name in NAMES.items():
        ys = qv[k][a]
        a_.plot(ep_x, [y if y is not None else float("nan") for y in ys], color=COLORS[a], lw=1.6,
                label=name)
        lastv = next((y for y in reversed(ys) if y is not None), None)
        if lastv is not None:
            ends.append([lastv, name])
    # direct labels at the line ends, nudged apart so close values do not overlap
    span = a_.get_ylim()[1] - a_.get_ylim()[0]
    ends.sort()
    for j in range(1, len(ends)):
        ends[j][0] = max(ends[j][0], ends[j - 1][0] + 0.07 * span)
    for y, name in ends:
        a_.annotate(name, (ep_x[-1], y), xytext=(4, 0), textcoords="offset points",
                    va="center", fontsize=7.5, color=INK2)
    a_.set_title(titles[k])
    a_.set_ylabel("Q")
fig.legend(*ax[0].get_legend_handles_labels(), loc="upper center", ncol=3, frameon=False,
           fontsize=7.5, bbox_to_anchor=(0.5, 0.955), title="acción", title_fontsize=7.5)
a_ = ax[2]
a_.step(ep_x, streaks, where="mid", color="#2a78d6", lw=1.6)
a_.axhline(K, color=INK2, lw=0.8, ls="--")
a_.text(1, K + 0.3, f"umbral: {K} episodios estables", fontsize=7, color=INK2, va="bottom")
a_.set_ylim(0, K + 2.5)
a_.set_ylabel("racha")
a_.set_title("(c) Episodios seguidos con el mismo plan sin exploración y |ΔQ| < 0,02")
a_ = ax[3]
free = [(x, d) for x, d, p in zip(ep_x, deliv, pinned) if not p]
a_.scatter([x for x, p in zip(ep_x, pinned) if p], [d for d, p in zip(deliv, pinned) if p], s=9,
           color="#b8b7b1", linewidths=0, label="join fijado a 1 subtarea")
a_.scatter([x for x, _ in free], [d for _, d in free], s=11, color="#2a78d6", linewidths=0,
           label="sin fijar")
ma = [sum(d for _, d in free[max(0, j - WIN + 1):j + 1]) / len(free[max(0, j - WIN + 1):j + 1])
      for j in range(len(free))]
a_.plot([x for x, _ in free], ma, color=INK, lw=1.6, label=f"media móvil sin fijar ({WIN} episodios)")
a_.set_ylim(0, 1.05)
a_.set_ylabel("entrega")
a_.set_xlabel("episodio")
a_.set_title("(d) Curva de aprendizaje: entrega por episodio (throughput / tasa pedida)")
a_.legend(loc="lower left", frameon=False, fontsize=6.5, ncol=2)
for a_ in ax:
    a_.grid(axis="y", color=GRID, lw=0.6)
    a_.spines[["top", "right"]].set_visible(False)
    if STOP <= len(ep_x):
        a_.axvline(STOP, color=INK, lw=0.8, ls=":")
ax[0].annotate(f"criterio cumplido\n(episodio {STOP})", (STOP, ax[0].get_ylim()[1]), xytext=(-4, -2),
               textcoords="offset points", ha="right", va="top", fontsize=7, color=INK)
ax[3].set_xlim(0, len(ep_x) + 9)
Path(OUT).parent.mkdir(parents=True, exist_ok=True)
fig.savefig(OUT, dpi=200, bbox_inches="tight", facecolor="#fcfcfb")
print(f"{len(ep_x)} episodios acreditados ({sum(pinned)} con el join fijado); racha máxima {max(streaks)}; -> {OUT}")
for lo in range(0, len(free), 10):
    seg = [d for _, d in free[lo:lo + 10]]
    print(f"  sin fijar, episodios {free[lo][0]}-{free[min(lo + 9, len(free) - 1)][0]}: media {sum(seg) / len(seg):.3f}")

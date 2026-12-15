#!/usr/bin/env python3
"""SARSA's learning, from the replayed trainings (replay_sarsa_training.py, validated against the
saved tables): how the Q values of the decisive decision evolved, and what each episode delivered.

WHY (2026-11-10, professor's meeting). The state followed is the dominant operator's, decided on a
clean cluster: load=HIGH, every machine with room, no heavy unit placed yet (free=222|heavy=000),
with the disk attribute that operator took most often in its training. The dominant operator is
NOT always the first decision (a saturated source goes first), so its position in each plan is
rebuilt from the epoch's placement trace (placement-epochNNN.txt: load, saturation and stages of
every slice, decided saturated first, then by decreasing load) — checked against the actions: the
rebuilt order matches every decision of the five trainings. Actions: 0 fast, 1 medium, 2 slow.

Writes to results/sessions/plots/tesis/:
  sarsa-q.png         Q(s, a) of that state after every episode, one panel per query
  sarsa-entrega.png   delivered throughput of every training episode, by width
  sarsa-preferencia.png  the action the table prefers after every episode (does it settle?)
  sarsa-q.tex         table: final Q and visits of that state, and the evaluation's choice

Usage: scripts/plot_sarsa_learning.py
"""
import csv
import glob
import json
import re
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt                                  # noqa: E402
from matplotlib.lines import Line2D                              # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import plot_phase1 as p1                                          # noqa: E402
import replay_sarsa_training as rp                                # noqa: E402

QUERIES = ["q3", "q8", "q5", "q6", "q11"]
QLABEL = {"q3": "Q3 (disco)", "q8": "Q8 (disco)", "q5": "Q5 (CPU)", "q6": "Q6 (CPU)", "q11": "Q11 (CPU)"}
RATE = {"q3": 40000, "q5": 4000, "q6": 95000, "q8": 20000, "q11": 95000}
ACTIONS = [("0", "rápida"), ("1", "intermedia"), ("2", "lenta")]
COLOUR = {"0": "#2a78d6", "1": "#1baf7a", "2": "#eda100"}
MIN_VISITS = 3          # the evaluation's rule: an action needs >= 3 visits to be chosen


DOM = {"q3": "q3-state-join", "q5": "hot-items-count", "q6": "q6-winning-bids",
       "q8": "new-users-join", "q11": "q11-sessions"}
TRACE = re.compile(r"slice (\d+) -> (\S+)\s+load=([\d.]+)\s+disco=[\d.]+MB/s(\s+SATURADO)?\s+(.*)")


def dominant_steps(run_dir, query, row):
    """Positions of the dominant operator's decisions in the row's plan, and the machines it got."""
    sl = [TRACE.match(line) for line in open(Path(run_dir) / f"placement-epoch{int(row['epoch']):03d}.txt")]
    order = sorted(range(len(sl)), key=lambda i: (not sl[i].group(4), -float(sl[i].group(3)), i))
    pos = [k for k, i in enumerate(order) if DOM[query] in sl[i].group(5)]
    where = "".join(sorted("RIL"[["fast", "medium", "slow"].index(sl[order[k]].group(2).split("-")[-1])]
                           for k in pos))
    return pos, where


# THE STATE OF THE EVALUATION, WHERE IT DIFFERS FROM TRAINING (2026-11-10). In Q5's training the
# window operator was labelled disk=Y most often, but in the evaluation (block G, V4_Q5 on q5, the
# three runs) the frozen table placed it fast+slow — which the table produces only from disk=N
# (slow first, +0.032, then fast); from disk=Y it would have produced fast+fast. The table shows
# the state that decided the evaluated plan.
EVAL_DISK = {"q5": "disk=N"}


def decisive_state(run_dir, query, rows):
    """free=222|heavy=000 with the disk attribute the dominant operator's first decision took most."""
    if query in EVAL_DISK:
        return f"load=HIGH|{EVAL_DISK[query]}|free=222|heavy=000"
    disk = {}
    for row in rows:
        pos, _ = dominant_steps(run_dir, query, row)
        d = rp.parse_plan(row["plan"])[pos[0]][0].split("|")[1]
        disk[d] = disk.get(d, 0) + 1
    return f"load=HIGH|{max(disk, key=disk.get)}|free=222|heavy=000"


def load(query):
    _table, run = rp.RUNS[query]
    run_dir = ROOT / run / "RL"
    path = sorted(glob.glob(str(run_dir / "agent-episodes-*.csv")))[0]
    rows = list(csv.DictReader(open(path)))
    state = decisive_state(run_dir, query, rows)
    traj = {a: [] for a, _ in ACTIONS}
    visits = {}
    for _k, (_row, q, n, _upd) in enumerate(rp.replay(path), 1):
        for a, _ in ACTIONS:
            traj[a].append(q.get(state, {}).get(a))
        visits = {a: n.get(state, {}).get(a, 0) for a, _ in ACTIONS}
    final = {a: traj[a][-1] for a, _ in ACTIONS}
    # What each credited episode MEASURED: the plan pending for its width (decided earlier).
    measured, pending = [], {}
    for k, row in enumerate(rows, 1):
        w = row["slices"]
        if row["credited"] == "True" and w in pending:
            measured.append((k, pending[w], float(row["rps"]) / RATE[query] * 100))
        pending[w] = dominant_steps(run_dir, query, row)[1]
    return rows, state, traj, final, visits, measured


def figure_q(data, path):
    fig, axes = plt.subplots(1, 5, figsize=(13.0, 3.3), sharey=True)
    for ax, q in zip(axes, QUERIES):
        rows, state, traj, _f, _v, _m = data[q]
        for a, name in ACTIONS:
            xs = [i + 1 for i, v in enumerate(traj[a]) if v is not None]
            ys = [v for v in traj[a] if v is not None]
            if xs:
                ax.step(xs, ys, where="post", color=COLOUR[a], linewidth=2)
        disk = "intensivo en disco" if "disk=Y" in state else "no intensivo en disco"
        ax.set_title(f"{QLABEL[q]}\n{disk}", loc="left", fontsize=10)
        ax.axhline(0, color=p1.GRID, linewidth=0.8, zorder=0)
        ax.set_xlim(0, len(rows) + 1)
        ax.set_xlabel("episodio", fontsize=9)
        ax.grid(axis="y", color=p1.GRID, linewidth=0.6)
        ax.set_axisbelow(True)
        ax.tick_params(labelsize=8, length=0)
    axes[0].set_ylabel("Q(s, a)", fontsize=10)
    handles = [Line2D([], [], color=COLOUR[a], linewidth=2, label=f"máquina {name}") for a, name in ACTIONS]
    fig.legend(handles=handles, loc="lower center", ncol=3, frameon=False, fontsize=9, bbox_to_anchor=(0.5, 0.0))
    fig.tight_layout(rect=(0, 0.1, 1, 1))
    fig.savefig(path, dpi=200)
    plt.close(fig)


def figure_delivery(data, path):
    fig, axes = plt.subplots(1, 5, figsize=(13.0, 3.3), sharey=True)
    for ax, q in zip(axes, QUERIES):
        rows = data[q][0]
        widths = sorted({int(r["slices"]) for r in rows})
        styles = {widths[-1]: ("#2a78d6", "dos subtareas"), widths[0]: ("#9aa0a6", "una subtarea")}
        for w in widths:
            pts = [(i + 1, float(r["rps"]) / RATE[q] * 100) for i, r in enumerate(rows) if int(r["slices"]) == w]
            ax.plot([p[0] for p in pts], [p[1] for p in pts], "o-", color=styles[w][0], markersize=4,
                    linewidth=1, markeredgecolor=p1.SURFACE)
        ax.set_title(QLABEL[q], loc="left", fontsize=10)
        ax.set_xlim(0, len(rows) + 1)
        ax.set_ylim(0, 115)
        ax.set_xlabel("episodio", fontsize=9)
        ax.grid(axis="y", color=p1.GRID, linewidth=0.6)
        ax.set_axisbelow(True)
        ax.tick_params(labelsize=8, length=0)
    axes[0].set_ylabel("throughput entregado (%)", fontsize=10)
    handles = [Line2D([], [], color="#2a78d6", marker="o", markersize=4, label="operador dominante con dos subtareas"),
               Line2D([], [], color="#9aa0a6", marker="o", markersize=4, label="operador dominante fijado en una subtarea")]
    fig.legend(handles=handles, loc="lower center", ncol=2, frameon=False, fontsize=9, bbox_to_anchor=(0.5, 0.0))
    fig.tight_layout(rect=(0, 0.1, 1, 1))
    fig.savefig(path, dpi=200)
    plt.close(fig)


def figure_leader(data, path):
    """Which action the table prefers after every episode (highest Q among those it has a value
    for), one strip per query: what has to settle is the preference, not the values."""
    fig, ax = plt.subplots(figsize=(5.0, 3.6))   # the UDP template's text width is 5 in: printed 1:1
    for row_i, q in enumerate(QUERIES):
        rows, _state, traj, _f, _v, _m = data[q]
        y = len(QUERIES) - 1 - row_i
        leaders = []
        for i in range(len(rows)):
            vals = {a: traj[a][i] for a, _ in ACTIONS if traj[a][i] is not None}
            leaders.append(max(vals, key=vals.get) if vals else None)
        for i, a in enumerate(leaders):
            if a is not None:
                ax.add_patch(plt.Rectangle((i + 0.5, y - 0.35), 1.0, 0.7, facecolor=COLOUR[a],
                                           edgecolor=p1.SURFACE, linewidth=1.0))
        last = max((i for i in range(1, len(leaders)) if leaders[i] != leaders[i - 1]
                    and leaders[i] is not None), default=None)
        if last is not None:
            ax.plot([last + 0.5, last + 0.5], [y - 0.45, y + 0.45], color=p1.INK, linewidth=1.6)
            # A change in the last five episodes is not a settled preference.
            label = (f"estable desde\nep. {last + 1}" if last + 1 <= len(rows) - 5 else
                     "sin\nestabilizar")
            ax.text(len(rows) + 0.8, y, label, va="center", fontsize=9, color=p1.INK2,
                    linespacing=1.05)
    ax.set_yticks(range(len(QUERIES)), [QLABEL[q] for q in reversed(QUERIES)], fontsize=10)
    ax.set_xlim(0.5, 30.5)
    ax.set_ylim(-0.6, len(QUERIES) - 0.4)
    ax.set_xticks([1, 5, 10, 15, 20, 25, 30])
    ax.set_xlabel("Episodio de entrenamiento", fontsize=10)
    ax.tick_params(length=0, labelsize=9.5)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    handles = [plt.Rectangle((0, 0), 1, 1, facecolor=COLOUR[a], label=f"prefiere la {name}")
               for a, name in ACTIONS]
    handles.append(Line2D([], [], color=p1.INK, linewidth=1.6, label="último cambio de preferencia"))
    fig.legend(handles=handles, loc="lower center", ncol=2, frameon=False, fontsize=9.5,
               bbox_to_anchor=(0.5, 0.0), handlelength=1.4, columnspacing=1.2)
    fig.tight_layout(rect=(0, 0.17, 0.83, 1))
    fig.savefig(path, dpi=200)
    plt.close(fig)


def table(data, path):
    def num(v):
        return "---" if v is None else f"{v:+.2f}".replace(".", ",").replace("-", "$-$")
    blocks = [(1, 10), (11, 20), (21, 30)]
    lines = [r"\begin{table}[!htb]", r"  \centering",
             r"  \caption{Aprendizaje de SARSA en el entrenamiento de cada tabla, por bloques de diez "
             r"episodios: throughput entregado medio de los episodios con el operador dominante en dos "
             r"subtareas, y valor Q de ubicar el operador dominante en cada máquina (con todas las máquinas "
             r"libres) al final del bloque. Entre paréntesis, el número de visitas al final del "
             r"entrenamiento; en negrita, la máquina que elige la tabla al evaluar. Disco: si el operador dominante "
             r"aparece como intensivo en disco en ese estado.}",
             r"  \label{tab:sarsa-q}", r"  \small",
             r"  \begin{tabular}{lcl r rrr}", r"    \hline",
             r"    & & & Throughput & \multicolumn{3}{c}{Valor Q al final del bloque} \\",
             r"    Tabla & Disco & Episodios & entregado (\%) & Rápida & Intermedia & Lenta \\", r"    \hline"]
    for q in QUERIES:
        _rows, state, traj, final, visits, measured = data[q]
        ok = [a for a, _ in ACTIONS if visits[a] >= MIN_VISITS and final[a] is not None]
        best = max(ok, key=lambda a: final[a]) if ok else None
        disk = "sí" if "disk=Y" in state else "no"
        for bi, (lo, hi) in enumerate(blocks):
            two = [d for k, w, d in measured if lo <= k <= hi and len(w) == 2]
            thr = f"{sum(two) / len(two):.0f}".replace(".", ",") if two else "---"
            cells = []
            for a, _ in ACTIONS:
                v = num(traj[a][hi - 1])
                if bi == len(blocks) - 1:
                    v = f"{v} ({visits[a]})"
                    if a == best:
                        v = r"\textbf{" + v + "}"
                cells.append(v)
            label = f"{QLABEL[q].split()[0]} & {disk}" if bi == 0 else " & "
            lines.append(f"    {label} & {lo}--{hi} & {thr} & " + " & ".join(cells) + r" \\")
        lines.append(r"    \hline")
    lines += [r"  \end{tabular}", r"\end{table}", ""]
    Path(path).write_text("\n".join(lines))


def main():
    p1.apply_theme(False)
    data = {q: load(q) for q in QUERIES}
    out = ROOT / "results" / "sessions" / "plots" / "tesis"
    out.mkdir(parents=True, exist_ok=True)
    figure_q(data, out / "sarsa-q.png")
    figure_delivery(data, out / "sarsa-entrega.png")
    figure_leader(data, out / "sarsa-preferencia.png")
    table(data, out / "sarsa-q.tex")
    for q in QUERIES:
        print(q, data[q][1], {a: (None if v is None else round(v, 3)) for a, v in data[q][3].items()}, data[q][4])
    print(out)


if __name__ == "__main__":
    main()

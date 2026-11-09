#!/usr/bin/env python3
"""Figures of phase 2 for the thesis: one figure per metric, the three blocks and the five queries.

WHY (2026-11-09). plot_phase2.py draws one query at a time (15 figures); the thesis needs the
comparison across queries in one place, and it needs to show the SPREAD of each strategy, not
only its mean: Flink's balanced tasks scheduling is bimodal (the heavy operator lands well in some
runs and on slow in others), and a mean alone hides that. So every run is a dot and the mean a short
horizontal bar.

Data: report_session.py's own loaders — blocks C and V merged with their extra-arms blocks (GX, VX),
plus the second session (A2, V2, R2: balanced tasks scheduling in C, V and R and Flink + bandit in
R). Flink's default runs of the original block R in which the common autoscaler did not act (the
fork did not publish the slice layout under STOCK, 2026-11-07) are drawn HOLLOW, so they stay
visible and marked.

Writes to results/sessions/plots/tesis/:
  entrega.png   delivered / offered (measured span of each block)
  latencia.png  p50 end-to-end latency (log scale)
  backpressure.png  sources' backpressured time, ms/s

Usage: scripts/plot_thesis.py
"""
import statistics as st
import sys
from pathlib import Path

import matplotlib
import matplotlib.ticker

matplotlib.use("Agg")
import matplotlib.pyplot as plt                                  # noqa: E402
from matplotlib.lines import Line2D                              # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import plot_phase1 as p1                                          # noqa: E402
import report_session as rs                                       # noqa: E402

QUERIES = ["q3", "q8", "q5", "q6", "q11"]          # the two disk-bound queries first, then CPU
QLABEL = {"q3": "Q3\n(disco)", "q8": "Q8\n(disco)", "q5": "Q5\n(CPU)", "q6": "Q6\n(CPU)", "q11": "Q11\n(CPU)"}
ARMS = ["STOCK", "STOCK_TASKS", "V4", "BANDIT", "STOCK_BANDIT", "V4_PRIOR_BANDIT"]
# Reference categorical palette (dataviz skill, references/palette.md), slots in fixed order;
# Flink's default in the neutral gray it has in every other figure.
COLOUR = {"STOCK": p1.GRAY, "V4": "#2a78d6", "BANDIT": "#eb6834", "STOCK_BANDIT": "#1baf7a",
          "V4_PRIOR_BANDIT": "#eda100", "STOCK_TASKS": "#e87ba4"}
BLOCKS = [("A", "Carga constante (C)"), ("V", "Carga variable (V)"), ("R", "Carga variable con reescalado (R)")]
# Flink's default runs of block R with no autoscaling (0 windows) or only at the start (partial).
NO_SCALER = {("q3", 3), ("q3", 4), ("q5", 2), ("q5", 3), ("q5", 5), ("q6", 2), ("q8", 5), ("q11", 1)}
METRICS = [
    ("w", "entrega.png", "Throughput entregado (% de la tasa ofrecida)", lambda v: v * 100, False, (0, 108)),
    ("w_lat", "latencia.png", "Latencia p50 (s, escala logarítmica)", lambda v: v, True, (0.5, 150)),
    ("w_bp", "backpressure.png", "Backpressure en las fuentes (ms/s)", lambda v: v, False, (0, 1050)),
]


def load(q, b):
    sess = ROOT / "results" / "sessions" / q
    span = rs.MEASURED[b]
    first = rs.load_merged(sess, b, span) if b in ("A", "V") else \
        rs.load_campaign(ROOT / (sess / f"block-{b}.done").read_text().strip(), span)
    mark = sess / f"block-{b}2.done"
    second = rs.load_campaign(ROOT / mark.read_text().strip(), span) if mark.exists() else []
    # Never pool an arm across the two sessions: a second-session arm already in the first is skipped.
    have = {r["arm"] for r in first}
    return first + [r for r in second if r["arm"] not in have]


def figure(data, key, fname, ylabel, conv, log, ylim):
    fig, axes = plt.subplots(3, 1, figsize=(7.0, 8.6), sharex=True)
    width = 0.13
    for ax, (b, title) in zip(axes, BLOCKS):
        for qi, q in enumerate(QUERIES):
            runs = data[(q, b)]
            arms = [a for a in ARMS if any(r["arm"] == a for r in runs)]
            for ai, a in enumerate(arms):
                x0 = qi + (ai - (len(arms) - 1) / 2) * width
                rr = [r for r in runs if r["arm"] == a and r.get(key) is not None]
                for j, r in enumerate(sorted(rr, key=lambda r: r["pass"])):
                    dx = (j - (len(rr) - 1) / 2) * width * 0.16      # small spread: equal values stay visible
                    hollow = b == "R" and a == "STOCK" and (q, r["pass"]) in NO_SCALER
                    ax.scatter(x0 + dx, conv(r[key]), s=16, zorder=3,
                               facecolor=p1.SURFACE if hollow else COLOUR[a],
                               edgecolor=COLOUR[a] if hollow else p1.SURFACE, linewidth=1.0)
                if rr:
                    ax.plot([x0 - width * 0.42, x0 + width * 0.42], [conv(st.mean(r[key] for r in rr))] * 2,
                            color=p1.INK, linewidth=1.6, solid_capstyle="round", zorder=4)
        ax.set_title(title, loc="left", fontsize=10.5)
        ax.set_ylim(*ylim)
        if log:
            ax.set_yscale("log")
            ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:g}"))
        ax.grid(axis="y", color=p1.GRID, linewidth=0.6)
        ax.set_axisbelow(True)
        for qi in range(1, len(QUERIES)):
            ax.axvline(qi - 0.5, color=p1.GRID, linewidth=0.6)
    axes[-1].set_xticks(range(len(QUERIES)))
    axes[-1].set_xticklabels([QLABEL[q] for q in QUERIES])
    axes[-1].set_xlim(-0.55, len(QUERIES) - 0.45)
    fig.supylabel(ylabel, fontsize=10, color=p1.INK2)
    handles = [Line2D([], [], marker="o", linestyle="", markersize=6, markerfacecolor=COLOUR[a],
                      markeredgecolor=p1.SURFACE, label=rs.arm_name(a)) for a in ARMS]
    handles += [Line2D([], [], marker="o", linestyle="", markersize=6, markerfacecolor=p1.SURFACE,
                       markeredgecolor=COLOUR["STOCK"], label="Flink, run de R sin autoescalador"),
                Line2D([], [], color=p1.INK, linewidth=1.6, label="promedio")]
    fig.legend(handles=handles, loc="upper center", ncol=3, frameon=False, fontsize=8,
               bbox_to_anchor=(0.5, 1.0))
    fig.tight_layout(rect=(0, 0, 1, 0.92))
    out = ROOT / "results" / "sessions" / "plots" / "tesis"
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / fname, dpi=200)
    plt.close(fig)
    print(out / fname)


def main():
    p1.apply_theme(False)
    data = {(q, b): load(q, b) for q in QUERIES for b, _ in BLOCKS}
    for key, fname, ylabel, conv, log, ylim in METRICS:
        figure(data, key, fname, ylabel, conv, log, ylim)


if __name__ == "__main__":
    main()

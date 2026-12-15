#!/usr/bin/env python3
"""Parallelism of the scaled (heavy) operator over time in block R, per query and arm.

WHY (2026-11-11). With Flink placing every rescale (R3), how often and when each arm rescales
matters: each rescale is one more chance for Flink to put the heavy operator on slow. The monitor's
CSV records, at every window, where the heavy operator's subtasks RUN ("q6-winning-b mediumx2+slowx1"),
so their sum is the parallelism actually running — not the one decided: a rescale takes ~2.5 min
to apply (project_rescale_does_not_replan), which the decision time would hide.

Between windows the last observed value is held; before the first window the job runs at its
starting parallelism (2). Windows with no heavy operator detected hold the previous value.

Block R arms: Flink, SARSA and SARSA + bandit from R4 (running subtasks keep their machine); balanced tasks
and Flink + bandit from R2 — never pooled across campaigns.

Usage: scripts/plot_parallelism.py [--queries "q3 q8 q5 q6 q11"]
Writes results/sessions/plots/tesis/res-paralelismo.png (and -oscuro.png).
"""
import argparse
import csv
import glob
import re
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt                                    # noqa: E402
import numpy as np                                                 # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import plot_phase2 as p2                                           # noqa: E402

ARMS = [("STOCK", "R3", "Flink"), ("STOCK_TASKS", "R2", "Balanceo de tareas"),
        ("STOCK_BANDIT", "R2", "Flink + bandit"), ("V4", "SR", "SARSA"),
        ("BANDIT", "SRB", "SARSA + bandit")]
# SARSA(lambda) (2026-11-26): the SARSA arms come from blocks SR/SRB, whose arms are renamed.
RENAME = {"V4_ALT": "V4", "BANDIT_ALT": "BANDIT"}
START_K = 2
QNAME = {"q3": "Q3", "q5": "Q5", "q6": "Q6", "q8": "Q8", "q11": "Q11"}


def heavy_k(placed, heavy):
    """Subtasks of the heavy operator in the monitor's placement column, or None."""
    for part in placed.split(";"):
        part = part.strip()
        if heavy and part.startswith(heavy[:12]):
            return sum(int(n) for n in re.findall(r"x(\d+)", part))
    return None


PERIOD = 1200.0
PHASE = np.arange(0, PERIOD, 10.0)


def phase_times(led):
    """Elapsed times inside the measured period (the run's last PERIOD s), one per PHASE value,
    PHASE measured from the sinusoid's minimum.

    WHY (2026-11-11): each run starts at a different phase of the sine (one at 41000 falling,
    another at 32000 rising), so averaging by minute of the run cancels the load and mixes what
    the autoscaler saw. The minimum is fitted (least squares, known period) on the offered rate."""
    t = np.array([float(r["elapsed_s"]) for r in led])
    v = np.array([float(r["offered_rate"]) for r in led])
    w = 2 * np.pi * t / PERIOD
    a = np.column_stack([np.ones_like(t), np.sin(w), np.cos(w)])
    _, b, c = np.linalg.lstsq(a, v, rcond=None)[0]
    # v = a + R sin(w + phi), phi = atan2(c, b): the minimum is at w + phi = 3 pi / 2
    t_min = ((1.5 * np.pi - np.arctan2(c, b)) % (2 * np.pi)) * PERIOD / (2 * np.pi)
    start = t[-1] - PERIOD
    return start + (t_min + PHASE - start) % PERIOD, t, v


def run_series(d):
    """(parallelism, offered rate) of one run on PHASE."""
    led = list(csv.DictReader(open(Path(d) / "ledger.csv")))
    times, t, v = phase_times(led)
    rows = [r for f in glob.glob(f"{d}/monitor2-*.csv") for r in csv.DictReader(open(f))]
    pts = sorted((float(r["elapsed_s"]), k) for r in rows
                 if (k := heavy_k(r.get("arm", ""), r.get("heavy", ""))))
    ks = []
    for x in times:
        k = START_K
        for te, kk in pts:
            if te > x:
                break
            k = kk
        ks.append(k)
    return np.array(ks, float), np.interp(times, t, v)


def campaign_runs(q, block):
    mark = ROOT / "results" / "sessions" / q / f"block-{block}.done"
    if mark.exists():
        camp = ROOT / mark.read_text().strip()
    elif block == "R3" and (mark.parent / "block-R3.log").exists():
        # Block still running: the newest R3 campaign of this query (STOCK V4 BANDIT).
        cands = [c for c in sorted((ROOT / "results" / "monitor-campaign").glob("2026111*"))
                 if (c / "config.txt").exists() and f"QUERY={q} " in (c / "config.txt").read_text()
                 and "ARMS=STOCK V4 BANDIT " in (c / "config.txt").read_text()]
        if not cands:
            return []
        camp = cands[-1]
    else:
        return []
    out = []
    for line in open(camp / "runs.txt"):
        p, arm, d = line.split()
        if (Path(d) / "ledger.csv").exists() and glob.glob(f"{d}/monitor2-*.csv"):
            out.append((RENAME.get(arm, arm), d))
    return out


def plot(queries, dark):
    plt.rcParams.update(p2.p1.rc(dark) if hasattr(p2.p1, "rc") else {})
    ink = "#e6e6e6" if dark else "#222222"
    muted = "#9a9a9a" if dark else "#666666"
    bg = "#1b1b1b" if dark else "white"
    fig, axes = plt.subplots(2, len(queries), figsize=(3.3 * len(queries), 4.6), sharex=True,
                             gridspec_kw={"height_ratios": [1, 2.6]}, squeeze=False, facecolor=bg)
    handles = {}
    for j, q in enumerate(queries):
        runs = {b: campaign_runs(q, b) for b in ("R2", "R3", "SR", "SRB")}
        top, ax = axes[0][j], axes[1][j]
        for a in (top, ax):
            a.set_facecolor(bg)
            for s in ("top", "right"):
                a.spines[s].set_visible(False)
            for s in ("left", "bottom"):
                a.spines[s].set_color(muted)
            a.tick_params(colors=muted, labelsize=8)
            a.grid(axis="y", color=muted, alpha=0.2, lw=0.6)
        offs = [run_series(d)[1] for arm, d in runs["R3"] + runs["R2"]]
        if offs:
            top.plot(PHASE / 60, np.mean(offs, axis=0) / 1000, color=muted, lw=1.5)
        top.set_title(QNAME[q], loc="left", color=ink, fontsize=11)
        top.set_ylim(bottom=0)
        if j == 0:
            top.set_ylabel("Tasa ofrecida\n(miles ev/s)", color=ink, fontsize=8)
            ax.set_ylabel("Paralelismo medio\ndel operador pesado", color=ink, fontsize=9)
        for arm, block, label in ARMS:
            series = [run_series(d)[0] for a, d in runs[block] if a == arm]
            if not series:
                continue
            h, = ax.step(PHASE / 60, np.mean(series, axis=0), where="post", lw=2,
                         color=p2.colour(arm, dark), label=f"{label}")
            handles[label] = h
        n = {label: sum(1 for a, d in runs[b] if a == arm) for arm, b, label in ARMS}
        if min(v for v in n.values() if v) < 5:
            ax.text(0.98, 0.04, "parcial: " + ", ".join(f"n={v}" for v in sorted(set(n.values())) if v),
                    transform=ax.transAxes, ha="right", fontsize=7, color=muted)
        ax.set_ylim(0.8, 3.2)
        ax.set_yticks([1, 2, 3])
        ax.set_xlabel("Minuto del período medido\n(desde la carga mínima)", color=ink, fontsize=9)
        ax.set_xlim(0, 20)
        ax.set_xticks([0, 5, 10, 15, 20])
    fig.legend([handles[l] for _, _, l in ARMS if l in handles], [l for _, _, l in ARMS if l in handles],
               loc="lower center", ncol=5, frameon=False, fontsize=9, labelcolor=ink,
               bbox_to_anchor=(0.5, -0.01))
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    out = ROOT / "results" / "sessions" / "plots" / "tesis"
    out.mkdir(parents=True, exist_ok=True)
    f = out / ("res-paralelismo-oscuro.png" if dark else "res-paralelismo.png")
    fig.savefig(f, dpi=200, facecolor=bg, bbox_inches="tight")
    print(f)


THESIS_NAME = {"STOCK": "Flink por defecto", "STOCK_TASKS": "Balanceo de tareas de Flink",
               "STOCK_BANDIT": "Flink con bandit", "V4": "SARSA", "BANDIT": "SARSA con bandit"}
LOW = lambda ph: (ph < 2.5) | (ph >= 17.5)        # noqa: E731  minutes of the period near the minimum
HIGH = lambda ph: (ph >= 7.5) & (ph < 12.5)       # noqa: E731  ... near the maximum


def style(ax, muted):
    for s_ in ("top", "right"):
        ax.spines[s_].set_visible(False)
    for s_ in ("left", "bottom"):
        ax.spines[s_].set_color(muted)
    ax.tick_params(colors=muted, labelsize=7.5)
    ax.grid(axis="y", color=muted, alpha=0.2, lw=0.6)


def plot_annex(queries):
    """The detailed figure for the annex: one query per cell (rate above, parallelism below), in a
    two-column grid drawn at the template's text width (5 in) so each panel stays legible."""
    import matplotlib.gridspec as gs
    ink, muted = "#222222", "#666666"
    fig = plt.figure(figsize=(5.0, 7.6))
    outer = gs.GridSpec(3, 2, figure=fig, hspace=0.55, wspace=0.32)
    handles = {}
    for j, q in enumerate(queries):
        inner = outer[j // 2, j % 2].subgridspec(2, 1, height_ratios=[1, 2.4], hspace=0.08)
        top, ax = fig.add_subplot(inner[0]), fig.add_subplot(inner[1])
        runs = {b: campaign_runs(q, b) for b in ("R2", "R3", "SR", "SRB")}
        for a in (top, ax):
            style(a, muted)
        offs = [run_series(d)[1] for arm, d in runs["R3"] + runs["R2"]]
        if offs:
            top.plot(PHASE / 60, np.mean(offs, axis=0) / 1000, color=muted, lw=1.2)
        top.set_title(QNAME[q], loc="left", color=ink, fontsize=9)
        top.set_ylim(bottom=0)
        top.set_xticks([])
        top.set_xlim(0, 20)
        top.set_ylabel("miles ev/s", color=muted, fontsize=7)
        for arm, block, _label in ARMS:
            series = [run_series(d)[0] for a, d in runs[block] if a == arm]
            if series:
                h, = ax.step(PHASE / 60, np.mean(series, axis=0), where="post", lw=1.4,
                             color=p2.colour(arm, False))
                handles[THESIS_NAME[arm]] = h
        ax.set_ylim(0.8, 3.2)
        ax.set_yticks([1, 2, 3])
        ax.set_xlim(0, 20)
        ax.set_xticks([0, 5, 10, 15, 20])
        ax.set_ylabel("subtareas", color=muted, fontsize=7)
        ax.set_xlabel("minuto desde la carga mínima", color=muted, fontsize=7)
    lax = fig.add_subplot(outer[2, 1])
    lax.axis("off")
    names = [THESIS_NAME[a] for a, _, _ in ARMS if THESIS_NAME[a] in handles]
    lax.legend([handles[n] for n in names], names, loc="center", frameon=False, fontsize=8,
               labelcolor=ink)
    out = ROOT / "results" / "sessions" / "plots" / "tesis"
    out.mkdir(parents=True, exist_ok=True)
    f = out / "anx-paralelismo.png"
    fig.savefig(f, dpi=200, facecolor="white", bbox_inches="tight")
    plt.close(fig)
    print(f)


def plot_summary(queries):
    """The figure for the results chapter: per strategy, the mean parallelism over the minutes near
    the load's minimum and near its maximum, averaged over the queries (one dumbbell per strategy)."""
    ink, muted = "#222222", "#666666"
    ph = PHASE / 60
    rows = []
    for arm, block, _label in ARMS:
        lo, hi = [], []
        for q in queries:
            series = [run_series(d)[0] for a, d in campaign_runs(q, block) if a == arm]
            if series:
                m = np.mean(series, axis=0)
                lo.append(m[LOW(ph)].mean())
                hi.append(m[HIGH(ph)].mean())
        rows.append((THESIS_NAME[arm], arm, float(np.mean(lo)), float(np.mean(hi))))
    fig, ax = plt.subplots(figsize=(5.0, 2.5))
    for i, (name, arm, lo, hi) in enumerate(rows):
        y = len(rows) - 1 - i
        ax.plot([hi, lo], [y, y], color=muted, lw=1.2, zorder=1)
        ax.scatter([lo], [y], s=42, facecolor="white", edgecolor=p2.colour(arm, False), lw=1.6, zorder=3)
        ax.scatter([hi], [y], s=42, color=p2.colour(arm, False), zorder=3)
        print(f"{name}: mínima {lo:.2f}  máxima {hi:.2f}")
    ax.set_yticks(range(len(rows)), [r[0] for r in reversed(rows)], fontsize=8.5)
    ax.set_xlim(1.4, 3.0)
    ax.set_xlabel("Paralelismo medio del operador escalado (subtareas)", fontsize=8.5, color=ink)
    style(ax, muted)
    ax.grid(axis="x", color=muted, alpha=0.2, lw=0.6)
    ax.grid(axis="y", visible=False)
    ax.tick_params(length=0)
    from matplotlib.lines import Line2D as L2
    ax.legend([L2([], [], marker="o", ls="", markerfacecolor="white", markeredgecolor=muted, markersize=6),
               L2([], [], marker="o", ls="", color=muted, markersize=6)],
              ["minutos de carga mínima", "minutos de carga máxima"], loc="upper center",
              bbox_to_anchor=(0.5, 1.22), ncol=2, frameon=False, fontsize=8)
    fig.tight_layout()
    out = ROOT / "results" / "sessions" / "plots" / "tesis"
    f = out / "res-paralelismo.png"
    fig.savefig(f, dpi=200, facecolor="white", bbox_inches="tight")
    plt.close(fig)
    print(f)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--queries", default="q3 q8 q5 q6 q11")
    args = ap.parse_args()
    qs = [q for q in args.queries.split()
          if (ROOT / "results" / "sessions" / q / "block-R3.done").exists()
          or (ROOT / "results" / "sessions" / q / "block-R3.log").exists()]
    plot_annex(qs)       # detailed, one query per panel (annex)
    plot_summary(qs)     # results chapter: minimum vs maximum load per strategy


if __name__ == "__main__":
    sys.exit(main())

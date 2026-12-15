#!/usr/bin/env python3
"""Plots of phase 2 for one query: blocks C (constant), V (sine) and R (sine + rescaling).

Same data as report_session.py — V merged with VX, delivery on the sources' clock, the measured span
of each block (last 10 min for C, one whole sine period for V and R) — and the names shown to
readers: block A is "C", STOCK is "Flink", STOCK_BANDIT is "Flink + BANDIT".

Writes PNGs to results/sessions/plots/<query>/ (or <query>-oscuro/ with --dark):
  bloque-C.png, bloque-V.png, bloque-R.png   every run and its mean, one panel per metric
  resumen.png                                mean delivery per arm across the three blocks

With --slides (to <query>-diapo[-oscuro]/) each block is split in two figures with larger type, so
each fits a slide on its own: bloque-X-principal.png (delivery, p50, backpressure — the metrics of
the hypothesis) and bloque-X-detalle.png (peak delivery, delivery per subtask, p99).

Usage:
  scripts/plot_phase2.py q8
  scripts/plot_phase2.py q8 --dark
  scripts/plot_phase2.py q8 --slides --dark
"""
import argparse
import statistics as st
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt                                  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import plot_phase1 as p1                                          # noqa: E402
import report_session as rs                                       # noqa: E402

# Fixed arm order and colour (reference categorical palette, slots in order; Flink in neutral gray).
ARMS = ["STOCK", "STOCK_TASKS", "V4", "BANDIT", "STOCK_BANDIT", "V4_PRIOR_BANDIT"]
LIGHT = {"V4": "#2a78d6", "BANDIT": "#eb6834", "STOCK_BANDIT": "#1baf7a", "V4_PRIOR_BANDIT": "#eda100",
         "STOCK_TASKS": "#e87ba4"}     # same as plot_thesis.py
DARK = {"V4": "#3987e5", "BANDIT": "#d95926", "STOCK_BANDIT": "#199e70", "V4_PRIOR_BANDIT": "#c98500",
        "STOCK_TASKS": "#9d74dc"}
BLOCKS = [("A", "constante", 600.0), ("V", "carga variable (sinusoide)", 1200.0),
          ("R", "carga variable con reescalado", 1200.0)]


def colour(arm, dark):
    if arm == "STOCK":
        return p1.GRAY
    return (DARK if dark else LIGHT)[arm]


def load(q, block, span):
    sess = ROOT / "results" / "sessions" / q
    if not (sess / f"block-{block}.done").exists():
        return []
    first = rs.load_merged(sess, block, span) if block in ("A", "V") else \
        rs.load_campaign(ROOT / (sess / f"block-{block}.done").read_text().strip(), span)
    if block == "R":
        # Block R as the thesis reports it (report_session.R_SOURCES): Flink from R3, SARSA and
        # SARSA + bandit from R4; the original R's arms (and V4_PRIOR_BANDIT) are not shown.
        redone = rs.load_r(sess, span)
        if redone is not None:
            first = redone
    # Second session (A2/V2/R2, 2026-11-07): balanced tasks scheduling, and Flink + bandit in R.
    # Never pool an arm across the two sessions: an arm already in the first one is skipped.
    mark = sess / f"block-{block}2.done"
    second = rs.load_campaign(ROOT / mark.read_text().strip(), span) if mark.exists() else []
    have = {r["arm"] for r in first}
    return first + [r for r in second if r["arm"] not in have]


def panels(block):
    out = [("w", "Throughput entregado", "% de la tasa ofrecida", 100.0)]
    if block in ("V", "R"):
        out.append(("w_peak", "Throughput en carga máxima", "% de la tasa ofrecida", 100.0))
    if block == "R":
        out.append(("eff", "Throughput por subtarea", "% de la tasa ofrecida / paralelismo", 100.0))
    out += [("w_lat", "Latencia extremo a extremo p50", "segundos", 1.0),
            ("w_p99", "Latencia extremo a extremo p99", "segundos", 1.0),
            ("w_bp", "Backpressure en las sources", "ms bloqueados por segundo", 1.0)]
    return out


MAIN = ("w", "w_lat", "w_bp")     # the metrics of the hypothesis: one slide per block


# The thesis's strategy names (the same as plot_thesis.py and the chapters' tables), not the session
# reports' shorthand ("Flink + bandit"), so the annex figures read like the text around them.
THESIS_NAME = {"STOCK": "Flink por defecto", "STOCK_TASKS": "Balanceo de tareas de Flink",
               "V4": "SARSA", "BANDIT": "SARSA con bandit", "STOCK_BANDIT": "Flink con bandit"}


def arm_label(a):
    return THESIS_NAME.get(a, rs.arm_name(a))


def block_plot(q, block, title, span, runs, dark, path, keys=None, big=False):
    arms = [a for a in ARMS if any(r["arm"] == a for r in runs)]
    ps = [p for p in panels(block) if keys is None or p[0] in keys]
    if not ps:
        return
    # More than four metrics go on two rows, so the figure keeps a slide's proportions.
    # Thesis page (2026-11-09): four panels in one row came out too small on the page, so they
    # go 2x2; slides keep one row when they fit.
    one_row = len(ps) <= (4 if big else 3)
    cols = len(ps) if one_row else (len(ps) + 1) // 2
    rows = 1 if one_row else 2
    # Slides: at most three panels, drawn wider and taller so the type survives being projected.
    w, h = (4.6, 5.0) if big else (3.4, 3.9)
    fig, axes = plt.subplots(rows, cols, figsize=(w * cols, h * rows + 0.6), squeeze=False)
    axes = list(axes.flat)
    for ax in axes[len(ps):]:
        ax.set_visible(False)
    fs = 1.35 if big else 1.0
    for ax, (key, name, unit, scale) in zip(axes, ps):
        for i, a in enumerate(arms):
            vs = [r[key] * scale for r in runs if r["arm"] == a and r.get(key) is not None]
            if not vs:
                continue
            c = colour(a, dark)
            ax.hlines(st.mean(vs), i - 0.32, i + 0.32, color=c, linewidth=2.5)
            jit = [i + (k - (len(vs) - 1) / 2) * 0.12 for k in range(len(vs))]
            ax.scatter(jit, vs, s=28 * fs * fs, color=c, edgecolor=p1.SURFACE, linewidth=1.1, zorder=3)
        ax.set_title(name, loc="left", fontsize=11 * fs)
        ax.set_ylabel(unit, fontsize=10 * fs)
        ax.tick_params(axis="y", labelsize=9 * fs)
        ax.set_ylim(0, 110 if scale == 100.0 else None)
        if key == "w_bp":
            ax.set_ylim(0, 1000)
        ax.set_xticks([])          # arms are named in the shared legend below (six names overlap)
        ax.set_xlim(-0.6, len(arms) - 0.4)
        ax.yaxis.grid(True, color=p1.GRID, linewidth=0.8)
        ax.set_axisbelow(True)
        ax.tick_params(length=0)
    disp = rs.DISPLAY.get(block, block)
    fig.suptitle(f"{q.upper()} — Bloque {disp}: {title}", x=0.01, ha="left", fontweight="bold",
                 fontsize=12 * fs, color=p1.TITLE)
    meas = "últimos 10 min" if span == 600.0 else "un periodo completo de la sinusoide (20 min)"
    fig.text(0.01, 1 - (0.2 if big else 0.19) / rows, f"{meas} · punto = una ejecución · raya = media\n"
             f"throughput entregado = eventos que emiten las sources / eventos que genera la carga (tasa ofrecida)\n"
             f"throughput: más alto es mejor; latencias y backpressure: más bajo es mejor", fontsize=9 * fs,
             color=p1.INK2)
    from matplotlib.lines import Line2D
    ncol = 3
    legend_rows = -(-len(arms) // ncol)
    handles = [Line2D([], [], marker="o", linestyle="", markersize=7 * fs, markerfacecolor=colour(a, dark),
                      markeredgecolor=p1.SURFACE, label=arm_label(a)) for a in arms]
    fig.legend(handles=handles, loc="lower center", ncol=ncol, frameon=False,
               fontsize=9 * fs, bbox_to_anchor=(0.5, 0.0))
    bottom = (0.10 if big else 0.06) * legend_rows / rows
    fig.tight_layout(rect=(0, bottom, 1, 1 - (0.215 if big else 0.2) / rows))
    fig.savefig(path, dpi=200)
    plt.close(fig)


def summary_plot(q, data, dark, path):
    fig, ax = plt.subplots(figsize=(7.4, 4.4))
    xs = list(range(len(BLOCKS)))
    labels = []                                  # (y, text, colour) at the last block, placed below
    for a in ARMS:
        pts = []
        for x, (block, _t, _s) in zip(xs, BLOCKS):
            vs = [r["w"] * 100 for r in data.get(block, []) if r["arm"] == a and r["w"] is not None]
            if vs:
                pts.append((x, st.mean(vs), min(vs), max(vs)))
        if not pts:
            continue
        c = colour(a, dark)
        ax.plot([p[0] for p in pts], [p[1] for p in pts], color=c, linewidth=2, marker="o", label=arm_label(a),
                markersize=8, markeredgecolor=p1.SURFACE, markeredgewidth=1.5, zorder=3)
        for x, m, lo, hi in pts:
            ax.vlines(x, lo, hi, color=c, linewidth=1, alpha=0.5)
        labels.append((pts[-1][0], pts[-1][1], rs.arm_name(a)))
    # Direct labels at each line's end, nudged apart so that close means (V4 and BANDIT on R) don't
    # overprint; a label sits at its line's end unless that collides.
    for x in sorted({l[0] for l in labels}):
        here = sorted([l for l in labels if l[0] == x], key=lambda l: -l[1])
        placed = []
        for _x, y, text in here:
            yy = y if not placed or placed[-1] - y >= 4.5 else placed[-1] - 4.5
            placed.append(yy)
            ax.text(x + 0.08, yy, text, va="center", fontsize=9, color=p1.INK)
    # A legend as well as the direct labels: the labels are nudged apart where means are close, and
    # the legend keeps every line identifiable whatever the nudge.
    leg = ax.legend(loc="lower left", fontsize=8.5, frameon=False, ncol=2)
    for t in leg.get_texts():
        t.set_color(p1.INK)
    ax.set_xticks(xs, [f"Bloque {rs.DISPLAY.get(b, b)}\n{t}" for b, t, _s in BLOCKS], fontsize=9)
    ax.set_xlim(-0.3, len(BLOCKS) - 0.3)
    ax.set_ylim(0, 105)
    ax.set_ylabel("throughput entregado (% de la tasa ofrecida)")
    ax.yaxis.grid(True, color=p1.GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(length=0)
    ax.set_title(f"{q.upper()} — throughput entregado medio por estrategia y bloque", loc="left", pad=22)
    ax.text(0, 1.02, "punto = media de 5 ejecuciones · línea vertical = rango entre ejecuciones",
            transform=ax.transAxes, fontsize=9, color=p1.INK2)
    fig.tight_layout()
    fig.savefig(path, dpi=200)
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("query")
    ap.add_argument("--dark", action="store_true", help="black background for the slides")
    ap.add_argument("--slides", action="store_true",
                    help="two larger figures per block (main metrics / detail) -> <query>-diapo/")
    args = ap.parse_args()
    p1.apply_theme(args.dark)
    out = ROOT / "results" / "sessions" / "plots" / (
        args.query + ("-diapo" if args.slides else "") + ("-oscuro" if args.dark else ""))
    out.mkdir(parents=True, exist_ok=True)
    data = {}
    for block, title, span in BLOCKS:
        runs = load(args.query, block, span)
        if not runs:
            continue
        data[block] = runs
        disp = rs.DISPLAY.get(block, block)
        if args.slides:
            rest = [k for k, *_ in panels(block) if k not in MAIN]
            # A detail figure of one panel (block C has only p99 left) is too narrow for its
            # subtitle: that panel joins the main figure instead.
            main = list(MAIN) + (rest if len(rest) < 2 else [])
            block_plot(args.query, block, title, span, runs, args.dark, out / f"bloque-{disp}-principal.png",
                       keys=main, big=True)
            (out / f"bloque-{disp}-detalle.png").unlink(missing_ok=True)
            if len(rest) >= 2:
                block_plot(args.query, block, title, span, runs, args.dark, out / f"bloque-{disp}-detalle.png",
                           keys=rest, big=True)
        else:
            block_plot(args.query, block, title, span, runs, args.dark, out / f"bloque-{disp}.png")
    summary_plot(args.query, data, args.dark, out / "resumen.png")
    for f in sorted(out.glob("*.png")):
        print(f)


if __name__ == "__main__":
    main()

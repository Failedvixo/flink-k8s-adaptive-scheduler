#!/usr/bin/env python3
"""Plots of phase 1 (the G blocks): which v4 table transfers to which query.

Same data and rules as select_v4.py — G + GX per query, runs with a replaced table or a delayed
initial plan dropped (report_session.load_g), delivery on the sources' clock, last 10 min — so the
figures show exactly what the selection saw.

Writes PNGs to results/sessions/plots/fase1/:
  entrega.png     mean delivery, table x query (heatmap)
  latencia.png    mean p50 latency, table x query (heatmap)
  runs.png        every run, one panel per query (the spread behind each mean)
  seleccion.png   position per query and worst case — the minimax rule
  <q>-metricas.png  per query: throughput, p50, p99 and backpressure, every run

Usage: scripts/plot_phase1.py
"""
import statistics as st
import sys
from pathlib import Path

import matplotlib
import matplotlib.patches
import matplotlib.ticker

matplotlib.use("Agg")
import matplotlib.pyplot as plt                                  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap            # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import report_session as rs                                       # noqa: E402

QUERIES = ["q3", "q5", "q6", "q8", "q11"]
QLABEL = {"q3": "Q3\n(disco)", "q5": "Q5\n(CPU)", "q6": "Q6\n(CPU)", "q8": "Q8\n(disco)",
          "q11": "Q11\n(CPU)"}
METRICS = (("w", True), ("w_lat", False), ("w_bp", False))      # select_v4's rule

# Reference palette (dataviz skill): one-hue blue ramp for magnitude, neutral ink for text.
RAMP = ["#cde2fb", "#9ec5f4", "#6da7ec", "#3987e5", "#256abf", "#184f95", "#0d366b"]
BLUE = "#2a78d6"
ACCENT = "#eb6834"      # categorical slot 2 (orange): marks the diagonal, a non-data highlight
GRAY = "#a3a29c"
INK, INK2, GRID, SURFACE = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
SEQ = LinearSegmentedColormap.from_list("seq", RAMP)

TITLE = INK


def apply_theme(dark):
    """Light (thesis) or dark (the slides' black template, titles in its cyan). On the dark surface
    the magnitude ramp runs dark -> light, so more is still more contrast against the background."""
    global INK, INK2, GRID, SURFACE, SEQ, TITLE, BLUE, GRAY
    if dark:
        INK, INK2, GRID, SURFACE = "#f0efec", "#c3c2b7", "#3a3a37", "#000000"
        TITLE, BLUE, GRAY = "#c6fbff", "#3987e5", "#8a8984"
        SEQ = LinearSegmentedColormap.from_list("seq", list(reversed(RAMP)))
    plt.rcParams.update({
        "figure.facecolor": SURFACE, "axes.facecolor": SURFACE, "savefig.facecolor": SURFACE,
        "axes.edgecolor": GRID, "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
        "text.color": INK, "font.size": 10, "axes.titlesize": 12, "axes.titleweight": "bold",
        "axes.titlecolor": TITLE, "axes.spines.top": False, "axes.spines.right": False,
    })


def load():
    data = {q: rs.load_g(ROOT / "results" / "sessions" / q, 600.0) for q in QUERIES}
    arms = sorted({r["arm"] for runs in data.values() for r in runs})
    return data, arms


def mean_of(runs, arm, key):
    v = [r[key] for r in runs if r["arm"] == arm and r[key] is not None]
    return st.mean(v) if v else None


def positions(data, arms):
    """arm -> {query: mean rank over the 3 metrics}, as select_v4.py computes it."""
    pos = {a: {} for a in arms}
    for q, runs in data.items():
        ranks = {a: [] for a in arms}
        for key, higher in METRICS:
            m = {a: mean_of(runs, a, key) for a in arms}
            m = {a: v for a, v in m.items() if v is not None}
            for i, a in enumerate(sorted(m, key=lambda a: -m[a] if higher else m[a]), 1):
                ranks[a].append(i)
        for a in arms:
            if ranks[a]:
                pos[a][q] = st.mean(ranks[a])
    return pos


def label(arm):
    return "SARSA\nsin entrenar" if arm == "V4_PRIOR" else f"SARSA ({arm[3:]})"


def heatmap(data, order, key, scale, fmt, title, subtitle, cbar, path, reverse=False):
    vals = [[mean_of(data[q], a, key) for q in QUERIES] for a in order]
    flat = [v * scale for row in vals for v in row if v is not None]
    lo, hi = min(flat), max(flat)
    fig, ax = plt.subplots(figsize=(7.6, 4.6))
    grid = [[(v * scale if v is not None else float("nan")) for v in row] for row in vals]
    cmap = SEQ.reversed() if reverse else SEQ
    im = ax.imshow(grid, cmap=cmap, vmin=lo, vmax=hi, aspect="auto")
    for i, row in enumerate(grid):
        for j, v in enumerate(row):
            if v != v:
                continue
            norm = (v - lo) / (hi - lo) if hi > lo else 0.0
            r, g, b_, _ = cmap(norm)
            light_cell = 0.2126 * r + 0.7152 * g + 0.0722 * b_ > 0.5
            ax.text(j, i, fmt(v), ha="center", va="center", fontsize=10,
                    color="#0b0b0b" if light_cell else "white")
    ax.set_xticks(range(len(QUERIES)), [QLABEL[q] for q in QUERIES])
    ax.set_yticks(range(len(order)), [label(a) for a in order])
    ax.tick_params(length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_xticks([x - 0.5 for x in range(1, len(QUERIES))], minor=True)
    ax.set_yticks([y - 0.5 for y in range(1, len(order))], minor=True)
    ax.grid(which="minor", color=SURFACE, linewidth=2)
    # The diagonal: each table on the query it was trained on (rows and columns share the order).
    for i, a in enumerate(order):
        if a.startswith("V4_Q") and a[3:].lower() in QUERIES:
            j = QUERIES.index(a[3:].lower())
            ax.add_patch(matplotlib.patches.Rectangle((j - 0.43, i - 0.41), 0.86, 0.82, fill=False,
                                                      edgecolor=ACCENT, linewidth=2.4, zorder=5))
    ax.tick_params(which="minor", length=0)
    cb = fig.colorbar(im, ax=ax, fraction=0.035, pad=0.02)
    cb.outline.set_visible(False)
    cb.set_label(cbar, color=INK2)
    ax.set_title(title, loc="left", pad=20 + 14 * subtitle.count("\n"))
    ax.text(0, 1.02, subtitle, transform=ax.transAxes, fontsize=9, color=INK2, va="bottom",
            linespacing=1.4)
    ax.set_xlabel("query donde se evalúa")
    ax.set_ylabel("tabla SARSA (query donde se entrenó)")
    fig.tight_layout()
    fig.savefig(path, dpi=200)
    plt.close(fig)


def runs_plot(data, order, selected, path):
    fig, axes = plt.subplots(1, len(QUERIES), figsize=(13, 4.4), sharey=True)
    for ax, q in zip(axes, QUERIES):
        for i, a in enumerate(order):
            ws = [r["w"] * 100 for r in data[q] if r["arm"] == a and r["w"] is not None]
            if not ws:
                continue
            c = BLUE if a == selected else GRAY
            ax.hlines(st.mean(ws), i - 0.32, i + 0.32, color=c, linewidth=2.5)
            jit = [i + (k - (len(ws) - 1) / 2) * 0.14 for k in range(len(ws))]
            ax.scatter(jit, ws, s=34, color=c, edgecolor=SURFACE, linewidth=1.2, zorder=3)
        ax.set_title(QLABEL[q].replace("\n", " "), fontsize=11)
        ax.set_xticks(range(len(order)), [a[3:] if a != "V4_PRIOR" else "sin\nentrenar" for a in order],
                      rotation=0, fontsize=8.5)
        ax.set_ylim(0, 108)
        ax.yaxis.grid(True, color=GRID, linewidth=0.8)
        ax.set_axisbelow(True)
        ax.tick_params(length=0)
    axes[0].set_ylabel("throughput entregado (% de la tasa ofrecida)")
    fig.suptitle("Cada ejecución del bloque G, por query", x=0.01, ha="left", fontweight="bold",
                 fontsize=12, color=TITLE)
    fig.text(0.01, 0.905, f"punto = una ejecución · raya = media · azul = tabla seleccionada "
             f"({selected[3:]}); eje x = tabla SARSA evaluada (query donde se entrenó) · últimos 10 min",
             fontsize=9, color=INK2)
    fig.tight_layout(rect=(0, 0, 1, 0.9))
    fig.savefig(path, dpi=200)
    plt.close(fig)


def selection_plot(pos, order, selected, path):
    fig, ax = plt.subplots(figsize=(8, 4.4))
    rows = list(reversed(order))
    for y, a in enumerate(rows):
        ps = [pos[a][q] for q in QUERIES if q in pos[a]]
        c = BLUE if a == selected else GRAY
        ax.hlines(y, min(ps), max(ps), color=c, linewidth=1.5, alpha=0.6)
        ax.scatter(ps, [y] * len(ps), s=26, color=c, alpha=0.55, edgecolor=SURFACE, zorder=3)
        ax.scatter([max(ps)], [y], s=90, color=c, marker="D", edgecolor=SURFACE, linewidth=1.5,
                   zorder=4)
        ax.text(max(ps) + 0.12, y, f"peor {max(ps):.2f}", va="center", fontsize=9, color=INK2)
    ax.set_yticks(range(len(rows)), [label(a) for a in rows])
    ax.set_xlim(0.7, 7.0)
    ax.set_xlabel("posición en la query (rango medio en throughput, latencia p50 y backpressure; 1 = mejor)")
    ax.xaxis.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(length=0)
    ax.spines["left"].set_visible(False)
    ax.set_title("Selección por peor caso (minimax)", loc="left", pad=22)
    ax.text(0, 1.02, "círculos = posición en cada una de las 5 queries · rombo = peor caso; gana el "
            "rombo más a la izquierda", transform=ax.transAxes, fontsize=9, color=INK2)
    fig.tight_layout()
    fig.savefig(path, dpi=200)
    plt.close(fig)


RATE = {"q3": 40000, "q5": 4000, "q6": 95000, "q8": 20000, "q11": 95000}   # run-session.sh
PANELS = (("w", "Throughput entregado", "eventos/s", None),
          ("w_lat", "Latencia extremo a extremo p50", "segundos", None),
          ("w_p99", "Latencia extremo a extremo p99", "segundos", None),
          ("w_bp", "Backpressure en las sources", "ms bloqueados por segundo", 1000))


def per_query_plot(q, runs, order, selected, path):
    """Four panels for one query — throughput, p50, p99, backpressure — every run and its mean."""
    fig, axes = plt.subplots(1, 4, figsize=(14, 4.2))
    names = [a[3:] if a != "V4_PRIOR" else "sin\nentrenar" for a in order]
    for ax, (key, title, unit, ceiling) in zip(axes, PANELS):
        for i, a in enumerate(order):
            vs = [r[key] for r in runs if r["arm"] == a and r[key] is not None]
            if key == "w":
                vs = [v * RATE[q] for v in vs]          # delivered/offered on the sources' clock
            if not vs:
                continue
            c = BLUE if a == selected else GRAY
            ax.hlines(st.mean(vs), i - 0.32, i + 0.32, color=c, linewidth=2.5)
            jit = [i + (k - (len(vs) - 1) / 2) * 0.14 for k in range(len(vs))]
            ax.scatter(jit, vs, s=30, color=c, edgecolor=SURFACE, linewidth=1.2, zorder=3)
        if key == "w":
            ax.axhline(RATE[q], color=INK2, linewidth=1, linestyle=(0, (4, 3)))
            ax.text(len(order) - 0.5, RATE[q], " tasa ofrecida", va="bottom", ha="right", fontsize=8.5,
                    color=INK2)
            ax.set_ylim(0, RATE[q] * 1.12)
        else:
            ax.set_ylim(0, ceiling if ceiling else None)
        ax.set_title(title, loc="left", fontsize=11)
        ax.set_ylabel(unit)
        ax.set_xticks(range(len(order)), names, fontsize=8.5)
        ax.yaxis.grid(True, color=GRID, linewidth=0.8)
        ax.set_axisbelow(True)
        ax.tick_params(length=0)
    axes[0].yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:,.0f}"))
    fig.suptitle(f"{QLABEL[q].replace(chr(10), ' ')} a {RATE[q]:,} ev/s — bloque G", x=0.01,
                 ha="left", fontweight="bold", fontsize=12, color=TITLE)
    fig.text(0.01, 0.885, f"últimos 10 min de cada ejecución · punto = una ejecución · raya = media · "
             f"azul = tabla seleccionada ({selected[3:]}) · eje x = tabla SARSA evaluada · throughput: más alto es mejor; "
             f"latencias y backpressure: más bajo es mejor", fontsize=9, color=INK2)
    fig.tight_layout(rect=(0, 0, 1, 0.88))
    fig.savefig(path, dpi=200)
    plt.close(fig)


def main():
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--dark", action="store_true", help="black background for the slides -> fase1-oscuro/")
    args = ap.parse_args()
    apply_theme(args.dark)
    data, arms = load()
    pos = positions(data, arms)
    order = sorted(arms, key=lambda a: (max(pos[a].values()), st.mean(pos[a].values())))
    selected = next(a for a in order if a != "V4_PRIOR")
    out = ROOT / "results" / "sessions" / "plots" / ("fase1-oscuro" if args.dark else "fase1")
    out.mkdir(parents=True, exist_ok=True)
    # Matrices: rows in the same order as the columns (training query = evaluation query on the
    # diagonal), the untrained control last.
    mat = [f"V4_{q.upper()}" for q in QUERIES if f"V4_{q.upper()}" in arms] + \
          [a for a in arms if a == "V4_PRIOR"]
    heatmap(data, mat, "w", 100, lambda v: f"{v:.0f}%",
            "Throughput entregado por tabla SARSA y query", "media de las ejecuciones, últimos 10 min, % de la tasa ofrecida\n"
            "(eventos emitidos por las sources / eventos generados por la carga)\n"
            "recuadro naranjo = la tabla en su propia query",
            "throughput entregado (%)", out / "entrega.png")
    heatmap(data, mat, "w_lat", 1, lambda v: f"{v:.1f} s",
            "Latencia extremo a extremo p50 por tabla SARSA y query", "media de las ejecuciones, últimos 10 min\n"
            "recuadro naranjo = la tabla en su propia query",
            "latencia p50 (s)", out / "latencia.png")
    heatmap(data, mat, "w_bp", 1, lambda v: f"{v:.0f}",
            "Backpressure en las sources por tabla SARSA y query", "media de las ejecuciones, últimos 10 min, "
            "ms por segundo con las sources bloqueadas\nrecuadro naranjo = la tabla en su propia query",
            "backpressure (ms/s)", out / "backpressure.png")
    runs_plot(data, order, selected, out / "runs.png")
    selection_plot(pos, order, selected, out / "seleccion.png")
    for q in QUERIES:
        per_query_plot(q, data[q], order, selected, out / f"{q}-metricas.png")
    for f in sorted(out.glob("*.png")):
        print(f)


if __name__ == "__main__":
    main()

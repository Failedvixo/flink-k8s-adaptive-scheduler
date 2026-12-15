#!/usr/bin/env python3
"""LaTeX rows of the results chapter and its annex, from the same loaders as plot_thesis.py
(2026-11-26: the SARSA arms are the SARSA(lambda) runs, report_session.lambda_swap).

Prints every table body (rows only) and the declared comparisons with their family threshold:
bold = under the family's Bonferroni threshold, \\dag = p < 0.05 uncorrected.
Usage: scripts/thesis_tables.py > out.txt     (read-only)
"""
import statistics as st
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import plot_thesis as pt                                            # noqa: E402
import report_session as rs                                         # noqa: E402

Q = ["q3", "q8", "q5", "q6", "q11"]
B = [("A", "C"), ("V", "V"), ("R", "R")]
ROWS = [("STOCK", "Flink por defecto"), ("STOCK_TASKS", "Balanceo de tareas de Flink"), ("V4", "SARSA"),
        ("BANDIT", "SARSA con \\textit{bandit}"), ("STOCK_BANDIT", "Flink con \\textit{bandit}")]
DATA = {(q, b): pt.load(q, b) for q in Q for b, _ in B}


def num(v, d=1):
    return "---" if v is None else f"{v:.{d}f}".replace(".", ",").replace("-", "$-$")


def mean(q, b, arm, key, conv=1.0):
    v = [r[key] for r in DATA[(q, b)] if r["arm"] == arm and r.get(key) is not None]
    return st.mean(v) * conv if v else None


def sd(q, b, arm):
    v = [100 * r["w"] for r in DATA[(q, b)] if r["arm"] == arm and r.get("w") is not None]
    return st.stdev(v) if len(v) > 1 else None


def table(key, conv, d, blocks=("A", "V", "R"), arms=None):
    for b, lbl in B:
        if b not in blocks:
            continue
        print(f"  % bloque {lbl}")
        for arm, name in (arms or ROWS):
            vals = [mean(q, b, arm, key, conv) for q in Q]
            print(f"    {name:30} & " + " & ".join(num(v, d) for v in vals) + " \\\\")


def cmp(b, a, ref, key, thr):
    c = rs.compare(DATA_[b][0] if False else None, a, ref, key) if False else None
    return c


def cell(q, b, a, ref, key, thr):
    c = rs.compare(DATA[(q, b)], a, ref, key)
    if not c:
        return "---"
    dd, p, _, _ = c
    s = f"{'+' if dd >= 0 else '$-$'}{abs(dd) * 100:.0f}\\% ({p:.3f})".replace(".", ",")
    if p < thr:
        return f"\\textbf{{{s}}}"
    return s + ("$\\dag$" if p < 0.05 else "")


THR = {"pi1": {"A": .0125, "V": .05 / 3, "R": .05 / 3},
       "bandit_v4": {"A": .0125, "V": .05 / 3, "R": .05 / 3},
       "sb_stock": {"A": .0125, "V": .025, "R": .025},
       "bandit_sb": {"A": .0125, "V": .025, "R": .05 / 3},
       "pi4": {"A": .025, "V": .025, "R": .05 / 3},
       "tasks": {"A": .05, "V": .05, "R": .025}}

print("== Tablas principales (entrega, latencia, backpressure)")
table("w", 100, 1); table("w_lat", 1, 1); table("w_bp", 1, 0)
print("== p99"); table("w_p99", 1, 1)
print("== carga maxima"); table("w_peak", 100, 1, blocks=("V", "R"))
print("== dispersion")
for b, lbl in B:
    print(f"  % bloque {lbl}")
    for arm, name in ROWS:
        print(f"    {name:30} & " + " & ".join(num(sd(q, b, arm)) for q in Q) + " \\\\")
print("== cambios"); table("moves", 1, 1, arms=ROWS[2:])
print("== paralelismo R"); table("k", 1, 2, blocks=("R",))
print("== por subtarea R"); table("eff", 100, 1, blocks=("R",))
for name, (a, ref, fam) in {"pi1 V4 vs STOCK": ("V4", "STOCK", "pi1"),
                             "tasks vs STOCK": ("STOCK_TASKS", "STOCK", "tasks")}.items():
    print("==", name)
    for b, lbl in B:
        for q in Q:
            print(f"    {lbl if q == 'q3' else ''} & {q.upper():3} & " + " & ".join(
                cell(q, b, a, ref, k, THR[fam][b]) for k in ("w", "w_lat", "w_bp")) + " \\\\")
for key in ("w", "w_lat", "w_bp"):
    print("== pi2", key)
    for b, lbl in B:
        for q in Q:
            print(f"    {lbl if q == 'q3' else ''} & {q.upper():3} & " + " & ".join([
                cell(q, b, "BANDIT", "V4", key, THR["bandit_v4"][b]),
                cell(q, b, "STOCK_BANDIT", "STOCK", key, THR["sb_stock"][b]),
                cell(q, b, "BANDIT", "STOCK_BANDIT", key, THR["bandit_sb"][b])]) + " \\\\")
print("== pi4")
for b, lbl in B:
    for q in Q:
        print(f"    {lbl if q == 'q3' else ''} & {q.upper():3} & " + " & ".join(
            [cell(q, b, "V4", "STOCK_TASKS", k, THR["pi4"][b]) for k in ("w", "w_lat", "w_bp")]
            + [cell(q, b, "BANDIT", "STOCK_TASKS", "w", THR["pi4"][b])]) + " \\\\")
print("== extra: BANDIT vs STOCK (w, lat, bp)")
for b, lbl in B:
    for q in Q:
        print(f"    {lbl} {q} " + " | ".join(cell(q, b, "BANDIT", "STOCK", k, 1) for k in ("w", "w_lat", "w_bp")))
print("== por ejecucion (w) y emplazamiento final, SARSA arms")
for b, lbl in B:
    for q in Q:
        for arm in ("V4", "BANDIT"):
            rr = sorted((r for r in DATA[(q, b)] if r["arm"] == arm), key=lambda r: r["pass"])
            print(f"    {lbl} {q} {arm:7} " + " ".join(f"{100 * r['w']:.1f}" for r in rr) + "  | "
                  + "; ".join(r["placed"] for r in rr))

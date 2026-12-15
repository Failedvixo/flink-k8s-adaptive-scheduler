#!/usr/bin/env python3
"""Numbers of block R for the thesis (2026-11-13): table rows in LaTeX and the figures quoted in the text.

Block R as report_session.load_r builds it (Flink from R3, SARSA and SARSA + bandit from R4) plus the
second-session arms (balanced tasks, Flink + bandit, from R2) and the explored variant R5. Families and
thresholds as declared (report_session.PRIMARY / SECOND_PAIRS / CROSS_PAIRS):
  main      SARSA vs Flink, SARSA+bandit vs SARSA, SARSA+bandit vs Flink         -> 3, p < 0.0167
  vs Flink  balanced vs Flink, Flink+bandit vs Flink                              -> 2, p < 0.025
  vs prop.  SARSA vs balanced, SARSA+bandit vs balanced, SARSA+bandit vs Flink+b. -> 3, p < 0.0167
R5 is descriptive (no family). The minimax ranking is phase 1's rule applied descriptively.

Usage: scripts/thesis_block_r.py > out.txt
"""
import statistics as st
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import report_session as rs                                       # noqa: E402

Q = ["q3", "q8", "q5", "q6", "q11"]
ARMS = [("STOCK", "Flink por defecto"), ("STOCK_TASKS", "Balanceo de tareas de Flink"),
        ("V4", "SARSA"), ("BANDIT", "SARSA con bandit"), ("STOCK_BANDIT", "Flink con bandit")]
R5 = "BANDIT_RESCALE"
FAM = {("V4", "STOCK"): 0.05 / 3, ("BANDIT", "V4"): 0.05 / 3, ("BANDIT", "STOCK"): 0.05 / 3,
       ("STOCK_TASKS", "STOCK"): 0.025, ("STOCK_BANDIT", "STOCK"): 0.025,
       ("V4", "STOCK_TASKS"): 0.05 / 3, ("BANDIT", "STOCK_TASKS"): 0.05 / 3,
       ("BANDIT", "STOCK_BANDIT"): 0.05 / 3}


def load(q):
    sess = ROOT / "results" / "sessions" / q
    span = rs.MEASURED["R"]
    runs = rs.load_r(sess, span)
    runs += [r for r in rs.load_campaign(ROOT / (sess / "block-R2.done").read_text().strip(), span)
             if r["arm"] in ("STOCK_TASKS", "STOCK_BANDIT")]
    runs += [dict(r, arm=R5) for r in rs.load_campaign(ROOT / (sess / "block-R5.done").read_text().strip(), span)
             if r["arm"] == "BANDIT"]
    return runs


def num(v, d=1):
    s = f"{v:.{d}f}".replace(".", ",")
    return s.replace("-", "$-$")


def mean(runs, arm, key):
    xs = [r[key] for r in runs if r["arm"] == arm and r.get(key) is not None]
    return st.mean(xs) if xs else None


def cell(runs, a, b, key, thr=None):
    x = [r[key] for r in runs if r["arm"] == a]
    y = [r[key] for r in runs if r["arm"] == b]
    d = st.mean(x) / st.mean(y) - 1
    p = rs.perm_p(x, y)
    pct = f"{round(100 * d):+d}\\%".replace("-", "$-$") if round(100 * d) else "0\\%"
    txt = f"{pct} ({num(p, 3)})"
    thr = thr if thr is not None else FAM.get((a, b))
    if thr is not None and p < thr:
        return f"\\textbf{{{txt}}}"
    return txt + ("$\\dag$" if p < 0.05 else "")


def main():
    data = {q: load(q) for q in Q}
    scale = {"w": 100, "w_peak": 100, "eff": 100, "w_lat": 1, "w_p99": 1, "w_bp": 1, "k": 1, "moves": 1}
    dec = {"w": 1, "w_peak": 1, "eff": 1, "w_lat": 1, "w_p99": 1, "w_bp": 0, "k": 2, "moves": 1}
    print("%% ---- filas del bloque R (medias), una tabla por métrica")
    for key in ("w", "w_lat", "w_bp", "w_p99", "w_peak", "k", "eff", "moves", "sd"):
        print(f"% {key}")
        for arm, name in ARMS:
            vals = []
            for q in Q:
                if key == "sd":
                    xs = [100 * r["w"] for r in data[q] if r["arm"] == arm]
                    vals.append(num(st.stdev(xs)))
                else:
                    m = mean(data[q], arm, key)
                    vals.append(num(m * scale[key], dec[key]) if m is not None else "--")
            print(f"    {name:30} & " + " & ".join(vals) + " \\\\")
    print("\n%% ---- comparaciones")
    blocks = {
        "pi1": [("V4", "STOCK", k) for k in ("w", "w_lat", "w_bp")],
        "pi2_w": [("BANDIT", "V4", "w"), ("STOCK_BANDIT", "STOCK", "w"), ("BANDIT", "STOCK_BANDIT", "w")],
        "pi2_lat": [("BANDIT", "V4", "w_lat"), ("STOCK_BANDIT", "STOCK", "w_lat"), ("BANDIT", "STOCK_BANDIT", "w_lat")],
        "pi2_bp": [("BANDIT", "V4", "w_bp"), ("STOCK_BANDIT", "STOCK", "w_bp"), ("BANDIT", "STOCK_BANDIT", "w_bp")],
        "pi4": [("V4", "STOCK_TASKS", "w"), ("V4", "STOCK_TASKS", "w_lat"), ("V4", "STOCK_TASKS", "w_bp"),
                ("BANDIT", "STOCK_TASKS", "w")],
        "bal_flink": [("STOCK_TASKS", "STOCK", k) for k in ("w", "w_lat", "w_bp")],
        "sb_flink": [("BANDIT", "STOCK", k) for k in ("w", "w_lat", "w_bp")],
    }
    for name, cols in blocks.items():
        print(f"% {name}")
        for i, q in enumerate(Q):
            lead = "    R" if i == 0 else "     "
            print(f"{lead} & {q.upper():3} & " + " & ".join(cell(data[q], a, b, k) for a, b, k in cols) + " \\\\")
    print("\n%% ---- R5 (descriptiva)")
    for q in Q:
        d = data[q]
        print(q, "R5: entrega", num(100 * mean(d, R5, "w")), "p50", num(mean(d, R5, "w_lat")),
              "bp", num(mean(d, R5, "w_bp"), 0), "por run", " ".join(f"{100*r['w']:.0f}" for r in d if r["arm"] == R5))
        for b in ("V4", "BANDIT", "STOCK", "STOCK_BANDIT"):
            print("   vs", b, " | ".join(cell(d, R5, b, k, thr=-1) for k in ("w", "w_lat", "w_bp")))
    print("\n%% ---- minimax descriptivo (regla de la fase 1)")
    pos = {a: [] for a, _ in ARMS}
    det = {a: [] for a, _ in ARMS}
    for q in Q:
        ranks = {a: [] for a, _ in ARMS}
        for key, hi in (("w", True), ("w_lat", False), ("w_bp", False)):
            m = {a: mean(data[q], a, key) for a, _ in ARMS}
            for i, a in enumerate(sorted(m, key=lambda a: -m[a] if hi else m[a]), 1):
                ranks[a].append(i)
        for a, _ in ARMS:
            pos[a].append(st.mean(ranks[a]))
            det[a].append(ranks[a])
    for a, name in sorted(ARMS, key=lambda an: (max(pos[an[0]]), st.mean(pos[an[0]]))):
        print(f"    {name:30} & " + " & ".join(num(p, 2) for p in pos[a])
              + f" & {num(max(pos[a]), 2)} & {num(st.mean(pos[a]), 2)} \\\\   % {det[a]}")
    print("\n%% ---- por run (entrega) y runs bajo 80%")
    for q in Q:
        for a, name in ARMS:
            xs = [100 * r["w"] for r in data[q] if r["arm"] == a]
            print(q, name, " ".join(f"{x:.0f}" for x in xs), "| min", f"{min(xs):.0f}")


if __name__ == "__main__":
    main()

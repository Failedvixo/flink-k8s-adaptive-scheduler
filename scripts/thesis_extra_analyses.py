#!/usr/bin/env python3
"""Post-hoc, descriptive analyses requested after the thesis review (2026-11-27). Read-only.

  1. SLA: fraction of measured minutes whose p99 latency exceeds a threshold, per strategy, block
     and query. Threshold = m x the lowest mean p99 any strategy reached in that query and block
     (m = 1.5, 2, 3, 5). A minute with no p99 sample (no results reached the sinks) counts as a
     violation. Figure: results/sessions/plots/tesis/sla.png
  2. Aggregate tests of SARSA + bandit against each Flink strategy over the 15 block x query
     combinations: sign test, and a stratified permutation test (labels permuted inside each
     combination; statistic = mean over combinations of the relative difference).
  3. SARSA + bandit vs Flink's default per block and query (declared in V and R).
  4. Empirical ceiling: the best mean delivery any strategy reached in each combination, and the
     share of it each strategy reached.
"""
import csv
import math
import random
import statistics as st
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import io, contextlib                                                 # noqa: E401,E402
with contextlib.redirect_stdout(io.StringIO()):
    import thesis_tables as tt                                        # noqa: E402
import report_session as rs                                           # noqa: E402

Q, B = tt.Q, ["A", "V", "R"]
BL = {"A": "C", "V": "V", "R": "R"}
ARMS = [a for a, _ in tt.ROWS]
NAME = {"STOCK": "Flink por defecto", "STOCK_TASKS": "Balanceo de tareas", "V4": "SARSA",
        "BANDIT": "SARSA con bandit", "STOCK_BANDIT": "Flink con bandit"}
M = [1.5, 2, 3, 5]


def minute_p99(r):
    led = list(csv.DictReader(open(Path(r["dir"]) / "ledger.csv")))
    t_end = float(led[-1]["elapsed_s"]); t0 = t_end - r["span"]
    bins = {}
    for x in led:
        t = float(x["elapsed_s"])
        if t0 <= t <= t_end:
            k = int((t - t0) // 60)
            bins.setdefault(k, [])
            if x.get("p99_ms") not in (None, "", "None"):
                bins[k].append(float(x["p99_ms"]) / 1000)
    n = int(r["span"] // 60)
    return [st.mean(bins[k]) if bins.get(k) else None for k in range(n)]


print("== 1. SLA: % de minutos con p99 > m x referencia (referencia = menor p99 medio de la combinación)")
mins = {}
for b in B:
    for q in Q:
        for r in tt.DATA[(q, b)]:
            mins[(q, b, r["arm"], r["pass"])] = minute_p99(r)
ref = {(q, b): min(tt.mean(q, b, a, "w_p99") for a in ARMS if tt.mean(q, b, a, "w_p99")) for b in B for q in Q}
viol = {}
for b in B:
    for a in ARMS:
        for m in M:
            per_q = []
            for q in Q:
                lim = m * ref[(q, b)]
                ms = [v for (qq, bb, aa, _), vs in mins.items() if qq == q and bb == b and aa == a for v in vs]
                if ms:
                    per_q.append(sum(1 for v in ms if v is None or v > lim) / len(ms))
            viol[(b, a, m)] = (st.mean(per_q), max(per_q), per_q)
for m in M:
    print(f"  m={m}")
    for a in ARMS:
        print(f"    {NAME[a]:20} " + "  ".join(f"{BL[b]}: {100 * viol[(b, a, m)][0]:5.1f}% (peor q {100 * viol[(b, a, m)][1]:5.1f}%)" for b in B))
print("  referencias (s):", {f"{BL[b]}{q}": round(ref[(q, b)], 1) for b in B for q in Q})
print("  por query m=2:")
for b in B:
    for a in ARMS:
        print(f"    {BL[b]} {NAME[a]:20} " + " ".join(f"{100 * v:5.1f}" for v in viol[(b, a, 2)][2]))

print("\n== 2. Pruebas agregadas sobre las 15 combinaciones (posteriores)")
rng = random.Random(7)


def rel(x, y, key):
    """Throughput: relative difference of means. Latency and backpressure: log ratio of means
    (+1 ms/s on backpressure, which can be 0), so one query with a 100x latency does not dominate."""
    mx, my = st.mean(x), st.mean(y)
    if key == "w":
        return (mx - my) / my if my else 0.0
    eps = 1.0 if key == "w_bp" else 0.0
    return math.log((mx + eps) / (my + eps))


def agg(a, ref_arm, key, n=20000):
    combos = []
    for b in B:
        for q in Q:
            x = [r[key] for r in tt.DATA[(q, b)] if r["arm"] == a and r[key] is not None]
            y = [r[key] for r in tt.DATA[(q, b)] if r["arm"] == ref_arm and r[key] is not None]
            if x and y:
                combos.append((x, y))
    obs = st.mean(rel(x, y, key) for x, y in combos)
    better = sum(1 for x, y in combos if (st.mean(x) > st.mean(y)) == (key == "w"))
    k, N = better, len(combos)
    tail = sum(math.comb(N, i) for i in range(max(k, N - k), N + 1)) / 2 ** N
    p_sign = min(1.0, 2 * tail)
    hit = 0
    for _ in range(n):
        s = 0.0
        for x, y in combos:
            z = x + y; rng.shuffle(z)
            s += rel(z[:len(x)], z[len(x):], key)
        s /= N
        hit += abs(s) >= abs(obs) - 1e-12
    return obs, k, N, p_sign, (hit + 1) / (n + 1)


for ref_arm in ("STOCK", "STOCK_TASKS", "STOCK_BANDIT"):
    for key, lbl in (("w", "throughput"), ("w_lat", "latencia p50"), ("w_bp", "backpressure")):
        obs, k, N, ps, pp = agg("BANDIT", ref_arm, key)
        shown = 100 * obs if key == "w" else 100 * (math.exp(obs) - 1)
        print(f"  SARSA con bandit vs {NAME[ref_arm]:20} {lbl:13} dif. media {shown:+6.1f}%  favorable en {k}/{N}  signos p={ps:.1e}  permutación estratificada p={pp:.1e}")
for key, lbl in (("w", "throughput"), ("w_lat", "latencia p50")):
    obs, k, N, ps, pp = agg("V4", "STOCK", key)
    shown = 100 * obs if key == "w" else 100 * (math.exp(obs) - 1)
    print(f"  SARSA vs Flink por defecto {lbl:13} dif. media {shown:+6.1f}%  favorable en {k}/{N}  signos p={ps:.1e}  perm p={pp:.1e}")

print("\n== 3. SARSA con bandit vs Flink por defecto (declarada en V y R, umbral 0,0167)")
for b in B:
    for q in Q:
        print(f"    {BL[b] if q == 'q3' else ''} & {q.upper():3} & " + " & ".join(
            tt.cell(q, b, "BANDIT", "STOCK", k, .05 / 3 if b != "A" else 0) for k in ("w", "w_lat", "w_bp")) + " \\\\")

print("\n== 4. Techo empírico: mejor entrega media de cualquier estrategia en cada combinación")
for b in B:
    tops = {q: max(tt.mean(q, b, a, "w") for a in ARMS) for q in Q}
    print(f"  {BL[b]} techo: " + " ".join(f"{q}:{100 * tops[q]:.1f}" for q in Q))
    for a in ARMS:
        sh = [100 * tt.mean(q, b, a, "w") / tops[q] for q in Q]
        print(f"    {NAME[a]:20} % del techo: media {st.mean(sh):5.1f}  mín {min(sh):5.1f}")
allsh = {a: [100 * tt.mean(q, b, a, "w") / max(tt.mean(q, b, x, "w") for x in ARMS) for b in B for q in Q] for a in ARMS}
for a in ARMS:
    print(f"  15 combinaciones {NAME[a]:20} media {st.mean(allsh[a]):5.1f}% del techo, mín {min(allsh[a]):5.1f}%, techo alcanzado (>=98%) en {sum(1 for v in allsh[a] if v >= 98)}")

# figure
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt                                     # noqa: E402
COL = {"STOCK": "#8f8e8a", "STOCK_TASKS": "#e87ba4", "V4": "#2a78d6", "BANDIT": "#eb6834", "STOCK_BANDIT": "#1baf7a"}
MS = [1.25, 1.5, 2, 2.5, 3, 4, 5]
for b in B:
    for a in ARMS:
        for m in MS:
            if (b, a, m) not in viol:
                per_q = []
                for q in Q:
                    lim = m * ref[(q, b)]
                    ms_ = [v for (qq, bb, aa, _), vs in mins.items() if qq == q and bb == b and aa == a for v in vs]
                    per_q.append(sum(1 for v in ms_ if v is None or v > lim) / len(ms_))
                viol[(b, a, m)] = (st.mean(per_q), max(per_q), per_q)
plt.rcParams.update({"font.size": 8, "axes.edgecolor": "#52514e", "axes.labelcolor": "#52514e",
                     "xtick.color": "#52514e", "ytick.color": "#52514e", "axes.titlesize": 8.5,
                     "axes.titleweight": "bold", "axes.titlelocation": "left"})
fig, ax = plt.subplots(1, 3, figsize=(5, 2.4), sharey=True)
TIT = {"A": "Constante (C)", "V": "Variable (V)", "R": "Reescalado (R)"}
for i, b in enumerate(B):
    for a in ARMS:
        ax[i].plot(MS, [100 * viol[(b, a, m)][0] for m in MS], color=COL[a], lw=1.6, marker="o", ms=3,
                   label=NAME[a])
    ax[i].set_title(TIT[b])
    ax[i].set_xlabel("umbral (× mejor p99)")
    ax[i].grid(axis="y", color="#e4e3df", lw=0.6)
    ax[i].spines[["top", "right"]].set_visible(False)
ax[0].set_ylabel("minutos con p99 sobre el umbral (%)")
fig.legend(*ax[0].get_legend_handles_labels(), loc="upper center", ncol=3, frameon=False, fontsize=7,
           bbox_to_anchor=(0.5, 1.12))
out = Path(__file__).resolve().parent.parent / "results/sessions/plots/tesis/sla.png"
fig.savefig(out, dpi=200, bbox_inches="tight", facecolor="#fcfcfb")
print("figura:", out)

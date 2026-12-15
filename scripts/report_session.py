#!/usr/bin/env python3
"""Results of one query's evaluation session: every block, every arm, the pre-declared comparisons.

WHY (2026-10-21). Sessions run one query at a time (scripts/run-session.sh), each block a separate
campaign with its own analysis. This gathers a query's blocks into one report, so a session's
result reads in one place the day it finishes:

  - per block and arm: delivered/offered and p50 latency over the LAST 10 MIN (steady state, the
    CAPSys protocol) and over the whole run (which includes settling, restarts and the bandit's
    exploration), per run and on average; bandit moves; where the heavy operator ended up;
  - the comparisons declared BEFORE the results (exact permutation test over runs):
      V4 vs STOCK                     does the trained planner help?
      BANDIT vs V4                    does monitoring add to it?
      STOCK_BANDIT vs STOCK           does the bandit work over any base?
      BANDIT vs STOCK_BANDIT          does v4 help the bandit?
      V4_<Qn> vs V4_PRIOR             does a table trained elsewhere beat not learning? (overfitting)
      V4_<Qn> vs V4 (own)             the generalisation gap
    plus the Bonferroni-corrected threshold for the primary pair of each block;
  - written to results/sessions/<query>/report.md and printed.

Usage:
  scripts/report_session.py q5
  scripts/report_session.py q5 --block A=results/monitor-campaign/20261019-191345   # any campaign
"""
import argparse
import collections
import csv
import glob
import itertools
import os
import statistics as st
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Names shown to readers (2026-10-27): block A is "C", for constant load; the scripts, markers and
# directories keep the letter A.
DISPLAY = {"A": "C"}
# Arm names shown to readers: STOCK is Flink's own scheduler. Internal names stay as they are.
# Names readers see (professor, 2026-10-28: "identificar claramente las propuestas"): the planner is
# SARSA, the online module the bandit; BANDIT is the whole proposal (SARSA plan + bandit online).
ARM_DISPLAY = {"STOCK": "Flink (por defecto)", "V4": "SARSA", "BANDIT": "SARSA + bandit",
               "STOCK_BANDIT": "Flink + bandit", "V4_PRIOR": "SARSA sin entrenar",
               "V4_PRIOR_BANDIT": "SARSA sin entrenar + bandit", "STOCK_TASKS": "Flink (balanceo por tareas)",
               "BANDIT_RESCALE": "SARSA + bandit solo al reescalar (explorada)"}


def arm_name(a):
    if a.startswith("V4_Q"):
        return f"SARSA ({a[3:]})"
    return ARM_DISPLAY.get(a, a)
BLOCK_TITLES = {"A": "constante, sin reescalado (incluye generalización)", "G": "constante, generalización",
                "V": "sinusoide, sin reescalado", "R": "sinusoide, con reescalado coordinado"}
# Measured span per block: the last 10 min under constant load (CAPSys' protocol); one whole sine
# period (20 min) under the sinusoidal load, so the whole rise and fall is seen.
MEASURED = {"A": 600.0, "G": 600.0, "V": 1200.0, "R": 1200.0}
PRIMARY = {"A": [("V4", "STOCK"), ("BANDIT", "V4"), ("STOCK_BANDIT", "STOCK"), ("BANDIT", "STOCK_BANDIT")],
           "V": [("V4", "STOCK"), ("BANDIT", "V4"), ("BANDIT", "STOCK")],
           "R": [("V4", "STOCK"), ("BANDIT", "V4"), ("BANDIT", "STOCK")]}
# BLOCK R REDONE (2026-11-10..13, professor's meeting). The original R had SARSA compute the plan of
# the new parallelism before each rescale; the thesis' R is now: Flink's default from R3 (Flink
# re-deals every slice at a rescale, which is what stock Flink does), SARSA and SARSA + bandit from
# R4 (--rescale-place keep: the running subtasks keep their machine, only the new one is placed by
# Flink's rule), balanced tasks and Flink + bandit from R2. SARSA + bandit's R3 runs are NOT used (the
# "flink" mode re-dealt the whole job, turning SARSA into Flink at the first rescale), and the untrained
# arm (V4_PRIOR_BANDIT) left block R. R5 — the bandit only at rescales — is an EXPLORED variant,
# reported apart with descriptive comparisons, outside the declared families.
R_SOURCES = (("R3", ("STOCK",)), ("R4", ("V4", "BANDIT")))
R5_ARM = "BANDIT_RESCALE"
LAST = 600.0


def skew_gain(skew, ta, tb):
    """Milliseconds the sources' clock gained on the wall clock between elapsed times ta and tb.

    RESTARTS RE-ANCHOR THE SOURCES (2026-11-05). Each source reads the wall clock once when it
    opens and then runs on the monotonic clock (NexmarkEpochs.Clock), so the skew grows from ~0
    after every (re)start and drops back at the next one. The schedule the sources were asked for
    is the sum of what each anchor segment's clock advanced; the old `skew(tb) - skew(ta)` took the
    jump at a restart as negative time. A Q5 run with a replan inside its window read 105.3%, and
    every R run (rescales) read low or high by the skew accumulated before each restart. Samples
    are (elapsed, skew_ms, restarts): increments count only between samples of the same segment."""
    g = 0.0
    for (t0, s0, r0), (t1, s1, r1) in zip(skew, skew[1:]):
        if r0 != r1 or t1 <= ta or t0 >= tb or t1 <= t0:
            continue
        lo, hi = max(t0, ta), min(t1, tb)
        g += (s1 - s0) * (hi - lo) / (t1 - t0)
    return g


def window(led, start, end, skew=None):
    """(delivered/offered, mean p50 latency in s, mean bp, mean p99 in s) between two elapsed times.

    OFFERED ON THE SOURCES' CLOCK (2026-10-24). The sources schedule events on the monotonic clock,
    which on this host runs ~7-8% faster than the wall clock the ledger integrates the rate with:
    a job that keeps up read 105.8% in the first G run of Q8. The monitor records the sources'
    clockSkewMs; offered over the window is the wall-clock integral plus the rate times the skew
    gained in it — what the sources were actually asked for."""
    a = min(led, key=lambda r: abs(float(r["elapsed_s"]) - start))
    b = min(led, key=lambda r: abs(float(r["elapsed_s"]) - end))
    off = float(b["offered_cum"]) - float(a["offered_cum"])
    if skew:
        ta, tb = float(a["elapsed_s"]), float(b["elapsed_s"])
        rate = off / (tb - ta) if tb > ta else 0.0
        off += rate * skew_gain(skew, ta, tb) / 1000.0
    lats = [float(r["p50_ms"]) for r in led if r["p50_ms"] not in ("", "None")
            and start <= float(r["elapsed_s"]) <= end]
    bps = [float(r["bp_ms"]) for r in led if r.get("bp_ms") not in (None, "", "None")
           and start <= float(r["elapsed_s"]) <= end]
    p99s = [float(r["p99_ms"]) for r in led if r.get("p99_ms") not in (None, "", "None")
            and start <= float(r["elapsed_s"]) <= end]
    return ((float(b["delivered_cum"]) - float(a["delivered_cum"])) / off if off > 0 else None,
            st.mean(lats) / 1000 if lats else None, st.mean(bps) if bps else None,
            st.mean(p99s) / 1000 if p99s else None)


PEAK = 0.8      # "the peak": offered rate >= 80% of the run's maximum (V and R blocks)


def peak_delivery(led, start, end, skew=None):
    """Delivered/offered over the minutes where the offered rate is near its maximum.

    WHY (2026-10-26). Over a whole sine period every placement keeps up in the valley, so the
    period's delivery dilutes the shortfall at the top (STOCK read 83-87% on Q8 while delivering
    77-91% near the peak). Descriptive, beside the period's delivery: the declared comparisons
    stay on the latter. Sums the ledger's increments over the samples whose offered rate is
    >= PEAK x the run's maximum, the offered ones corrected by the sources' clock skew."""
    rows = [r for r in led if start <= float(r["elapsed_s"]) <= end]
    if len(rows) < 2:
        return None
    top = max(float(r["offered_rate"]) for r in rows)
    off = got = 0.0
    for a, b in zip(rows, rows[1:]):
        if float(b["offered_rate"]) < PEAK * top:
            continue
        ta, tb = float(a["elapsed_s"]), float(b["elapsed_s"])
        d_off = float(b["offered_cum"]) - float(a["offered_cum"])
        if skew and tb > ta:
            d_off += d_off / (tb - ta) * skew_gain(skew, ta, tb) / 1000.0
        off += d_off
        got += float(b["delivered_cum"]) - float(a["delivered_cum"])
    return got / off if off > 0 else None


def load_campaign(camp, last=None):
    runs = []
    for line in open(Path(camp) / "runs.txt"):
        p, arm, d = line.split()
        led_f = Path(d) / "ledger.csv"
        if not led_f.exists():
            continue
        led = list(csv.DictReader(open(led_f)))
        if len(led) < 10:
            continue
        t_end = float(led[-1]["elapsed_s"])
        span = LAST if last is None else last
        mon = [r for f in glob.glob(f"{d}/monitor2-*.csv") for r in csv.DictReader(open(f))]
        # The sources' clock skew: the ledger's own column first (2026-10-26, every arm), else the
        # monitor's windows (none for a STOCK run that opens a block), else estimated below.
        # Each sample carries the ledger's restart count, so skew_gain can tell segments apart.
        led_t = [(float(r["elapsed_s"]), r.get("restarts", "0")) for r in led]
        restarts_at = lambda t: min(led_t, key=lambda x: abs(x[0] - t))[1]   # noqa: E731
        skew = sorted((float(r["elapsed_s"]), float(r["clock_skew_ms"]), r.get("restarts", "0"))
                      for r in led if r.get("clock_skew_ms") not in (None, "", "None"))
        if len(skew) < 2:
            skew = sorted((float(r["elapsed_s"]), float(r["clock_skew_ms"]),
                           restarts_at(float(r["elapsed_s"])))
                          for r in mon if r.get("clock_skew_ms") not in (None, "", "None"))
        # p99 (2026-10-24): descriptive, reported beside p50; NOT part of select_v4's rule, which
        # was fixed before any result with delivery, p50 and backpressure.
        w_ratio, w_lat, w_bp, w_p99 = window(led, t_end - span, t_end, skew)
        f_ratio, f_lat, _, _ = window(led, 0, t_end, skew)
        w_peak = peak_delivery(led, t_end - span, t_end, skew)
        late = [r for r in mon if float(r.get("elapsed_s") or 0) >= t_end - span] or mon
        k_avg = None
        for line in open(Path(d) / "monitor.log", errors="ignore") if (Path(d) / "monitor.log").exists() else []:
            if "paralelismo medio del operador escalado:" in line:
                k_avg = float(line.split(":")[1].split()[0])
        placed = collections.Counter(r.get("arm", "") for r in late).most_common(1)
        # The initial plan waited for the periodic checkpoint (manual one failed) — the behaviour
        # replaced on 2026-10-25 by an immediate replan; such a run measured a stuck job, not a table.
        mlog = Path(d) / "monitor.log"
        stuck = mlog.exists() and "queda para el periódico" in open(mlog, errors="ignore").read()
        table = ""
        drv = Path(d) / "driver.log"
        for dline in open(drv, errors="ignore") if drv.exists() else []:
            if "tabla v4:" in dline:
                table = dline.split("tabla v4:")[1].split()[0]
                break
        # Validity control (2026-10-22): records the sinks received per second over the measured
        # span, and whether they still received anything in the run's last 2 min (Q8, 2026-09-18:
        # the join went silent at minute 2 while delivery and latency looked fine). None = old ledger.
        sink, sink_dead = None, None
        if led[-1].get("sink_cum") not in (None, ""):
            def sink_at(t):
                return float(min(led, key=lambda r: abs(float(r["elapsed_s"]) - t))["sink_cum"] or 0)
            sink = (sink_at(t_end) - sink_at(t_end - span)) / span
            sink_dead = sink_at(t_end) - sink_at(t_end - 120) <= 0
        runs.append({"stuck": stuck, "table": table, "sink": sink, "sink_dead": sink_dead, "pass": int(p), "arm": arm, "w": w_ratio, "w_lat": w_lat, "w_bp": w_bp, "w_p99": w_p99, "w_peak": w_peak, "f": f_ratio,
                     "f_lat": f_lat, "moves": sum(r.get("decision") == "mover" for r in mon),
                     "placed": placed[0][0] if placed else "", "k": k_avg, "dir": d,
                     "skew": skew, "led": led, "span": span, "skew_est": False})
    # A run with no skew at all: use the campaign's median drift (ms of skew per s of wall clock),
    # measured on its other runs — the drift varies 6.6-8.3% between runs, so this is good to ~1%.
    rates = [skew_gain(r["skew"], r["skew"][0][0], r["skew"][-1][0]) / (r["skew"][-1][0] - r["skew"][0][0])
             for r in runs if len(r["skew"]) >= 2 and r["skew"][-1][0] > r["skew"][0][0]]
    if rates:
        rate = sorted(rates)[len(rates) // 2]
        for r in runs:
            if len(r["skew"]) < 2:
                led, t_end = r["led"], float(r["led"][-1]["elapsed_s"])
                est = [(0.0, 0.0, "0"), (t_end, rate * t_end, "0")]
                r["w"] = window(led, t_end - r["span"], t_end, est)[0]
                r["f"] = window(led, 0, t_end, est)[0]
                r["w_peak"] = peak_delivery(led, t_end - r["span"], t_end, est)
                r["skew_est"] = True
    for r in runs:
        r.pop("led", None)
        # EFFICIENCY (2026-10-26, block R): delivery per subtask of the scaled operator — what the
        # rescaling buys is fewer subtasks, which delivery alone does not show. Descriptive.
        r["eff"] = r["w"] / r["k"] if r.get("w") is not None and r.get("k") else None
    return runs


def current_table(arm):
    """The table a V4_<Qn> arm should be using now: that query's trained table, or None."""
    q = arm[3:].lower()
    hits = sorted(glob.glob(str(ROOT / f"results/characterizer/{q}-v4-cpu2105-r*-ucb.json")))
    return hits[0][len(str(ROOT)) + 1:] if hits else None


# Added AFTER Q8's results (2026-10-26): STOCK_BANDIT in block V. Kept apart from the declared pairs,
# with their own Bonferroni, so adding them does not move the threshold of the original comparisons.
ADDED = {"V": [("STOCK_BANDIT", "STOCK"), ("BANDIT", "STOCK_BANDIT")]}

# SECOND SESSION (2026-11-07): blocks A2, V2, R2 (scripts/run-session.sh), run about a week after the
# original ones on a redeployed fork, with Flink's balanced tasks scheduling (STOCK_TASKS) in C, V
# and R and Flink + bandit (STOCK_BANDIT) in R. By default WITHOUT Flink's default run again: then
# the new arms are compared with the original runs directly, labelled as across sessions. If STOCK
# was run again in the second session:
#   - IN-SESSION pairs: the new arms against the second session's own STOCK, never against the
#     original block's — the two STOCKs are not pooled.
#   - CROSS-SESSION pairs (the new arms against SARSA's): on values normalised by each session's
#     own STOCK mean, so a drift between the sessions cancels as long as it moves every arm alike.
#   - DRIFT CHECK: STOCK of the second session against STOCK of the first, raw and descriptive.
# Each family carries its own Bonferroni, as ADDED does.
SECOND = {"A": "A2", "V": "V2", "R": "R2"}
SECOND_PAIRS = {"A": [("STOCK_TASKS", "STOCK")], "V": [("STOCK_TASKS", "STOCK")],
                "R": [("STOCK_TASKS", "STOCK"), ("STOCK_BANDIT", "STOCK")]}
CROSS_PAIRS = {"A": [("V4", "STOCK_TASKS"), ("BANDIT", "STOCK_TASKS")],
               "V": [("V4", "STOCK_TASKS"), ("BANDIT", "STOCK_TASKS")],
               "R": [("V4", "STOCK_TASKS"), ("BANDIT", "STOCK_TASKS"), ("BANDIT", "STOCK_BANDIT")]}
METRICS = ("w", "w_peak", "eff", "w_lat", "w_p99", "w_bp", "f", "k")


def normalise(runs, ref="STOCK"):
    """Copies of the runs with every metric divided by the mean of the reference arm in the SAME
    list (one session's block). The reference itself is left out: it reads 1 by construction."""
    means = {}
    for key in METRICS:
        v = [r[key] for r in runs if r["arm"] == ref and r.get(key) is not None]
        means[key] = st.mean(v) if v and st.mean(v) else None
    out = []
    for r in runs:
        if r["arm"] == ref:
            continue
        n = dict(r)
        for key in METRICS:
            n[key] = r[key] / means[key] if r.get(key) is not None and means[key] else None
        out.append(n)
    return out


def load_g(sess, last):
    """Block G of a query: its campaign plus GX (extra arms run later), without the V4_<Qn> runs
    made with a table that has since been replaced (2026-10-24: Q3 recalibrated and retrained)."""
    return load_merged(sess, "G", last)


def load_merged(sess, block, last):
    """A block plus its extra-arms block (G + GX, A + AX, V + VX), without runs made with a replaced table
    or with the initial plan delayed by the old checkpoint fallback."""
    runs = []
    for b in (block, block + "X"):
        mark = sess / f"block-{b}.done"
        if mark.exists():
            runs += load_campaign(ROOT / mark.read_text().strip(), last)
    keep = []
    for r in runs:
        if r["arm"].startswith("V4_Q") and r["table"] and r["table"] != current_table(r["arm"]):
            continue
        if r["stuck"]:                 # initial plan delayed by the old checkpoint fallback
            print(f"  (descartada: {Path(r['dir']).name} — plan inicial retrasado por checkpoint fallido)",
                  file=sys.stderr)
            continue
        keep.append(r)
    return lambda_swap(sess, block, last, keep)


def load_r(sess, last):
    """Block R as the thesis reports it (see R_SOURCES), or None when R3/R4 have not run."""
    runs = []
    for b, arms in R_SOURCES:
        mark = sess / f"block-{b}.done"
        if not mark.exists():
            return None
        runs += [r for r in load_campaign(ROOT / mark.read_text().strip(), last) if r["arm"] in arms]
    return lambda_swap(sess, "R", last, runs)


# SARSA(lambda) IN THE THESIS (2026-11-26, professor: the writing describes only the corrected
# SARSA). The SARSA and SARSA + bandit arms of the thesis' blocks are replaced by the runs of the
# table retrained with SARSA(lambda) until convergence: blocks S/SB (C), SV/SVB (V), SR/SRB (R),
# whose arms V4_ALT and BANDIT_ALT are renamed V4 and BANDIT, so every report, figure and test reads
# them as the thesis' SARSA arms. These runs were made after the other arms' (not interleaved in the
# same passes). THESIS_LAMBDA=0 restores the original arms.
LAMBDA_SOURCES = {"A": (("S", "V4_ALT", "V4"), ("SB", "BANDIT_ALT", "BANDIT")),
                  "V": (("SV", "V4_ALT", "V4"), ("SVB", "BANDIT_ALT", "BANDIT")),
                  "R": (("SR", "V4_ALT", "V4"), ("SRB", "BANDIT_ALT", "BANDIT"))}


def lambda_swap(sess, block, last, runs):
    if os.environ.get("THESIS_LAMBDA", "1") == "0" or block not in LAMBDA_SOURCES:
        return runs
    src = LAMBDA_SOURCES[block]
    marks = [sess / f"block-{b}.done" for b, _, _ in src]
    if not all(m.exists() for m in marks):
        return runs
    out = [r for r in runs if r["arm"] not in {new for _, _, new in src}]
    for (b, old, new), m in zip(src, marks):
        out += [dict(r, arm=new) for r in load_campaign(ROOT / m.read_text().strip(), last)
                if r["arm"] == old]
    return out


def r5_section(sess, runs, lbl, sine, scaled):
    """The explored variant R5 (SARSA + bandit, the bandit only at rescales), apart from the declared
    comparisons: it was defined after seeing R4, so its pairs are descriptive (no family, no Bonferroni)."""
    mark = sess / "block-R5.done"
    if not mark.exists():
        return []
    r5 = [dict(r, arm=R5_ARM) for r in load_campaign(ROOT / mark.read_text().strip(), MEASURED["R"])
          if r["arm"] == "BANDIT"]
    out = ["", "### Variante explorada R5: SARSA + bandit, el bandit solo al reescalar",
           f"campaña: `{mark.read_text().strip()}` — definida tras observar R4; comparaciones descriptivas, "
           "fuera de las familias declaradas", ""]
    out += arm_table(r5, [R5_ARM], lbl, sine, scaled)
    both = runs + r5
    out += ["", "Comparaciones descriptivas (sin corrección):", ""]
    for other in ("STOCK", "V4", "BANDIT"):
        for key, label in (("w", f"entrega ({lbl})"), ("w_lat", "latencia p50"), ("w_bp", "backpressure")):
            c = compare(both, R5_ARM, other, key)
            if c:
                out.append(f"- {arm_name(R5_ARM)} vs {arm_name(other)}, {label}: {c[0]:+.1%}, p={c[1]:.3f}")
    return out


def perm_p(x, y):
    """Exact two-sided permutation test on the difference of means."""
    obs = abs(st.mean(x) - st.mean(y))
    pool, n, hits, tot = x + y, len(x), 0, 0
    for c in itertools.combinations(range(len(pool)), n):
        a = [pool[i] for i in c]
        b = [pool[i] for i in range(len(pool)) if i not in c]
        hits += abs(st.mean(a) - st.mean(b)) >= obs - 1e-12
        tot += 1
    return hits / tot


def compare(runs, a, b, key):
    x = [r[key] for r in runs if r["arm"] == a and r[key] is not None]
    y = [r[key] for r in runs if r["arm"] == b and r[key] is not None]
    if len(x) < 2 or len(y) < 2:
        return None
    return st.mean(x) / st.mean(y) - 1, perm_p(x, y), len(x), len(y)


def fmt_pct(v):
    return "—" if v is None else f"{v:.1%}"


def arm_table(runs, arms, lbl, sine, scaled):
    """Per arm: means over its runs, each run's delivery, where the heavy operator ended up; then
    the runs with an estimated clock skew and the sinks' output control."""
    out = [f"| Brazo | n | Entrega ({lbl}) " + ("| Entrega en carga máxima " if sine else "")
           + ("| Entrega por subtarea " if scaled else "")
           + "| Latencia p50 | Latencia p99 | Entrega toda la corrida "
           "| Cambios | Paralelismo medio | Por corrida | Pesado al final |",
           "|---|---|---|---|---|---|---|---|---|---|" + ("---|" if sine else "") + ("---|" if scaled else "")]
    for a in arms:
        rs = sorted((r for r in runs if r["arm"] == a), key=lambda r: r["pass"])
        ws = [r["w"] for r in rs if r["w"] is not None]
        ls_ = [r["w_lat"] for r in rs if r["w_lat"] is not None]
        p99_ = [r["w_p99"] for r in rs if r["w_p99"] is not None]
        pk = [r["w_peak"] for r in rs if r.get("w_peak") is not None]
        ef = [r["eff"] for r in rs if r.get("eff") is not None]
        fs = [r["f"] for r in rs if r["f"] is not None]
        places = collections.Counter(r["placed"] for r in rs).most_common(1)
        out.append(f"| {arm_name(a)} | {len(rs)} | {fmt_pct(st.mean(ws)) if ws else '—'} | "
                   + (f"{fmt_pct(st.mean(pk)) if pk else '—'} | " if sine else "")
                   + (f"{fmt_pct(st.mean(ef)) if ef else '—'} | " if scaled else "") +
                   f"{(f'{st.mean(ls_):.1f} s') if ls_ else '—'} | {(f'{st.mean(p99_):.1f} s') if p99_ else '—'} | "
                   f"{fmt_pct(st.mean(fs)) if fs else '—'} | "
                   f"{st.mean(r['moves'] for r in rs):.1f} | "
                   f"{(f'{st.mean(r[chr(107)] for r in rs if r[chr(107)]):.2f}') if any(r['k'] for r in rs) else '2'} | "
                   f"{' · '.join(fmt_pct(r['w']) for r in rs)} | "
                   f"{places[0][0] if places else ''} |")
    est = [f"{r['arm']} pasada {r['pass']}" for r in runs if r.get("skew_est")]
    if est:
        out += ["", "Entrega con desfase de reloj ESTIMADO (deriva mediana de la campaña; el "
                f"monitor no registró ventanas): {', '.join(est)}."]
    sinks = [r for r in runs if r["sink"] is not None]
    if sinks:
        dead = [f"{r['arm']} pasada {r['pass']}" for r in sinks if r["sink_dead"]]
        per_arm = "; ".join(f"{a} {st.mean(r['sink'] for r in sinks if r['arm'] == a):.0f}"
                            for a in arms if any(r["arm"] == a for r in sinks))
        out += ["", f"Control de salida — registros/s que reciben los sinks ({lbl}): {per_arm}."
                + (f" **SIN SALIDA en los últimos 2 min: {', '.join(dead)}**" if dead else
                   " Todas las corridas siguen emitiendo al final.")]
    return out


def comparisons(runs, title, group, lbl, normalised=False):
    """One family of pairs: exact permutation test per metric, Bonferroni over the family."""
    k = len(group)
    out = ["", f"{title} (permutación exacta; con Bonferroni sobre {k} "
               f"comparaciones el umbral es p < {0.05 / k:.4f}):", ""]
    for x, y in group:
        for key, label in (("w", f"entrega ({lbl})"), ("w_peak", "entrega en carga máxima (descriptiva)"),
                           ("eff", "entrega por subtarea (descriptiva)"),
                           ("w_lat", "latencia"), ("w_p99", "latencia p99"), ("w_bp", "backpressure"),
                           ("f", "entrega toda la corrida"),
                           ("k", "paralelismo medio")):
            c = compare(runs, x, y, key)
            if c:
                d, p, nx, ny = c
                mark = " ✔" if p < 0.05 / k else (" (p<0,05 sin corregir)" if p < 0.05 else "")
                out.append(f"- {arm_name(x)} vs {arm_name(y)}, {label}{' (normalizada)' if normalised else ''}: "
                           f"{d:+.1%}, p={p:.3f} (n={nx} vs {ny}){mark}")
    return out


def second_session(sess, b, runs1, lbl, sine, scaled):
    """The block's second session (A2, V2, R2), if it ran: its table, the in-session pairs, the
    drift of Flink's default between sessions and the cross-session pairs on normalised values."""
    mark = sess / f"block-{SECOND[b]}.done"
    # A marker that names no campaign is a hold (2026-11-07: R2 held back until the fork that
    # publishes the slice layout under STOCK is deployed), not a finished block.
    if not mark.exists() or not (ROOT / mark.read_text().strip() / "runs.txt").exists():
        return []
    runs2 = load_campaign(ROOT / mark.read_text().strip(), MEASURED.get(b, LAST))
    arms2 = list(dict.fromkeys(r["arm"] for r in runs2))
    ref = any(r["arm"] == "STOCK" for r in runs2)
    out = ["", f"### Segunda sesión ({SECOND[b]}): brazos agregados"
               + (", con Flink por defecto repetido" if ref else ", sin repetir Flink por defecto"),
           f"campaña: `{mark.read_text().strip()}`", ""]
    out += arm_table(runs2, arms2, lbl, sine, scaled)
    pairs = [(x, y) for x, y in SECOND_PAIRS[b] if x in arms2 and y in arms2]
    if pairs:
        out += comparisons(runs2, "Comparaciones dentro de la segunda sesión", pairs, lbl)
    s1 = [r for r in runs1 if r["arm"] == "STOCK"]
    s2 = [r for r in runs2 if r["arm"] == "STOCK"]
    if not s2:
        # NO STOCK IN THE SECOND SESSION (the default since 2026-11-07): the new arms are compared
        # with the original block's runs as they are. Labelled as across sessions: a drift between
        # the sessions is not separated from the strategy's effect.
        both = runs1 + [r for r in runs2 if not any(q["arm"] == r["arm"] for q in runs1)]
        arms_all = {r["arm"] for r in both}
        for title, group in (
                ("Comparaciones ENTRE SESIONES con Flink por defecto (sin referencia en la segunda sesión)",
                 SECOND_PAIRS[b]),
                ("Comparaciones ENTRE SESIONES con la propuesta (sin referencia en la segunda sesión)",
                 CROSS_PAIRS[b])):
            group = [(x, y) for x, y in group if x in arms_all and y in arms_all]
            if group:
                out += comparisons(both, title, group, lbl)
        return out
    if s1 and s2:
        drift = [dict(r, arm="STOCK_2") for r in s2] + s1
        out += ["", "Deriva entre sesiones — Flink por defecto de la segunda sesión contra el de la primera "
                "(descriptiva; si es grande, las comparaciones normalizadas pesan menos):", ""]
        for key, label in (("w", f"entrega ({lbl})"), ("w_lat", "latencia"), ("w_bp", "backpressure")):
            c = compare(drift, "STOCK_2", "STOCK", key)
            if c:
                out.append(f"- {label}: {c[0]:+.1%}, p={c[1]:.3f} (n={c[2]} vs {c[3]})")
    cross = [(x, y) for x, y in CROSS_PAIRS[b]
             if any(r["arm"] == x for r in runs1) and any(r["arm"] == y for r in runs2)]
    if cross and s1 and s2:
        keep1 = {x for x, _ in cross}
        keep2 = {y for _, y in cross}
        norm = [r for r in normalise(runs1) if r["arm"] in keep1] + \
               [r for r in normalise(runs2) if r["arm"] in keep2]
        out += comparisons(norm, "Comparaciones entre sesiones, sobre valores normalizados por el Flink por "
                           "defecto de cada sesión", cross, lbl, normalised=True)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("query")
    ap.add_argument("--block", action="append", default=[],
                    help="NAME=campaign dir, overriding the session's marker (e.g. A=results/...)")
    args = ap.parse_args()
    sess = ROOT / "results" / "sessions" / args.query
    blocks = {}
    for b in "AGVR":
        mark = sess / f"block-{b}.done"
        if mark.exists():
            blocks[b] = ROOT / mark.read_text().strip()
    for o in args.block:
        name, _, camp = o.partition("=")
        blocks[name] = Path(camp) if Path(camp).is_absolute() else ROOT / camp
    if not blocks:
        sys.exit(f"sin bloques terminados en {sess} (ni --block)")

    out = [f"# Resultados de la sesión {args.query}", ""]
    sel = ROOT / "results" / "sessions" / "selected-v4.txt"
    if sel.exists():
        t, arm, score = (sel.read_text().split() + ["", "", ""])[:3]
        out += [f"v4 seleccionado en la fase G (todas las queries) para A, V y R: `{t}` ({arm}, peor posición entre queries "
                f"{score}; scripts/select_v4.py).", ""]
    own_v4_w = None
    for b in "AGVR":
        if b not in blocks:
            continue
        span = MEASURED.get(b, LAST)
        runs = load_merged(sess, b, span) if b in ("G", "A", "V") and not any(o.startswith(f"{b}=") for o in args.block) \
            else load_campaign(blocks[b], span)
        if b == "R" and not any(o.startswith("R=") for o in args.block):
            redone = load_r(sess, span)
            if redone is not None:
                runs = redone
        arms = list(dict.fromkeys(r["arm"] for r in runs))
        lbl = f"{span / 60:.0f} min medidos"
        sine = b in ("V", "R")
        scaled = b == "R"
        camp = f"`{blocks[b].relative_to(ROOT)}`"
        if b == "R" and load_r(sess, span) is not None:
            camp = ", ".join(f"{', '.join(arms_)} de `{(sess / f'block-{rb}.done').read_text().strip()}`"
                             for rb, arms_ in R_SOURCES)
        out += [f"## Bloque {DISPLAY.get(b, b)} — {BLOCK_TITLES.get(b, b)}", f"campaña: {camp}", ""]
        out += arm_table(runs, arms, lbl, sine, scaled)
        own_arm = "V4" if b == "A" else f"V4_{args.query.upper()}"
        if b in ("A", "G"):
            own = [r["w"] for r in runs if r["arm"] == own_arm and r["w"] is not None]
            own_v4_w = own or own_v4_w
        pairs = list(PRIMARY.get(b, []))
        if b in ("A", "G"):
            pairs += [(a, "V4_PRIOR") for a in arms if a.startswith("V4_Q")]
            if "V4_PRIOR" in arms and "V4" in arms:
                pairs.append(("V4", "V4_PRIOR"))
        pairs = [(x, y) for x, y in pairs if x in arms and y in arms]
        added = [(x, y) for x, y in ADDED.get(b, []) if x in arms and y in arms]
        for title, group in (("Comparaciones declaradas", pairs),
                             ("Comparaciones AGREGADAS después del diseño original" if b == "A"
                              else "Comparaciones AGREGADAS tras los resultados de Q8", added)):
            if not group:
                continue
            out += comparisons(runs, title, group, lbl)
        if b in ("A", "G") and own_v4_w and any(a.startswith("V4_Q") for a in arms):
            out += ["", f"Brecha de generalización (últimos 10 min, contra {own_arm}, la tabla entrenada en esta query):", ""]
            for a in arms:
                if a.startswith("V4_Q") and a != own_arm:
                    x = [r["w"] for r in runs if r["arm"] == a and r["w"] is not None]
                    if len(x) >= 2:
                        out.append(f"- {a}: {st.mean(x):.1%} vs V4 propio {st.mean(own_v4_w):.1%} "
                                   f"({st.mean(x) / st.mean(own_v4_w) - 1:+.1%}, p={perm_p(x, own_v4_w):.3f})")
        if b in SECOND:
            out += second_session(sess, b, runs, lbl, sine, scaled)
        if b == "R":
            out += r5_section(sess, runs, lbl, sine, scaled)
        out.append("")
    text = "\n".join(out)
    if sess.exists() or not args.block:
        sess.mkdir(parents=True, exist_ok=True)
        (sess / "report.md").write_text(text)
    print(text)


if __name__ == "__main__":
    main()

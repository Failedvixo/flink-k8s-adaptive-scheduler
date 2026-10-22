#!/usr/bin/env python3
"""Does every operator of the running job still EMIT, minute after minute, and does the sink receive?

WHY (2026-10-22). On 2026-09-18 the Q8 join turned out to insert into its state and emit nothing
from minute 2 on, in every campaign since the move to reference Nexmark: the throughput metric
(records the SOURCES emit) and the sink latency (the last sample, from minute 1) both looked
healthy. Before the sessions run Q3, Q5, Q6, Q8 and Q11, this watches the RUNNING job — a training
episode, a session run, anything — read-only, and prints per operator the records in and out per
second in each interval, from the vertices' cumulative read-records / write-records:

  - an operator that RECEIVES but emits nothing for --dead consecutive intervals (sinks excepted)
    is flagged: the Q8 signature;
  - the sinks' input rate per interval, and its ratio to what the sources emit;
  - a verdict at the end: OK only if the sinks received records in EVERY interval after the first.

Read-only (REST GETs only): safe to run in a second console during a training or a session.
A window or session operator emits in bursts (Q5's 60-s window slides every second; Q11 closes a
session after its gap), so use intervals of 30 s or more.

Usage:
  scripts/check-sinks.py                         # 10 intervals of 30 s
  scripts/check-sinks.py --intervals 14 --every 30
"""
import argparse
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import arm_controller as ac                                    # noqa: E402


def counters(base):
    jid = ac.running_job(base)
    if not jid:
        return None, None, None
    d = ac.rest(base, f"/jobs/{jid}")
    if not d:
        return jid, None, None
    out = {}
    for v in d.get("vertices", []):
        m = v.get("metrics") or {}
        out[v["id"]] = (v["name"][:34], float(m.get("read-records") or 0), float(m.get("write-records") or 0))
    return jid, d, out


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--intervals", type=int, default=10)
    ap.add_argument("--every", type=float, default=30.0)
    ap.add_argument("--dead", type=int, default=2, help="intervals with input and no output = dead")
    ap.add_argument("--namespace", default="flink")
    args = ap.parse_args()
    ac._NAMESPACE = args.namespace
    ac._JM_POD = subprocess.run(
        ["kubectl", "get", "pods", "-n", args.namespace, "-l", "component=jobmanager",
         "--field-selector=status.phase=Running", "-o", "jsonpath={.items[-1:].metadata.name}"],
        capture_output=True, text=True, timeout=30).stdout.strip() or None
    base = ac.DEFAULT_REST

    jid, detail, prev = counters(base)
    if not prev:
        sys.exit("no hay un job corriendo")
    sources, sinks = ac.graph_roles(detail)
    print(f"job {jid}  ({detail.get('name', '')})  {len(prev)} operadores; "
          f"intervalos de {args.every:.0f} s x{args.intervals}")
    silent = {vid: 0 for vid in prev}
    flagged, sink_rates, ratios = set(), [], []
    t_prev = time.time()
    for i in range(1, args.intervals + 1):
        time.sleep(args.every)
        jid2, _d, cur = counters(base)
        now = time.time()
        if jid2 != jid or not cur:
            print(f"  [{i}] el job cambió o se reinició — se vuelve a empezar desde aquí")
            jid, detail, prev = counters(base)
            if not prev:
                sys.exit("no hay un job corriendo")
            sources, sinks = ac.graph_roles(detail)
            silent = {vid: 0 for vid in prev}
            t_prev = now
            continue
        dt = now - t_prev
        src_out = sink_in = 0.0
        print(f"  [{i}] {time.strftime('%H:%M:%S')}  (registros/s: entra -> sale)")
        for vid, (name, rin, rout) in cur.items():
            if vid not in prev:
                continue
            _n, pin, pout = prev[vid]
            r_in, r_out = max(0.0, rin - pin) / dt, max(0.0, rout - pout) / dt
            role = "fuente" if vid in sources else "sink" if vid in sinks else ""
            if vid in sources:
                src_out += r_out
            if vid in sinks:
                sink_in += r_in
            if vid not in sources and vid not in sinks:
                silent[vid] = silent[vid] + 1 if (r_in > 0 and r_out == 0) else 0
                if silent[vid] >= args.dead:
                    flagged.add(name)
            mark = "   <- RECIBE Y NO EMITE" if silent.get(vid, 0) >= args.dead else ""
            print(f"      {name:34s} {role:6s} {r_in:10.0f} -> {r_out:10.0f}{mark}")
        sink_rates.append(sink_in)
        ratios.append(sink_in / src_out if src_out else 0.0)
        print(f"      sinks reciben {sink_in:.1f} rec/s = {ratios[-1]:.2%} de lo que emiten las fuentes")
        prev, t_prev = cur, now

    print("")
    tail = sink_rates[1:] or sink_rates
    zero = sum(1 for r in tail if r == 0)
    print(f"sinks: {', '.join(f'{r:.0f}' for r in sink_rates)} rec/s por intervalo; "
          f"salida/entrada media {sum(ratios) / len(ratios):.2%}" if ratios else "sin intervalos")
    if flagged:
        print(f"MAL: operadores que reciben y no emiten: {', '.join(sorted(flagged))}")
    if zero:
        print(f"MAL: el sink no recibió nada en {zero} de {len(tail)} intervalos")
    if not flagged and not zero and tail:
        print("OK: el sink recibió registros en todos los intervalos y ningún operador quedó mudo")
    return 1 if (flagged or zero) else 0


if __name__ == "__main__":
    sys.exit(main())

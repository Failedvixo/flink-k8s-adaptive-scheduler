#!/usr/bin/env python3
"""Blocks H and T5 of one query (2026-11-20): reported apart from the thesis' families.

  H   SARSA (the selected table) vs HEUR, a hand-written rule fed the same attributes.
  RH  the same pair under block R4: sine, autoscaler, running subtasks keep their machine.
      Answers: how much of SARSA's gain comes from LEARNING and how much from KNOWING which
      resource limits each operator?
  S   the table retrained with SARSA(lambda) until convergence vs block C's SARSA.
  T5  (q5 only) the Q5 table retrained without the one-subtask episodes (V4_ALT) vs the
      original Q5 table (V4_Q5). Answers: was Q5's failure the shared state, as the thesis says?

Both blocks run their arms rotated in the same session, constant load, last 10 min measured, so
the numbers are directly comparable within the block. Exact permutation test per metric, one
family per block and query (delivery, p50 latency, backpressure: Bonferroni over 3).

Usage:
  scripts/report_extra.py q5            # every one of H / T5 that has finished for q5
  scripts/report_extra.py all           # H in every query, then a cross-query summary
Writes results/sessions/<query>/report-extra.md.
"""
import statistics as st
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import report_session as rs                                      # noqa: E402

ROOT = rs.ROOT
QUERIES = ["q3", "q8", "q5", "q6", "q11"]
NAMES = {"V4": "SARSA", "HEUR": "Heurística (mismos atributos)",
         "V4_Q5": "Tabla de Q5 (original)", "V4_ALT": "Tabla de Q5 sin episodios de una subtarea"}
METRICS = (("w", "entrega"), ("w_lat", "latencia p50"), ("w_bp", "backpressure"))
BLOCKS = {"H": ("V4", "HEUR"), "RH": ("V4", "HEUR"), "T5": ("V4_ALT", "V4_Q5"), "S": ("V4_ALT", "V4"), "SV": ("V4_ALT", "V4"), "SR": ("V4_ALT", "V4"), "SB": ("BANDIT_ALT", "BANDIT"), "SVB": ("BANDIT_ALT", "BANDIT"), "SRB": ("BANDIT_ALT", "BANDIT")}
TITLES = {"H": "carga constante", "RH": "sinusoide con reescalado (condiciones del bloque R4)",
          "T5": "carga constante", "S": "carga constante (condiciones del bloque C)", "SV": "sinusoide sin reescalado (condiciones del bloque V)", "SR": "sinusoide con reescalado (condiciones del bloque R4)", "SB": "carga constante (condiciones del bloque C)", "SVB": "sinusoide sin reescalado (condiciones del bloque V)", "SRB": "sinusoide con reescalado (condiciones del bloque R4)"}


SPAN = {"H": 600.0, "T5": 600.0, "RH": 1200.0, "S": 600.0, "SV": 1200.0, "SR": 1200.0, "SB": 600.0, "SVB": 1200.0, "SRB": 1200.0}     # measured seconds, as report_session (A: 600, R: 1200)
SARSA_FROM = {"H": "A", "RH": "R4", "S": "A", "SV": "V", "SR": "R4", "SB": "A", "SVB": "V", "SRB": "R4"}   # where SARSA's runs come from when the block ran only HEUR
SHOWN = {"A": "C", "R4": "R4", "V": "V"}        # block A is "C" in the thesis


def block_runs(q, b):
    """The block's runs. RH runs only HEUR by default: SARSA's runs then come from block R4 of the
    same query (2026-11-12, same conditions, same measured span) and are flagged as another session."""
    mark = ROOT / "results/sessions" / q / f"block-{b}.done"
    if not mark.exists():
        return None, None
    camp = mark.read_text().strip()
    runs = rs.load_campaign(ROOT / camp, SPAN[b])
    # The reference arms a block did not run come from the thesis' block (SARSA always; SARSA +
    # bandit when the block ran BANDIT_ALT, the bandit started from the new table).
    want = {BLOCKS[b][1]} | ({"BANDIT"} if any(r["arm"] == "BANDIT_ALT" for r in runs) else set())
    missing = {a for a in want if not any(r["arm"] == a for r in runs)}
    if b in SARSA_FROM and missing:
        src = SARSA_FROM[b]
        m = ROOT / "results/sessions" / q / f"block-{src}.done"
        if m.exists():
            prev = m.read_text().strip()
            runs += [dict(r, other_session=src) for r in rs.load_campaign(ROOT / prev, SPAN[b])
                     if r["arm"] in missing]
            camp += f"` + {' y '.join(sorted(missing))} del bloque {SHOWN[src]} `{prev}"
    return camp, runs


def mean(runs, arm, key):
    v = [r[key] for r in runs if r["arm"] == arm and r[key] is not None]
    return st.mean(v) if v else None


ALT_NAME = {"T5": NAMES["V4_ALT"], "S": "SARSA(λ) hasta converger", "SV": "SARSA(λ) hasta converger", "SR": "SARSA(λ) hasta converger"}


def section(q, b, camp, runs, pair=None):
    a, ref = pair or BLOCKS[b]
    NAMES["V4_ALT"] = ALT_NAME.get(b, NAMES["V4_ALT"])
    NAMES["V4"] = "SARSA (regla de la tesis)" if b in ("S", "SV", "SR", "SB", "SVB", "SRB") else "SARSA"
    NAMES["BANDIT_ALT"] = "SARSA(λ) + bandit"
    NAMES["BANDIT"] = "SARSA + bandit (regla de la tesis)"
    out = [f"## Bloque {b} — {q.upper()}, {TITLES[b]}  (`{camp}`)", ""]
    out.append("| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |")
    out.append("|---|---|---|---|---|---|---|")
    for arm in (a, ref):
        rr = sorted((r for r in runs if r["arm"] == arm), key=lambda r: r["pass"])
        if not rr:
            continue
        w, lat, bp = (mean(runs, arm, k) for k, _ in METRICS)
        placed = rs.collections.Counter(r["placed"] for r in rr).most_common(1)
        src = rr[0].get("other_session")
        tag = f" (bloque {SHOWN[src]}, otra sesión)" if src else ""
        out.append(f"| {NAMES.get(arm, arm)}{tag} | {len(rr)} | {rs.fmt_pct(w)} | "
                   f"{'—' if lat is None else f'{lat:.1f} s'} | {'—' if bp is None else f'{bp:.0f} ms/s'} | "
                   f"{' · '.join(rs.fmt_pct(r['w']) for r in rr)} | {placed[0][0] if placed else ''} |")
    out += ["", f"{NAMES.get(a, a)} frente a {NAMES.get(ref, ref)} (permutación exacta; "
                f"umbral con Bonferroni sobre 3 métricas: p < {0.05 / 3:.4f}):", ""]
    if any(r.get("other_session") for r in runs):
        src = next(r["other_session"] for r in runs if r.get("other_session"))
        out += [f"**Comparación ENTRE SESIONES** ({NAMES.get(ref, ref)} viene del bloque {SHOWN[src]}): "
                "la diferencia mezcla la política con cualquier cambio del clúster entre días.", ""]
    for key, label in METRICS:
        c = rs.compare(runs, a, ref, key)
        if c:
            d, p, nx, ny = c
            mark = " ✔" if p < 0.05 / 3 else (" (p<0,05 sin corregir)" if p < 0.05 else "")
            out.append(f"- {label}: {d:+.1%}, p={p:.3f} (n={nx} vs {ny}){mark}")
    dead = [f"{r['arm']} pasada {r['pass']}" for r in runs if r.get("sink_dead")]
    if dead:
        out.append(f"- **SIN SALIDA en los últimos 2 min: {', '.join(dead)}**")
    return out + [""]


def main():
    qs = QUERIES if sys.argv[1:] == ["all"] else sys.argv[1:2]
    if not qs:
        sys.exit(__doc__)
    summary = []
    for q in qs:
        lines = [f"# Bloques adicionales de {q.upper()} (fuera de las familias de la tesis)", ""]
        found = False
        for b in BLOCKS:
            camp, runs = block_runs(q, b)
            if not runs:
                continue
            found = True
            lines += section(q, b, camp, runs)
            if BLOCKS[b][0] != "BANDIT_ALT" and any(r["arm"] == "BANDIT_ALT" for r in runs):
                lines += section(q, b, camp, runs, pair=("BANDIT_ALT", "BANDIT"))
            if b == "H":
                summary.append((q, mean(runs, "V4", "w"), mean(runs, "HEUR", "w"),
                                mean(runs, "V4", "w_lat"), mean(runs, "HEUR", "w_lat")))
        if not found:
            print(f"{q}: sin bloques H, RH ni T5 terminados")
            continue
        text = "\n".join(lines)
        (ROOT / "results/sessions" / q / "report-extra.md").write_text(text + "\n")
        print(text)
    if len(summary) > 1:
        print("## Resumen del bloque H entre queries", "",
              "| Query | Entrega SARSA | Entrega heurística | p50 SARSA | p50 heurística |",
              "|---|---|---|---|---|", sep="\n")
        for q, ws, wh, ls_, lh in summary:
            f = lambda v: "—" if v is None else f"{v:.1f} s"            # noqa: E731
            print(f"| {q.upper()} | {rs.fmt_pct(ws)} | {rs.fmt_pct(wh)} | {f(ls_)} | {f(lh)} |")


if __name__ == "__main__":
    main()

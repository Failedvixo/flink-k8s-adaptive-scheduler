#!/bin/bash
# ============================================
# One evaluation session per query: every condition and arm of the final design, unattended
# ============================================
#
# WHY (2026-10-21). The design agreed with the professor — five CAPSys queries, constant and
# sinusoidal load, with and without rescaling, 5 repetitions — in TWO PHASES:
#
#   phase 1, SELECTION (every query):
#   G  constant, 6 + 10 min, parallelism 2: the v4 trained on EACH of the five queries (V4_<Qn>,
#      this query's own included) + the untrained one (V4_PRIOR)                         x3
#   -> scripts/select_v4.py picks ONE table for all queries: lowest mean rank over 5 queries x
#      {delivery, p50 latency, sources' backpressure}; the rule is fixed before any result.
#
#   phase 2, EVALUATION (every query, with the selected table, on fresh runs):
#   A  constant, 6 + 10 min           STOCK V4 STOCK_BANDIT BANDIT                         x5
#   V  sine of 20 min, 6 min + one whole period, no rescaling   STOCK V4 STOCK_BANDIT BANDIT x5
#   R  same sine, WITH the common proactive autoscaler (1-3 subtasks of the heavy operator),
#      placement coordinated for V4 and the bandit       STOCK V4 BANDIT V4_PRIOR_BANDIT  x5
#
# Rates: where the best placement at parallelism 2 keeps up and a bad one does not
# (scripts/run-plan-calibrations.sh). The 20-min period: detecting, rescaling and settling take
# ~3-5 min, so a 10-min sine left no room for rescaling to pay (simulator: every arm worse).
#
# RESUMABLE: a finished block leaves a marker in results/sessions/<query>/ and is skipped on a
# relaunch. report_session.py writes the query's report.md at the end.
#
# Usage:
#   BLOCKS=G scripts/run-session.sh q5        # phase 1, for each query
#   scripts/select_v4.py                      # the selection, once all G blocks are done
#   scripts/run-session.sh q5                 # phase 2 (A V R), for each query
#   BLOCKS="A2 V2 R2" scripts/run-session.sh q5   # second session: Flink's balanced scheduling
#                                             # (C, V, R) and Flink + bandit (R)
#   BLOCKS=R3 scripts/run-session.sh q5        # block R again, Flink places every rescale (11-10)
#   BLOCKS=R5 scripts/run-session.sh q5        # SARSA + bandit, the bandit only at rescales (11-12)
#   BLOCKS=R4 scripts/run-session.sh q5        # SARSA arms of R: running subtasks keep their machine (11-12)
#   BLOCKS=H scripts/run-session.sh q5         # SARSA vs the heuristic with the same attributes (11-20)
#   BLOCKS=T5 scripts/run-session.sh q5        # Q5 table retrained without one-subtask episodes (11-20)
#   BLOCKS="S SV SR" scripts/run-session.sh q5  # SARSA(lambda) table (ep. 68): constant, sine, sine + rescaling
#   BLOCKS=RH scripts/run-session.sh q5        # SARSA vs the heuristic under block R4's conditions (11-20)
set -u

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
ROOT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
Q="${1:?uso: scripts/run-session.sh <q3|q5|q6|q8|q11>}"
BLOCKS="${BLOCKS:-A V R}"
SELECTED="$ROOT_DIR/results/sessions/selected-v4.txt"
ALL="q3 q5 q6 q8 q11"
PERIOD="${PERIOD:-1200}"
# G WITH 3 PASSES, NOT 5 (2026-10-24). At ~24 min a run the full design came to ~199 h against
# ~191 h left before Nov 1. G only SELECTS — no claim is tested on it; A, V and R evaluate on fresh
# runs and keep the professor's 5 repetitions — and each table is still judged over 15 runs
# (5 queries x 3), by worst-case ranks. Saves ~24 h.
G_RUNS="${G_RUNS:-3}"
# GX — EXTRA G ARMS (2026-10-24). Q3 was recalibrated and its table retrained after the G blocks of
# Q5 and Q8 had run with the old one: GX runs only the given arms (G_EXTRA_ARMS, e.g. "V4_Q3") on
# this query, same conditions as G. select_v4.py and report_session.py merge GX into G and drop the
# V4_<Qn> runs whose table is not the current one (the run's driver.log names its table).
G_EXTRA_ARMS="${G_EXTRA_ARMS:-}"
# STOCK_BANDIT IN V (2026-10-26, added after Q8's results). Block V had no "bandit without v4" arm:
# it answered whether monitoring improves a good plan (on Q8: no), not whether it corrects a bad one
# under a varying load. From Q5 on, V runs STOCK_BANDIT beside the others, rotated in the same
# session. VX runs extra arms (V_EXTRA_ARMS) on a V block already done — Q8's — and the report
# merges it into V, as GX into G.
V_EXTRA_ARMS="${V_EXTRA_ARMS:-}"
# SECOND SESSION: A2, V2, R2 (2026-11-07). Arms added after every session had run: Flink's balanced
# tasks scheduling (STOCK_TASKS, FLIP-370 — the state-of-the-art baseline the professor asked for)
# in C, V and R, and Flink + bandit (STOCK_BANDIT) in R, which had no "bandit without SARSA" arm.
# They run about a week after the original blocks, on a redeployed fork. Flink's default (STOCK) is
# NOT run again by default (Vicente, 2026-11-07: ~37 h more): report_session.py then compares the new
# arms with the original block's runs, labelled as across sessions. Adding STOCK to the arms
# (e.g. A2_ARMS="STOCK STOCK_TASKS") switches the report to in-session pairs plus normalised ones.
A2_ARMS="${A2_ARMS:-STOCK_TASKS}"
V2_ARMS="${V2_ARMS:-STOCK_TASKS}"
R2_ARMS="${R2_ARMS:-STOCK_TASKS STOCK_BANDIT}"
# R3 (2026-11-10, professor's meeting): block R again for Flink's default, SARSA and SARSA + bandit,
# with --rescale-place flink: on a rescale Flink places the new parallelism (no plan computed in
# advance) and only the bandit corrects it. Flink's default is repeated too: in the original R it
# ran 6 of 25 runs without the autoscaler acting (the fork's missing slice layout, fixed 2026-11-07).
R3_ARMS="${R3_ARMS:-STOCK V4 BANDIT}"
# R4 (2026-11-12): what R3 should have measured for SARSA and SARSA + bandit. R3's "flink" handed the
# whole job to the STOCK arm at every rescale, and stock Flink (no local recovery) re-deals EVERY
# slice, so SARSA became Flink from the first rescale. With --rescale-place keep the subtasks that
# run keep their machine and only the new one is placed by Flink's own rule (fork: "rest flink").
# Flink's default keeps its R3 runs: for STOCK the two modes are the same thing.
R4_ARMS="${R4_ARMS:-V4 BANDIT}"
# R5 (2026-11-12, after the professor: "the contribution is adaptive scheduling"): SARSA + bandit with
# the bandit acting ONLY at rescales — the rescale restarts the job anyway, so deciding where the
# parallelism changes costs no extra restart; between rescales SARSA's placement is left alone (in R4
# the bandit's exploration on a good placement cost more than it fixed). Rule fixed before any R5 run:
# candidates = the placement in force with one heavy subtask more/less on each machine class, valued
# by the bandit's predicted() (measured, else optimistic by machine speed), no move cost.
R5_ARMS="${R5_ARMS:-BANDIT}"
# H (2026-11-20, the reviewer's open question): SARSA against a HAND-WRITTEN RULE fed the same
# attributes (HEUR: heavy+disk -> fastest machine with a normal disk; heavy -> fastest; light ->
# slowest; same decision order). Constant load, both arms rotated in the SAME session (SARSA is run
# again rather than compared with block A's runs from October). Declared comparison: SARSA vs HEUR
# on delivery, p50 latency and backpressure, one family per query (no Bonferroni across metrics,
# as in the thesis). ~10 runs x ~17 min per query.
# From Q8 on only HEUR is run (Vicente, 2026-11-20 19:45, to free the cluster sooner): report_extra.py
# then compares it with block A's SARSA runs (same table, same conditions), labelled ACROSS SESSIONS.
# Q5 and Q3 ran both arms in the same session.
H_ARMS="${H_ARMS:-HEUR}"
# T5 (2026-11-20, q5 only): the Q5 table retrained without the one-subtask episodes
# (NOPINS=1 scripts/run-trainings.sh) against the original Q5 table, on Q5, constant load, rotated
# in the same session. Same conditions as phase 1 (block G), 5 runs each.
T5_TABLE="${T5_TABLE:-results/characterizer/q5-v4-cpu2105-r4000-ucb-nopins.json}"
# RH (2026-11-20): block H under block R4's conditions — the same sine and common autoscaler (heavy
# operator 1-3 subtasks) with --rescale-place keep: the running subtasks keep their machine and
# Flink's own rule places the new one. Only HEUR is run (Vicente, 2026-11-20: half the cluster time);
# report_extra.py compares it with block R4's SARSA runs of 2026-11-12, labelled ACROSS SESSIONS.
# RH_ARMS="V4 HEUR" runs SARSA again in the same session instead.
RH_ARMS="${RH_ARMS:-HEUR}"
# S (2026-11-21): the table retrained with SARSA(lambda) until convergence (SARSA_LAMBDA=1
# scripts/run-trainings.sh on the selected query), evaluated as block A/C: constant load, 5 runs,
# arm V4_ALT. report_extra.py compares it with block A's SARSA (same conditions, ACROSS SESSIONS).
# SV and SR: the same table under block V's sine (no rescaling) and block R4's sine + autoscaler
# (running subtasks keep their machine, Flink places the new one), 5 runs each; compared with SARSA
# of blocks V and R4. Default table: the one at the episode where the stopping rule first held (68).
S_TABLE="${S_TABLE:-results/characterizer/q3-v4-cpu2105-r40000-sarsalam-ep68.json}"
S_ARMS="${S_ARMS:-V4_ALT}"

# rate, JOB_WINDOW, the heavy operator (what the autoscaler scales), sine low and high (the peak
# goes past the best placement's capacity at parallelism 2; Q6 collapses for every placement
# above ~110000, so its peak stays short of that)
case "$Q" in
    q3)  RATE=40000; WIN=10;     HEAVY=q3-state-join;   LO=20000; HI=50000 ;;   # 40000 since 2026-10-24
    q5)  RATE=4000;  WIN="60:1"; HEAVY=hot-items-count; LO=2000;  HI=5000 ;;
    q6)  RATE=95000; WIN=10;     HEAVY=q6-winning-bids; LO=47500; HI=105000 ;;
    q8)  RATE=20000; WIN=10;     HEAVY=new-users-join;  LO=10000; HI=25000 ;;
    q11) RATE=95000; WIN=10;     HEAVY=q11-sessions;    LO=47500; HI=118750 ;;
    *) echo "consulta desconocida: $Q" >&2; exit 2 ;;
esac
OUT="$ROOT_DIR/results/sessions/$Q"
mkdir -p "$OUT"
LOG="$OUT/session.log"

table_for() { ls "$ROOT_DIR"/results/characterizer/"$1"-v4-cpu2105-r*-ucb.json 2>/dev/null | head -1 \
    | sed "s|^$ROOT_DIR/||"; }

tables_arms() {        # V4_<Qn> for every query with a trained table (this one's own included)
    local a=""
    for o in $ALL; do
        if [ -n "$(table_for "$o")" ]; then
            a="$a V4_$(echo "$o" | tr 'q' 'Q')"
        else
            echo "  ! sin tabla entrenada de $o: V4_$o queda fuera del bloque G" | tee -a "$LOG" >&2
        fi
    done
    echo "$a"
}

own=$(table_for "$Q")
[ -n "$own" ] || { echo "ERROR: falta la tabla entrenada de $Q" >&2; exit 2; }

echo "==========================================" | tee -a "$LOG"
echo "  Sesión $Q   tasa $RATE   sinusoide $LO-$HI (periodo $((PERIOD / 60)) min)   bloques: $BLOCKS" | tee -a "$LOG"
echo "  tabla propia: $own   operador escalado en R: $HEAVY" | tee -a "$LOG"
echo "  inicio $(date '+%d-%m %H:%M')" | tee -a "$LOG"
echo "==========================================" | tee -a "$LOG"

run_block() {          # name arms runs dist duration measure_last [extra env assignments...]
    local name="$1" arms="$2" runs="$3" dist="$4" dur="$5" last="$6"
    shift 6
    if [ -f "$OUT/block-$name.done" ]; then
        echo "## bloque $name ya terminado ($(cat "$OUT/block-$name.done")) — se omite" | tee -a "$LOG"
        return
    fi
    # FRESH PODS BEFORE EVERY BLOCK (2026-11-24). Two blocks run back to back (SRB q5, SVB q3)
    # each lost delivery run after run (100,84,75,81,66 and 91,88,85,83,79; p 0.019 and 0.009 for
    # a within-block slope), with the same placement delivering less late in the block; after
    # restarting MinIO and the TaskManagers the next block oscillated (81,90,85,88). MinIO's memory
    # grew within a run (0.3 -> 1.0 GB) with the node at 82% of 7 GiB. The JobManager is left alone
    # (its restarts have lost the uploaded JAR before). RESET_PODS=0 turns it off.
    if [ "${RESET_PODS:-1}" = 1 ]; then
        local ns=flink before d i n s
        before=$(kubectl exec -n $ns deploy/flink-jobmanager -- curl -s -m 10 localhost:8081/overview 2>/dev/null \
                 | python3 -c "import json,sys; print(json.load(sys.stdin)['slots-total'])" 2>/dev/null)
        echo "## reinicio de MinIO y TaskManagers antes del bloque $name ($(date '+%d-%m %H:%M'); slots antes: ${before:-?})" | tee -a "$LOG"
        kubectl rollout restart deployment/minio deployment/flink-tm-fast deployment/flink-tm-medium \
            deployment/flink-tm-slow -n $ns >>"$LOG" 2>&1
        for d in minio flink-tm-fast flink-tm-medium flink-tm-slow; do
            kubectl rollout status deployment/$d -n $ns --timeout=600s >>"$LOG" 2>&1 \
                || echo "## ! $d no quedó listo" | tee -a "$LOG"
        done
        for i in $(seq 1 60); do          # old pods gone and every slot registered again
            n=$(kubectl get pods -n $ns --no-headers 2>/dev/null | grep -c Terminating)
            s=$(kubectl exec -n $ns deploy/flink-jobmanager -- curl -s -m 10 localhost:8081/overview 2>/dev/null \
                | python3 -c "import json,sys; o=json.load(sys.stdin); print(o['taskmanagers'], o['slots-total'])" 2>/dev/null)
            [ "$n" = 0 ] && [ "${s%% *}" = 3 ] && { [ -z "$before" ] || [ "${s##* }" = "$before" ]; } && break
            sleep 10
        done
        sleep 30
        echo "## pods listos: TMs y slots ${s:-?} ($(date '+%d-%m %H:%M'))" | tee -a "$LOG"
    fi
    echo "## bloque $name: $arms  x$runs  $dist  ${dur}s (medidos ${last}s)  $*  ($(date '+%d-%m %H:%M'))" | tee -a "$LOG"
    env "$@" ARMS="$arms" RUNS="$runs" QUERY="$Q" RATE="$RATE" DIST="$dist" DURATION="$dur" \
        JOB_WINDOW="$WIN" MEASURE_LAST="$last" \
        "$SCRIPT_DIR/run-monitor-campaign.sh" 2>&1 | tee "$OUT/block-$name.log"
    local camp
    camp=$(grep -o "results/monitor-campaign/[0-9-]*" "$OUT/block-$name.log" | tail -1)
    if [ -n "$camp" ] && [ -f "$ROOT_DIR/$camp/summary.txt" ]; then
        echo "$camp" > "$OUT/block-$name.done"
        echo "## bloque $name terminado -> $camp ($(date '+%d-%m %H:%M'))" | tee -a "$LOG"
    else
        echo "## bloque $name SIN resumen: no se marca como terminado" | tee -a "$LOG"
    fi
}

for b in $BLOCKS; do
    if [ "$b" != G ] && [ "$b" != GX ]; then
        [ -f "$SELECTED" ] || { echo "ERROR: falta $SELECTED — corre G en todas las queries y scripts/select_v4.py" | tee -a "$LOG" >&2; exit 2; }
        read -r SEL SEL_ARM SEL_SCORE < "$SELECTED"
        echo "  v4 seleccionado: $SEL  ($SEL_ARM, peor posición entre queries $SEL_SCORE)" | tee -a "$LOG"
    fi
    case "$b" in
        G) run_block G "$(tables_arms) V4_PRIOR" "$G_RUNS" CONSTANT 960 600 ;;
        GX) [ -n "$G_EXTRA_ARMS" ] || { echo "GX necesita G_EXTRA_ARMS (p. ej. V4_Q3)" | tee -a "$LOG"; continue; }
            run_block GX "$G_EXTRA_ARMS" "$G_RUNS" CONSTANT 960 600 ;;
        A) run_block A "STOCK V4 STOCK_BANDIT BANDIT" 5 CONSTANT 960 600 QTABLE="$SEL" ;;
        A2) run_block A2 "$A2_ARMS" 5 CONSTANT 960 600 QTABLE="$SEL" ;;
        V) run_block V "STOCK V4 STOCK_BANDIT BANDIT" 5 "SINE:$PERIOD:$LO,$HI" $((360 + PERIOD)) "$PERIOD" QTABLE="$SEL" ;;
        VX) [ -n "$V_EXTRA_ARMS" ] || { echo "VX necesita V_EXTRA_ARMS (p. ej. STOCK_BANDIT)" | tee -a "$LOG"; continue; }
            run_block VX "$V_EXTRA_ARMS" 5 "SINE:$PERIOD:$LO,$HI" $((360 + PERIOD)) "$PERIOD" QTABLE="$SEL" ;;
        R) run_block R "STOCK V4 BANDIT V4_PRIOR_BANDIT" 5 "SINE:$PERIOD:$LO,$HI" $((360 + PERIOD)) "$PERIOD" \
               QTABLE="$SEL" MONITOR_ARGS="--autoscale --scale-vertex $HEAVY --kmin 1 --kmax 3 --forecast 180" ;;
        V2) run_block V2 "$V2_ARMS" 5 "SINE:$PERIOD:$LO,$HI" $((360 + PERIOD)) "$PERIOD" QTABLE="$SEL" ;;
        R2) run_block R2 "$R2_ARMS" 5 "SINE:$PERIOD:$LO,$HI" $((360 + PERIOD)) "$PERIOD" \
               QTABLE="$SEL" MONITOR_ARGS="--autoscale --scale-vertex $HEAVY --kmin 1 --kmax 3 --forecast 180" ;;
        R3) run_block R3 "$R3_ARMS" 5 "SINE:$PERIOD:$LO,$HI" $((360 + PERIOD)) "$PERIOD" \
               QTABLE="$SEL" MONITOR_ARGS="--autoscale --scale-vertex $HEAVY --kmin 1 --kmax 3 --forecast 180 --rescale-place flink" ;;
        R4) run_block R4 "$R4_ARMS" 5 "SINE:$PERIOD:$LO,$HI" $((360 + PERIOD)) "$PERIOD" \
               QTABLE="$SEL" MONITOR_ARGS="--autoscale --scale-vertex $HEAVY --kmin 1 --kmax 3 --forecast 180 --rescale-place keep" ;;
        R5) run_block R5 "$R5_ARMS" 5 "SINE:$PERIOD:$LO,$HI" $((360 + PERIOD)) "$PERIOD" \
               QTABLE="$SEL" MONITOR_ARGS="--autoscale --scale-vertex $HEAVY --kmin 1 --kmax 3 --forecast 180 --rescale-place bandit" ;;
        H) run_block H "$H_ARMS" 5 CONSTANT 960 600 QTABLE="$SEL" ;;
        RH) run_block RH "$RH_ARMS" 5 "SINE:$PERIOD:$LO,$HI" $((360 + PERIOD)) "$PERIOD" \
               QTABLE="$SEL" MONITOR_ARGS="--autoscale --scale-vertex $HEAVY --kmin 1 --kmax 3 --forecast 180 --rescale-place keep" ;;
        S) [ -f "$ROOT_DIR/$S_TABLE" ] || { echo "S necesita $S_TABLE (SARSA_LAMBDA=1 QUERIES=q3 scripts/run-trainings.sh)" | tee -a "$LOG"; continue; }
           run_block S "$S_ARMS" 5 CONSTANT 960 600 QTABLE="$SEL" ALT_QTABLE="$S_TABLE" ;;
        SV) [ -f "$ROOT_DIR/$S_TABLE" ] || { echo "SV necesita $S_TABLE" | tee -a "$LOG"; continue; }
            run_block SV "$S_ARMS" 5 "SINE:$PERIOD:$LO,$HI" $((360 + PERIOD)) "$PERIOD" QTABLE="$SEL" ALT_QTABLE="$S_TABLE" ;;
        SR) [ -f "$ROOT_DIR/$S_TABLE" ] || { echo "SR necesita $S_TABLE" | tee -a "$LOG"; continue; }
            run_block SR "$S_ARMS" 5 "SINE:$PERIOD:$LO,$HI" $((360 + PERIOD)) "$PERIOD" \
               QTABLE="$SEL" ALT_QTABLE="$S_TABLE" MONITOR_ARGS="--autoscale --scale-vertex $HEAVY --kmin 1 --kmax 3 --forecast 180 --rescale-place keep" ;;
        # SB / SVB / SRB: the same three cases for SARSA(lambda) + bandit (arm BANDIT_ALT), run after
        # S / SV / SR so the decision on retraining does not wait for the bandit (Vicente, 11-22).
        SB) [ -f "$ROOT_DIR/$S_TABLE" ] || { echo "SB necesita $S_TABLE" | tee -a "$LOG"; continue; }
            run_block SB BANDIT_ALT 5 CONSTANT 960 600 QTABLE="$SEL" ALT_QTABLE="$S_TABLE" ;;
        SVB) [ -f "$ROOT_DIR/$S_TABLE" ] || { echo "SVB necesita $S_TABLE" | tee -a "$LOG"; continue; }
            run_block SVB BANDIT_ALT 5 "SINE:$PERIOD:$LO,$HI" $((360 + PERIOD)) "$PERIOD" QTABLE="$SEL" ALT_QTABLE="$S_TABLE" ;;
        SRB) [ -f "$ROOT_DIR/$S_TABLE" ] || { echo "SRB necesita $S_TABLE" | tee -a "$LOG"; continue; }
            run_block SRB BANDIT_ALT 5 "SINE:$PERIOD:$LO,$HI" $((360 + PERIOD)) "$PERIOD" \
               QTABLE="$SEL" ALT_QTABLE="$S_TABLE" MONITOR_ARGS="--autoscale --scale-vertex $HEAVY --kmin 1 --kmax 3 --forecast 180 --rescale-place keep" ;;
        T5) [ "$Q" = q5 ] || { echo "T5 es solo para q5" | tee -a "$LOG"; continue; }
            [ -f "$ROOT_DIR/$T5_TABLE" ] || { echo "T5 necesita $T5_TABLE (NOPINS=1 QUERIES=q5 scripts/run-trainings.sh)" | tee -a "$LOG"; continue; }
            run_block T5 "V4_Q5 V4_ALT" 5 CONSTANT 960 600 ALT_QTABLE="$T5_TABLE" ;;
        *) echo "bloque desconocido: $b" | tee -a "$LOG" ;;
    esac
done
echo "fin de la sesión $Q ($(date '+%d-%m %H:%M'))" | tee -a "$LOG"
echo "" | tee -a "$LOG"
# The query's report: every finished block, the declared comparisons -> results/sessions/<q>/report.md
python3 "$SCRIPT_DIR/report_session.py" "$Q" 2>&1 | tee -a "$LOG"
# Blocks H and T5 (2026-11-20) are reported apart, outside the thesis' families.
case " $BLOCKS " in *" H "*|*" T5 "*|*" RH "*|*" S "*|*" SV "*|*" SR "*|*" SB "*|*" SVB "*|*" SRB "*) python3 "$SCRIPT_DIR/report_extra.py" "$Q" 2>&1 | tee -a "$LOG" ;; esac

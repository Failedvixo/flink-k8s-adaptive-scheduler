#!/bin/bash
# ============================================
# Train one v4 table per query, at its campaign rate, one after the other
# ============================================
#
# WHY (2026-10-20). The generalisation protocol agreed with the professor trains v4 on ONE query
# and evaluates it on the others, rotating over the five CAPSys queries; all five tables must be
# ready before the per-query sessions start. Same recipe as the Q8 table of 2026-10-19 (from
# entrena-v4.log): run-placement-experiment.sh, arm RL with the characteriser, 30 reps of the
# schedule "wide -> 2*", warm-up 180 s + window 300 s, fast's disk at 5M, the heavy operator
# pinned to 1 subtask in a random half of the reps (RANDOM_PINS), the same four agent flags.
# Each query at its campaign rate (calibrated by fixed placements, scripts/run-plan-calibrations.sh):
# where the best placement at parallelism 2 keeps up and a bad one does not.
#
# Tables: results/characterizer/<query>-v4-cpu2105-r<rate>-ucb.json. An existing table is NOT
# overwritten: that query is skipped, so the script can be relaunched after an interruption.
#
# Usage:
#   scripts/run-trainings.sh                      # q8 q3 q5 q6 q11
#   QUERIES="q5 q6" scripts/run-trainings.sh
#   NOPINS=1 QUERIES=q5 scripts/run-trainings.sh  # Q5 retrained without the one-subtask episodes
#   SARSA_LAMBDA=1 QUERIES=q3 scripts/run-trainings.sh  # SARSA(lambda) until convergence (11-21)
#   RESUME=1 SARSA_LAMBDA=1 QUERIES=q3 scripts/run-trainings.sh  # ...continued past REPS_MAX
set -u

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
ROOT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
QUERIES="${QUERIES:-q8 q3 q5 q6 q11}"
LOG_DIR="${LOG_DIR:-$HOME/thesis-logs}"
REPS="${REPS:-30}"
# EXPLORATION BY UCB (2026-10-21). With epsilon-greedy (0.3 -> 0.05) the Q8 and Q3 tables never tried
# medium for the SECOND join — the state is reached late, after epsilon had decayed — and proposed
# fast+medium where medium x2 is best by 10-13 points (fixed-placement calibration). The same symptom
# --ucb was added for on 2026-09-29: it tries the least-visited actions first. 0.5 = the value of
# the 2026-09-30 training. Tables get the "-ucb" suffix; the epsilon ones stay as they are.
AGENT_UCB="${AGENT_UCB:-0.5}"
# WITHOUT THE ONE-SUBTASK EPISODES (2026-11-20, the Q5 diagnosis). The Q5 table failed on its own
# query because the episodes with the heavy operator pinned to ONE subtask (RANDOM_PINS) share the
# state that decides where its first subtask goes, and diluted what the two-subtask episodes showed.
# NOPINS=1 trains only at the evaluation parallelism (no RANDOM_PINS) and writes "<...>-ucb-nopins.json",
# so the evaluated table is never overwritten.
NOPINS="${NOPINS:-0}"
# SARSA(lambda) UNTIL IT CONVERGES (2026-11-21, the professor's priority). SARSA_LAMBDA=1 trains with
# the corrected rule — successor = the next decision of the SAME plan, terminal reward carried back
# by eligibility traces (characterizer_agent.py --update inplan) — step 1/n(s,a), reward against the
# requested rate (a fixed reference), and stops when the plan a frozen evaluation would apply has
# not changed for CONV_K credited episodes with values moving less than CONV_TOL (at least 30
# episodes; no cap: segments of REPS_MAX reps until it converges). Everything else as the tables of the thesis (UCB 0.5, pins,
# rate, state). Table: <query>-v4-cpu2105-r<rate>-sarsalam.json.
SARSA_LAMBDA="${SARSA_LAMBDA:-0}"
LAMBDA="${LAMBDA:-0.9}"
CONV_K="${CONV_K:-8}"
CONV_TOL="${CONV_TOL:-0.02}"
REPS_MAX="${REPS_MAX:-90}"
# RESUME=1 (2026-11-21): continue a SARSA_LAMBDA table that stopped at REPS_MAX without converging.
# The agent loads Q AND the visit counts, so the 1/n steps and UCB carry on where they were; only the
# convergence streak restarts (conservative), and the 30-episode minimum is not asked again.
# The table is copied to <table>.before-resume-<time> first.
RESUME="${RESUME:-0}"

for q in $QUERIES; do
    # rate, JOB_WINDOW, heavy operator, submit width (wide enough that all 12 slots join the pool)
    # TRANSITION STEP (2026-10-23). Each rep goes <transition> -> 2: the restart at 2 is where the
    # fork applies the agent's plan, so the transition MUST land. Q6 has FIVE stages (two sources,
    # winning-bids, seller-avg, sink): at 3 it needs 15 slots of 12 and the rescale never landed —
    # the job stayed at 2, the PUT 2 was a no-op and the plan was never applied. Q6 steps DOWN to
    # 1 (5 slots) instead; submitting at 3 still brings all 12 slots into the pool.
    TRANS=""
    case "$q" in
        q3)  RATE=40000; WIN=10;     HEAVY=q3-state-join;   SUBMIT=3 ;;   # TTL 60 s; 40000 since 2026-10-24 (30000: only ~12 points between plans)
        q5)  RATE=4000;  WIN="60:1"; HEAVY=hot-items-count; SUBMIT=3 ;;
        q6)  RATE=95000; WIN=10;     HEAVY=q6-winning-bids; SUBMIT=3; TRANS=1 ;;
        q8)  RATE=20000; WIN=10;     HEAVY=new-users-join;  SUBMIT=3 ;;
        q11) RATE=95000; WIN=10;     HEAVY=q11-sessions;    SUBMIT=4 ;;
        *) echo "consulta desconocida: $q" >&2; continue ;;
    esac
    TABLE="results/characterizer/$q-v4-cpu2105-r$RATE-ucb.json"
    PINS="$HEAVY:1 none"
    if [ "$NOPINS" = 1 ]; then
        TABLE="results/characterizer/$q-v4-cpu2105-r$RATE-ucb-nopins.json"
        PINS=""
    fi
    REPS_Q="$REPS"; RULE_ARGS=""; SUFFIX="$([ "$NOPINS" = 1 ] && echo -nopins)"
    if [ "$SARSA_LAMBDA" = 1 ]; then
        TABLE="results/characterizer/$q-v4-cpu2105-r$RATE-sarsalam$SUFFIX.json"
        REPS_Q="$REPS_MAX"; SUFFIX="-sarsalam$SUFFIX"
        RULE_ARGS="--update inplan --gamma 1 --lam $LAMBDA --alpha-schedule visits --reward-ref $RATE --converge-window $CONV_K --converge-tol $CONV_TOL --min-episodes 30"
    fi
    if [ -f "$ROOT_DIR/$TABLE" ] && [ "$RESUME" = 1 ] && [ "$SARSA_LAMBDA" = 1 ]; then
        cp -p "$ROOT_DIR/$TABLE" "$ROOT_DIR/$TABLE.before-resume-$(date +%Y%m%d-%H%M)"
        RULE_ARGS="${RULE_ARGS/--min-episodes 30/--min-episodes 0}"
        echo "################ $q: se CONTINÚA $TABLE (copia en $TABLE.before-resume-*)"
    elif [ -f "$ROOT_DIR/$TABLE" ]; then
        echo "################ $q: ya existe $TABLE — se omite"
        continue
    fi
    echo "################ $q a $RATE ev/s -> $TABLE  ($(date '+%d-%m %H:%M'))"
    # UNTIL IT CONVERGES (2026-11-21, Vicente: "the limits are no use"). With SARSA_LAMBDA=1 the
    # training runs in SEGMENTS of REPS_MAX reps (one Flink job each, so the job length stays
    # bounded) and a new segment continues the same table — Q and visit counts — until the agent
    # writes converged.txt. It stops early only if a segment adds no episode at all (the table
    # was not touched: cluster or job failure), which looping would never fix.
    SEG=0
    while :; do
        SEG=$((SEG + 1))
        MARK="$(mktemp)"
        BEFORE=$(stat -c %Y "$ROOT_DIR/$TABLE" 2>/dev/null || echo 0)
        [ "$SEG" -gt 1 ] && echo "################ $q: tramo $SEG ($(date '+%d-%m %H:%M'))"
        (cd "$ROOT_DIR" && \
         TM_DEPLOYMENTS="flink-tm-fast:1 flink-tm-medium:1 flink-tm-slow:1" WIDE_HOLD=120 \
         CHARACTERISER=1 ARMS=RL JOB_CLASS=com.thesis.benchmark.nexmark.ref.RefNexmarkJob \
         QUERY="$q" RATE="$RATE" DIST=CONSTANT JOB_WINDOW="$WIN" MAX_EVENT_AGE=5000 \
         SUBMIT_PAR="$SUBMIT" TARGET_PAR=2 SCHEDULE="${TRANS:-$SUBMIT} 2*" REPS="$REPS_Q" \
         WARMUP=180 WINDOW=300 SLOT_SHARING=PER_STAGE DISK_LIMIT="fast:5M" \
         AGENT_QTABLE="$TABLE" AGENT_UCB="$AGENT_UCB" \
         AGENT_ARGS_RL="--machine-load --disk-suffix .rocksdb_compact_write_bytes --disk-floor 1e6 --latency-source record $RULE_ARGS" \
         RANDOM_PINS="$PINS" \
           scripts/run-placement-experiment.sh) 2>&1 | tee -a "$LOG_DIR/entrena-v4-$q-cpu2105-ucb$SUFFIX.log"
        [ "$SARSA_LAMBDA" = 1 ] || { rm -f "$MARK"; break; }
        CONV=$(find "$ROOT_DIR/results/placement-experiment" -newer "$MARK" -name converged.txt 2>/dev/null | head -1)
        rm -f "$MARK"
        if [ -n "$CONV" ]; then
            echo "################ $q CONVERGIÓ en el tramo $SEG: $(head -1 "$CONV")  ($CONV)"
            break
        fi
        if [ "$(stat -c %Y "$ROOT_DIR/$TABLE" 2>/dev/null || echo 0)" = "$BEFORE" ]; then
            echo "################ $q: el tramo $SEG no agregó ningún episodio — se detiene (revisar el clúster)"
            break
        fi
        RULE_ARGS="${RULE_ARGS/--min-episodes 30/--min-episodes 0}"
        echo "################ $q: tramo $SEG terminado SIN converger — se continúa la misma tabla"
    done
    echo "################ $q terminado ($(date '+%d-%m %H:%M')): $(ls -la "$ROOT_DIR/$TABLE" 2>/dev/null || echo 'SIN TABLA')"
done

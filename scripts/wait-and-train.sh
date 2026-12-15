#!/bin/bash
# ============================================
# Wait for the training in progress to finish, then train the remaining queries
# ============================================
#
# WHY (2026-10-21). The five v4 trainings take ~8.5 h each and are launched one per query; this
# chains the rest behind the one already running (from another console), so the cluster does not
# sit idle overnight. It waits while any run-placement-experiment.sh / run-trainings.sh is alive,
# then gives the JobManager a minute to cancel the finished job, and runs run-trainings.sh with
# QUERIES (each query logs to ~/thesis-logs/entrena-v4-<q>-cpu2105.log, and a query whose table
# already exists is skipped).
#
# Usage (foreground, in a second console):
#   scripts/wait-and-train.sh                          # q3 q5 q6 q11 after the current one
#   QUERIES="q5 q6" scripts/wait-and-train.sh
set -u

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
export QUERIES="${QUERIES:-q3 q5 q6 q11}"

busy() {
    pgrep -f "scripts/run-placement-experiment\.sh" >/dev/null 2>&1 \
        || pgrep -f "scripts/run-trainings\.sh" >/dev/null 2>&1
}

if busy; then
    echo "[$(date '+%d-%m %H:%M')] hay un entrenamiento en curso; espero a que termine para seguir con: $QUERIES"
    while busy; do sleep 60; done
    echo "[$(date '+%d-%m %H:%M')] terminó; espero 60 s a que el job se cancele"
    sleep 60
else
    echo "[$(date '+%d-%m %H:%M')] no hay entrenamiento en curso; empiezo ya con: $QUERIES"
fi

"$SCRIPT_DIR/run-trainings.sh"
echo "[$(date '+%d-%m %H:%M')] entrenamientos terminados: $QUERIES"
ls -la "$SCRIPT_DIR/../results/characterizer/"*-v4-cpu2105-r*.json

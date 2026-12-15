#!/usr/bin/env python3
"""Convergence of a SARSA(lambda) training, recomputed offline from its episode log (2026-11-22).

Replays the training's updates (same plans, same rps -> the same table; the script checks it
against the live table) and, after every credited episode, the plan a FROZEN evaluation would
apply (min_visits 3) for every decision order seen, keyed by the profiles in decision order.
The first training (21-11) ran with the key as a multiset of profiles, whose inputs were refreshed
every epoch, so measurement noise changed the decision order and could reset the counter; this
script gives the counter with the corrected key. Read-only: it never touches the cluster.

Usage:
  scripts/convergence_check.py results/placement-experiment/20261121-173950 40000 \
      results/characterizer/q3-v4-cpu2105-r40000-sarsalam.json [K=8] [TOL=0.02] [LAMBDA=0.9]
"""
import sys, csv, glob, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); import characterizer_agent as ca
RUN, RATE, TABLE = sys.argv[1], float(sys.argv[2]), sys.argv[3]
K = int(sys.argv[4]) if len(sys.argv) > 4 else 8
TOL = float(sys.argv[5]) if len(sys.argv) > 5 else 0.02
LAM = float(sys.argv[6]) if len(sys.argv) > 6 else 0.9
rows = [r for f in sorted(glob.glob(f'{RUN}/RL/agent-episodes-*.csv')) for r in csv.DictReader(open(f))]
CAP = [2, 4, 6]
def states_for(order, chooser):
    room, heavy_on, out = list(CAP), [0, 0, 0], []
    for tag in order:
        L, D = tag
        allowed = [i for i, r in enumerate(room) if r > 0]
        mask = "".join(ca.room_bucket(room[i], CAP[i]) for i in range(3))
        s = f"load={L}|disk={D}|free={mask}|heavy=" + "".join(str(min(2, h)) for h in heavy_on)
        a = chooser(s, allowed)
        out.append((s, str(a))); room[a] -= 1
        if L == 'HIGH': heavy_on[a] += 1
    return tuple(out)
def tags(r):
    return tuple((t.split('|')[0][5:], t.split('|')[1][5:]) for t in (x.rsplit(':', 1)[0] for x in r['plan'].split()))
# check the state reconstruction against the log
ok = sum(states_for(tags(r), lambda s, al, it=iter(int(x.rsplit(':',1)[1]) for x in r['plan'].split()): next(it))
         == tuple((x.rsplit(':',1)[0], x.rsplit(':',1)[1]) for x in r['plan'].split()) for r in rows)
print(f"estados reconstruidos = registrados en {ok}/{len(rows)} planes")
agent = ca.SliceSarsa(0, 1.0, None, 0, alpha_visits=True)
greedy = ca.SliceSarsa(0, 0, None, 3); greedy.q, greedy.n = agent.q, agent.n
pending, orders, last, streak, ep = {}, [], None, 0, 0
for r in rows:
    w = r['slices']; plan = [(x.rsplit(':',1)[0], x.rsplit(':',1)[1]) for x in r['plan'].split()]
    if tuple(tags(r)) not in orders: orders.append(tuple(tags(r)))
    if r['credited'] == 'True' and w in pending:
        agent.update_plan(pending[w], float(r['rps']) / RATE - 1, LAM); ep += 1
        now = {o: states_for(o, lambda s, al: greedy.choose(s, al, 0)) for o in orders}
        vals = {p: agent.value(*p) for o in now for p in now[o]}
        moved = max((abs(v - last[1].get(p, 9)) for p, v in vals.items()), default=9) if last else 9
        same = last is not None and all(last[0].get(o) == now[o] for o in last[0])
        streak = streak + 1 if same and moved < TOL else 0
        print(f"  ep {ep:2d}: órdenes {len(now)}  plan voraz {'igual' if same else 'CAMBIA'}  max|dQ| {moved if moved < 9 else float('nan'):.3f}  estable {streak}/{K}")
        last = (now, vals)
    pending[w] = plan
d = json.load(open(TABLE))
print("dif. máx. con la tabla en vivo:", max(abs(agent.value(s, a) - v) for s, av in d["q"].items() for a, v in av.items()), "| pares:", sum(len(v) for v in agent.q.values()), "vs", sum(len(v) for v in d["q"].values()))
print(f"episodios acreditados {ep}; racha actual {streak}/{K}" + ("  -> CONVERGIDO (si ep >= 30)" if streak >= K else ""))

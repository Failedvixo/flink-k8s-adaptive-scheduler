# Bloques adicionales de Q8 (fuera de las familias de la tesis)

## Bloque H — Q8, carga constante  (`results/monitor-campaign/20261120-210418`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| Heurística (mismos atributos) | 5 | 98.9% | 8.7 s | 170 ms/s | 100.2% · 99.2% · 96.8% · 100.7% · 97.6% | new-users-jo mediumx2 |

SARSA frente a Heurística (mismos atributos) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):


## Bloque RH — Q8, sinusoide con reescalado (condiciones del bloque R4)  (`results/monitor-campaign/20261121-073259`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| Heurística (mismos atributos) | 5 | 88.2% | 10.8 s | 232 ms/s | 91.3% · 96.2% · 65.6% · 92.5% · 95.2% | new-users-jo mediumx1 |

SARSA frente a Heurística (mismos atributos) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):


## Bloque S — Q8, carga constante (condiciones del bloque C)  (`results/monitor-campaign/20261122-231713` + V4 del bloque C `results/monitor-campaign/20261025-223139`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| SARSA(λ) hasta converger | 5 | 99.5% | 8.4 s | 134 ms/s | 98.3% · 98.0% · 101.4% · 100.2% · 99.5% | new-users-jo mediumx2 |
| SARSA (regla de la tesis) (bloque C, otra sesión) | 5 | 97.3% | 9.1 s | 216 ms/s | 94.0% · 96.3% · 100.5% · 96.3% · 99.6% | new-users-jo mediumx2 |

SARSA(λ) hasta converger frente a SARSA (regla de la tesis) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):

**Comparación ENTRE SESIONES** (SARSA (regla de la tesis) viene del bloque C): la diferencia mezcla la política con cualquier cambio del clúster entre días.

- entrega: +2.2%, p=0.159 (n=5 vs 5)
- latencia p50: -8.2%, p=0.008 (n=5 vs 5) ✔
- backpressure: -38.1%, p=0.016 (n=5 vs 5) ✔

## Bloque SV — Q8, sinusoide sin reescalado (condiciones del bloque V)  (`results/monitor-campaign/20261125-085836` + V4 del bloque V `results/monitor-campaign/20261026-075800`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| SARSA(λ) hasta converger | 5 | 98.6% | 8.5 s | 147 ms/s | 99.0% · 96.2% · 100.2% · 97.4% · 100.3% | new-users-jo mediumx2 |
| SARSA (regla de la tesis) (bloque V, otra sesión) | 5 | 96.5% | 9.3 s | 238 ms/s | 96.6% · 94.4% · 100.2% · 97.2% · 94.4% | new-users-jo mediumx1+slowx1 |

SARSA(λ) hasta converger frente a SARSA (regla de la tesis) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):

**Comparación ENTRE SESIONES** (SARSA (regla de la tesis) viene del bloque V): la diferencia mezcla la política con cualquier cambio del clúster entre días.

- entrega: +2.1%, p=0.175 (n=5 vs 5)
- latencia p50: -8.9%, p=0.016 (n=5 vs 5) ✔
- backpressure: -38.2%, p=0.016 (n=5 vs 5) ✔

## Bloque SR — Q8, sinusoide con reescalado (condiciones del bloque R4)  (`results/monitor-campaign/20261125-113455` + V4 del bloque R4 `results/monitor-campaign/20261112-144847`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| SARSA(λ) hasta converger | 5 | 91.4% | 10.1 s | 204 ms/s | 94.0% · 100.2% · 98.3% · 70.6% · 93.7% | new-users-jo mediumx1 |
| SARSA (regla de la tesis) (bloque R4, otra sesión) | 5 | 94.5% | 9.8 s | 193 ms/s | 94.3% · 92.0% · 96.6% · 93.2% · 96.3% | new-users-jo mediumx2 |

SARSA(λ) hasta converger frente a SARSA (regla de la tesis) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):

**Comparación ENTRE SESIONES** (SARSA (regla de la tesis) viene del bloque R4): la diferencia mezcla la política con cualquier cambio del clúster entre días.

- entrega: -3.3%, p=0.865 (n=5 vs 5)
- latencia p50: +2.4%, p=0.984 (n=5 vs 5)
- backpressure: +5.6%, p=0.944 (n=5 vs 5)

## Bloque SB — Q8, carga constante (condiciones del bloque C)  (`results/monitor-campaign/20261123-094801` + BANDIT del bloque C `results/monitor-campaign/20261025-223139`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| SARSA(λ) + bandit | 5 | 87.0% | 11.9 s | 397 ms/s | 83.3% · 77.6% · 76.8% · 99.7% · 97.8% | new-users-jo mediumx2 |
| SARSA + bandit (regla de la tesis) (bloque C, otra sesión) | 5 | 93.5% | 10.5 s | 270 ms/s | 94.8% · 99.4% · 98.5% · 95.1% · 79.6% | new-users-jo mediumx2 |

SARSA(λ) + bandit frente a SARSA + bandit (regla de la tesis) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):

**Comparación ENTRE SESIONES** (SARSA + bandit (regla de la tesis) viene del bloque C): la diferencia mezcla la política con cualquier cambio del clúster entre días.

- entrega: -6.9%, p=0.397 (n=5 vs 5)
- latencia p50: +12.8%, p=0.484 (n=5 vs 5)
- backpressure: +47.5%, p=0.286 (n=5 vs 5)

## Bloque SVB — Q8, sinusoide sin reescalado (condiciones del bloque V)  (`results/monitor-campaign/20261124-070241` + BANDIT del bloque V `results/monitor-campaign/20261026-075800`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| SARSA(λ) + bandit | 5 | 92.9% | 10.0 s | 201 ms/s | 96.8% · 92.9% · 94.6% · 97.6% · 82.5% | new-users-jo mediumx2 |
| SARSA + bandit (regla de la tesis) (bloque V, otra sesión) | 5 | 86.3% | 12.1 s | 246 ms/s | 82.1% · 100.2% · 92.6% · 67.8% · 88.6% | new-users-jo mediumx2 |

SARSA(λ) + bandit frente a SARSA + bandit (regla de la tesis) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):

**Comparación ENTRE SESIONES** (SARSA + bandit (regla de la tesis) viene del bloque V): la diferencia mezcla la política con cualquier cambio del clúster entre días.

- entrega: +7.7%, p=0.333 (n=5 vs 5)
- latencia p50: -17.6%, p=0.302 (n=5 vs 5)
- backpressure: -18.2%, p=0.365 (n=5 vs 5)

## Bloque SRB — Q8, sinusoide con reescalado (condiciones del bloque R4)  (`results/monitor-campaign/20261124-093734` + BANDIT del bloque R4 `results/monitor-campaign/20261112-144847`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| SARSA(λ) + bandit | 5 | 92.8% | 10.0 s | 192 ms/s | 99.6% · 77.1% · 97.9% · 91.2% · 98.1% | new-users-jo mediumx1 |
| SARSA + bandit (regla de la tesis) (bloque R4, otra sesión) | 5 | 92.5% | 10.2 s | 212 ms/s | 92.1% · 94.3% · 94.9% · 84.8% · 96.3% | new-users-jo mediumx1 |

SARSA(λ) + bandit frente a SARSA + bandit (regla de la tesis) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):

**Comparación ENTRE SESIONES** (SARSA + bandit (regla de la tesis) viene del bloque R4): la diferencia mezcla la política con cualquier cambio del clúster entre días.

- entrega: +0.3%, p=0.968 (n=5 vs 5)
- latencia p50: -2.5%, p=0.849 (n=5 vs 5)
- backpressure: -9.4%, p=0.778 (n=5 vs 5)


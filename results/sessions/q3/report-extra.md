# Bloques adicionales de Q3 (fuera de las familias de la tesis)

## Bloque H — Q3, carga constante  (`results/monitor-campaign/20261120-173257`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| SARSA | 5 | 94.8% | 2.1 s | 452 ms/s | 91.3% · 95.3% · 94.6% · 96.3% · 96.4% | q3-state-joi mediumx1+slowx1 |
| Heurística (mismos atributos) | 5 | 97.5% | 0.9 s | 260 ms/s | 98.4% · 96.0% · 99.0% · 96.1% · 97.9% | q3-state-joi mediumx2 |

SARSA frente a Heurística (mismos atributos) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):

- entrega: -2.8%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- latencia p50: +134.7%, p=0.063 (n=5 vs 5)
- backpressure: +73.3%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)

## Bloque RH — Q3, sinusoide con reescalado (condiciones del bloque R4)  (`results/monitor-campaign/20261121-022326`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| Heurística (mismos atributos) | 5 | 85.1% | 2.0 s | 341 ms/s | 76.1% · 92.9% · 79.8% · 83.5% · 93.3% | q3-state-joi mediumx2 |

SARSA frente a Heurística (mismos atributos) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):


## Bloque S — Q3, carga constante (condiciones del bloque C)  (`results/monitor-campaign/20261123-010147` + V4 del bloque C `results/monitor-campaign/20261028-120937`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| SARSA(λ) hasta converger | 5 | 75.3% | 4.2 s | 606 ms/s | 58.6% · 63.7% · 61.1% · 95.8% · 97.3% | q3-state-joi fastx2 |
| SARSA (regla de la tesis) (bloque C, otra sesión) | 5 | 93.1% | 1.7 s | 419 ms/s | 91.5% · 91.4% · 93.3% · 95.6% · 93.9% | q3-state-joi mediumx1+slowx1 |

SARSA(λ) hasta converger frente a SARSA (regla de la tesis) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):

**Comparación ENTRE SESIONES** (SARSA (regla de la tesis) viene del bloque C): la diferencia mezcla la política con cualquier cambio del clúster entre días.

- entrega: -19.2%, p=0.167 (n=5 vs 5)
- latencia p50: +146.8%, p=0.167 (n=5 vs 5)
- backpressure: +44.5%, p=0.167 (n=5 vs 5)

## Bloque SV — Q3, sinusoide sin reescalado (condiciones del bloque V)  (`results/monitor-campaign/20261124-223707` + V4 del bloque V `results/monitor-campaign/20261028-190759`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| SARSA(λ) hasta converger | 5 | 80.0% | 2.9 s | 430 ms/s | 92.0% · 89.1% · 66.7% · 85.3% · 66.8% | q3-state-joi mediumx1+slowx1 |
| SARSA (regla de la tesis) (bloque V, otra sesión) | 5 | 91.1% | 1.8 s | 308 ms/s | 90.5% · 89.4% · 92.6% · 90.7% · 92.4% | q3-state-joi mediumx2 |

SARSA(λ) hasta converger frente a SARSA (regla de la tesis) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):

**Comparación ENTRE SESIONES** (SARSA (regla de la tesis) viene del bloque V): la diferencia mezcla la política con cualquier cambio del clúster entre días.

- entrega: -12.2%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- latencia p50: +67.8%, p=0.262 (n=5 vs 5)
- backpressure: +39.7%, p=0.119 (n=5 vs 5)

## Bloque SR — Q3, sinusoide con reescalado (condiciones del bloque R4)  (`results/monitor-campaign/20261125-011544` + V4 del bloque R4 `results/monitor-campaign/20261112-094132`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| SARSA(λ) hasta converger | 5 | 79.4% | 2.7 s | 398 ms/s | 86.1% · 70.7% · 74.7% · 90.0% · 75.7% | q3-state-joi mediumx1+slowx1 |
| SARSA (regla de la tesis) (bloque R4, otra sesión) | 5 | 81.2% | 2.9 s | 458 ms/s | 90.2% · 92.1% · 78.7% · 81.2% · 64.0% | q3-state-joi mediumx1+slowx2 |

SARSA(λ) hasta converger frente a SARSA (regla de la tesis) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):

**Comparación ENTRE SESIONES** (SARSA (regla de la tesis) viene del bloque R4): la diferencia mezcla la política con cualquier cambio del clúster entre días.

- entrega: -2.2%, p=0.786 (n=5 vs 5)
- latencia p50: -5.1%, p=0.913 (n=5 vs 5)
- backpressure: -13.1%, p=0.627 (n=5 vs 5)

## Bloque SB — Q3, carga constante (condiciones del bloque C)  (`results/monitor-campaign/20261123-080132` + BANDIT del bloque C `results/monitor-campaign/20261028-120937`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| SARSA(λ) + bandit | 5 | 94.7% | 1.2 s | 290 ms/s | 100.1% · 99.5% · 94.0% · 85.5% · 94.2% | q3-state-joi mediumx2 |
| SARSA + bandit (regla de la tesis) (bloque C, otra sesión) | 5 | 80.6% | 3.0 s | 492 ms/s | 78.2% · 81.5% · 75.3% · 82.3% · 85.8% | q3-state-joi mediumx2 |

SARSA(λ) + bandit frente a SARSA + bandit (regla de la tesis) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):

**Comparación ENTRE SESIONES** (SARSA + bandit (regla de la tesis) viene del bloque C): la diferencia mezcla la política con cualquier cambio del clúster entre días.

- entrega: +17.4%, p=0.016 (n=5 vs 5) ✔
- latencia p50: -60.1%, p=0.024 (n=5 vs 5) (p<0,05 sin corregir)
- backpressure: -41.1%, p=0.032 (n=5 vs 5) (p<0,05 sin corregir)

## Bloque SVB — Q3, sinusoide sin reescalado (condiciones del bloque V)  (`results/monitor-campaign/20261125-215547` + BANDIT del bloque V `results/monitor-campaign/20261028-190759`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| SARSA(λ) + bandit | 5 | 78.9% | 1.7 s | 331 ms/s | 77.3% · 81.8% · 83.0% · 73.8% · 78.4% | q3-state-joi mediumx2 |
| SARSA + bandit (regla de la tesis) (bloque V, otra sesión) | 5 | 77.1% | 2.8 s | 364 ms/s | 71.6% · 73.4% · 85.0% · 73.9% · 81.5% | q3-state-joi mediumx1+slowx1 |

SARSA(λ) + bandit frente a SARSA + bandit (regla de la tesis) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):

**Comparación ENTRE SESIONES** (SARSA + bandit (regla de la tesis) viene del bloque V): la diferencia mezcla la política con cualquier cambio del clúster entre días.

- entrega: +2.3%, p=0.548 (n=5 vs 5)
- latencia p50: -38.6%, p=0.040 (n=5 vs 5) (p<0,05 sin corregir)
- backpressure: -9.2%, p=0.405 (n=5 vs 5)

## Bloque SRB — Q3, sinusoide con reescalado (condiciones del bloque R4)  (`results/monitor-campaign/20261123-232053` + BANDIT del bloque R4 `results/monitor-campaign/20261112-094132`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| SARSA(λ) + bandit | 5 | 84.5% | 1.7 s | 329 ms/s | 81.0% · 90.2% · 85.0% · 87.8% · 78.7% | q3-state-joi fastx2+mediumx1 |
| SARSA + bandit (regla de la tesis) (bloque R4, otra sesión) | 5 | 83.1% | 2.4 s | 403 ms/s | 88.8% · 72.0% · 81.7% · 86.7% · 86.5% | q3-state-joi mediumx1+slowx2 |

SARSA(λ) + bandit frente a SARSA + bandit (regla de la tesis) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):

**Comparación ENTRE SESIONES** (SARSA + bandit (regla de la tesis) viene del bloque R4): la diferencia mezcla la política con cualquier cambio del clúster entre días.

- entrega: +1.7%, p=0.746 (n=5 vs 5)
- latencia p50: -27.2%, p=0.230 (n=5 vs 5)
- backpressure: -18.3%, p=0.198 (n=5 vs 5)


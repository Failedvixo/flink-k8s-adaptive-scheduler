# Bloques adicionales de Q6 (fuera de las familias de la tesis)

## Bloque H — Q6, carga constante  (`results/monitor-campaign/20261120-225135`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| Heurística (mismos atributos) | 5 | 99.7% | 2.6 s | 177 ms/s | 100.2% · 99.0% · 100.2% · 98.5% · 100.7% | q6-winning-b mediumx2 |

SARSA frente a Heurística (mismos atributos) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):


## Bloque RH — Q6, sinusoide con reescalado (condiciones del bloque R4)  (`results/monitor-campaign/20261121-100529`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| Heurística (mismos atributos) | 5 | 99.7% | 2.7 s | 64 ms/s | 100.5% · 97.2% · 100.9% · 99.5% · 100.6% | q6-winning-b fastx2 |

SARSA frente a Heurística (mismos atributos) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):


## Bloque S — Q6, carga constante (condiciones del bloque C)  (`results/monitor-campaign/20261123-024940` + V4 del bloque C `results/monitor-campaign/20261029-155213`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| SARSA(λ) hasta converger | 5 | 99.1% | 2.8 s | 185 ms/s | 100.5% · 98.3% · 96.3% · 101.3% · 99.3% | q6-winning-b mediumx2 |
| SARSA (regla de la tesis) (bloque C, otra sesión) | 5 | 97.0% | 4.1 s | 262 ms/s | 100.3% · 100.8% · 98.5% · 84.4% · 101.0% | q6-winning-b mediumx2 |

SARSA(λ) hasta converger frente a SARSA (regla de la tesis) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):

**Comparación ENTRE SESIONES** (SARSA (regla de la tesis) viene del bloque C): la diferencia mezcla la política con cualquier cambio del clúster entre días.

- entrega: +2.2%, p=0.794 (n=5 vs 5)
- latencia p50: -33.3%, p=0.214 (n=5 vs 5)
- backpressure: -29.4%, p=0.421 (n=5 vs 5)

## Bloque SV — Q6, sinusoide sin reescalado (condiciones del bloque V)  (`results/monitor-campaign/20261125-140857` + V4 del bloque V `results/monitor-campaign/20261029-225519`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| SARSA(λ) hasta converger | 5 | 99.7% | 2.5 s | 55 ms/s | 100.5% · 100.7% · 98.4% · 101.4% · 97.4% | q6-winning-b fastx2 |
| SARSA (regla de la tesis) (bloque V, otra sesión) | 5 | 92.2% | 5.5 s | 112 ms/s | 101.8% · 66.1% · 98.9% · 99.2% · 94.9% | q6-winning-b fastx1+mediumx1 |

SARSA(λ) hasta converger frente a SARSA (regla de la tesis) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):

**Comparación ENTRE SESIONES** (SARSA (regla de la tesis) viene del bloque V): la diferencia mezcla la política con cualquier cambio del clúster entre días.

- entrega: +8.1%, p=0.278 (n=5 vs 5)
- latencia p50: -55.0%, p=0.278 (n=5 vs 5)
- backpressure: -51.2%, p=0.476 (n=5 vs 5)

## Bloque SR — Q6, sinusoide con reescalado (condiciones del bloque R4)  (`results/monitor-campaign/20261125-164552` + V4 del bloque R4 `results/monitor-campaign/20261112-015624`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| SARSA(λ) hasta converger | 5 | 91.4% | 4.3 s | 126 ms/s | 97.6% · 97.0% · 82.8% · 81.2% · 98.6% | q6-winning-b mediumx2 |
| SARSA (regla de la tesis) (bloque R4, otra sesión) | 5 | 97.0% | 3.2 s | 110 ms/s | 95.4% · 99.5% · 97.2% · 100.2% · 93.0% | q6-winning-b mediumx2+slowx1 |

SARSA(λ) hasta converger frente a SARSA (regla de la tesis) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):

**Comparación ENTRE SESIONES** (SARSA (regla de la tesis) viene del bloque R4): la diferencia mezcla la política con cualquier cambio del clúster entre días.

- entrega: -5.8%, p=0.286 (n=5 vs 5)
- latencia p50: +33.3%, p=0.262 (n=5 vs 5)
- backpressure: +15.3%, p=0.722 (n=5 vs 5)

## Bloque SB — Q6, carga constante (condiciones del bloque C)  (`results/monitor-campaign/20261123-113503` + BANDIT del bloque C `results/monitor-campaign/20261029-155213`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| SARSA(λ) + bandit | 5 | 100.0% | 2.4 s | 100 ms/s | 101.4% · 99.0% · 99.9% · 100.5% · 99.1% | q6-winning-b mediumx2 |
| SARSA + bandit (regla de la tesis) (bloque C, otra sesión) | 5 | 97.8% | 3.4 s | 180 ms/s | 99.5% · 95.5% · 99.0% · 98.7% · 96.2% | q6-winning-b mediumx2 |

SARSA(λ) + bandit frente a SARSA + bandit (regla de la tesis) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):

**Comparación ENTRE SESIONES** (SARSA + bandit (regla de la tesis) viene del bloque C): la diferencia mezcla la política con cualquier cambio del clúster entre días.

- entrega: +2.2%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- latencia p50: -27.8%, p=0.016 (n=5 vs 5) ✔
- backpressure: -44.6%, p=0.143 (n=5 vs 5)

## Bloque SVB — Q6, sinusoide sin reescalado (condiciones del bloque V)  (`results/monitor-campaign/20261124-121046` + BANDIT del bloque V `results/monitor-campaign/20261029-225519`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| SARSA(λ) + bandit | 5 | 95.2% | 3.5 s | 77 ms/s | 100.5% · 101.2% · 97.2% · 79.5% · 97.4% | q6-winning-b fastx2 |
| SARSA + bandit (regla de la tesis) (bloque V, otra sesión) | 5 | 94.8% | 3.4 s | 76 ms/s | 72.4% · 100.0% · 100.0% · 100.7% · 101.0% | q6-winning-b fastx1+mediumx1 |

SARSA(λ) + bandit frente a SARSA + bandit (regla de la tesis) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):

**Comparación ENTRE SESIONES** (SARSA + bandit (regla de la tesis) viene del bloque V): la diferencia mezcla la política con cualquier cambio del clúster entre días.

- entrega: +0.4%, p=0.913 (n=5 vs 5)
- latencia p50: +2.5%, p=0.833 (n=5 vs 5)
- backpressure: +0.9%, p=1.000 (n=5 vs 5)

## Bloque SRB — Q6, sinusoide con reescalado (condiciones del bloque R4)  (`results/monitor-campaign/20261124-144616` + BANDIT del bloque R4 `results/monitor-campaign/20261112-015624`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| SARSA(λ) + bandit | 5 | 89.8% | 5.7 s | 160 ms/s | 67.3% · 92.8% · 95.0% · 93.7% · 100.3% | q6-winning-b mediumx3 |
| SARSA + bandit (regla de la tesis) (bloque R4, otra sesión) | 5 | 91.3% | 5.1 s | 120 ms/s | 101.2% · 94.2% · 66.4% · 100.0% · 94.6% | q6-winning-b fastx1+mediumx1 |

SARSA(λ) + bandit frente a SARSA + bandit (regla de la tesis) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):

**Comparación ENTRE SESIONES** (SARSA + bandit (regla de la tesis) viene del bloque R4): la diferencia mezcla la política con cualquier cambio del clúster entre días.

- entrega: -1.6%, p=0.690 (n=5 vs 5)
- latencia p50: +12.5%, p=0.516 (n=5 vs 5)
- backpressure: +32.9%, p=0.524 (n=5 vs 5)


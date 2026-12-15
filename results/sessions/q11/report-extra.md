# Bloques adicionales de Q11 (fuera de las familias de la tesis)

## Bloque H — Q11, carga constante  (`results/monitor-campaign/20261121-003855`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| Heurística (mismos atributos) | 5 | 95.7% | 3.4 s | 205 ms/s | 101.1% · 77.1% · 99.6% · 100.5% · 100.0% | q11-sessions fastx1+mediumx1 |

SARSA frente a Heurística (mismos atributos) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):


## Bloque RH — Q11, sinusoide con reescalado (condiciones del bloque R4)  (`results/monitor-campaign/20261121-124240`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| Heurística (mismos atributos) | 5 | 92.5% | 5.1 s | 347 ms/s | 94.0% · 100.4% · 80.8% · 99.3% · 88.3% | q11-sessions mediumx2+slowx1 |

SARSA frente a Heurística (mismos atributos) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):


## Bloque S — Q11, carga constante (condiciones del bloque C)  (`results/monitor-campaign/20261123-043352` + V4 del bloque C `results/monitor-campaign/20261030-193059`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| SARSA(λ) hasta converger | 5 | 78.7% | 8.3 s | 977 ms/s | 77.9% · 77.2% · 82.8% · 77.9% · 77.8% | q11-sessions mediumx2 |
| SARSA (regla de la tesis) (bloque C, otra sesión) | 5 | 100.0% | 2.3 s | 5 ms/s | 99.3% · 99.6% · 100.0% · 100.4% · 100.7% | q11-sessions fastx1+mediumx1 |

SARSA(λ) hasta converger frente a SARSA (regla de la tesis) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):

**Comparación ENTRE SESIONES** (SARSA (regla de la tesis) viene del bloque C): la diferencia mezcla la política con cualquier cambio del clúster entre días.

- entrega: -21.3%, p=0.008 (n=5 vs 5) ✔
- latencia p50: +263.1%, p=0.008 (n=5 vs 5) ✔
- backpressure: +20887.6%, p=0.008 (n=5 vs 5) ✔

## Bloque SV — Q11, sinusoide sin reescalado (condiciones del bloque V)  (`results/monitor-campaign/20261125-035404` + V4 del bloque V `results/monitor-campaign/20261031-022015`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| SARSA(λ) hasta converger | 5 | 88.3% | 4.5 s | 358 ms/s | 84.4% · 79.5% · 99.2% · 79.4% · 98.7% | q11-sessions mediumx2 |
| SARSA (regla de la tesis) (bloque V, otra sesión) | 5 | 99.8% | 2.6 s | 159 ms/s | 100.3% · 100.3% · 98.6% · 102.3% · 97.4% | q11-sessions fastx1+mediumx1 |

SARSA(λ) hasta converger frente a SARSA (regla de la tesis) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):

**Comparación ENTRE SESIONES** (SARSA (regla de la tesis) viene del bloque V): la diferencia mezcla la política con cualquier cambio del clúster entre días.

- entrega: -11.6%, p=0.063 (n=5 vs 5)
- latencia p50: +73.9%, p=0.167 (n=5 vs 5)
- backpressure: +124.9%, p=0.190 (n=5 vs 5)

## Bloque SR — Q11, sinusoide con reescalado (condiciones del bloque R4)  (`results/monitor-campaign/20261125-062521` + V4 del bloque R4 `results/monitor-campaign/20261113-010951`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| SARSA(λ) hasta converger | 5 | 81.9% | 5.8 s | 535 ms/s | 72.0% · 84.8% · 80.3% · 91.2% · 81.0% | q11-sessions fastx1+slowx2 |
| SARSA (regla de la tesis) (bloque R4, otra sesión) | 5 | 88.5% | 4.6 s | 392 ms/s | 99.5% · 76.9% · 98.2% · 77.4% · 90.5% | q11-sessions fastx1+mediumx1 |

SARSA(λ) hasta converger frente a SARSA (regla de la tesis) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):

**Comparación ENTRE SESIONES** (SARSA (regla de la tesis) viene del bloque R4): la diferencia mezcla la política con cualquier cambio del clúster entre días.

- entrega: -7.5%, p=0.278 (n=5 vs 5)
- latencia p50: +27.2%, p=0.183 (n=5 vs 5)
- backpressure: +36.6%, p=0.238 (n=5 vs 5)

## Bloque SB — Q11, carga constante (condiciones del bloque C)  (`results/monitor-campaign/20261123-131900` + BANDIT del bloque C `results/monitor-campaign/20261030-193059`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| SARSA(λ) + bandit | 5 | 100.1% | 2.3 s | 6 ms/s | 100.0% · 100.0% · 99.2% · 101.4% · 99.7% | q11-sessions fastx1+mediumx1 |
| SARSA + bandit (regla de la tesis) (bloque C, otra sesión) | 5 | 100.2% | 2.3 s | 17 ms/s | 100.0% · 99.6% · 100.4% · 100.3% · 100.7% | q11-sessions fastx1+mediumx1 |

SARSA(λ) + bandit frente a SARSA + bandit (regla de la tesis) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):

**Comparación ENTRE SESIONES** (SARSA + bandit (regla de la tesis) viene del bloque C): la diferencia mezcla la política con cualquier cambio del clúster entre días.

- entrega: -0.2%, p=0.722 (n=5 vs 5)
- latencia p50: -0.2%, p=0.119 (n=5 vs 5)
- backpressure: -62.6%, p=0.389 (n=5 vs 5)

## Bloque SVB — Q11, sinusoide sin reescalado (condiciones del bloque V)  (`results/monitor-campaign/20261124-015817` + BANDIT del bloque V `results/monitor-campaign/20261031-022015`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| SARSA(λ) + bandit | 5 | 99.5% | 2.9 s | 29 ms/s | 96.1% · 101.5% · 99.7% · 99.7% · 100.5% | q11-sessions fastx2 |
| SARSA + bandit (regla de la tesis) (bloque V, otra sesión) | 5 | 99.2% | 2.5 s | 66 ms/s | 98.8% · 100.0% · 97.7% · 101.4% · 98.3% | q11-sessions fastx1+mediumx1 |

SARSA(λ) + bandit frente a SARSA + bandit (regla de la tesis) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):

**Comparación ENTRE SESIONES** (SARSA + bandit (regla de la tesis) viene del bloque V): la diferencia mezcla la política con cualquier cambio del clúster entre días.

- entrega: +0.3%, p=0.833 (n=5 vs 5)
- latencia p50: +18.1%, p=0.373 (n=5 vs 5)
- backpressure: -56.3%, p=0.214 (n=5 vs 5)

## Bloque SRB — Q11, sinusoide con reescalado (condiciones del bloque R4)  (`results/monitor-campaign/20261124-043134` + BANDIT del bloque R4 `results/monitor-campaign/20261113-010951`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| SARSA(λ) + bandit | 5 | 95.7% | 3.1 s | 135 ms/s | 98.6% · 90.6% · 99.4% · 92.2% · 97.4% | q11-sessions fastx2 |
| SARSA + bandit (regla de la tesis) (bloque R4, otra sesión) | 5 | 90.4% | 4.0 s | 247 ms/s | 78.9% · 99.1% · 94.3% · 95.9% · 83.6% | q11-sessions fastx1+mediumx1 |

SARSA(λ) + bandit frente a SARSA + bandit (regla de la tesis) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):

**Comparación ENTRE SESIONES** (SARSA + bandit (regla de la tesis) viene del bloque R4): la diferencia mezcla la política con cualquier cambio del clúster entre días.

- entrega: +5.8%, p=0.286 (n=5 vs 5)
- latencia p50: -22.7%, p=0.413 (n=5 vs 5)
- backpressure: -45.2%, p=0.262 (n=5 vs 5)


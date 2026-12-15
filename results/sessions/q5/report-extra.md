# Bloques adicionales de Q5 (fuera de las familias de la tesis)

## Bloque H — Q5, carga constante  (`results/monitor-campaign/20261120-140335`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| SARSA | 5 | 98.3% | 2.9 s | 6 ms/s | 100.2% · 97.7% · 98.2% · 97.2% · 98.2% | hot-items-co fastx1+mediumx1 |
| Heurística (mismos atributos) | 5 | 98.8% | 3.1 s | 17 ms/s | 98.1% · 99.3% · 98.3% · 100.3% · 98.2% | hot-items-co fastx1+mediumx1 |

SARSA frente a Heurística (mismos atributos) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):

- entrega: -0.6%, p=0.373 (n=5 vs 5)
- latencia p50: -4.5%, p=0.437 (n=5 vs 5)
- backpressure: -63.6%, p=0.563 (n=5 vs 5)

## Bloque RH — Q5, sinusoide con reescalado (condiciones del bloque R4)  (`results/monitor-campaign/20261121-045932`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| Heurística (mismos atributos) | 5 | 87.2% | 8.1 s | 284 ms/s | 80.3% · 97.9% · 74.4% · 95.7% · 87.6% | hot-items-co fastx2+mediumx1 |

SARSA frente a Heurística (mismos atributos) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):


## Bloque T5 — Q5, carga constante  (`results/monitor-campaign/20261120-103234`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| Tabla de Q5 sin episodios de una subtarea | 5 | 54.4% | 20.1 s | 1000 ms/s | 54.8% · 50.9% · 56.7% · 54.5% · 55.2% | hot-items-co mediumx2 |
| Tabla de Q5 (original) | 5 | 46.3% | 24.9 s | 1000 ms/s | 48.3% · 45.9% · 44.8% · 45.7% · 46.8% | hot-items-co fastx1+slowx1 |

Tabla de Q5 sin episodios de una subtarea frente a Tabla de Q5 (original) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):

- entrega: +17.5%, p=0.008 (n=5 vs 5) ✔
- latencia p50: -19.5%, p=0.008 (n=5 vs 5) ✔
- backpressure: +0.0%, p=1.000 (n=5 vs 5)

## Bloque S — Q5, carga constante (condiciones del bloque C)  (`results/monitor-campaign/20261122-213057` + V4 del bloque C `results/monitor-campaign/20261027-083019`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| SARSA(λ) hasta converger | 5 | 68.9% | 15.2 s | 600 ms/s | 99.5% · 98.9% · 49.2% · 48.6% · 48.6% | hot-items-co mediumx1+slowx1 |
| SARSA (regla de la tesis) (bloque C, otra sesión) | 5 | 98.1% | 9.6 s | 630 ms/s | 98.1% · 98.2% · 98.5% · 97.5% · 98.0% | hot-items-co fastx1+mediumx1 |

SARSA(λ) hasta converger frente a SARSA (regla de la tesis) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):

**Comparación ENTRE SESIONES** (SARSA (regla de la tesis) viene del bloque C): la diferencia mezcla la política con cualquier cambio del clúster entre días.

- entrega: -29.7%, p=0.167 (n=5 vs 5)
- latencia p50: +58.3%, p=0.262 (n=5 vs 5)
- backpressure: -4.7%, p=0.984 (n=5 vs 5)

## Bloque SV — Q5, sinusoide sin reescalado (condiciones del bloque V)  (`results/monitor-campaign/20261124-172148` + V4 del bloque V `results/monitor-campaign/20261027-151911`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| SARSA(λ) hasta converger | 5 | 93.0% | 6.8 s | 362 ms/s | 95.2% · 87.9% · 92.8% · 91.2% · 97.7% | hot-items-co fastx1+mediumx1 |
| SARSA (regla de la tesis) (bloque V, otra sesión) | 5 | 92.5% | 6.6 s | 335 ms/s | 92.6% · 91.2% · 92.3% · 89.7% · 96.7% | hot-items-co fastx1+mediumx1 |

SARSA(λ) hasta converger frente a SARSA (regla de la tesis) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):

**Comparación ENTRE SESIONES** (SARSA (regla de la tesis) viene del bloque V): la diferencia mezcla la política con cualquier cambio del clúster entre días.

- entrega: +0.5%, p=0.817 (n=5 vs 5)
- latencia p50: +3.2%, p=0.619 (n=5 vs 5)
- backpressure: +7.8%, p=0.508 (n=5 vs 5)

## Bloque SR — Q5, sinusoide con reescalado (condiciones del bloque R4)  (`results/monitor-campaign/20261124-195956` + V4 del bloque R4 `results/monitor-campaign/20261112-195614`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| SARSA(λ) hasta converger | 5 | 77.5% | 12.1 s | 480 ms/s | 80.7% · 83.5% · 58.7% · 77.7% · 87.0% | hot-items-co fastx1+mediumx1+slowx1 |
| SARSA (regla de la tesis) (bloque R4, otra sesión) | 5 | 68.1% | 17.2 s | 591 ms/s | 76.6% · 79.5% · 59.8% · 42.6% · 82.3% | hot-items-co fastx1+mediumx1+slowx1 |

SARSA(λ) hasta converger frente a SARSA (regla de la tesis) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):

**Comparación ENTRE SESIONES** (SARSA (regla de la tesis) viene del bloque R4): la diferencia mezcla la política con cualquier cambio del clúster entre días.

- entrega: +13.8%, p=0.278 (n=5 vs 5)
- latencia p50: -29.5%, p=0.183 (n=5 vs 5)
- backpressure: -18.8%, p=0.444 (n=5 vs 5)

## Bloque SB — Q5, carga constante (condiciones del bloque C)  (`results/monitor-campaign/20261123-061641` + BANDIT del bloque C `results/monitor-campaign/20261027-083019`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| SARSA(λ) + bandit | 5 | 98.4% | 2.8 s | 0 ms/s | 97.6% · 97.9% · 99.6% · 98.6% · 98.3% | hot-items-co fastx1+mediumx1 |
| SARSA + bandit (regla de la tesis) (bloque C, otra sesión) | 5 | 90.4% | 10.0 s | 481 ms/s | 85.8% · 86.4% · 96.9% · 85.7% · 97.4% | hot-items-co fastx1+mediumx1 |

SARSA(λ) + bandit frente a SARSA + bandit (regla de la tesis) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):

**Comparación ENTRE SESIONES** (SARSA + bandit (regla de la tesis) viene del bloque C): la diferencia mezcla la política con cualquier cambio del clúster entre días.

- entrega: +8.8%, p=0.008 (n=5 vs 5) ✔
- latencia p50: -71.9%, p=0.008 (n=5 vs 5) ✔
- backpressure: -100.0%, p=0.008 (n=5 vs 5) ✔

## Bloque SVB — Q5, sinusoide sin reescalado (condiciones del bloque V)  (`results/monitor-campaign/20261123-152756` + BANDIT del bloque V `results/monitor-campaign/20261027-151911`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| SARSA(λ) + bandit | 5 | 86.1% | 6.9 s | 216 ms/s | 84.2% · 92.4% · 83.3% · 86.2% · 84.1% | hot-items-co fastx1+mediumx1 |
| SARSA + bandit (regla de la tesis) (bloque V, otra sesión) | 5 | 81.7% | 8.7 s | 364 ms/s | 83.1% · 81.5% · 81.7% · 82.0% · 80.4% | hot-items-co fastx1+mediumx1 |

SARSA(λ) + bandit frente a SARSA + bandit (regla de la tesis) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):

**Comparación ENTRE SESIONES** (SARSA + bandit (regla de la tesis) viene del bloque V): la diferencia mezcla la política con cualquier cambio del clúster entre días.

- entrega: +5.3%, p=0.008 (n=5 vs 5) ✔
- latencia p50: -20.6%, p=0.040 (n=5 vs 5) (p<0,05 sin corregir)
- backpressure: -40.6%, p=0.016 (n=5 vs 5) ✔

## Bloque SRB — Q5, sinusoide con reescalado (condiciones del bloque R4)  (`results/monitor-campaign/20261125-192228` + BANDIT del bloque R4 `results/monitor-campaign/20261112-195614`)

| Brazo | n | Entrega | Latencia p50 | Backpressure | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|
| SARSA(λ) + bandit | 5 | 88.5% | 7.7 s | 183 ms/s | 77.1% · 87.2% · 96.1% · 96.0% · 86.0% | hot-items-co fastx1+mediumx1 |
| SARSA + bandit (regla de la tesis) (bloque R4, otra sesión) | 5 | 82.2% | 9.6 s | 294 ms/s | 85.3% · 73.9% · 85.0% · 86.2% · 80.6% | hot-items-co fastx1+mediumx1 |

SARSA(λ) + bandit frente a SARSA + bandit (regla de la tesis) (permutación exacta; umbral con Bonferroni sobre 3 métricas: p < 0.0167):

**Comparación ENTRE SESIONES** (SARSA + bandit (regla de la tesis) viene del bloque R4): la diferencia mezcla la política con cualquier cambio del clúster entre días.

- entrega: +7.6%, p=0.175 (n=5 vs 5)
- latencia p50: -19.4%, p=0.111 (n=5 vs 5)
- backpressure: -37.7%, p=0.063 (n=5 vs 5)


# Resultados de la sesión q8

v4 seleccionado en la fase G (todas las queries) para A, V y R: `results/characterizer/q3-v4-cpu2105-r40000-ucb.json` (V4_Q3, peor posición entre queries 2.33; scripts/select_v4.py).

## Bloque C — constante, sin reescalado (incluye generalización)
campaña: `results/monitor-campaign/20261025-223139`

| Brazo | n | Entrega (10 min medidos) | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|
| Flink (por defecto) | 5 | 67.0% | 16.9 s | 23.8 s | 69.3% | 0.0 | 2 | 79.2% · 83.5% · 76.4% · 47.8% · 48.2% | new-users-jo slowx2 |
| SARSA | 5 | 97.3% | 9.1 s | 14.2 s | 91.2% | 1.0 | 2 | 94.0% · 96.3% · 100.5% · 96.3% · 99.6% | new-users-jo mediumx2 |
| Flink + bandit | 5 | 77.3% | 14.6 s | 21.6 s | 75.9% | 3.4 | 2 | 78.4% · 70.8% · 73.6% · 96.4% · 67.3% | new-users-jo fastx1+mediumx1 |
| SARSA + bandit | 5 | 93.5% | 10.5 s | 16.2 s | 88.8% | 2.0 | 2 | 94.8% · 99.4% · 98.5% · 95.1% · 79.6% | new-users-jo mediumx2 |

Entrega con desfase de reloj ESTIMADO (deriva mediana de la campaña; el monitor no registró ventanas): STOCK pasada 1.

Control de salida — registros/s que reciben los sinks (10 min medidos): STOCK 8377; V4 14069; STOCK_BANDIT 10673; BANDIT 13072. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 4 comparaciones el umbral es p < 0.0125):

- SARSA vs Flink (por defecto), entrega (10 min medidos): +45.3%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), entrega en carga máxima (descriptiva): +45.1%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), latencia: -46.0%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), latencia p99: -40.2%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), backpressure: -63.9%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), entrega toda la corrida: +31.6%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs SARSA, entrega (10 min medidos): -4.0%, p=0.389 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega en carga máxima (descriptiva): -4.2%, p=0.373 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia: +15.0%, p=0.270 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia p99: +13.7%, p=0.222 (n=5 vs 5)
- SARSA + bandit vs SARSA, backpressure: +24.5%, p=0.333 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega toda la corrida: -2.6%, p=0.405 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), entrega (10 min medidos): +15.3%, p=0.286 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): +14.8%, p=0.302 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), latencia: -13.6%, p=0.437 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), latencia p99: -9.1%, p=0.563 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), backpressure: -12.4%, p=0.532 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), entrega toda la corrida: +9.5%, p=0.476 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega (10 min medidos): +20.9%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink + bandit, entrega en carga máxima (descriptiva): +21.1%, p=0.032 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink + bandit, latencia: -28.1%, p=0.063 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia p99: -25.2%, p=0.063 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, backpressure: -48.8%, p=0.032 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink + bandit, entrega toda la corrida: +17.1%, p=0.056 (n=5 vs 5)

### Segunda sesión (A2): brazos agregados, sin repetir Flink por defecto
campaña: `results/monitor-campaign/20261107-031647`

| Brazo | n | Entrega (10 min medidos) | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|
| Flink (balanceo por tareas) | 5 | 82.3% | 12.7 s | 18.2 s | 82.8% | 0.0 | 2 | 95.5% · 98.6% · 97.4% · 59.5% · 60.7% | new-users-jo mediumx2 |

Control de salida — registros/s que reciben los sinks (10 min medidos): STOCK_TASKS 11063. Todas las corridas siguen emitiendo al final.

Comparaciones ENTRE SESIONES con Flink por defecto (sin referencia en la segunda sesión) (permutación exacta; con Bonferroni sobre 1 comparaciones el umbral es p < 0.0500):

- Flink (balanceo por tareas) vs Flink (por defecto), entrega (10 min medidos): +22.9%, p=0.254 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), entrega en carga máxima (descriptiva): +23.0%, p=0.254 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), latencia: -25.2%, p=0.278 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), latencia p99: -23.4%, p=0.206 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), backpressure: -34.6%, p=0.151 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), entrega toda la corrida: +19.4%, p=0.325 (n=5 vs 5)

Comparaciones ENTRE SESIONES con la propuesta (sin referencia en la segunda sesión) (permutación exacta; con Bonferroni sobre 2 comparaciones el umbral es p < 0.0250):

- SARSA vs Flink (balanceo por tareas), entrega (10 min medidos): +18.2%, p=0.214 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), entrega en carga máxima (descriptiva): +17.9%, p=0.246 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), latencia: -27.8%, p=0.421 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), latencia p99: -21.9%, p=0.333 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), backpressure: -44.8%, p=0.333 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), entrega toda la corrida: +10.2%, p=0.444 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega (10 min medidos): +13.5%, p=0.317 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega en carga máxima (descriptiva): +13.0%, p=0.341 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), latencia: -16.9%, p=0.405 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), latencia p99: -11.2%, p=0.468 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), backpressure: -31.3%, p=0.397 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega toda la corrida: +7.3%, p=0.476 (n=5 vs 5)

## Bloque G — constante, generalización
campaña: `results/monitor-campaign/20261024-011134`

| Brazo | n | Entrega (10 min medidos) | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|
| SARSA (Q5) | 3 | 54.1% | 21.0 s | 28.3 s | 62.7% | 1.0 | 2 | 57.2% · 54.1% · 51.0% | Map slowx2; new-users-jo fastx2 |
| SARSA (Q6) | 3 | 97.2% | 8.8 s | 13.8 s | 97.1% | 0.3 | 2 | 97.7% · 97.7% · 96.1% | new-users-jo mediumx2 |
| SARSA (Q8) | 3 | 97.1% | 9.2 s | 14.6 s | 94.1% | 1.0 | 2 | 98.0% · 97.9% · 95.4% | new-users-jo mediumx2 |
| SARSA (Q11) | 3 | 54.3% | 19.4 s | 27.1 s | 60.3% | 1.0 | 2 | 53.3% · 54.5% · 55.1% | Map slowx2; new-users-jo fastx2 |
| SARSA sin entrenar | 3 | 81.9% | 12.7 s | 19.2 s | 84.9% | 0.3 | 2 | 55.5% · 95.3% · 94.8% | new-users-jo mediumx2 |
| SARSA (Q3) | 3 | 98.7% | 8.9 s | 14.0 s | 91.8% | 1.0 | 2 | 99.1% · 98.1% · 99.0% | new-users-jo mediumx2 |

Control de salida — registros/s que reciben los sinks (10 min medidos): V4_Q5 7491; V4_Q6 15651; V4_Q8 15687; V4_Q11 7202; V4_PRIOR 12720; V4_Q3 14248. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 5 comparaciones el umbral es p < 0.0100):

- SARSA (Q5) vs SARSA sin entrenar, entrega (10 min medidos): -33.9%, p=0.200 (n=3 vs 3)
- SARSA (Q5) vs SARSA sin entrenar, entrega en carga máxima (descriptiva): -34.4%, p=0.200 (n=3 vs 3)
- SARSA (Q5) vs SARSA sin entrenar, latencia: +65.7%, p=0.200 (n=3 vs 3)
- SARSA (Q5) vs SARSA sin entrenar, latencia p99: +47.2%, p=0.300 (n=3 vs 3)
- SARSA (Q5) vs SARSA sin entrenar, backpressure: +94.4%, p=0.300 (n=3 vs 3)
- SARSA (Q5) vs SARSA sin entrenar, entrega toda la corrida: -26.2%, p=0.300 (n=3 vs 3)
- SARSA (Q6) vs SARSA sin entrenar, entrega (10 min medidos): +18.7%, p=0.100 (n=3 vs 3)
- SARSA (Q6) vs SARSA sin entrenar, entrega en carga máxima (descriptiva): +17.8%, p=0.200 (n=3 vs 3)
- SARSA (Q6) vs SARSA sin entrenar, latencia: -30.7%, p=0.300 (n=3 vs 3)
- SARSA (Q6) vs SARSA sin entrenar, latencia p99: -28.2%, p=0.100 (n=3 vs 3)
- SARSA (Q6) vs SARSA sin entrenar, backpressure: -54.8%, p=0.300 (n=3 vs 3)
- SARSA (Q6) vs SARSA sin entrenar, entrega toda la corrida: +14.4%, p=0.300 (n=3 vs 3)
- SARSA (Q8) vs SARSA sin entrenar, entrega (10 min medidos): +18.6%, p=0.100 (n=3 vs 3)
- SARSA (Q8) vs SARSA sin entrenar, entrega en carga máxima (descriptiva): +17.9%, p=0.200 (n=3 vs 3)
- SARSA (Q8) vs SARSA sin entrenar, latencia: -27.6%, p=0.500 (n=3 vs 3)
- SARSA (Q8) vs SARSA sin entrenar, latencia p99: -24.0%, p=0.900 (n=3 vs 3)
- SARSA (Q8) vs SARSA sin entrenar, backpressure: -37.7%, p=0.800 (n=3 vs 3)
- SARSA (Q8) vs SARSA sin entrenar, entrega toda la corrida: +10.8%, p=0.800 (n=3 vs 3)
- SARSA (Q11) vs SARSA sin entrenar, entrega (10 min medidos): -33.7%, p=0.100 (n=3 vs 3)
- SARSA (Q11) vs SARSA sin entrenar, entrega en carga máxima (descriptiva): -34.2%, p=0.100 (n=3 vs 3)
- SARSA (Q11) vs SARSA sin entrenar, latencia: +53.1%, p=0.300 (n=3 vs 3)
- SARSA (Q11) vs SARSA sin entrenar, latencia p99: +41.0%, p=0.400 (n=3 vs 3)
- SARSA (Q11) vs SARSA sin entrenar, backpressure: +100.7%, p=0.200 (n=3 vs 3)
- SARSA (Q11) vs SARSA sin entrenar, entrega toda la corrida: -29.0%, p=0.100 (n=3 vs 3)
- SARSA (Q3) vs SARSA sin entrenar, entrega (10 min medidos): +20.6%, p=0.100 (n=3 vs 3)
- SARSA (Q3) vs SARSA sin entrenar, entrega en carga máxima (descriptiva): +19.9%, p=0.100 (n=3 vs 3)
- SARSA (Q3) vs SARSA sin entrenar, latencia: -29.7%, p=0.400 (n=3 vs 3)
- SARSA (Q3) vs SARSA sin entrenar, latencia p99: -27.3%, p=0.200 (n=3 vs 3)
- SARSA (Q3) vs SARSA sin entrenar, backpressure: -47.9%, p=0.700 (n=3 vs 3)
- SARSA (Q3) vs SARSA sin entrenar, entrega toda la corrida: +8.0%, p=1.000 (n=3 vs 3)

Brecha de generalización (últimos 10 min, contra V4_Q8, la tabla entrenada en esta query):

- V4_Q5: 54.1% vs V4 propio 97.1% (-44.3%, p=0.100)
- V4_Q6: 97.2% vs V4 propio 97.1% (+0.1%, p=1.000)
- V4_Q11: 54.3% vs V4 propio 97.1% (-44.1%, p=0.100)
- V4_Q3: 98.7% vs V4 propio 97.1% (+1.7%, p=0.100)

## Bloque V — sinusoide, sin reescalado
campaña: `results/monitor-campaign/20261026-075800`

| Brazo | n | Entrega (20 min medidos) | Entrega en carga máxima | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|---|
| Flink (por defecto) | 5 | 78.7% | 65.1% | 12.9 s | 18.5 s | 77.5% | 0.0 | 2 | 83.3% · 87.0% · 58.0% · 82.3% · 83.1% | Map fastx1+slowx1; new-users-jo mediumx1+slowx1 |
| SARSA | 5 | 96.5% | 91.7% | 9.3 s | 14.7 s | 95.9% | 1.0 | 2 | 96.6% · 94.4% · 100.2% · 97.2% · 94.4% | new-users-jo mediumx1+slowx1 |
| SARSA + bandit | 5 | 86.3% | 75.9% | 12.1 s | 17.9 s | 83.5% | 2.6 | 2 | 82.1% · 100.2% · 92.6% · 67.8% · 88.6% | new-users-jo mediumx2 |
| Flink + bandit | 5 | 75.1% | 60.6% | 15.7 s | 22.2 s | 74.6% | 3.6 | 2 | 66.4% · 69.8% · 77.4% · 83.6% · 78.4% | Map fastx1+slowx1; new-users-jo fastx1+slowx1 |

Control de salida — registros/s que reciben los sinks (20 min medidos): STOCK 9075; V4 11782; BANDIT 10596; STOCK_BANDIT 8527. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 3 comparaciones el umbral es p < 0.0167):

- SARSA vs Flink (por defecto), entrega (20 min medidos): +22.6%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), entrega en carga máxima (descriptiva): +41.0%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), latencia: -27.5%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), latencia p99: -20.8%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), backpressure: -35.2%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), entrega toda la corrida: +23.8%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs SARSA, entrega (20 min medidos): -10.6%, p=0.095 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega en carga máxima (descriptiva): -17.3%, p=0.111 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia: +29.8%, p=0.087 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia p99: +22.0%, p=0.159 (n=5 vs 5)
- SARSA + bandit vs SARSA, backpressure: +3.4%, p=0.825 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega toda la corrida: -12.9%, p=0.024 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink (por defecto), entrega (20 min medidos): +9.6%, p=0.357 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): +16.6%, p=0.341 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), latencia: -5.9%, p=0.635 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), latencia p99: -3.3%, p=0.714 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), backpressure: -33.0%, p=0.103 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega toda la corrida: +7.8%, p=0.468 (n=5 vs 5)

Comparaciones AGREGADAS tras los resultados de Q8 (permutación exacta; con Bonferroni sobre 2 comparaciones el umbral es p < 0.0250):

- Flink + bandit vs Flink (por defecto), entrega (20 min medidos): -4.6%, p=0.587 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): -6.9%, p=0.659 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), latencia: +21.7%, p=0.294 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), latencia p99: +19.7%, p=0.198 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), backpressure: -8.8%, p=0.690 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), entrega toda la corrida: -3.7%, p=0.690 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega (20 min medidos): +14.9%, p=0.127 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega en carga máxima (descriptiva): +25.3%, p=0.175 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia: -22.7%, p=0.214 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia p99: -19.2%, p=0.183 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, backpressure: -26.6%, p=0.119 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega toda la corrida: +11.9%, p=0.143 (n=5 vs 5)

### Segunda sesión (V2): brazos agregados, sin repetir Flink por defecto
campaña: `results/monitor-campaign/20261107-045940`

| Brazo | n | Entrega (20 min medidos) | Entrega en carga máxima | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|---|
| Flink (balanceo por tareas) | 5 | 86.2% | 78.2% | 11.4 s | 16.9 s | 86.8% | 0.0 | 2 | 98.1% · 67.2% · 66.5% · 99.3% · 99.8% | new-users-jo mediumx2 |

Control de salida — registros/s que reciben los sinks (20 min medidos): STOCK_TASKS 10420. Todas las corridas siguen emitiendo al final.

Comparaciones ENTRE SESIONES con Flink por defecto (sin referencia en la segunda sesión) (permutación exacta; con Bonferroni sobre 1 comparaciones el umbral es p < 0.0500):

- Flink (balanceo por tareas) vs Flink (por defecto), entrega (20 min medidos): +9.5%, p=0.468 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), entrega en carga máxima (descriptiva): +20.2%, p=0.302 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), latencia: -11.7%, p=0.587 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), latencia p99: -8.9%, p=0.651 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), backpressure: -27.2%, p=0.381 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), entrega toda la corrida: +11.9%, p=0.357 (n=5 vs 5)

Comparaciones ENTRE SESIONES con la propuesta (sin referencia en la segunda sesión) (permutación exacta; con Bonferroni sobre 2 comparaciones el umbral es p < 0.0250):

- SARSA vs Flink (balanceo por tareas), entrega (20 min medidos): +12.0%, p=0.421 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), entrega en carga máxima (descriptiva): +17.3%, p=0.444 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), latencia: -17.9%, p=0.444 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), latencia p99: -13.1%, p=0.444 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), backpressure: -11.0%, p=0.683 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), entrega toda la corrida: +10.6%, p=0.437 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega (20 min medidos): +0.1%, p=0.992 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega en carga máxima (descriptiva): -3.0%, p=0.881 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), latencia: +6.6%, p=0.810 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), latencia p99: +6.1%, p=0.762 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), backpressure: -8.0%, p=0.833 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega toda la corrida: -3.7%, p=0.738 (n=5 vs 5)

## Bloque R — sinusoide, con reescalado coordinado
campaña: STOCK de `results/monitor-campaign/20261111-050911`, V4, BANDIT de `results/monitor-campaign/20261112-144847`

| Brazo | n | Entrega (20 min medidos) | Entrega en carga máxima | Entrega por subtarea | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Flink (por defecto) | 5 | 82.8% | 70.6% | 39.3% | 12.3 s | 17.9 s | 84.1% | 0.0 | 2.21 | 64.7% · 96.5% · 76.3% · 87.3% · 89.3% | new-users-jo fastx1+slowx1 |
| SARSA | 5 | 94.5% | 88.8% | 48.6% | 9.8 s | 15.4 s | 92.4% | 1.0 | 2.03 | 94.3% · 92.0% · 96.6% · 93.2% · 96.3% | new-users-jo mediumx2 |
| SARSA + bandit | 5 | 92.5% | 88.4% | 54.5% | 10.2 s | 15.8 s | 90.7% | 1.2 | 1.84 | 92.1% · 94.3% · 94.9% · 84.8% · 96.3% | new-users-jo mediumx1 |

Control de salida — registros/s que reciben los sinks (20 min medidos): STOCK 10043; V4 11470; BANDIT 11216. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 3 comparaciones el umbral es p < 0.0167):

- SARSA vs Flink (por defecto), entrega (20 min medidos): +14.1%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA vs Flink (por defecto), entrega en carga máxima (descriptiva): +25.8%, p=0.063 (n=5 vs 5)
- SARSA vs Flink (por defecto), entrega por subtarea (descriptiva): +23.6%, p=0.254 (n=5 vs 5)
- SARSA vs Flink (por defecto), latencia: -20.2%, p=0.127 (n=5 vs 5)
- SARSA vs Flink (por defecto), latencia p99: -13.9%, p=0.206 (n=5 vs 5)
- SARSA vs Flink (por defecto), backpressure: -32.9%, p=0.167 (n=5 vs 5)
- SARSA vs Flink (por defecto), entrega toda la corrida: +9.9%, p=0.167 (n=5 vs 5)
- SARSA vs Flink (por defecto), paralelismo medio: -8.2%, p=0.532 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega (20 min medidos): -2.1%, p=0.468 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega en carga máxima (descriptiva): -0.4%, p=0.944 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega por subtarea (descriptiva): +12.1%, p=0.524 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia: +4.0%, p=0.603 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia p99: +2.9%, p=0.722 (n=5 vs 5)
- SARSA + bandit vs SARSA, backpressure: +9.9%, p=0.714 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega toda la corrida: -1.9%, p=0.500 (n=5 vs 5)
- SARSA + bandit vs SARSA, paralelismo medio: -9.6%, p=0.563 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega (20 min medidos): +11.6%, p=0.143 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): +25.3%, p=0.103 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega por subtarea (descriptiva): +38.6%, p=0.119 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), latencia: -17.0%, p=0.270 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), latencia p99: -11.4%, p=0.381 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), backpressure: -26.2%, p=0.254 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega toda la corrida: +7.8%, p=0.278 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), paralelismo medio: -17.0%, p=0.302 (n=5 vs 5)

### Segunda sesión (R2): brazos agregados, sin repetir Flink por defecto
campaña: `results/monitor-campaign/20261107-073449`

| Brazo | n | Entrega (20 min medidos) | Entrega en carga máxima | Entrega por subtarea | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Flink (balanceo por tareas) | 5 | 92.0% | 88.1% | 51.0% | 9.7 s | 15.1 s | 93.4% | 0.0 | 1.92 | 94.9% · 95.0% · 98.2% · 76.2% · 95.4% | new-users-jo mediumx2 |
| Flink + bandit | 5 | 81.2% | 70.2% | 38.3% | 12.1 s | 17.6 s | 83.2% | 1.6 | 2.27 | 91.2% · 92.3% · 78.6% · 70.8% · 73.2% | new-users-jo mediumx1 |

Control de salida — registros/s que reciben los sinks (20 min medidos): STOCK_TASKS 11655; STOCK_BANDIT 9723. Todas las corridas siguen emitiendo al final.

Comparaciones ENTRE SESIONES con Flink por defecto (sin referencia en la segunda sesión) (permutación exacta; con Bonferroni sobre 2 comparaciones el umbral es p < 0.0250):

- Flink (balanceo por tareas) vs Flink (por defecto), entrega (20 min medidos): +11.0%, p=0.230 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), entrega en carga máxima (descriptiva): +24.9%, p=0.151 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), entrega por subtarea (descriptiva): +29.8%, p=0.214 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), latencia: -21.2%, p=0.214 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), latencia p99: -15.4%, p=0.222 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), backpressure: -32.5%, p=0.206 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), entrega toda la corrida: +11.0%, p=0.167 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), paralelismo medio: -13.1%, p=0.341 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), entrega (20 min medidos): -2.0%, p=0.825 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): -0.6%, p=0.960 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), entrega por subtarea (descriptiva): -2.7%, p=0.873 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), latencia: -2.3%, p=0.881 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), latencia p99: -1.2%, p=0.937 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), backpressure: +5.3%, p=0.802 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), entrega toda la corrida: -1.1%, p=0.881 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), paralelismo medio: +2.4%, p=0.817 (n=5 vs 5)

Comparaciones ENTRE SESIONES con la propuesta (sin referencia en la segunda sesión) (permutación exacta; con Bonferroni sobre 3 comparaciones el umbral es p < 0.0167):

- SARSA vs Flink (balanceo por tareas), entrega (20 min medidos): +2.7%, p=0.865 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), entrega en carga máxima (descriptiva): +0.7%, p=0.984 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), entrega por subtarea (descriptiva): -4.8%, p=0.762 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), latencia: +1.2%, p=0.976 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), latencia p99: +1.8%, p=0.913 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), backpressure: -0.6%, p=0.984 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), entrega toda la corrida: -1.0%, p=0.802 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), paralelismo medio: +5.6%, p=0.770 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega (20 min medidos): +0.6%, p=0.913 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega en carga máxima (descriptiva): +0.3%, p=0.976 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega por subtarea (descriptiva): +6.8%, p=0.754 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), latencia: +5.3%, p=0.635 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), latencia p99: +4.7%, p=0.516 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), backpressure: +9.3%, p=0.516 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega toda la corrida: -2.9%, p=0.500 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), paralelismo medio: -4.5%, p=0.825 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega (20 min medidos): +13.8%, p=0.063 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega en carga máxima (descriptiva): +26.1%, p=0.063 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega por subtarea (descriptiva): +42.4%, p=0.111 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia: -15.0%, p=0.206 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia p99: -10.3%, p=0.222 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, backpressure: -29.9%, p=0.063 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega toda la corrida: +9.0%, p=0.175 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, paralelismo medio: -19.0%, p=0.270 (n=5 vs 5)

### Variante explorada R5: SARSA + bandit, el bandit solo al reescalar
campaña: `results/monitor-campaign/20261113-140057` — definida tras observar R4; comparaciones descriptivas, fuera de las familias declaradas

| Brazo | n | Entrega (20 min medidos) | Entrega en carga máxima | Entrega por subtarea | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SARSA + bandit solo al reescalar (explorada) | 5 | 84.3% | 79.1% | 51.4% | 13.2 s | 19.1 s | 84.7% | 1.0 | 1.80 | 100.0% · 85.6% · 72.9% · 78.3% · 84.4% | new-users-jo mediumx1 |

Control de salida — registros/s que reciben los sinks (20 min medidos): BANDIT_RESCALE 10180. Todas las corridas siguen emitiendo al final.

Comparaciones descriptivas (sin corrección):

- SARSA + bandit solo al reescalar (explorada) vs Flink (por defecto), entrega (20 min medidos): +1.7%, p=0.873
- SARSA + bandit solo al reescalar (explorada) vs Flink (por defecto), latencia p50: +7.0%, p=0.675
- SARSA + bandit solo al reescalar (explorada) vs Flink (por defecto), backpressure: +5.0%, p=0.841
- SARSA + bandit solo al reescalar (explorada) vs SARSA, entrega (20 min medidos): -10.8%, p=0.056
- SARSA + bandit solo al reescalar (explorada) vs SARSA, latencia p50: +34.2%, p=0.048
- SARSA + bandit solo al reescalar (explorada) vs SARSA, backpressure: +56.5%, p=0.063
- SARSA + bandit solo al reescalar (explorada) vs SARSA + bandit, entrega (20 min medidos): -8.9%, p=0.127
- SARSA + bandit solo al reescalar (explorada) vs SARSA + bandit, latencia p50: +29.0%, p=0.087
- SARSA + bandit solo al reescalar (explorada) vs SARSA + bandit, backpressure: +42.4%, p=0.167

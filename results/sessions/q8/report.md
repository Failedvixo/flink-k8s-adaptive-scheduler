# Resultados de la sesión q8

v4 seleccionado en la fase G (todas las queries) para A, V y R: `results/characterizer/q3-v4-cpu2105-r40000-ucb.json` (V4_Q3, peor posición entre queries 2.33; scripts/select_v4.py).

## Bloque C — constante, sin reescalado (incluye generalización)
campaña: `results/monitor-campaign/20261025-223139`

| Brazo | n | Entrega (10 min medidos) | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|
| Flink (por defecto) | 5 | 66.4% | 16.9 s | 23.8 s | 68.7% | 0.0 | 2 | 76.4% · 83.5% · 76.4% · 47.8% · 48.2% | new-users-jo slowx2 |
| SARSA | 5 | 97.3% | 9.1 s | 14.2 s | 90.8% | 1.0 | 2 | 94.0% · 96.3% · 100.5% · 96.3% · 99.6% | new-users-jo mediumx2 |
| Flink + bandit | 5 | 75.2% | 14.6 s | 21.6 s | 74.4% | 3.4 | 2 | 78.2% · 65.4% · 68.7% · 96.4% · 67.3% | new-users-jo fastx1+mediumx1 |
| SARSA + bandit | 5 | 92.7% | 10.5 s | 16.2 s | 88.0% | 2.0 | 2 | 92.0% · 99.4% · 98.5% · 95.1% · 78.7% | new-users-jo mediumx2 |

Entrega con desfase de reloj ESTIMADO (deriva mediana de la campaña; el monitor no registró ventanas): STOCK pasada 1.

Control de salida — registros/s que reciben los sinks (10 min medidos): STOCK 8377; V4 14069; STOCK_BANDIT 10673; BANDIT 13072. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 4 comparaciones el umbral es p < 0.0125):

- SARSA vs Flink (por defecto), entrega (10 min medidos): +46.5%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), entrega en carga máxima (descriptiva): +46.3%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), latencia: -46.0%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), latencia p99: -40.2%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), backpressure: -63.9%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), entrega toda la corrida: +32.1%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs SARSA, entrega (10 min medidos): -4.8%, p=0.286 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega en carga máxima (descriptiva): -4.9%, p=0.302 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia: +15.0%, p=0.270 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia p99: +13.7%, p=0.222 (n=5 vs 5)
- SARSA + bandit vs SARSA, backpressure: +24.5%, p=0.333 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega toda la corrida: -3.0%, p=0.349 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), entrega (10 min medidos): +13.2%, p=0.333 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): +12.6%, p=0.341 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), latencia: -13.6%, p=0.437 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), latencia p99: -9.1%, p=0.563 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), backpressure: -12.4%, p=0.532 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), entrega toda la corrida: +8.3%, p=0.556 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega (10 min medidos): +23.3%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink + bandit, entrega en carga máxima (descriptiva): +23.5%, p=0.032 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink + bandit, latencia: -28.1%, p=0.063 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia p99: -25.2%, p=0.063 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, backpressure: -48.8%, p=0.032 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink + bandit, entrega toda la corrida: +18.3%, p=0.063 (n=5 vs 5)

## Bloque G — constante, generalización
campaña: `results/monitor-campaign/20261024-011134`

| Brazo | n | Entrega (10 min medidos) | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|
| SARSA (Q5) | 3 | 54.1% | 21.0 s | 28.3 s | 62.7% | 1.0 | 2 | 57.2% · 54.1% · 51.0% | Map slowx2; new-users-jo fastx2 |
| SARSA (Q6) | 3 | 97.2% | 8.8 s | 13.8 s | 97.0% | 0.3 | 2 | 97.7% · 97.7% · 96.1% | new-users-jo mediumx2 |
| SARSA (Q8) | 3 | 97.1% | 9.2 s | 14.6 s | 94.1% | 1.0 | 2 | 98.0% · 97.9% · 95.4% | new-users-jo mediumx2 |
| SARSA (Q11) | 3 | 54.3% | 19.4 s | 27.1 s | 60.2% | 1.0 | 2 | 53.3% · 54.5% · 55.1% | Map slowx2; new-users-jo fastx2 |
| SARSA sin entrenar | 3 | 81.9% | 12.7 s | 19.2 s | 84.9% | 0.3 | 2 | 55.5% · 95.3% · 94.8% | new-users-jo mediumx2 |
| SARSA (Q3) | 3 | 98.7% | 8.9 s | 14.0 s | 91.7% | 1.0 | 2 | 99.1% · 98.1% · 99.0% | new-users-jo mediumx2 |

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
- SARSA (Q6) vs SARSA sin entrenar, entrega toda la corrida: +14.3%, p=0.300 (n=3 vs 3)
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
- SARSA (Q11) vs SARSA sin entrenar, entrega toda la corrida: -29.1%, p=0.100 (n=3 vs 3)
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
| SARSA | 5 | 96.0% | 91.7% | 9.3 s | 14.7 s | 95.2% | 1.0 | 2 | 96.6% · 94.4% · 100.2% · 94.6% · 94.4% | new-users-jo mediumx1+slowx1 |
| SARSA + bandit | 5 | 83.7% | 71.2% | 12.1 s | 17.9 s | 81.1% | 2.6 | 2 | 78.3% · 100.2% · 88.1% · 63.0% · 88.7% | new-users-jo mediumx2 |
| Flink + bandit | 5 | 70.5% | 53.0% | 15.7 s | 22.2 s | 70.4% | 3.6 | 2 | 62.3% · 64.6% · 75.2% · 77.7% · 72.6% | Map fastx1+slowx1; new-users-jo fastx1+slowx1 |

Control de salida — registros/s que reciben los sinks (20 min medidos): STOCK 9075; V4 11782; BANDIT 10596; STOCK_BANDIT 8527. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 3 comparaciones el umbral es p < 0.0167):

- SARSA vs Flink (por defecto), entrega (20 min medidos): +22.0%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), entrega en carga máxima (descriptiva): +41.0%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), latencia: -27.5%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), latencia p99: -20.8%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), backpressure: -35.2%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), entrega toda la corrida: +22.9%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs SARSA, entrega (20 min medidos): -12.9%, p=0.056 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega en carga máxima (descriptiva): -22.4%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs SARSA, latencia: +29.8%, p=0.087 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia p99: +22.0%, p=0.159 (n=5 vs 5)
- SARSA + bandit vs SARSA, backpressure: +3.4%, p=0.825 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega toda la corrida: -14.8%, p=0.024 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink (por defecto), entrega (20 min medidos): +6.2%, p=0.524 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): +9.4%, p=0.627 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), latencia: -5.9%, p=0.635 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), latencia p99: -3.3%, p=0.714 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), backpressure: -33.0%, p=0.103 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega toda la corrida: +4.7%, p=0.643 (n=5 vs 5)

Comparaciones AGREGADAS tras los resultados de Q8 (permutación exacta; con Bonferroni sobre 2 comparaciones el umbral es p < 0.0250):

- Flink + bandit vs Flink (por defecto), entrega (20 min medidos): -10.5%, p=0.190 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): -18.6%, p=0.167 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), latencia: +21.7%, p=0.294 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), latencia p99: +19.7%, p=0.198 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), backpressure: -8.8%, p=0.690 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), entrega toda la corrida: -9.1%, p=0.310 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega (20 min medidos): +18.7%, p=0.087 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega en carga máxima (descriptiva): +34.3%, p=0.151 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia: -22.7%, p=0.214 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia p99: -19.2%, p=0.183 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, backpressure: -26.6%, p=0.119 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega toda la corrida: +15.2%, p=0.111 (n=5 vs 5)

## Bloque R — sinusoide, con reescalado coordinado
campaña: `results/monitor-campaign/20261026-173924`

| Brazo | n | Entrega (20 min medidos) | Entrega en carga máxima | Entrega por subtarea | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Flink (por defecto) | 5 | 73.4% | 60.7% | 36.4% | 14.4 s | 20.6 s | 75.3% | 0.0 | 2.23 | 72.2% · 83.6% · 91.5% · 65.3% · 54.2% | Map mediumx1+slowx1; new-users-jo mediumx1+slowx1 |
| SARSA | 5 | 85.5% | 79.5% | 51.4% | 12.4 s | 18.8 s | 84.3% | 1.0 | 1.78 | 88.3% · 71.3% · 93.3% · 85.0% · 89.6% | new-users-jo mediumx1 |
| SARSA + bandit | 5 | 85.0% | 80.7% | 51.0% | 11.1 s | 16.6 s | 83.9% | 1.4 | 1.79 | 89.9% · 79.9% · 86.1% · 86.1% · 82.8% | new-users-jo mediumx1 |
| SARSA sin entrenar + bandit | 5 | 80.3% | 75.4% | 41.4% | 13.6 s | 19.2 s | 79.8% | 1.6 | 2.08 | 63.6% · 89.3% · 86.7% · 73.5% · 88.3% | new-users-jo fastx1+mediumx2 |

Control de salida — registros/s que reciben los sinks (20 min medidos): STOCK 8798; V4 10948; BANDIT 10879; V4_PRIOR_BANDIT 10114. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 4 comparaciones el umbral es p < 0.0125):

- SARSA vs Flink (por defecto), entrega (20 min medidos): +16.6%, p=0.151 (n=5 vs 5)
- SARSA vs Flink (por defecto), entrega en carga máxima (descriptiva): +30.9%, p=0.246 (n=5 vs 5)
- SARSA vs Flink (por defecto), entrega por subtarea (descriptiva): +41.0%, p=0.190 (n=5 vs 5)
- SARSA vs Flink (por defecto), latencia: -13.5%, p=0.635 (n=5 vs 5)
- SARSA vs Flink (por defecto), latencia p99: -8.8%, p=0.706 (n=5 vs 5)
- SARSA vs Flink (por defecto), backpressure: -37.0%, p=0.111 (n=5 vs 5)
- SARSA vs Flink (por defecto), entrega toda la corrida: +12.0%, p=0.246 (n=5 vs 5)
- SARSA vs Flink (por defecto), paralelismo medio: -20.3%, p=0.254 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega (20 min medidos): -0.6%, p=0.905 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega en carga máxima (descriptiva): +1.5%, p=0.929 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega por subtarea (descriptiva): -0.6%, p=0.984 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia: -11.1%, p=0.865 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia p99: -11.3%, p=0.857 (n=5 vs 5)
- SARSA + bandit vs SARSA, backpressure: +17.7%, p=0.262 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega toda la corrida: -0.5%, p=0.976 (n=5 vs 5)
- SARSA + bandit vs SARSA, paralelismo medio: +0.6%, p=0.960 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega (20 min medidos): +15.8%, p=0.135 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): +32.9%, p=0.151 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega por subtarea (descriptiva): +40.1%, p=0.206 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), latencia: -23.1%, p=0.262 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), latencia p99: -19.0%, p=0.198 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), backpressure: -25.8%, p=0.333 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega toda la corrida: +11.5%, p=0.198 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), paralelismo medio: -19.9%, p=0.254 (n=5 vs 5)
- SARSA + bandit vs SARSA sin entrenar + bandit, entrega (20 min medidos): +5.9%, p=0.437 (n=5 vs 5)
- SARSA + bandit vs SARSA sin entrenar + bandit, entrega en carga máxima (descriptiva): +7.0%, p=0.706 (n=5 vs 5)
- SARSA + bandit vs SARSA sin entrenar + bandit, entrega por subtarea (descriptiva): +23.2%, p=0.341 (n=5 vs 5)
- SARSA + bandit vs SARSA sin entrenar + bandit, latencia: -18.7%, p=0.476 (n=5 vs 5)
- SARSA + bandit vs SARSA sin entrenar + bandit, latencia p99: -13.3%, p=0.444 (n=5 vs 5)
- SARSA + bandit vs SARSA sin entrenar + bandit, backpressure: -7.5%, p=0.683 (n=5 vs 5)
- SARSA + bandit vs SARSA sin entrenar + bandit, entrega toda la corrida: +5.2%, p=0.397 (n=5 vs 5)
- SARSA + bandit vs SARSA sin entrenar + bandit, paralelismo medio: -14.2%, p=0.357 (n=5 vs 5)

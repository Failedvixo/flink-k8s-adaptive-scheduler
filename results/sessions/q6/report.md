# Resultados de la sesión q6

v4 seleccionado en la fase G (todas las queries) para A, V y R: `results/characterizer/q3-v4-cpu2105-r40000-ucb.json` (V4_Q3, peor posición entre queries 2.33; scripts/select_v4.py).

## Bloque C — constante, sin reescalado (incluye generalización)
campaña: `results/monitor-campaign/20261029-155213`

| Brazo | n | Entrega (10 min medidos) | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|
| Flink (por defecto) | 5 | 30.6% | 96.0 s | 108.8 s | 32.4% | 0.0 | 2 | 98.9% · 10.9% · 3.3% · 22.3% · 17.7% | q6-winning-b mediumx1+slowx1 |
| SARSA | 5 | 97.0% | 4.1 s | 5.5 s | 88.3% | 1.0 | 2 | 100.3% · 100.8% · 98.5% · 84.4% · 101.0% | q6-winning-b mediumx2 |
| Flink + bandit | 5 | 100.2% | 2.5 s | 3.3 s | 93.1% | 0.6 | 2 | 99.5% · 99.6% · 100.4% · 100.7% · 100.9% | q6-winning-b fastx1+mediumx1 |
| SARSA + bandit | 5 | 97.6% | 3.4 s | 5.7 s | 84.1% | 1.8 | 2 | 99.5% · 95.5% · 99.0% · 98.7% · 95.4% | q6-winning-b mediumx2 |

Control de salida — registros/s que reciben los sinks (10 min medidos): STOCK 874; V4 2726; STOCK_BANDIT 2784; BANDIT 2709. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 4 comparaciones el umbral es p < 0.0125):

- SARSA vs Flink (por defecto), entrega (10 min medidos): +216.9%, p=0.024 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA vs Flink (por defecto), entrega en carga máxima (descriptiva): +215.8%, p=0.032 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA vs Flink (por defecto), latencia: -95.7%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA vs Flink (por defecto), latencia p99: -94.9%, p=0.040 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA vs Flink (por defecto), backpressure: -62.7%, p=0.056 (n=5 vs 5)
- SARSA vs Flink (por defecto), entrega toda la corrida: +173.0%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs SARSA, entrega (10 min medidos): +0.6%, p=0.976 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega en carga máxima (descriptiva): +1.1%, p=0.929 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia: -18.0%, p=0.611 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia p99: +3.0%, p=0.865 (n=5 vs 5)
- SARSA + bandit vs SARSA, backpressure: -31.3%, p=0.460 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega toda la corrida: -4.8%, p=0.571 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), entrega (10 min medidos): +227.4%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): +227.4%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), latencia: -97.4%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- Flink + bandit vs Flink (por defecto), latencia p99: -97.0%, p=0.040 (n=5 vs 5) (p<0,05 sin corregir)
- Flink + bandit vs Flink (por defecto), backpressure: -89.1%, p=0.040 (n=5 vs 5) (p<0,05 sin corregir)
- Flink + bandit vs Flink (por defecto), entrega toda la corrida: +187.7%, p=0.032 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink + bandit, entrega (10 min medidos): -2.6%, p=0.016 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink + bandit, entrega en carga máxima (descriptiva): -2.5%, p=0.024 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink + bandit, latencia: +33.7%, p=0.079 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia p99: +72.4%, p=0.127 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, backpressure: +135.5%, p=0.143 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega toda la corrida: -9.7%, p=0.254 (n=5 vs 5)

## Bloque G — constante, generalización
campaña: `results/monitor-campaign/20261025-002510`

| Brazo | n | Entrega (10 min medidos) | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|
| SARSA (Q5) | 3 | 66.0% | 31.3 s | 38.2 s | 55.9% | 1.0 | 2 | 89.5% · 99.8% · 8.6% | q6-winning-b mediumx2 |
| SARSA (Q6) | 3 | 91.8% | 6.1 s | 7.8 s | 87.8% | 0.7 | 2 | 98.3% · 90.0% · 87.0% | q6-winning-b mediumx2 |
| SARSA (Q8) | 3 | 45.9% | 31.3 s | 41.1 s | 36.5% | 1.0 | 2 | 23.2% · 21.1% · 93.5% | q6-winning-b mediumx1+slowx1 |
| SARSA (Q11) | 3 | 91.7% | 12.3 s | 19.9 s | 65.2% | 1.0 | 2 | 100.1% · 90.2% · 84.7% | q6-winning-b fastx2 |
| SARSA sin entrenar | 3 | 100.2% | 2.5 s | 3.7 s | 80.1% | 1.0 | 2 | 101.4% · 99.5% · 99.7% | q6-winning-b fastx1+mediumx1 |
| SARSA (Q3) | 3 | 94.2% | 4.8 s | 9.7 s | 72.6% | 1.0 | 2 | 98.9% · 99.3% · 84.5% | q6-winning-b mediumx2 |

Control de salida — registros/s que reciben los sinks (10 min medidos): V4_Q5 1763; V4_Q6 2549; V4_Q8 1316; V4_Q11 2425; V4_PRIOR 2739; V4_Q3 2654. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 5 comparaciones el umbral es p < 0.0100):

- SARSA (Q5) vs SARSA sin entrenar, entrega (10 min medidos): -34.2%, p=0.300 (n=3 vs 3)
- SARSA (Q5) vs SARSA sin entrenar, entrega en carga máxima (descriptiva): -33.8%, p=0.300 (n=3 vs 3)
- SARSA (Q5) vs SARSA sin entrenar, latencia: +1167.5%, p=0.400 (n=3 vs 3)
- SARSA (Q5) vs SARSA sin entrenar, latencia p99: +927.4%, p=0.300 (n=3 vs 3)
- SARSA (Q5) vs SARSA sin entrenar, backpressure: +452.5%, p=0.300 (n=3 vs 3)
- SARSA (Q5) vs SARSA sin entrenar, entrega toda la corrida: -30.2%, p=0.300 (n=3 vs 3)
- SARSA (Q6) vs SARSA sin entrenar, entrega (10 min medidos): -8.4%, p=0.100 (n=3 vs 3)
- SARSA (Q6) vs SARSA sin entrenar, entrega en carga máxima (descriptiva): -8.0%, p=0.100 (n=3 vs 3)
- SARSA (Q6) vs SARSA sin entrenar, latencia: +145.1%, p=0.100 (n=3 vs 3)
- SARSA (Q6) vs SARSA sin entrenar, latencia p99: +110.7%, p=0.200 (n=3 vs 3)
- SARSA (Q6) vs SARSA sin entrenar, backpressure: +354.5%, p=0.100 (n=3 vs 3)
- SARSA (Q6) vs SARSA sin entrenar, entrega toda la corrida: +9.7%, p=0.500 (n=3 vs 3)
- SARSA (Q8) vs SARSA sin entrenar, entrega (10 min medidos): -54.2%, p=0.100 (n=3 vs 3)
- SARSA (Q8) vs SARSA sin entrenar, entrega en carga máxima (descriptiva): -53.9%, p=0.100 (n=3 vs 3)
- SARSA (Q8) vs SARSA sin entrenar, latencia: +1167.8%, p=0.100 (n=3 vs 3)
- SARSA (Q8) vs SARSA sin entrenar, latencia p99: +1006.8%, p=0.100 (n=3 vs 3)
- SARSA (Q8) vs SARSA sin entrenar, backpressure: +673.2%, p=0.100 (n=3 vs 3)
- SARSA (Q8) vs SARSA sin entrenar, entrega toda la corrida: -54.5%, p=0.200 (n=3 vs 3)
- SARSA (Q11) vs SARSA sin entrenar, entrega (10 min medidos): -8.5%, p=0.300 (n=3 vs 3)
- SARSA (Q11) vs SARSA sin entrenar, entrega en carga máxima (descriptiva): -8.1%, p=0.300 (n=3 vs 3)
- SARSA (Q11) vs SARSA sin entrenar, latencia: +397.2%, p=0.400 (n=3 vs 3)
- SARSA (Q11) vs SARSA sin entrenar, latencia p99: +436.3%, p=0.300 (n=3 vs 3)
- SARSA (Q11) vs SARSA sin entrenar, backpressure: +116.3%, p=0.200 (n=3 vs 3)
- SARSA (Q11) vs SARSA sin entrenar, entrega toda la corrida: -18.5%, p=0.200 (n=3 vs 3)
- SARSA (Q3) vs SARSA sin entrenar, entrega (10 min medidos): -6.0%, p=0.100 (n=3 vs 3)
- SARSA (Q3) vs SARSA sin entrenar, entrega en carga máxima (descriptiva): -5.4%, p=0.200 (n=3 vs 3)
- SARSA (Q3) vs SARSA sin entrenar, latencia: +92.5%, p=0.100 (n=3 vs 3)
- SARSA (Q3) vs SARSA sin entrenar, latencia p99: +161.7%, p=0.200 (n=3 vs 3)
- SARSA (Q3) vs SARSA sin entrenar, backpressure: +266.6%, p=0.200 (n=3 vs 3)
- SARSA (Q3) vs SARSA sin entrenar, entrega toda la corrida: -9.3%, p=0.500 (n=3 vs 3)

Brecha de generalización (últimos 10 min, contra V4_Q6, la tabla entrenada en esta query):

- V4_Q5: 66.0% vs V4 propio 91.8% (-28.1%, p=0.800)
- V4_Q8: 45.9% vs V4 propio 91.8% (-50.0%, p=0.300)
- V4_Q11: 91.7% vs V4 propio 91.8% (-0.1%, p=1.000)
- V4_Q3: 94.2% vs V4 propio 91.8% (+2.7%, p=0.800)

## Bloque V — sinusoide, sin reescalado
campaña: `results/monitor-campaign/20261029-225519`

| Brazo | n | Entrega (20 min medidos) | Entrega en carga máxima | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|---|
| Flink (por defecto) | 5 | 46.1% | 21.2% | 38.1 s | 45.2 s | 47.9% | 0.0 | 2 | 54.4% · 51.7% · 31.9% · 52.6% · 39.7% | q6-winning-b mediumx1+slowx1 |
| SARSA | 5 | 92.2% | 85.4% | 5.5 s | 6.4 s | 89.1% | 0.8 | 2 | 101.8% · 66.1% · 98.9% · 99.2% · 94.9% | q6-winning-b fastx1+mediumx1 |
| Flink + bandit | 5 | 94.7% | 90.7% | 3.1 s | 4.7 s | 90.5% | 1.2 | 2 | 99.8% · 91.8% · 100.4% · 87.9% · 93.5% | q6-winning-b fastx1+mediumx1 |
| SARSA + bandit | 5 | 94.4% | 90.4% | 3.4 s | 4.8 s | 93.2% | 2.4 | 2 | 70.4% · 100.0% · 100.0% · 100.7% · 101.0% | q6-winning-b fastx1+mediumx1 |

Control de salida — registros/s que reciben los sinks (20 min medidos): STOCK 1013; V4 2015; STOCK_BANDIT 2096; BANDIT 2094. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 3 comparaciones el umbral es p < 0.0167):

- SARSA vs Flink (por defecto), entrega (20 min medidos): +100.2%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), entrega en carga máxima (descriptiva): +303.0%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), latencia: -85.7%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), latencia p99: -85.7%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), backpressure: -78.0%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), entrega toda la corrida: +85.9%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs SARSA, entrega (20 min medidos): +2.4%, p=0.540 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega en carga máxima (descriptiva): +5.8%, p=0.532 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia: -36.9%, p=0.532 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia p99: -25.1%, p=0.532 (n=5 vs 5)
- SARSA + bandit vs SARSA, backpressure: -32.3%, p=0.571 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega toda la corrida: +4.6%, p=0.683 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega (20 min medidos): +105.0%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): +326.4%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink (por defecto), latencia: -91.0%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink (por defecto), latencia p99: -89.3%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink (por defecto), backpressure: -85.1%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink (por defecto), entrega toda la corrida: +94.5%, p=0.008 (n=5 vs 5) ✔

Comparaciones AGREGADAS tras los resultados de Q8 (permutación exacta; con Bonferroni sobre 2 comparaciones el umbral es p < 0.0250):

- Flink + bandit vs Flink (por defecto), entrega (20 min medidos): +105.6%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): +328.1%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), latencia: -91.9%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), latencia p99: -89.5%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), backpressure: -85.8%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), entrega toda la corrida: +88.9%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink + bandit, entrega (20 min medidos): -0.3%, p=0.976 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega en carga máxima (descriptiva): -0.4%, p=0.929 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia: +11.7%, p=0.913 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia p99: +2.0%, p=0.944 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, backpressure: +4.6%, p=0.968 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega toda la corrida: +3.0%, p=0.619 (n=5 vs 5)

## Bloque R — sinusoide, con reescalado coordinado
campaña: `results/monitor-campaign/20261030-091247`

| Brazo | n | Entrega (20 min medidos) | Entrega en carga máxima | Entrega por subtarea | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Flink (por defecto) | 5 | 49.3% | 33.7% | 20.0% | 42.4 s | 52.5 s | 51.3% | 0.0 | 2.72 | 98.6% · 57.0% · 33.0% · 21.9% · 35.8% | q6-winning-b slowx2 |
| SARSA | 5 | 95.9% | 97.9% | 48.7% | 2.8 s | 5.1 s | 93.9% | 1.0 | 1.97 | 101.3% · 93.3% · 93.1% · 94.6% · 97.0% | q6-winning-b fastx1+mediumx1 |
| SARSA + bandit | 5 | 87.0% | 81.5% | 41.4% | 4.7 s | 9.8 s | 85.5% | 2.0 | 2.16 | 92.3% · 86.2% · 93.9% · 94.8% · 68.0% | q6-winning-b fastx1+mediumx1 |
| SARSA sin entrenar + bandit | 5 | 91.9% | 90.8% | 43.6% | 3.1 s | 6.6 s | 89.6% | 1.2 | 2.19 | 92.5% · 89.9% · 92.7% · 93.5% · 90.6% | q6-winning-b fastx1+mediumx2 |

Control de salida — registros/s que reciben los sinks (20 min medidos): STOCK 1064; V4 2080; BANDIT 1930; V4_PRIOR_BANDIT 2053. **SIN SALIDA en los últimos 2 min: STOCK pasada 3**

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 4 comparaciones el umbral es p < 0.0125):

- SARSA vs Flink (por defecto), entrega (20 min medidos): +94.6%, p=0.040 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA vs Flink (por defecto), entrega en carga máxima (descriptiva): +190.7%, p=0.040 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA vs Flink (por defecto), entrega por subtarea (descriptiva): +144.2%, p=0.032 (n=5 vs 4) (p<0,05 sin corregir)
- SARSA vs Flink (por defecto), latencia: -93.3%, p=0.032 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA vs Flink (por defecto), latencia p99: -90.3%, p=0.040 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA vs Flink (por defecto), backpressure: -93.2%, p=0.040 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA vs Flink (por defecto), entrega toda la corrida: +83.3%, p=0.040 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA vs Flink (por defecto), paralelismo medio: -27.7%, p=0.032 (n=5 vs 4) (p<0,05 sin corregir)
- SARSA + bandit vs SARSA, entrega (20 min medidos): -9.2%, p=0.087 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega en carga máxima (descriptiva): -16.7%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs SARSA, entrega por subtarea (descriptiva): -15.1%, p=0.111 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia: +65.3%, p=0.095 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia p99: +92.5%, p=0.071 (n=5 vs 5)
- SARSA + bandit vs SARSA, backpressure: +211.1%, p=0.119 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega toda la corrida: -9.0%, p=0.111 (n=5 vs 5)
- SARSA + bandit vs SARSA, paralelismo medio: +10.0%, p=0.333 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega (20 min medidos): +76.7%, p=0.056 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): +142.2%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink (por defecto), entrega por subtarea (descriptiva): +107.4%, p=0.087 (n=5 vs 4)
- SARSA + bandit vs Flink (por defecto), latencia: -89.0%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink (por defecto), latencia p99: -81.3%, p=0.063 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), backpressure: -78.8%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink (por defecto), entrega toda la corrida: +66.8%, p=0.071 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), paralelismo medio: -20.5%, p=0.143 (n=5 vs 4)
- SARSA + bandit vs SARSA sin entrenar + bandit, entrega (20 min medidos): -5.2%, p=0.484 (n=5 vs 5)
- SARSA + bandit vs SARSA sin entrenar + bandit, entrega en carga máxima (descriptiva): -10.2%, p=0.444 (n=5 vs 5)
- SARSA + bandit vs SARSA sin entrenar + bandit, entrega por subtarea (descriptiva): -5.1%, p=0.905 (n=5 vs 5)
- SARSA + bandit vs SARSA sin entrenar + bandit, latencia: +52.5%, p=0.262 (n=5 vs 5)
- SARSA + bandit vs SARSA sin entrenar + bandit, latencia p99: +47.7%, p=0.111 (n=5 vs 5)
- SARSA + bandit vs SARSA sin entrenar + bandit, backpressure: +58.6%, p=0.437 (n=5 vs 5)
- SARSA + bandit vs SARSA sin entrenar + bandit, entrega toda la corrida: -4.6%, p=0.349 (n=5 vs 5)
- SARSA + bandit vs SARSA sin entrenar + bandit, paralelismo medio: -1.3%, p=0.849 (n=5 vs 5)

# Resultados de la sesión q6

v4 seleccionado en la fase G (todas las queries) para A, V y R: `results/characterizer/q3-v4-cpu2105-r40000-ucb.json` (V4_Q3, peor posición entre queries 2.33; scripts/select_v4.py).

## Bloque C — constante, sin reescalado (incluye generalización)
campaña: `results/monitor-campaign/20261029-155213`

| Brazo | n | Entrega (10 min medidos) | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|
| Flink (por defecto) | 5 | 30.6% | 96.0 s | 108.8 s | 32.4% | 0.0 | 2 | 98.9% · 10.9% · 3.3% · 22.3% · 17.7% | q6-winning-b mediumx1+slowx1 |
| SARSA | 5 | 97.0% | 4.1 s | 5.5 s | 88.3% | 1.0 | 2 | 100.3% · 100.8% · 98.5% · 84.4% · 101.0% | q6-winning-b mediumx2 |
| Flink + bandit | 5 | 100.2% | 2.5 s | 3.3 s | 93.1% | 0.6 | 2 | 99.5% · 99.6% · 100.4% · 100.7% · 100.9% | q6-winning-b fastx1+mediumx1 |
| SARSA + bandit | 5 | 97.8% | 3.4 s | 5.7 s | 84.2% | 1.8 | 2 | 99.5% · 95.5% · 99.0% · 98.7% · 96.2% | q6-winning-b mediumx2 |

Control de salida — registros/s que reciben los sinks (10 min medidos): STOCK 874; V4 2726; STOCK_BANDIT 2784; BANDIT 2709. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 4 comparaciones el umbral es p < 0.0125):

- SARSA vs Flink (por defecto), entrega (10 min medidos): +216.9%, p=0.024 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA vs Flink (por defecto), entrega en carga máxima (descriptiva): +215.8%, p=0.032 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA vs Flink (por defecto), latencia: -95.7%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA vs Flink (por defecto), latencia p99: -94.9%, p=0.040 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA vs Flink (por defecto), backpressure: -62.7%, p=0.056 (n=5 vs 5)
- SARSA vs Flink (por defecto), entrega toda la corrida: +173.1%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs SARSA, entrega (10 min medidos): +0.8%, p=0.976 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega en carga máxima (descriptiva): +1.3%, p=0.929 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia: -18.0%, p=0.611 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia p99: +3.0%, p=0.865 (n=5 vs 5)
- SARSA + bandit vs SARSA, backpressure: -31.3%, p=0.460 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega toda la corrida: -4.7%, p=0.556 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), entrega (10 min medidos): +227.4%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): +227.4%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), latencia: -97.4%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- Flink + bandit vs Flink (por defecto), latencia p99: -97.0%, p=0.040 (n=5 vs 5) (p<0,05 sin corregir)
- Flink + bandit vs Flink (por defecto), backpressure: -89.1%, p=0.040 (n=5 vs 5) (p<0,05 sin corregir)
- Flink + bandit vs Flink (por defecto), entrega toda la corrida: +187.7%, p=0.032 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink + bandit, entrega (10 min medidos): -2.4%, p=0.016 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink + bandit, entrega en carga máxima (descriptiva): -2.3%, p=0.024 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink + bandit, latencia: +33.7%, p=0.079 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia p99: +72.4%, p=0.127 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, backpressure: +135.5%, p=0.143 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega toda la corrida: -9.6%, p=0.254 (n=5 vs 5)

### Segunda sesión (A2): brazos agregados, sin repetir Flink por defecto
campaña: `results/monitor-campaign/20261108-111531`

| Brazo | n | Entrega (10 min medidos) | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|
| Flink (balanceo por tareas) | 5 | 76.4% | 11.5 s | 15.2 s | 78.1% | 0.0 | 2 | 100.4% · 100.4% · 99.3% · 32.9% · 49.3% | q6-winning-b fastx1+mediumx1 |

Control de salida — registros/s que reciben los sinks (10 min medidos): STOCK_TASKS 2128. Todas las corridas siguen emitiendo al final.

Comparaciones ENTRE SESIONES con Flink por defecto (sin referencia en la segunda sesión) (permutación exacta; con Bonferroni sobre 1 comparaciones el umbral es p < 0.0500):

- Flink (balanceo por tareas) vs Flink (por defecto), entrega (10 min medidos): +149.7%, p=0.056 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), entrega en carga máxima (descriptiva): +148.8%, p=0.063 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), latencia: -88.1%, p=0.048 (n=5 vs 5) ✔
- Flink (balanceo por tareas) vs Flink (por defecto), latencia p99: -86.1%, p=0.032 (n=5 vs 5) ✔
- Flink (balanceo por tareas) vs Flink (por defecto), backpressure: -62.2%, p=0.056 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), entrega toda la corrida: +141.4%, p=0.079 (n=5 vs 5)

Comparaciones ENTRE SESIONES con la propuesta (sin referencia en la segunda sesión) (permutación exacta; con Bonferroni sobre 2 comparaciones el umbral es p < 0.0250):

- SARSA vs Flink (balanceo por tareas), entrega (10 min medidos): +26.9%, p=0.302 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), entrega en carga máxima (descriptiva): +26.9%, p=0.294 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), latencia: -64.0%, p=0.421 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), latencia p99: -63.5%, p=0.437 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), backpressure: -1.5%, p=1.000 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), entrega toda la corrida: +13.1%, p=0.484 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega (10 min medidos): +27.9%, p=0.437 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega en carga máxima (descriptiva): +28.5%, p=0.397 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), latencia: -70.4%, p=0.444 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), latencia p99: -62.4%, p=0.444 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), backpressure: -32.3%, p=0.563 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega toda la corrida: +7.8%, p=0.722 (n=5 vs 5)

## Bloque G — constante, generalización
campaña: `results/monitor-campaign/20261025-002510`

| Brazo | n | Entrega (10 min medidos) | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|
| SARSA (Q5) | 3 | 66.0% | 31.3 s | 38.2 s | 55.9% | 1.0 | 2 | 89.5% · 99.8% · 8.6% | q6-winning-b mediumx2 |
| SARSA (Q6) | 3 | 91.8% | 6.1 s | 7.8 s | 87.9% | 0.7 | 2 | 98.3% · 90.0% · 87.0% | q6-winning-b mediumx2 |
| SARSA (Q8) | 3 | 45.9% | 31.3 s | 41.1 s | 36.4% | 1.0 | 2 | 23.2% · 21.1% · 93.5% | q6-winning-b mediumx1+slowx1 |
| SARSA (Q11) | 3 | 91.7% | 12.3 s | 19.9 s | 65.3% | 1.0 | 2 | 100.1% · 90.4% · 84.7% | q6-winning-b fastx2 |
| SARSA sin entrenar | 3 | 100.2% | 2.5 s | 3.7 s | 80.0% | 1.0 | 2 | 101.4% · 99.5% · 99.7% | q6-winning-b fastx1+mediumx1 |
| SARSA (Q3) | 3 | 94.2% | 4.8 s | 9.7 s | 72.5% | 1.0 | 2 | 98.9% · 99.3% · 84.5% | q6-winning-b mediumx2 |

Control de salida — registros/s que reciben los sinks (10 min medidos): V4_Q5 1763; V4_Q6 2549; V4_Q8 1316; V4_Q11 2425; V4_PRIOR 2739; V4_Q3 2654. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 5 comparaciones el umbral es p < 0.0100):

- SARSA (Q5) vs SARSA sin entrenar, entrega (10 min medidos): -34.2%, p=0.300 (n=3 vs 3)
- SARSA (Q5) vs SARSA sin entrenar, entrega en carga máxima (descriptiva): -33.8%, p=0.300 (n=3 vs 3)
- SARSA (Q5) vs SARSA sin entrenar, latencia: +1167.5%, p=0.400 (n=3 vs 3)
- SARSA (Q5) vs SARSA sin entrenar, latencia p99: +927.4%, p=0.300 (n=3 vs 3)
- SARSA (Q5) vs SARSA sin entrenar, backpressure: +452.5%, p=0.300 (n=3 vs 3)
- SARSA (Q5) vs SARSA sin entrenar, entrega toda la corrida: -30.1%, p=0.300 (n=3 vs 3)
- SARSA (Q6) vs SARSA sin entrenar, entrega (10 min medidos): -8.4%, p=0.100 (n=3 vs 3)
- SARSA (Q6) vs SARSA sin entrenar, entrega en carga máxima (descriptiva): -8.0%, p=0.100 (n=3 vs 3)
- SARSA (Q6) vs SARSA sin entrenar, latencia: +145.1%, p=0.100 (n=3 vs 3)
- SARSA (Q6) vs SARSA sin entrenar, latencia p99: +110.7%, p=0.200 (n=3 vs 3)
- SARSA (Q6) vs SARSA sin entrenar, backpressure: +354.5%, p=0.100 (n=3 vs 3)
- SARSA (Q6) vs SARSA sin entrenar, entrega toda la corrida: +9.8%, p=0.500 (n=3 vs 3)
- SARSA (Q8) vs SARSA sin entrenar, entrega (10 min medidos): -54.2%, p=0.100 (n=3 vs 3)
- SARSA (Q8) vs SARSA sin entrenar, entrega en carga máxima (descriptiva): -53.9%, p=0.100 (n=3 vs 3)
- SARSA (Q8) vs SARSA sin entrenar, latencia: +1167.8%, p=0.100 (n=3 vs 3)
- SARSA (Q8) vs SARSA sin entrenar, latencia p99: +1006.8%, p=0.100 (n=3 vs 3)
- SARSA (Q8) vs SARSA sin entrenar, backpressure: +673.2%, p=0.100 (n=3 vs 3)
- SARSA (Q8) vs SARSA sin entrenar, entrega toda la corrida: -54.4%, p=0.200 (n=3 vs 3)
- SARSA (Q11) vs SARSA sin entrenar, entrega (10 min medidos): -8.5%, p=0.300 (n=3 vs 3)
- SARSA (Q11) vs SARSA sin entrenar, entrega en carga máxima (descriptiva): -8.1%, p=0.300 (n=3 vs 3)
- SARSA (Q11) vs SARSA sin entrenar, latencia: +397.2%, p=0.400 (n=3 vs 3)
- SARSA (Q11) vs SARSA sin entrenar, latencia p99: +436.3%, p=0.300 (n=3 vs 3)
- SARSA (Q11) vs SARSA sin entrenar, backpressure: +116.3%, p=0.200 (n=3 vs 3)
- SARSA (Q11) vs SARSA sin entrenar, entrega toda la corrida: -18.4%, p=0.200 (n=3 vs 3)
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
| SARSA | 5 | 92.2% | 85.4% | 5.5 s | 6.4 s | 89.3% | 0.8 | 2 | 101.8% · 66.1% · 98.9% · 99.2% · 94.9% | q6-winning-b fastx1+mediumx1 |
| Flink + bandit | 5 | 95.1% | 91.5% | 3.1 s | 4.7 s | 90.8% | 1.2 | 2 | 99.8% · 91.8% · 100.4% · 88.4% · 95.2% | q6-winning-b fastx1+mediumx1 |
| SARSA + bandit | 5 | 94.8% | 90.7% | 3.4 s | 4.8 s | 93.6% | 2.4 | 2 | 72.4% · 100.0% · 100.0% · 100.7% · 101.0% | q6-winning-b fastx1+mediumx1 |

Control de salida — registros/s que reciben los sinks (20 min medidos): STOCK 1013; V4 2015; STOCK_BANDIT 2096; BANDIT 2094. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 3 comparaciones el umbral es p < 0.0167):

- SARSA vs Flink (por defecto), entrega (20 min medidos): +100.2%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), entrega en carga máxima (descriptiva): +303.0%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), latencia: -85.7%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), latencia p99: -85.7%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), backpressure: -78.0%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), entrega toda la corrida: +86.5%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs SARSA, entrega (20 min medidos): +2.8%, p=0.540 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega en carga máxima (descriptiva): +6.2%, p=0.532 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia: -36.9%, p=0.532 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia p99: -25.1%, p=0.532 (n=5 vs 5)
- SARSA + bandit vs SARSA, backpressure: -32.3%, p=0.571 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega toda la corrida: +4.8%, p=0.690 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega (20 min medidos): +105.9%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): +327.9%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink (por defecto), latencia: -91.0%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink (por defecto), latencia p99: -89.3%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink (por defecto), backpressure: -85.1%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink (por defecto), entrega toda la corrida: +95.4%, p=0.008 (n=5 vs 5) ✔

Comparaciones AGREGADAS tras los resultados de Q8 (permutación exacta; con Bonferroni sobre 2 comparaciones el umbral es p < 0.0250):

- Flink + bandit vs Flink (por defecto), entrega (20 min medidos): +106.5%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): +331.8%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), latencia: -91.9%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), latencia p99: -89.5%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), backpressure: -85.8%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), entrega toda la corrida: +89.6%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink + bandit, entrega (20 min medidos): -0.3%, p=0.976 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega en carga máxima (descriptiva): -0.9%, p=0.929 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia: +11.7%, p=0.913 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia p99: +2.0%, p=0.944 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, backpressure: +4.6%, p=0.968 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega toda la corrida: +3.1%, p=0.619 (n=5 vs 5)

### Segunda sesión (V2): brazos agregados, sin repetir Flink por defecto
campaña: `results/monitor-campaign/20261108-130025`

| Brazo | n | Entrega (20 min medidos) | Entrega en carga máxima | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|---|
| Flink (balanceo por tareas) | 5 | 91.0% | 86.9% | 5.8 s | 7.5 s | 93.0% | 0.0 | 2 | 99.9% · 99.4% · 56.4% · 96.5% · 102.9% | q6-winning-b fastx1+mediumx1 |

Control de salida — registros/s que reciben los sinks (20 min medidos): STOCK_TASKS 1937. Todas las corridas siguen emitiendo al final.

Comparaciones ENTRE SESIONES con Flink por defecto (sin referencia en la segunda sesión) (permutación exacta; con Bonferroni sobre 1 comparaciones el umbral es p < 0.0500):

- Flink (balanceo por tareas) vs Flink (por defecto), entrega (20 min medidos): +97.6%, p=0.008 (n=5 vs 5) ✔
- Flink (balanceo por tareas) vs Flink (por defecto), entrega en carga máxima (descriptiva): +310.2%, p=0.008 (n=5 vs 5) ✔
- Flink (balanceo por tareas) vs Flink (por defecto), latencia: -84.9%, p=0.008 (n=5 vs 5) ✔
- Flink (balanceo por tareas) vs Flink (por defecto), latencia p99: -83.3%, p=0.016 (n=5 vs 5) ✔
- Flink (balanceo por tareas) vs Flink (por defecto), backpressure: -81.5%, p=0.032 (n=5 vs 5) ✔
- Flink (balanceo por tareas) vs Flink (por defecto), entrega toda la corrida: +94.1%, p=0.008 (n=5 vs 5) ✔

Comparaciones ENTRE SESIONES con la propuesta (sin referencia en la segunda sesión) (permutación exacta; con Bonferroni sobre 2 comparaciones el umbral es p < 0.0250):

- SARSA vs Flink (balanceo por tareas), entrega (20 min medidos): +1.3%, p=0.833 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), entrega en carga máxima (descriptiva): -1.8%, p=0.706 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), latencia: -5.4%, p=0.905 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), latencia p99: -14.5%, p=0.937 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), backpressure: +18.5%, p=0.746 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), entrega toda la corrida: -3.9%, p=0.611 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega (20 min medidos): +4.2%, p=0.611 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega en carga máxima (descriptiva): +4.3%, p=0.460 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), latencia: -40.3%, p=0.849 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), latencia p99: -36.0%, p=0.889 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), backpressure: -19.8%, p=0.984 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega toda la corrida: +0.7%, p=0.929 (n=5 vs 5)

## Bloque R — sinusoide, con reescalado coordinado
campaña: STOCK de `results/monitor-campaign/20261112-070633`, V4, BANDIT de `results/monitor-campaign/20261112-015624`

| Brazo | n | Entrega (20 min medidos) | Entrega en carga máxima | Entrega por subtarea | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Flink (por defecto) | 5 | 76.8% | 66.7% | 33.8% | 9.9 s | 14.8 s | 76.0% | 0.0 | 2.40 | 100.9% · 48.6% · 42.8% · 91.7% · 100.0% | q6-winning-b fastx1+mediumx1 |
| SARSA | 5 | 97.0% | 94.2% | 41.2% | 3.2 s | 5.1 s | 86.7% | 1.0 | 2.42 | 95.4% · 99.5% · 97.2% · 100.2% · 93.0% | q6-winning-b mediumx2+slowx1 |
| SARSA + bandit | 5 | 91.3% | 84.9% | 40.9% | 5.1 s | 8.6 s | 89.7% | 1.8 | 2.34 | 101.2% · 94.2% · 66.4% · 100.0% · 94.6% | q6-winning-b fastx1+mediumx1 |

Control de salida — registros/s que reciben los sinks (20 min medidos): STOCK 1681; V4 2151; BANDIT 2007. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 3 comparaciones el umbral es p < 0.0167):

- SARSA vs Flink (por defecto), entrega (20 min medidos): +26.4%, p=0.254 (n=5 vs 5)
- SARSA vs Flink (por defecto), entrega en carga máxima (descriptiva): +41.3%, p=0.310 (n=5 vs 5)
- SARSA vs Flink (por defecto), entrega por subtarea (descriptiva): +22.0%, p=0.278 (n=5 vs 5)
- SARSA vs Flink (por defecto), latencia: -67.5%, p=0.230 (n=5 vs 5)
- SARSA vs Flink (por defecto), latencia p99: -65.8%, p=0.246 (n=5 vs 5)
- SARSA vs Flink (por defecto), backpressure: -56.7%, p=0.238 (n=5 vs 5)
- SARSA vs Flink (por defecto), entrega toda la corrida: +14.1%, p=0.452 (n=5 vs 5)
- SARSA vs Flink (por defecto), paralelismo medio: +0.8%, p=1.000 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega (20 min medidos): -5.9%, p=0.595 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega en carga máxima (descriptiva): -9.9%, p=0.690 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega por subtarea (descriptiva): -0.6%, p=0.992 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia: +57.5%, p=0.675 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia p99: +69.2%, p=0.325 (n=5 vs 5)
- SARSA + bandit vs SARSA, backpressure: +9.6%, p=0.865 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega toda la corrida: +3.4%, p=0.730 (n=5 vs 5)
- SARSA + bandit vs SARSA, paralelismo medio: -3.0%, p=0.762 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega (20 min medidos): +18.9%, p=0.286 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): +27.4%, p=0.317 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega por subtarea (descriptiva): +21.2%, p=0.476 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), latencia: -48.9%, p=0.294 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), latencia p99: -42.1%, p=0.373 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), backpressure: -52.5%, p=0.302 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega toda la corrida: +17.9%, p=0.357 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), paralelismo medio: -2.2%, p=0.857 (n=5 vs 5)

### Segunda sesión (R2): brazos agregados, sin repetir Flink por defecto
campaña: `results/monitor-campaign/20261108-153608`

| Brazo | n | Entrega (20 min medidos) | Entrega en carga máxima | Entrega por subtarea | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Flink (balanceo por tareas) | 5 | 73.9% | 63.9% | 37.6% | 19.4 s | 25.2 s | 79.0% | 0.0 | 2.27 | 94.8% · 101.6% · 94.0% · 45.7% · 33.3% | q6-winning-b fastx1+mediumx1 |
| Flink + bandit | 5 | 76.2% | 62.0% | 31.4% | 10.4 s | 15.8 s | 72.8% | 2.2 | 2.49 | 70.9% · 62.7% · 99.4% · 90.3% · 57.9% | q6-winning-b fastx1+slowx1 |

Control de salida — registros/s que reciben los sinks (20 min medidos): STOCK_TASKS 1572; STOCK_BANDIT 1603. Todas las corridas siguen emitiendo al final.

Comparaciones ENTRE SESIONES con Flink por defecto (sin referencia en la segunda sesión) (permutación exacta; con Bonferroni sobre 2 comparaciones el umbral es p < 0.0250):

- Flink (balanceo por tareas) vs Flink (por defecto), entrega (20 min medidos): -3.8%, p=0.746 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), entrega en carga máxima (descriptiva): -4.1%, p=0.778 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), entrega por subtarea (descriptiva): +11.3%, p=0.778 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), latencia: +94.7%, p=0.452 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), latencia p99: +70.6%, p=0.421 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), backpressure: +4.0%, p=0.937 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), entrega toda la corrida: +3.9%, p=0.770 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), paralelismo medio: -5.1%, p=0.690 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), entrega (20 min medidos): -0.7%, p=0.944 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): -7.1%, p=0.929 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), entrega por subtarea (descriptiva): -7.0%, p=0.810 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), latencia: +4.3%, p=0.944 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), latencia p99: +7.1%, p=0.881 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), backpressure: +0.2%, p=0.992 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), entrega toda la corrida: -4.2%, p=0.849 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), paralelismo medio: +4.0%, p=0.738 (n=5 vs 5)

Comparaciones ENTRE SESIONES con la propuesta (sin referencia en la segunda sesión) (permutación exacta; con Bonferroni sobre 3 comparaciones el umbral es p < 0.0167):

- SARSA vs Flink (balanceo por tareas), entrega (20 min medidos): +31.3%, p=0.222 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), entrega en carga máxima (descriptiva): +47.4%, p=0.302 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), entrega por subtarea (descriptiva): +9.6%, p=0.746 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), latencia: -83.3%, p=0.143 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), latencia p99: -79.9%, p=0.119 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), backpressure: -58.3%, p=0.365 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), entrega toda la corrida: +9.7%, p=0.492 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), paralelismo medio: +6.2%, p=0.746 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega (20 min medidos): +23.6%, p=0.310 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega en carga máxima (descriptiva): +32.8%, p=0.333 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega por subtarea (descriptiva): +8.9%, p=0.810 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), latencia: -73.7%, p=0.222 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), latencia p99: -66.0%, p=0.286 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), backpressure: -54.3%, p=0.357 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega toda la corrida: +13.5%, p=0.413 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), paralelismo medio: +3.1%, p=0.921 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega (20 min medidos): +19.8%, p=0.159 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega en carga máxima (descriptiva): +37.1%, p=0.222 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega por subtarea (descriptiva): +30.4%, p=0.206 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia: -51.0%, p=0.238 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia p99: -45.9%, p=0.278 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, backpressure: -52.6%, p=0.151 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega toda la corrida: +23.2%, p=0.135 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, paralelismo medio: -5.9%, p=0.635 (n=5 vs 5)

### Variante explorada R5: SARSA + bandit, el bandit solo al reescalar
campaña: `results/monitor-campaign/20261113-084924` — definida tras observar R4; comparaciones descriptivas, fuera de las familias declaradas

| Brazo | n | Entrega (20 min medidos) | Entrega en carga máxima | Entrega por subtarea | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SARSA + bandit solo al reescalar (explorada) | 5 | 99.0% | 98.7% | 51.2% | 2.9 s | 4.9 s | 95.7% | 0.8 | 1.96 | 100.1% · 98.7% · 98.2% · 100.2% · 98.1% | q6-winning-b fastx1+mediumx1 |

Control de salida — registros/s que reciben los sinks (20 min medidos): BANDIT_RESCALE 2114. Todas las corridas siguen emitiendo al final.

Comparaciones descriptivas (sin corrección):

- SARSA + bandit solo al reescalar (explorada) vs Flink (por defecto), entrega (20 min medidos): +29.0%, p=0.151
- SARSA + bandit solo al reescalar (explorada) vs Flink (por defecto), latencia p50: -70.8%, p=0.175
- SARSA + bandit solo al reescalar (explorada) vs Flink (por defecto), backpressure: -86.0%, p=0.127
- SARSA + bandit solo al reescalar (explorada) vs SARSA, entrega (20 min medidos): +2.1%, p=0.214
- SARSA + bandit solo al reescalar (explorada) vs SARSA, latencia p50: -9.9%, p=0.516
- SARSA + bandit solo al reescalar (explorada) vs SARSA, backpressure: -67.7%, p=0.151
- SARSA + bandit solo al reescalar (explorada) vs SARSA + bandit, entrega (20 min medidos): +8.5%, p=0.167
- SARSA + bandit solo al reescalar (explorada) vs SARSA + bandit, latencia p50: -42.8%, p=0.389
- SARSA + bandit solo al reescalar (explorada) vs SARSA + bandit, backpressure: -70.5%, p=0.087

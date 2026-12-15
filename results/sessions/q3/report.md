# Resultados de la sesión q3

v4 seleccionado en la fase G (todas las queries) para A, V y R: `results/characterizer/q3-v4-cpu2105-r40000-ucb.json` (V4_Q3, peor posición entre queries 2.33; scripts/select_v4.py).

## Bloque C — constante, sin reescalado (incluye generalización)
campaña: `results/monitor-campaign/20261028-120937`

| Brazo | n | Entrega (10 min medidos) | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|
| Flink (por defecto) | 5 | 63.8% | 7.6 s | 15.3 s | 64.3% | 0.0 | 2 | 69.2% · 72.8% · 48.2% · 83.0% · 45.9% | q3-state-joi mediumx1+slowx1 |
| SARSA | 5 | 93.1% | 1.7 s | 6.8 s | 91.8% | 0.4 | 2 | 91.5% · 91.4% · 93.3% · 95.6% · 93.9% | q3-state-joi mediumx1+slowx1 |
| Flink + bandit | 5 | 67.7% | 5.5 s | 14.3 s | 70.9% | 3.6 | 2 | 65.2% · 65.6% · 70.2% · 64.8% · 72.7% | q3-state-joi fastx1+mediumx1 |
| SARSA + bandit | 5 | 80.6% | 3.0 s | 9.1 s | 86.4% | 3.4 | 2 | 78.2% · 81.5% · 75.3% · 82.3% · 85.8% | q3-state-joi mediumx2 |

Control de salida — registros/s que reciben los sinks (10 min medidos): STOCK 1565; V4 2804; STOCK_BANDIT 1824; BANDIT 2330. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 4 comparaciones el umbral es p < 0.0125):

- SARSA vs Flink (por defecto), entrega (10 min medidos): +46.0%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), entrega en carga máxima (descriptiva): +45.8%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), latencia: -77.9%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), latencia p99: -55.6%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), backpressure: -50.9%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), entrega toda la corrida: +42.7%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs SARSA, entrega (10 min medidos): -13.4%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs SARSA, entrega en carga máxima (descriptiva): -14.0%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs SARSA, latencia: +77.4%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs SARSA, latencia p99: +34.3%, p=0.024 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs SARSA, backpressure: +17.4%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs SARSA, entrega toda la corrida: -5.9%, p=0.040 (n=5 vs 5) (p<0,05 sin corregir)
- Flink + bandit vs Flink (por defecto), entrega (10 min medidos): +6.1%, p=0.595 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): +6.1%, p=0.595 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), latencia: -27.3%, p=0.119 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), latencia p99: -6.5%, p=0.675 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), backpressure: -20.2%, p=0.024 (n=5 vs 5) (p<0,05 sin corregir)
- Flink + bandit vs Flink (por defecto), entrega toda la corrida: +10.3%, p=0.421 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega (10 min medidos): +19.1%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink + bandit, entrega en carga máxima (descriptiva): +18.1%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink + bandit, latencia: -46.1%, p=0.032 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink + bandit, latencia p99: -36.2%, p=0.016 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink + bandit, backpressure: -27.8%, p=0.024 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink + bandit, entrega toda la corrida: +21.8%, p=0.008 (n=5 vs 5) ✔

### Segunda sesión (A2): brazos agregados, sin repetir Flink por defecto
campaña: `results/monitor-campaign/20261108-204713`

| Brazo | n | Entrega (10 min medidos) | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|
| Flink (balanceo por tareas) | 5 | 89.4% | 2.7 s | 7.3 s | 89.1% | 0.0 | 2 | 91.0% · 91.1% · 88.4% · 94.5% · 82.3% | q3-state-joi fastx1+slowx1 |

Control de salida — registros/s que reciben los sinks (10 min medidos): STOCK_TASKS 2388. Todas las corridas siguen emitiendo al final.

Comparaciones ENTRE SESIONES con Flink por defecto (sin referencia en la segunda sesión) (permutación exacta; con Bonferroni sobre 1 comparaciones el umbral es p < 0.0500):

- Flink (balanceo por tareas) vs Flink (por defecto), entrega (10 min medidos): +40.1%, p=0.016 (n=5 vs 5) ✔
- Flink (balanceo por tareas) vs Flink (por defecto), entrega en carga máxima (descriptiva): +39.9%, p=0.016 (n=5 vs 5) ✔
- Flink (balanceo por tareas) vs Flink (por defecto), latencia: -63.9%, p=0.008 (n=5 vs 5) ✔
- Flink (balanceo por tareas) vs Flink (por defecto), latencia p99: -52.1%, p=0.008 (n=5 vs 5) ✔
- Flink (balanceo por tareas) vs Flink (por defecto), backpressure: -36.7%, p=0.008 (n=5 vs 5) ✔
- Flink (balanceo por tareas) vs Flink (por defecto), entrega toda la corrida: +38.6%, p=0.008 (n=5 vs 5) ✔

Comparaciones ENTRE SESIONES con la propuesta (sin referencia en la segunda sesión) (permutación exacta; con Bonferroni sobre 2 comparaciones el umbral es p < 0.0250):

- SARSA vs Flink (balanceo por tareas), entrega (10 min medidos): +4.1%, p=0.127 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), entrega en carga máxima (descriptiva): +4.2%, p=0.135 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), latencia: -38.8%, p=0.095 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), latencia p99: -7.4%, p=0.556 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), backpressure: -22.4%, p=0.111 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), entrega toda la corrida: +3.0%, p=0.254 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega (10 min medidos): -9.8%, p=0.016 (n=5 vs 5) ✔
- SARSA + bandit vs Flink (balanceo por tareas), entrega en carga máxima (descriptiva): -10.4%, p=0.016 (n=5 vs 5) ✔
- SARSA + bandit vs Flink (balanceo por tareas), latencia: +8.5%, p=0.762 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), latencia p99: +24.3%, p=0.167 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), backpressure: -8.9%, p=0.532 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega toda la corrida: -3.1%, p=0.095 (n=5 vs 5)

## Bloque G — constante, generalización
campaña: `results/monitor-campaign/20261025-133008`

| Brazo | n | Entrega (10 min medidos) | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|
| SARSA (Q3) | 3 | 95.8% | 1.3 s | 5.4 s | 94.0% | 0.7 | 2 | 95.6% · 98.0% · 93.9% | q3-state-joi mediumx2 |
| SARSA (Q5) | 3 | 63.8% | 5.6 s | 16.6 s | 67.0% | 1.0 | 2 | 84.0% · 50.6% · 56.9% | q3-state-joi fastx2 |
| SARSA (Q6) | 3 | 97.1% | 1.5 s | 5.1 s | 95.8% | 1.0 | 2 | 95.8% · 98.9% · 96.5% | q3-state-joi mediumx2 |
| SARSA (Q8) | 3 | 93.1% | 1.8 s | 6.6 s | 94.0% | 0.0 | 2 | 87.5% · 98.5% · 93.3% | q3-state-joi mediumx1+slowx1 |
| SARSA (Q11) | 3 | 52.7% | 7.5 s | 21.0 s | 60.1% | 1.0 | 2 | 52.8% · 51.6% · 53.6% | q3-state-joi fastx2 |
| SARSA sin entrenar | 3 | 80.9% | 3.6 s | 10.2 s | 82.6% | 1.0 | 2 | 89.4% · 96.8% · 56.5% | q3-state-joi mediumx2 |

Control de salida — registros/s que reciben los sinks (10 min medidos): V4_Q3 2814; V4_Q5 1614; V4_Q6 2869; V4_Q8 2741; V4_Q11 1216; V4_PRIOR 2261. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 5 comparaciones el umbral es p < 0.0100):

- SARSA (Q3) vs SARSA sin entrenar, entrega (10 min medidos): +18.5%, p=0.300 (n=3 vs 3)
- SARSA (Q3) vs SARSA sin entrenar, entrega en carga máxima (descriptiva): +18.3%, p=0.300 (n=3 vs 3)
- SARSA (Q3) vs SARSA sin entrenar, latencia: -64.0%, p=0.400 (n=3 vs 3)
- SARSA (Q3) vs SARSA sin entrenar, latencia p99: -47.1%, p=0.400 (n=3 vs 3)
- SARSA (Q3) vs SARSA sin entrenar, backpressure: -42.1%, p=0.300 (n=3 vs 3)
- SARSA (Q3) vs SARSA sin entrenar, entrega toda la corrida: +13.8%, p=0.300 (n=3 vs 3)
- SARSA (Q5) vs SARSA sin entrenar, entrega (10 min medidos): -21.1%, p=0.300 (n=3 vs 3)
- SARSA (Q5) vs SARSA sin entrenar, entrega en carga máxima (descriptiva): -22.2%, p=0.200 (n=3 vs 3)
- SARSA (Q5) vs SARSA sin entrenar, latencia: +54.2%, p=0.500 (n=3 vs 3)
- SARSA (Q5) vs SARSA sin entrenar, latencia p99: +62.8%, p=0.200 (n=3 vs 3)
- SARSA (Q5) vs SARSA sin entrenar, backpressure: +35.0%, p=0.400 (n=3 vs 3)
- SARSA (Q5) vs SARSA sin entrenar, entrega toda la corrida: -18.9%, p=0.200 (n=3 vs 3)
- SARSA (Q6) vs SARSA sin entrenar, entrega (10 min medidos): +20.0%, p=0.300 (n=3 vs 3)
- SARSA (Q6) vs SARSA sin entrenar, entrega en carga máxima (descriptiva): +19.3%, p=0.300 (n=3 vs 3)
- SARSA (Q6) vs SARSA sin entrenar, latencia: -58.1%, p=0.400 (n=3 vs 3)
- SARSA (Q6) vs SARSA sin entrenar, latencia p99: -49.8%, p=0.300 (n=3 vs 3)
- SARSA (Q6) vs SARSA sin entrenar, backpressure: -35.7%, p=0.400 (n=3 vs 3)
- SARSA (Q6) vs SARSA sin entrenar, entrega toda la corrida: +16.0%, p=0.200 (n=3 vs 3)
- SARSA (Q8) vs SARSA sin entrenar, entrega (10 min medidos): +15.1%, p=0.600 (n=3 vs 3)
- SARSA (Q8) vs SARSA sin entrenar, entrega en carga máxima (descriptiva): +16.0%, p=0.600 (n=3 vs 3)
- SARSA (Q8) vs SARSA sin entrenar, latencia: -50.1%, p=0.400 (n=3 vs 3)
- SARSA (Q8) vs SARSA sin entrenar, latencia p99: -34.9%, p=0.900 (n=3 vs 3)
- SARSA (Q8) vs SARSA sin entrenar, backpressure: -27.7%, p=0.500 (n=3 vs 3)
- SARSA (Q8) vs SARSA sin entrenar, entrega toda la corrida: +13.8%, p=0.300 (n=3 vs 3)
- SARSA (Q11) vs SARSA sin entrenar, entrega (10 min medidos): -34.9%, p=0.100 (n=3 vs 3)
- SARSA (Q11) vs SARSA sin entrenar, entrega en carga máxima (descriptiva): -35.2%, p=0.100 (n=3 vs 3)
- SARSA (Q11) vs SARSA sin entrenar, latencia: +107.9%, p=0.100 (n=3 vs 3)
- SARSA (Q11) vs SARSA sin entrenar, latencia p99: +105.9%, p=0.100 (n=3 vs 3)
- SARSA (Q11) vs SARSA sin entrenar, backpressure: +61.0%, p=0.100 (n=3 vs 3)
- SARSA (Q11) vs SARSA sin entrenar, entrega toda la corrida: -27.2%, p=0.200 (n=3 vs 3)

Brecha de generalización (últimos 10 min, contra V4_Q3, la tabla entrenada en esta query):

- V4_Q5: 63.8% vs V4 propio 95.8% (-33.4%, p=0.100)
- V4_Q6: 97.1% vs V4 propio 95.8% (+1.3%, p=0.400)
- V4_Q8: 93.1% vs V4 propio 95.8% (-2.8%, p=0.500)
- V4_Q11: 52.7% vs V4 propio 95.8% (-45.0%, p=0.100)

## Bloque V — sinusoide, sin reescalado
campaña: `results/monitor-campaign/20261028-190759`

| Brazo | n | Entrega (20 min medidos) | Entrega en carga máxima | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|---|
| Flink (por defecto) | 5 | 78.4% | 64.7% | 3.5 s | 8.7 s | 79.6% | 0.0 | 2 | 77.2% · 86.1% · 95.1% · 77.5% · 56.1% | q3-state-joi mediumx1+slowx1 |
| SARSA | 5 | 91.1% | 84.1% | 1.8 s | 5.0 s | 90.7% | 0.6 | 2 | 90.5% · 89.4% · 92.6% · 90.7% · 92.4% | q3-state-joi mediumx2 |
| Flink + bandit | 5 | 72.5% | 55.7% | 4.7 s | 9.8 s | 74.4% | 4.8 | 2 | 72.1% · 71.0% · 73.6% · 64.8% · 80.8% | q3-state-joi fastx1+mediumx1 |
| SARSA + bandit | 5 | 77.1% | 63.9% | 2.8 s | 7.7 s | 80.7% | 4.0 | 2 | 71.6% · 73.4% · 85.0% · 73.9% · 81.5% | q3-state-joi mediumx1+slowx1 |

Control de salida — registros/s que reciben los sinks (20 min medidos): STOCK 1807; V4 2264; STOCK_BANDIT 1734; BANDIT 1892. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 3 comparaciones el umbral es p < 0.0167):

- SARSA vs Flink (por defecto), entrega (20 min medidos): +16.2%, p=0.063 (n=5 vs 5)
- SARSA vs Flink (por defecto), entrega en carga máxima (descriptiva): +29.9%, p=0.087 (n=5 vs 5)
- SARSA vs Flink (por defecto), latencia: -50.4%, p=0.127 (n=5 vs 5)
- SARSA vs Flink (por defecto), latencia p99: -42.5%, p=0.079 (n=5 vs 5)
- SARSA vs Flink (por defecto), backpressure: -31.4%, p=0.127 (n=5 vs 5)
- SARSA vs Flink (por defecto), entrega toda la corrida: +14.0%, p=0.087 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega (20 min medidos): -15.4%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs SARSA, entrega en carga máxima (descriptiva): -24.0%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs SARSA, latencia: +58.5%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs SARSA, latencia p99: +53.9%, p=0.063 (n=5 vs 5)
- SARSA + bandit vs SARSA, backpressure: +18.2%, p=0.119 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega toda la corrida: -11.1%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink (por defecto), entrega (20 min medidos): -1.7%, p=0.857 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): -1.3%, p=0.952 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), latencia: -21.4%, p=0.595 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), latencia p99: -11.6%, p=0.651 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), backpressure: -19.0%, p=0.429 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega toda la corrida: +1.4%, p=0.913 (n=5 vs 5)

Comparaciones AGREGADAS tras los resultados de Q8 (permutación exacta; con Bonferroni sobre 2 comparaciones el umbral es p < 0.0250):

- Flink + bandit vs Flink (por defecto), entrega (20 min medidos): -7.6%, p=0.413 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): -14.0%, p=0.389 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), latencia: +31.3%, p=0.413 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), latencia p99: +12.7%, p=0.635 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), backpressure: -5.7%, p=0.802 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), entrega toda la corrida: -6.6%, p=0.492 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega (20 min medidos): +6.4%, p=0.206 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega en carga máxima (descriptiva): +14.8%, p=0.238 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia: -40.1%, p=0.079 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia p99: -21.5%, p=0.278 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, backpressure: -14.1%, p=0.222 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega toda la corrida: +8.5%, p=0.056 (n=5 vs 5)

### Segunda sesión (V2): brazos agregados, sin repetir Flink por defecto
campaña: `results/monitor-campaign/20261108-223211`

| Brazo | n | Entrega (20 min medidos) | Entrega en carga máxima | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|---|
| Flink (balanceo por tareas) | 5 | 89.2% | 80.3% | 1.4 s | 5.3 s | 90.1% | 0.0 | 2 | 86.9% · 91.1% · 86.5% · 90.9% · 90.6% | q3-state-joi fastx1+mediumx1 |

Control de salida — registros/s que reciben los sinks (20 min medidos): STOCK_TASKS 2079. Todas las corridas siguen emitiendo al final.

Comparaciones ENTRE SESIONES con Flink por defecto (sin referencia en la segunda sesión) (permutación exacta; con Bonferroni sobre 1 comparaciones el umbral es p < 0.0500):

- Flink (balanceo por tareas) vs Flink (por defecto), entrega (20 min medidos): +13.8%, p=0.103 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), entrega en carga máxima (descriptiva): +24.2%, p=0.135 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), latencia: -59.9%, p=0.079 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), latencia p99: -38.5%, p=0.095 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), backpressure: -29.0%, p=0.175 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), entrega toda la corrida: +13.2%, p=0.103 (n=5 vs 5)

Comparaciones ENTRE SESIONES con la propuesta (sin referencia en la segunda sesión) (permutación exacta; con Bonferroni sobre 2 comparaciones el umbral es p < 0.0250):

- SARSA vs Flink (balanceo por tareas), entrega (20 min medidos): +2.2%, p=0.175 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), entrega en carga máxima (descriptiva): +4.6%, p=0.071 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), latencia: +23.6%, p=0.310 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), latencia p99: -6.6%, p=0.468 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), backpressure: -3.4%, p=0.786 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), entrega toda la corrida: +0.7%, p=0.698 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega (20 min medidos): -13.6%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink (balanceo por tareas), entrega en carga máxima (descriptiva): -20.5%, p=0.016 (n=5 vs 5) ✔
- SARSA + bandit vs Flink (balanceo por tareas), latencia: +95.9%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink (balanceo por tareas), latencia p99: +43.7%, p=0.111 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), backpressure: +14.2%, p=0.262 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega toda la corrida: -10.4%, p=0.008 (n=5 vs 5) ✔

## Bloque R — sinusoide, con reescalado coordinado
campaña: STOCK de `results/monitor-campaign/20261110-204427`, V4, BANDIT de `results/monitor-campaign/20261112-094132`

| Brazo | n | Entrega (20 min medidos) | Entrega en carga máxima | Entrega por subtarea | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Flink (por defecto) | 5 | 73.5% | 59.7% | 29.2% | 3.5 s | 9.1 s | 73.2% | 0.0 | 2.58 | 57.6% · 76.6% · 73.6% · 74.3% · 85.3% | q3-state-joi fastx1+slowx2 |
| SARSA | 5 | 81.2% | 71.9% | 36.6% | 2.9 s | 7.2 s | 84.4% | 0.2 | 2.28 | 90.2% · 92.1% · 78.7% · 81.2% · 64.0% | q3-state-joi mediumx1+slowx2 |
| SARSA + bandit | 5 | 83.1% | 73.9% | 38.2% | 2.4 s | 6.3 s | 85.7% | 1.6 | 2.24 | 88.8% · 72.0% · 81.7% · 86.7% · 86.5% | q3-state-joi mediumx1+slowx2 |

Control de salida — registros/s que reciben los sinks (20 min medidos): STOCK 1674; V4 1909; BANDIT 1971. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 3 comparaciones el umbral es p < 0.0167):

- SARSA vs Flink (por defecto), entrega (20 min medidos): +10.6%, p=0.302 (n=5 vs 5)
- SARSA vs Flink (por defecto), entrega en carga máxima (descriptiva): +20.4%, p=0.302 (n=5 vs 5)
- SARSA vs Flink (por defecto), entrega por subtarea (descriptiva): +25.3%, p=0.183 (n=5 vs 5)
- SARSA vs Flink (por defecto), latencia: -18.4%, p=0.571 (n=5 vs 5)
- SARSA vs Flink (por defecto), latencia p99: -20.7%, p=0.333 (n=5 vs 5)
- SARSA vs Flink (por defecto), backpressure: -3.9%, p=0.865 (n=5 vs 5)
- SARSA vs Flink (por defecto), entrega toda la corrida: +15.2%, p=0.127 (n=5 vs 5)
- SARSA vs Flink (por defecto), paralelismo medio: -11.7%, p=0.270 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega (20 min medidos): +2.3%, p=0.762 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega en carga máxima (descriptiva): +2.9%, p=0.825 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega por subtarea (descriptiva): +4.2%, p=0.738 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia: -16.4%, p=0.690 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia p99: -12.8%, p=0.667 (n=5 vs 5)
- SARSA + bandit vs SARSA, backpressure: -12.0%, p=0.675 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega toda la corrida: +1.5%, p=0.770 (n=5 vs 5)
- SARSA + bandit vs SARSA, paralelismo medio: -1.8%, p=0.913 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega (20 min medidos): +13.2%, p=0.127 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): +23.9%, p=0.111 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega por subtarea (descriptiva): +30.6%, p=0.103 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), latencia: -31.7%, p=0.230 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), latencia p99: -30.8%, p=0.071 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), backpressure: -15.4%, p=0.429 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega toda la corrida: +17.0%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink (por defecto), paralelismo medio: -13.3%, p=0.183 (n=5 vs 5)

### Segunda sesión (R2): brazos agregados, sin repetir Flink por defecto
campaña: `results/monitor-campaign/20261109-010726`

| Brazo | n | Entrega (20 min medidos) | Entrega en carga máxima | Entrega por subtarea | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Flink (balanceo por tareas) | 5 | 78.1% | 65.0% | 35.7% | 3.3 s | 8.1 s | 80.1% | 0.0 | 2.20 | 73.9% · 84.9% · 77.5% · 75.1% · 78.9% | q3-state-joi mediumx1+slowx2 |
| Flink + bandit | 5 | 75.7% | 63.0% | 29.4% | 2.9 s | 8.1 s | 74.8% | 2.2 | 2.63 | 88.9% · 76.8% · 78.4% · 69.9% · 64.7% | q3-state-joi fastx2+mediumx1 |

Control de salida — registros/s que reciben los sinks (20 min medidos): STOCK_TASKS 1883; STOCK_BANDIT 1798. Todas las corridas siguen emitiendo al final.

Comparaciones ENTRE SESIONES con Flink por defecto (sin referencia en la segunda sesión) (permutación exacta; con Bonferroni sobre 2 comparaciones el umbral es p < 0.0250):

- Flink (balanceo por tareas) vs Flink (por defecto), entrega (20 min medidos): +6.2%, p=0.381 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), entrega en carga máxima (descriptiva): +9.0%, p=0.532 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), entrega por subtarea (descriptiva): +22.1%, p=0.127 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), latencia: -6.0%, p=0.794 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), latencia p99: -10.8%, p=0.563 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), backpressure: -14.9%, p=0.421 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), entrega toda la corrida: +9.4%, p=0.230 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), paralelismo medio: -14.9%, p=0.103 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), entrega (20 min medidos): +3.1%, p=0.714 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): +5.5%, p=0.730 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), entrega por subtarea (descriptiva): +0.5%, p=0.960 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), latencia: -16.1%, p=0.571 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), latencia p99: -11.2%, p=0.603 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), backpressure: -12.3%, p=0.500 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), entrega toda la corrida: +2.1%, p=0.817 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), paralelismo medio: +2.1%, p=0.889 (n=5 vs 5)

Comparaciones ENTRE SESIONES con la propuesta (sin referencia en la segunda sesión) (permutación exacta; con Bonferroni sobre 3 comparaciones el umbral es p < 0.0167):

- SARSA vs Flink (balanceo por tareas), entrega (20 min medidos): +4.1%, p=0.595 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), entrega en carga máxima (descriptiva): +10.5%, p=0.381 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), entrega por subtarea (descriptiva): +2.6%, p=0.825 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), latencia: -13.1%, p=0.667 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), latencia p99: -11.2%, p=0.563 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), backpressure: +13.0%, p=0.667 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), entrega toda la corrida: +5.3%, p=0.302 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), paralelismo medio: +3.7%, p=0.683 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega (20 min medidos): +6.5%, p=0.198 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega en carga máxima (descriptiva): +13.7%, p=0.087 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega por subtarea (descriptiva): +7.0%, p=0.556 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), latencia: -27.4%, p=0.310 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), latencia p99: -22.5%, p=0.190 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), backpressure: -0.5%, p=0.976 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega toda la corrida: +6.9%, p=0.079 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), paralelismo medio: +1.8%, p=0.849 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega (20 min medidos): +9.8%, p=0.183 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega en carga máxima (descriptiva): +17.4%, p=0.135 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega por subtarea (descriptiva): +30.0%, p=0.071 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia: -18.6%, p=0.421 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia p99: -22.1%, p=0.183 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, backpressure: -3.5%, p=0.841 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega toda la corrida: +14.6%, p=0.040 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink + bandit, paralelismo medio: -15.1%, p=0.119 (n=5 vs 5)

### Variante explorada R5: SARSA + bandit, el bandit solo al reescalar
campaña: `results/monitor-campaign/20261113-112537` — definida tras observar R4; comparaciones descriptivas, fuera de las familias declaradas

| Brazo | n | Entrega (20 min medidos) | Entrega en carga máxima | Entrega por subtarea | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SARSA + bandit solo al reescalar (explorada) | 5 | 79.5% | 70.6% | 34.6% | 2.6 s | 7.1 s | 82.6% | 0.4 | 2.30 | 77.0% · 70.0% · 87.8% · 69.2% · 93.5% | q3-state-joi fastx1+mediumx1+slowx1 |

Control de salida — registros/s que reciben los sinks (20 min medidos): BANDIT_RESCALE 1909. Todas las corridas siguen emitiendo al final.

Comparaciones descriptivas (sin corrección):

- SARSA + bandit solo al reescalar (explorada) vs Flink (por defecto), entrega (20 min medidos): +8.2%, p=0.429
- SARSA + bandit solo al reescalar (explorada) vs Flink (por defecto), latencia p50: -24.7%, p=0.405
- SARSA + bandit solo al reescalar (explorada) vs Flink (por defecto), backpressure: -26.9%, p=0.175
- SARSA + bandit solo al reescalar (explorada) vs SARSA, entrega (20 min medidos): -2.1%, p=0.817
- SARSA + bandit solo al reescalar (explorada) vs SARSA, latencia p50: -7.8%, p=0.873
- SARSA + bandit solo al reescalar (explorada) vs SARSA, backpressure: -23.9%, p=0.357
- SARSA + bandit solo al reescalar (explorada) vs SARSA + bandit, entrega (20 min medidos): -4.4%, p=0.524
- SARSA + bandit solo al reescalar (explorada) vs SARSA + bandit, latencia p50: +10.3%, p=0.810
- SARSA + bandit solo al reescalar (explorada) vs SARSA + bandit, backpressure: -13.6%, p=0.421

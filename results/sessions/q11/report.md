# Resultados de la sesión q11

v4 seleccionado en la fase G (todas las queries) para A, V y R: `results/characterizer/q3-v4-cpu2105-r40000-ucb.json` (V4_Q3, peor posición entre queries 2.33; scripts/select_v4.py).

## Bloque C — constante, sin reescalado (incluye generalización)
campaña: `results/monitor-campaign/20261030-193059`

| Brazo | n | Entrega (10 min medidos) | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|
| Flink (por defecto) | 5 | 57.1% | 10.1 s | 13.0 s | 56.7% | 0.0 | 2 | 58.8% · 40.0% · 67.8% · 82.2% · 36.9% | q11-sessions slowx2 |
| SARSA | 5 | 100.0% | 2.3 s | 2.4 s | 95.8% | 1.0 | 2 | 99.3% · 99.6% · 100.0% · 100.4% · 100.7% | q11-sessions fastx1+mediumx1 |
| Flink + bandit | 5 | 100.4% | 2.3 s | 2.7 s | 90.9% | 1.2 | 2 | 101.0% · 100.3% · 99.9% · 100.7% · 100.0% | q11-sessions fastx1+mediumx1 |
| SARSA + bandit | 5 | 100.2% | 2.3 s | 2.4 s | 98.9% | 0.4 | 2 | 100.0% · 99.6% · 100.4% · 100.3% · 100.7% | q11-sessions fastx1+mediumx1 |

Control de salida — registros/s que reciben los sinks (10 min medidos): STOCK 1380; V4 1904; STOCK_BANDIT 1909; BANDIT 1906. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 4 comparaciones el umbral es p < 0.0125):

- SARSA vs Flink (por defecto), entrega (10 min medidos): +75.0%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), entrega en carga máxima (descriptiva): +74.8%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), latencia: -77.4%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), latencia p99: -81.4%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), backpressure: -99.5%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), entrega toda la corrida: +68.9%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs SARSA, entrega (10 min medidos): +0.2%, p=0.587 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega en carga máxima (descriptiva): -0.4%, p=0.389 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia: +0.2%, p=0.103 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia p99: +0.9%, p=0.238 (n=5 vs 5)
- SARSA + bandit vs SARSA, backpressure: +257.9%, p=0.254 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega toda la corrida: +3.2%, p=0.016 (n=5 vs 5) (p<0,05 sin corregir)
- Flink + bandit vs Flink (por defecto), entrega (10 min medidos): +75.7%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): +74.7%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), latencia: -77.1%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), latencia p99: -79.2%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), backpressure: -99.4%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), entrega toda la corrida: +60.2%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink + bandit, entrega (10 min medidos): -0.2%, p=0.556 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega en carga máxima (descriptiva): -0.3%, p=0.548 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia: -1.2%, p=0.873 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia p99: -10.0%, p=0.825 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, backpressure: +192.7%, p=0.365 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega toda la corrida: +8.8%, p=0.008 (n=5 vs 5) ✔

### Segunda sesión (A2): brazos agregados, sin repetir Flink por defecto
campaña: `results/monitor-campaign/20261107-224822`

| Brazo | n | Entrega (10 min medidos) | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|
| Flink (balanceo por tareas) | 5 | 84.6% | 6.1 s | 7.0 s | 85.4% | 0.0 | 2 | 77.1% · 64.4% · 100.0% · 81.4% · 100.1% | q11-sessions fastx1+slowx1 |

Control de salida — registros/s que reciben los sinks (10 min medidos): STOCK_TASKS 1853. Todas las corridas siguen emitiendo al final.

Comparaciones ENTRE SESIONES con Flink por defecto (sin referencia en la segunda sesión) (permutación exacta; con Bonferroni sobre 1 comparaciones el umbral es p < 0.0500):

- Flink (balanceo por tareas) vs Flink (por defecto), entrega (10 min medidos): +48.1%, p=0.056 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), entrega en carga máxima (descriptiva): +47.8%, p=0.056 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), latencia: -39.5%, p=0.063 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), latencia p99: -46.5%, p=0.048 (n=5 vs 5) ✔
- Flink (balanceo por tareas) vs Flink (por defecto), backpressure: -39.7%, p=0.413 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), entrega toda la corrida: +50.5%, p=0.048 (n=5 vs 5) ✔

Comparaciones ENTRE SESIONES con la propuesta (sin referencia en la segunda sesión) (permutación exacta; con Bonferroni sobre 2 comparaciones el umbral es p < 0.0250):

- SARSA vs Flink (balanceo por tareas), entrega (10 min medidos): +18.2%, p=0.103 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), entrega en carga máxima (descriptiva): +18.3%, p=0.111 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), latencia: -62.7%, p=0.079 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), latencia p99: -65.3%, p=0.040 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA vs Flink (balanceo por tareas), backpressure: -99.2%, p=0.056 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), entrega toda la corrida: +12.2%, p=0.167 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega (10 min medidos): +18.5%, p=0.063 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega en carga máxima (descriptiva): +17.8%, p=0.127 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), latencia: -62.6%, p=0.159 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), latencia p99: -65.0%, p=0.119 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), backpressure: -97.2%, p=0.103 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega toda la corrida: +15.8%, p=0.135 (n=5 vs 5)

## Bloque G — constante, generalización
campaña: `results/monitor-campaign/20261025-065500`

| Brazo | n | Entrega (10 min medidos) | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|
| SARSA (Q3) | 3 | 100.4% | 2.3 s | 2.5 s | 97.1% | 0.7 | 2 | 99.7% · 100.3% · 101.0% | q11-sessions fastx1+mediumx1 |
| SARSA (Q5) | 3 | 71.8% | 8.7 s | 10.3 s | 74.1% | 1.0 | 2 | 77.2% · 62.7% · 75.6% | q11-sessions fastx1+slowx1 |
| SARSA (Q6) | 3 | 80.1% | 6.7 s | 7.8 s | 80.1% | 1.0 | 2 | 100.0% · 69.5% · 70.8% | q11-sessions mediumx2 |
| SARSA (Q8) | 3 | 82.5% | 6.5 s | 7.5 s | 82.0% | 0.0 | 2 | 70.3% · 100.6% · 76.5% | q11-sessions mediumx2 |
| SARSA (Q11) | 3 | 99.7% | 2.3 s | 2.5 s | 94.9% | 1.0 | 2 | 99.7% · 100.5% · 98.9% | q11-sessions fastx1+mediumx1 |
| SARSA sin entrenar | 3 | 79.5% | 6.7 s | 7.7 s | 79.5% | 0.7 | 2 | 69.6% · 69.1% · 99.9% | q11-sessions mediumx2 |

Control de salida — registros/s que reciben los sinks (10 min medidos): V4_Q3 1998; V4_Q5 1759; V4_Q6 1924; V4_Q8 1893; V4_Q11 1992; V4_PRIOR 1920. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 5 comparaciones el umbral es p < 0.0100):

- SARSA (Q3) vs SARSA sin entrenar, entrega (10 min medidos): +26.2%, p=0.200 (n=3 vs 3)
- SARSA (Q3) vs SARSA sin entrenar, entrega en carga máxima (descriptiva): +27.1%, p=0.100 (n=3 vs 3)
- SARSA (Q3) vs SARSA sin entrenar, latencia: -65.8%, p=0.400 (n=3 vs 3)
- SARSA (Q3) vs SARSA sin entrenar, latencia p99: -67.9%, p=0.300 (n=3 vs 3)
- SARSA (Q3) vs SARSA sin entrenar, backpressure: -92.6%, p=0.300 (n=3 vs 3)
- SARSA (Q3) vs SARSA sin entrenar, entrega toda la corrida: +22.0%, p=0.300 (n=3 vs 3)
- SARSA (Q5) vs SARSA sin entrenar, entrega (10 min medidos): -9.7%, p=0.700 (n=3 vs 3)
- SARSA (Q5) vs SARSA sin entrenar, entrega en carga máxima (descriptiva): -9.0%, p=0.700 (n=3 vs 3)
- SARSA (Q5) vs SARSA sin entrenar, latencia: +29.6%, p=0.700 (n=3 vs 3)
- SARSA (Q5) vs SARSA sin entrenar, latencia p99: +33.5%, p=0.600 (n=3 vs 3)
- SARSA (Q5) vs SARSA sin entrenar, backpressure: +49.3%, p=0.500 (n=3 vs 3)
- SARSA (Q5) vs SARSA sin entrenar, entrega toda la corrida: -6.8%, p=0.800 (n=3 vs 3)
- SARSA (Q6) vs SARSA sin entrenar, entrega (10 min medidos): +0.7%, p=0.700 (n=3 vs 3)
- SARSA (Q6) vs SARSA sin entrenar, entrega en carga máxima (descriptiva): +1.2%, p=0.600 (n=3 vs 3)
- SARSA (Q6) vs SARSA sin entrenar, latencia: -0.2%, p=0.700 (n=3 vs 3)
- SARSA (Q6) vs SARSA sin entrenar, latencia p99: +1.4%, p=0.700 (n=3 vs 3)
- SARSA (Q6) vs SARSA sin entrenar, backpressure: +0.4%, p=0.800 (n=3 vs 3)
- SARSA (Q6) vs SARSA sin entrenar, entrega toda la corrida: +0.7%, p=0.700 (n=3 vs 3)
- SARSA (Q8) vs SARSA sin entrenar, entrega (10 min medidos): +3.7%, p=0.500 (n=3 vs 3)
- SARSA (Q8) vs SARSA sin entrenar, entrega en carga máxima (descriptiva): +3.6%, p=0.500 (n=3 vs 3)
- SARSA (Q8) vs SARSA sin entrenar, latencia: -3.6%, p=0.700 (n=3 vs 3)
- SARSA (Q8) vs SARSA sin entrenar, latencia p99: -3.0%, p=0.900 (n=3 vs 3)
- SARSA (Q8) vs SARSA sin entrenar, backpressure: +5.7%, p=0.900 (n=3 vs 3)
- SARSA (Q8) vs SARSA sin entrenar, entrega toda la corrida: +3.1%, p=0.600 (n=3 vs 3)
- SARSA (Q11) vs SARSA sin entrenar, entrega (10 min medidos): +25.3%, p=0.300 (n=3 vs 3)
- SARSA (Q11) vs SARSA sin entrenar, entrega en carga máxima (descriptiva): +26.1%, p=0.100 (n=3 vs 3)
- SARSA (Q11) vs SARSA sin entrenar, latencia: -65.8%, p=0.400 (n=3 vs 3)
- SARSA (Q11) vs SARSA sin entrenar, latencia p99: -67.2%, p=0.400 (n=3 vs 3)
- SARSA (Q11) vs SARSA sin entrenar, backpressure: -89.4%, p=0.400 (n=3 vs 3)
- SARSA (Q11) vs SARSA sin entrenar, entrega toda la corrida: +19.4%, p=0.400 (n=3 vs 3)

Brecha de generalización (últimos 10 min, contra V4_Q11, la tabla entrenada en esta query):

- V4_Q3: 100.4% vs V4 propio 99.7% (+0.7%, p=0.500)
- V4_Q5: 71.8% vs V4 propio 99.7% (-28.0%, p=0.100)
- V4_Q6: 80.1% vs V4 propio 99.7% (-19.7%, p=0.300)
- V4_Q8: 82.5% vs V4 propio 99.7% (-17.3%, p=0.400)

## Bloque V — sinusoide, sin reescalado
campaña: `results/monitor-campaign/20261031-022015`

| Brazo | n | Entrega (20 min medidos) | Entrega en carga máxima | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|---|
| Flink (por defecto) | 5 | 71.4% | 59.6% | 7.3 s | 9.0 s | 71.6% | 0.0 | 2 | 64.1% · 39.9% · 101.2% · 74.6% · 77.1% | q11-sessions fastx1+slowx1 |
| SARSA | 5 | 99.8% | 98.9% | 2.6 s | 2.9 s | 98.9% | 0.4 | 2 | 100.3% · 100.3% · 98.6% · 102.3% · 97.4% | q11-sessions fastx1+mediumx1 |
| Flink + bandit | 5 | 99.1% | 98.7% | 2.5 s | 3.1 s | 94.6% | 1.2 | 2 | 100.1% · 99.5% · 100.6% · 96.8% · 98.4% | q11-sessions fastx2 |
| SARSA + bandit | 5 | 99.2% | 99.0% | 2.5 s | 3.1 s | 97.9% | 1.6 | 2 | 98.8% · 100.0% · 97.7% · 101.4% · 98.3% | q11-sessions fastx1+mediumx1 |

Control de salida — registros/s que reciben los sinks (20 min medidos): STOCK 1521; V4 1746; STOCK_BANDIT 1741; BANDIT 1744. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 3 comparaciones el umbral es p < 0.0167):

- SARSA vs Flink (por defecto), entrega (20 min medidos): +39.8%, p=0.040 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA vs Flink (por defecto), entrega en carga máxima (descriptiva): +65.8%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA vs Flink (por defecto), latencia: -64.7%, p=0.032 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA vs Flink (por defecto), latencia p99: -68.2%, p=0.032 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA vs Flink (por defecto), backpressure: -75.2%, p=0.032 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA vs Flink (por defecto), entrega toda la corrida: +38.1%, p=0.040 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs SARSA, entrega (20 min medidos): -0.6%, p=0.595 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega en carga máxima (descriptiva): +0.1%, p=0.889 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia: -3.4%, p=0.841 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia p99: +7.8%, p=0.929 (n=5 vs 5)
- SARSA + bandit vs SARSA, backpressure: -58.8%, p=0.183 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega toda la corrida: -1.0%, p=0.540 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega (20 min medidos): +39.0%, p=0.040 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): +66.0%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink (por defecto), latencia: -65.9%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink (por defecto), latencia p99: -65.7%, p=0.032 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink (por defecto), backpressure: -89.8%, p=0.024 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink (por defecto), entrega toda la corrida: +36.8%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)

Comparaciones AGREGADAS tras los resultados de Q8 (permutación exacta; con Bonferroni sobre 2 comparaciones el umbral es p < 0.0250):

- Flink + bandit vs Flink (por defecto), entrega (20 min medidos): +38.8%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- Flink + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): +65.5%, p=0.040 (n=5 vs 5) (p<0,05 sin corregir)
- Flink + bandit vs Flink (por defecto), latencia: -65.9%, p=0.040 (n=5 vs 5) (p<0,05 sin corregir)
- Flink + bandit vs Flink (por defecto), latencia p99: -65.2%, p=0.032 (n=5 vs 5) (p<0,05 sin corregir)
- Flink + bandit vs Flink (por defecto), backpressure: -93.1%, p=0.016 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), entrega toda la corrida: +32.0%, p=0.063 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega (20 min medidos): +0.1%, p=0.881 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega en carga máxima (descriptiva): +0.3%, p=0.802 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia: -0.0%, p=0.992 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia p99: -1.6%, p=0.794 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, backpressure: +49.2%, p=0.540 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega toda la corrida: +3.6%, p=0.238 (n=5 vs 5)

### Segunda sesión (V2): brazos agregados, sin repetir Flink por defecto
campaña: `results/monitor-campaign/20261108-003225`

| Brazo | n | Entrega (20 min medidos) | Entrega en carga máxima | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|---|
| Flink (balanceo por tareas) | 5 | 79.8% | 66.8% | 5.7 s | 6.8 s | 80.6% | 0.0 | 2 | 72.7% · 72.4% · 97.7% · 81.9% · 74.0% | q11-sessions fastx1+slowx1 |

Control de salida — registros/s que reciben los sinks (20 min medidos): STOCK_TASKS 1471. Todas las corridas siguen emitiendo al final.

Comparaciones ENTRE SESIONES con Flink por defecto (sin referencia en la segunda sesión) (permutación exacta; con Bonferroni sobre 1 comparaciones el umbral es p < 0.0500):

- Flink (balanceo por tareas) vs Flink (por defecto), entrega (20 min medidos): +11.8%, p=0.460 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), entrega en carga máxima (descriptiva): +11.9%, p=0.627 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), latencia: -21.5%, p=0.381 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), latencia p99: -24.0%, p=0.341 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), backpressure: -14.1%, p=0.476 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), entrega toda la corrida: +12.5%, p=0.460 (n=5 vs 5)

Comparaciones ENTRE SESIONES con la propuesta (sin referencia en la segunda sesión) (permutación exacta; con Bonferroni sobre 2 comparaciones el umbral es p < 0.0250):

- SARSA vs Flink (balanceo por tareas), entrega (20 min medidos): +25.1%, p=0.016 (n=5 vs 5) ✔
- SARSA vs Flink (balanceo por tareas), entrega en carga máxima (descriptiva): +48.2%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (balanceo por tareas), latencia: -55.1%, p=0.032 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA vs Flink (balanceo por tareas), latencia p99: -58.2%, p=0.032 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA vs Flink (balanceo por tareas), backpressure: -71.1%, p=0.032 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA vs Flink (balanceo por tareas), entrega toda la corrida: +22.7%, p=0.016 (n=5 vs 5) ✔
- SARSA + bandit vs Flink (balanceo por tareas), entrega (20 min medidos): +24.4%, p=0.016 (n=5 vs 5) ✔
- SARSA + bandit vs Flink (balanceo por tareas), entrega en carga máxima (descriptiva): +48.3%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink (balanceo por tareas), latencia: -56.6%, p=0.032 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink (balanceo por tareas), latencia p99: -54.9%, p=0.032 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink (balanceo por tareas), backpressure: -88.1%, p=0.032 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink (balanceo por tareas), entrega toda la corrida: +21.6%, p=0.016 (n=5 vs 5) ✔

## Bloque R — sinusoide, con reescalado coordinado
campaña: STOCK de `results/monitor-campaign/20261113-061613`, V4, BANDIT de `results/monitor-campaign/20261113-010951`

| Brazo | n | Entrega (20 min medidos) | Entrega en carga máxima | Entrega por subtarea | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Flink (por defecto) | 5 | 67.6% | 57.2% | 29.9% | 8.3 s | 11.0 s | 69.1% | 0.0 | 2.43 | 53.1% · 62.6% · 66.7% · 55.7% · 100.1% | q11-sessions mediumx1+slowx2 |
| SARSA | 5 | 88.5% | 81.6% | 41.6% | 4.6 s | 6.2 s | 89.8% | 0.8 | 2.14 | 99.5% · 76.9% · 98.2% · 77.4% · 90.5% | q11-sessions fastx1+mediumx1 |
| SARSA + bandit | 5 | 90.4% | 83.8% | 46.0% | 4.0 s | 5.7 s | 91.9% | 1.8 | 2.00 | 78.9% · 99.1% · 94.3% · 95.9% · 83.6% | q11-sessions fastx1+mediumx1 |

Control de salida — registros/s que reciben los sinks (20 min medidos): STOCK 1391; V4 1639; BANDIT 1660. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 3 comparaciones el umbral es p < 0.0167):

- SARSA vs Flink (por defecto), entrega (20 min medidos): +30.9%, p=0.071 (n=5 vs 5)
- SARSA vs Flink (por defecto), entrega en carga máxima (descriptiva): +42.6%, p=0.111 (n=5 vs 5)
- SARSA vs Flink (por defecto), entrega por subtarea (descriptiva): +39.1%, p=0.151 (n=5 vs 5)
- SARSA vs Flink (por defecto), latencia: -44.8%, p=0.056 (n=5 vs 5)
- SARSA vs Flink (por defecto), latencia p99: -43.5%, p=0.040 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA vs Flink (por defecto), backpressure: -47.0%, p=0.111 (n=5 vs 5)
- SARSA vs Flink (por defecto), entrega toda la corrida: +30.0%, p=0.071 (n=5 vs 5)
- SARSA vs Flink (por defecto), paralelismo medio: -11.6%, p=0.278 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega (20 min medidos): +2.1%, p=0.722 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega en carga máxima (descriptiva): +2.7%, p=0.738 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega por subtarea (descriptiva): +10.5%, p=0.325 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia: -12.1%, p=0.627 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia p99: -8.1%, p=0.817 (n=5 vs 5)
- SARSA + bandit vs SARSA, backpressure: -37.0%, p=0.190 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega toda la corrida: +2.4%, p=0.683 (n=5 vs 5)
- SARSA + bandit vs SARSA, paralelismo medio: -6.8%, p=0.421 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega (20 min medidos): +33.6%, p=0.063 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): +46.5%, p=0.079 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega por subtarea (descriptiva): +53.7%, p=0.087 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), latencia: -51.5%, p=0.032 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink (por defecto), latencia p99: -48.1%, p=0.063 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), backpressure: -66.6%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink (por defecto), entrega toda la corrida: +33.1%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink (por defecto), paralelismo medio: -17.6%, p=0.143 (n=5 vs 5)

### Segunda sesión (R2): brazos agregados, sin repetir Flink por defecto
campaña: `results/monitor-campaign/20261108-030644`

| Brazo | n | Entrega (20 min medidos) | Entrega en carga máxima | Entrega por subtarea | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Flink (balanceo por tareas) | 5 | 87.1% | 80.2% | 41.0% | 4.7 s | 6.8 s | 88.1% | 0.0 | 2.18 | 93.2% · 86.4% · 78.8% · 98.7% · 78.2% | q11-sessions fastx1+mediumx1+slowx1 |
| Flink + bandit | 5 | 94.0% | 91.3% | 37.4% | 3.5 s | 4.9 s | 91.3% | 0.8 | 2.53 | 96.9% · 99.9% · 95.6% · 81.3% · 96.2% | q11-sessions fastx1+mediumx1+slowx1 |

Control de salida — registros/s que reciben los sinks (20 min medidos): STOCK_TASKS 1643; STOCK_BANDIT 1713. Todas las corridas siguen emitiendo al final.

Comparaciones ENTRE SESIONES con Flink por defecto (sin referencia en la segunda sesión) (permutación exacta; con Bonferroni sobre 2 comparaciones el umbral es p < 0.0250):

- Flink (balanceo por tareas) vs Flink (por defecto), entrega (20 min medidos): +28.7%, p=0.079 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), entrega en carga máxima (descriptiva): +40.1%, p=0.127 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), entrega por subtarea (descriptiva): +37.2%, p=0.206 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), latencia: -43.4%, p=0.040 (n=5 vs 5) (p<0,05 sin corregir)
- Flink (balanceo por tareas) vs Flink (por defecto), latencia p99: -38.2%, p=0.040 (n=5 vs 5) (p<0,05 sin corregir)
- Flink (balanceo por tareas) vs Flink (por defecto), backpressure: -52.6%, p=0.119 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), entrega toda la corrida: +27.5%, p=0.071 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), paralelismo medio: -10.1%, p=0.365 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), entrega (20 min medidos): +38.9%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- Flink + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): +59.6%, p=0.040 (n=5 vs 5) (p<0,05 sin corregir)
- Flink + bandit vs Flink (por defecto), entrega por subtarea (descriptiva): +24.9%, p=0.341 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), latencia: -57.8%, p=0.032 (n=5 vs 5) (p<0,05 sin corregir)
- Flink + bandit vs Flink (por defecto), latencia p99: -55.6%, p=0.032 (n=5 vs 5) (p<0,05 sin corregir)
- Flink + bandit vs Flink (por defecto), backpressure: -66.2%, p=0.040 (n=5 vs 5) (p<0,05 sin corregir)
- Flink + bandit vs Flink (por defecto), entrega toda la corrida: +32.1%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- Flink + bandit vs Flink (por defecto), paralelismo medio: +4.4%, p=0.659 (n=5 vs 5)

Comparaciones ENTRE SESIONES con la propuesta (sin referencia en la segunda sesión) (permutación exacta; con Bonferroni sobre 3 comparaciones el umbral es p < 0.0167):

- SARSA vs Flink (balanceo por tareas), entrega (20 min medidos): +1.7%, p=0.841 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), entrega en carga máxima (descriptiva): +1.8%, p=0.778 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), entrega por subtarea (descriptiva): +1.4%, p=0.929 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), latencia: -2.5%, p=0.889 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), latencia p99: -8.7%, p=0.579 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), backpressure: +11.8%, p=0.762 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), entrega toda la corrida: +2.0%, p=0.841 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), paralelismo medio: -1.7%, p=0.849 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega (20 min medidos): +3.8%, p=0.532 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega en carga máxima (descriptiva): +4.6%, p=0.722 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega por subtarea (descriptiva): +12.0%, p=0.413 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), latencia: -14.3%, p=0.548 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), latencia p99: -16.1%, p=0.571 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), backpressure: -29.6%, p=0.365 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega toda la corrida: +4.4%, p=0.373 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), paralelismo medio: -8.4%, p=0.413 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega (20 min medidos): -3.8%, p=0.484 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega en carga máxima (descriptiva): -8.2%, p=0.317 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega por subtarea (descriptiva): +23.0%, p=0.087 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia: +15.0%, p=0.675 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia p99: +16.9%, p=0.722 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, backpressure: -1.4%, p=0.984 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega toda la corrida: +0.7%, p=0.833 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, paralelismo medio: -21.1%, p=0.024 (n=5 vs 5) (p<0,05 sin corregir)

### Variante explorada R5: SARSA + bandit, el bandit solo al reescalar
campaña: `results/monitor-campaign/20261113-191010` — definida tras observar R4; comparaciones descriptivas, fuera de las familias declaradas

| Brazo | n | Entrega (20 min medidos) | Entrega en carga máxima | Entrega por subtarea | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SARSA + bandit solo al reescalar (explorada) | 5 | 97.5% | 96.7% | 46.2% | 4.0 s | 7.4 s | 96.2% | 0.4 | 2.13 | 98.5% · 99.1% · 95.7% · 96.5% · 97.8% | q11-sessions fastx2 |

Control de salida — registros/s que reciben los sinks (20 min medidos): BANDIT_RESCALE 1647. Todas las corridas siguen emitiendo al final.

Comparaciones descriptivas (sin corrección):

- SARSA + bandit solo al reescalar (explorada) vs Flink (por defecto), entrega (20 min medidos): +44.2%, p=0.048
- SARSA + bandit solo al reescalar (explorada) vs Flink (por defecto), latencia p50: -51.6%, p=0.048
- SARSA + bandit solo al reescalar (explorada) vs Flink (por defecto), backpressure: -87.7%, p=0.024
- SARSA + bandit solo al reescalar (explorada) vs SARSA, entrega (20 min medidos): +10.2%, p=0.151
- SARSA + bandit solo al reescalar (explorada) vs SARSA, latencia p50: -12.2%, p=0.437
- SARSA + bandit solo al reescalar (explorada) vs SARSA, backpressure: -76.8%, p=0.008
- SARSA + bandit solo al reescalar (explorada) vs SARSA + bandit, entrega (20 min medidos): +7.9%, p=0.103
- SARSA + bandit solo al reescalar (explorada) vs SARSA + bandit, latencia p50: -0.2%, p=0.984
- SARSA + bandit solo al reescalar (explorada) vs SARSA + bandit, backpressure: -63.1%, p=0.048

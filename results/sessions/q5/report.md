# Resultados de la sesión q5

v4 seleccionado en la fase G (todas las queries) para A, V y R: `results/characterizer/q3-v4-cpu2105-r40000-ucb.json` (V4_Q3, peor posición entre queries 2.33; scripts/select_v4.py).

## Bloque C — constante, sin reescalado (incluye generalización)
campaña: `results/monitor-campaign/20261027-083019`

| Brazo | n | Entrega (10 min medidos) | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|
| Flink (por defecto) | 5 | 34.3% | 34.9 s | 41.7 s | 34.2% | 0.0 | 2 | 23.7% · 48.3% · 23.8% · 52.5% · 23.2% | hot-items-co slowx2 |
| SARSA | 5 | 98.1% | 9.6 s | 11.7 s | 90.5% | 1.0 | 2 | 98.1% · 98.2% · 98.5% · 97.5% · 98.0% | hot-items-co fastx1+mediumx1 |
| Flink + bandit | 5 | 97.1% | 7.4 s | 9.6 s | 92.7% | 1.0 | 2 | 95.9% · 99.7% · 98.8% · 98.7% · 92.4% | hot-items-co fastx1+mediumx1 |
| SARSA + bandit | 5 | 90.4% | 10.0 s | 12.4 s | 84.7% | 3.2 | 2 | 85.8% · 86.4% · 96.9% · 85.7% · 97.4% | hot-items-co fastx1+mediumx1 |

Control de salida — registros/s que reciben los sinks (10 min medidos): STOCK 1; V4 1; STOCK_BANDIT 1; BANDIT 1. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 4 comparaciones el umbral es p < 0.0125):

- SARSA vs Flink (por defecto), entrega (10 min medidos): +186.0%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), entrega en carga máxima (descriptiva): +185.1%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), latencia: -72.5%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), latencia p99: -72.1%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), backpressure: -32.5%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), entrega toda la corrida: +164.8%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs SARSA, entrega (10 min medidos): -7.8%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs SARSA, entrega en carga máxima (descriptiva): -7.5%, p=0.056 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia: +4.5%, p=0.810 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia p99: +6.7%, p=0.738 (n=5 vs 5)
- SARSA + bandit vs SARSA, backpressure: -23.7%, p=0.452 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega toda la corrida: -6.4%, p=0.040 (n=5 vs 5) (p<0,05 sin corregir)
- Flink + bandit vs Flink (por defecto), entrega (10 min medidos): +183.1%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): +183.9%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), latencia: -78.8%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), latencia p99: -76.9%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), backpressure: -63.2%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), entrega toda la corrida: +171.2%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink + bandit, entrega (10 min medidos): -6.8%, p=0.071 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega en carga máxima (descriptiva): -7.1%, p=0.071 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia: +35.3%, p=0.206 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia p99: +28.9%, p=0.222 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, backpressure: +39.9%, p=0.421 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega toda la corrida: -8.6%, p=0.071 (n=5 vs 5)

### Segunda sesión (A2): brazos agregados, sin repetir Flink por defecto
campaña: `results/monitor-campaign/20261107-130607`

| Brazo | n | Entrega (10 min medidos) | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|
| Flink (balanceo por tareas) | 5 | 69.8% | 14.5 s | 17.8 s | 70.3% | 0.0 | 2 | 46.4% · 99.9% · 56.3% · 47.0% · 99.2% | hot-items-co fastx1+mediumx1 |

Control de salida — registros/s que reciben los sinks (10 min medidos): STOCK_TASKS 1. Todas las corridas siguen emitiendo al final.

Comparaciones ENTRE SESIONES con Flink por defecto (sin referencia en la segunda sesión) (permutación exacta; con Bonferroni sobre 1 comparaciones el umbral es p < 0.0500):

- Flink (balanceo por tareas) vs Flink (por defecto), entrega (10 min medidos): +103.4%, p=0.048 (n=5 vs 5) ✔
- Flink (balanceo por tareas) vs Flink (por defecto), entrega en carga máxima (descriptiva): +101.9%, p=0.048 (n=5 vs 5) ✔
- Flink (balanceo por tareas) vs Flink (por defecto), latencia: -58.5%, p=0.048 (n=5 vs 5) ✔
- Flink (balanceo por tareas) vs Flink (por defecto), latencia p99: -57.4%, p=0.048 (n=5 vs 5) ✔
- Flink (balanceo por tareas) vs Flink (por defecto), backpressure: -35.6%, p=0.444 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), entrega toda la corrida: +105.5%, p=0.032 (n=5 vs 5) ✔

Comparaciones ENTRE SESIONES con la propuesta (sin referencia en la segunda sesión) (permutación exacta; con Bonferroni sobre 2 comparaciones el umbral es p < 0.0250):

- SARSA vs Flink (balanceo por tareas), entrega (10 min medidos): +40.6%, p=0.167 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), entrega en carga máxima (descriptiva): +41.2%, p=0.095 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), latencia: -33.8%, p=0.333 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), latencia p99: -34.4%, p=0.317 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), backpressure: +4.8%, p=0.984 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), entrega toda la corrida: +28.8%, p=0.167 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega (10 min medidos): +29.7%, p=0.167 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega en carga máxima (descriptiva): +30.6%, p=0.167 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), latencia: -30.8%, p=0.397 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), latencia p99: -30.0%, p=0.357 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), backpressure: -20.0%, p=0.643 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega toda la corrida: +20.6%, p=0.238 (n=5 vs 5)

## Bloque G — constante, generalización
campaña: `results/monitor-campaign/20261024-072228`

| Brazo | n | Entrega (10 min medidos) | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|
| SARSA (Q5) | 3 | 47.2% | 24.9 s | 30.2 s | 47.8% | 1.0 | 2 | 47.1% · 47.7% · 46.8% | hot-items-co fastx1+slowx1 |
| SARSA (Q6) | 3 | 53.6% | 20.4 s | 24.1 s | 54.8% | 0.0 | 2 | 53.8% · 52.9% · 54.2% | hot-items-co mediumx2 |
| SARSA (Q8) | 3 | 53.4% | 20.4 s | 24.1 s | 54.4% | 0.0 | 2 | 52.7% · 53.2% · 54.2% | hot-items-co mediumx2 |
| SARSA (Q11) | 3 | 98.9% | 5.4 s | 7.4 s | 92.7% | 1.0 | 2 | 97.6% · 99.2% · 100.0% | hot-items-co fastx1+mediumx1 |
| SARSA sin entrenar | 3 | 53.9% | 20.4 s | 23.9 s | 53.3% | 0.3 | 2 | 54.3% · 55.0% · 52.5% | hot-items-co mediumx2 |
| SARSA (Q3) | 3 | 81.8% | 11.3 s | 14.3 s | 77.8% | 1.0 | 2 | 99.3% · 98.0% · 48.1% | hot-items-co fastx1+mediumx1 |

Control de salida — registros/s que reciben los sinks (10 min medidos): V4_Q5 1; V4_Q6 1; V4_Q8 1; V4_Q11 1; V4_PRIOR 1; V4_Q3 1. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 5 comparaciones el umbral es p < 0.0100):

- SARSA (Q5) vs SARSA sin entrenar, entrega (10 min medidos): -12.5%, p=0.100 (n=3 vs 3)
- SARSA (Q5) vs SARSA sin entrenar, entrega en carga máxima (descriptiva): -12.4%, p=0.100 (n=3 vs 3)
- SARSA (Q5) vs SARSA sin entrenar, latencia: +22.1%, p=0.100 (n=3 vs 3)
- SARSA (Q5) vs SARSA sin entrenar, latencia p99: +26.1%, p=0.100 (n=3 vs 3)
- SARSA (Q5) vs SARSA sin entrenar, backpressure: +0.5%, p=0.700 (n=3 vs 3)
- SARSA (Q5) vs SARSA sin entrenar, entrega toda la corrida: -10.2%, p=0.100 (n=3 vs 3)
- SARSA (Q6) vs SARSA sin entrenar, entrega (10 min medidos): -0.6%, p=0.700 (n=3 vs 3)
- SARSA (Q6) vs SARSA sin entrenar, entrega en carga máxima (descriptiva): +0.1%, p=0.900 (n=3 vs 3)
- SARSA (Q6) vs SARSA sin entrenar, latencia: +0.0%, p=1.000 (n=3 vs 3)
- SARSA (Q6) vs SARSA sin entrenar, latencia p99: +0.9%, p=0.800 (n=3 vs 3)
- SARSA (Q6) vs SARSA sin entrenar, backpressure: -2.5%, p=0.600 (n=3 vs 3)
- SARSA (Q6) vs SARSA sin entrenar, entrega toda la corrida: +2.9%, p=0.300 (n=3 vs 3)
- SARSA (Q8) vs SARSA sin entrenar, entrega (10 min medidos): -1.1%, p=0.600 (n=3 vs 3)
- SARSA (Q8) vs SARSA sin entrenar, entrega en carga máxima (descriptiva): -0.7%, p=0.800 (n=3 vs 3)
- SARSA (Q8) vs SARSA sin entrenar, latencia: +0.3%, p=0.900 (n=3 vs 3)
- SARSA (Q8) vs SARSA sin entrenar, latencia p99: +0.7%, p=0.800 (n=3 vs 3)
- SARSA (Q8) vs SARSA sin entrenar, backpressure: -0.0%, p=0.600 (n=3 vs 3)
- SARSA (Q8) vs SARSA sin entrenar, entrega toda la corrida: +2.0%, p=0.400 (n=3 vs 3)
- SARSA (Q11) vs SARSA sin entrenar, entrega (10 min medidos): +83.4%, p=0.100 (n=3 vs 3)
- SARSA (Q11) vs SARSA sin entrenar, entrega en carga máxima (descriptiva): +84.6%, p=0.100 (n=3 vs 3)
- SARSA (Q11) vs SARSA sin entrenar, latencia: -73.5%, p=0.100 (n=3 vs 3)
- SARSA (Q11) vs SARSA sin entrenar, latencia p99: -69.1%, p=0.100 (n=3 vs 3)
- SARSA (Q11) vs SARSA sin entrenar, backpressure: -83.7%, p=0.100 (n=3 vs 3)
- SARSA (Q11) vs SARSA sin entrenar, entrega toda la corrida: +74.0%, p=0.100 (n=3 vs 3)
- SARSA (Q3) vs SARSA sin entrenar, entrega (10 min medidos): +51.7%, p=0.400 (n=3 vs 3)
- SARSA (Q3) vs SARSA sin entrenar, entrega en carga máxima (descriptiva): +51.3%, p=0.400 (n=3 vs 3)
- SARSA (Q3) vs SARSA sin entrenar, latencia: -44.5%, p=0.400 (n=3 vs 3)
- SARSA (Q3) vs SARSA sin entrenar, latencia p99: -40.3%, p=0.400 (n=3 vs 3)
- SARSA (Q3) vs SARSA sin entrenar, backpressure: -59.8%, p=0.400 (n=3 vs 3)
- SARSA (Q3) vs SARSA sin entrenar, entrega toda la corrida: +45.9%, p=0.100 (n=3 vs 3)

Brecha de generalización (últimos 10 min, contra V4_Q5, la tabla entrenada en esta query):

- V4_Q6: 53.6% vs V4 propio 47.2% (+13.6%, p=0.100)
- V4_Q8: 53.4% vs V4 propio 47.2% (+13.0%, p=0.100)
- V4_Q11: 98.9% vs V4 propio 47.2% (+109.6%, p=0.100)
- V4_Q3: 81.8% vs V4 propio 47.2% (+73.3%, p=0.100)

## Bloque V — sinusoide, sin reescalado
campaña: `results/monitor-campaign/20261027-151911`

| Brazo | n | Entrega (20 min medidos) | Entrega en carga máxima | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|---|
| Flink (por defecto) | 5 | 51.9% | 38.4% | 23.9 s | 28.7 s | 51.0% | 0.0 | 2 | 61.2% · 28.2% · 60.3% · 55.1% · 54.6% | hot-items-co mediumx2 |
| SARSA | 5 | 92.5% | 86.0% | 6.6 s | 8.3 s | 90.5% | 0.6 | 2 | 92.6% · 91.2% · 92.3% · 89.7% · 96.7% | hot-items-co fastx1+mediumx1 |
| Flink + bandit | 5 | 82.9% | 77.2% | 9.0 s | 14.3 s | 76.2% | 4.6 | 2 | 75.3% · 83.5% · 80.6% · 85.2% · 89.9% | hot-items-co fastx2 |
| SARSA + bandit | 5 | 81.7% | 72.7% | 8.7 s | 13.5 s | 82.3% | 4.0 | 2 | 83.1% · 81.5% · 81.7% · 82.0% · 80.4% | hot-items-co fastx1+mediumx1 |

Control de salida — registros/s que reciben los sinks (20 min medidos): STOCK 1; V4 1; STOCK_BANDIT 1; BANDIT 1. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 3 comparaciones el umbral es p < 0.0167):

- SARSA vs Flink (por defecto), entrega (20 min medidos): +78.3%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), entrega en carga máxima (descriptiva): +123.9%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), latencia: -72.4%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), latencia p99: -71.1%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), backpressure: -63.3%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), entrega toda la corrida: +77.4%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs SARSA, entrega (20 min medidos): -11.6%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs SARSA, entrega en carga máxima (descriptiva): -15.4%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs SARSA, latencia: +32.6%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs SARSA, latencia p99: +62.4%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs SARSA, backpressure: +8.5%, p=0.476 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega toda la corrida: -9.1%, p=0.016 (n=5 vs 5) ✔
- SARSA + bandit vs Flink (por defecto), entrega (20 min medidos): +57.6%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): +89.4%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink (por defecto), latencia: -63.4%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink (por defecto), latencia p99: -53.0%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink (por defecto), backpressure: -60.2%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink (por defecto), entrega toda la corrida: +61.3%, p=0.008 (n=5 vs 5) ✔

Comparaciones AGREGADAS tras los resultados de Q8 (permutación exacta; con Bonferroni sobre 2 comparaciones el umbral es p < 0.0250):

- Flink + bandit vs Flink (por defecto), entrega (20 min medidos): +59.8%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): +100.9%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), latencia: -62.4%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), latencia p99: -50.0%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), backpressure: -65.9%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), entrega toda la corrida: +49.4%, p=0.016 (n=5 vs 5) ✔
- SARSA + bandit vs Flink + bandit, entrega (20 min medidos): -1.4%, p=0.627 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega en carga máxima (descriptiva): -5.8%, p=0.397 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia: -2.8%, p=0.770 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia p99: -6.1%, p=0.532 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, backpressure: +16.8%, p=0.437 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega toda la corrida: +8.0%, p=0.206 (n=5 vs 5)

### Segunda sesión (V2): brazos agregados, sin repetir Flink por defecto
campaña: `results/monitor-campaign/20261107-145029`

| Brazo | n | Entrega (20 min medidos) | Entrega en carga máxima | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|---|
| Flink (balanceo por tareas) | 5 | 64.8% | 55.3% | 19.6 s | 23.5 s | 65.8% | 0.0 | 2 | 54.9% · 29.1% · 90.2% · 95.7% · 54.3% | hot-items-co fastx1+slowx1 |

Control de salida — registros/s que reciben los sinks (20 min medidos): STOCK_TASKS 1. Todas las corridas siguen emitiendo al final.

Comparaciones ENTRE SESIONES con Flink por defecto (sin referencia en la segunda sesión) (permutación exacta; con Bonferroni sobre 1 comparaciones el umbral es p < 0.0500):

- Flink (balanceo por tareas) vs Flink (por defecto), entrega (20 min medidos): +25.0%, p=0.389 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), entrega en carga máxima (descriptiva): +43.9%, p=0.349 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), latencia: -18.2%, p=0.563 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), latencia p99: -18.1%, p=0.556 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), backpressure: -19.8%, p=0.341 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), entrega toda la corrida: +29.0%, p=0.302 (n=5 vs 5)

Comparaciones ENTRE SESIONES con la propuesta (sin referencia en la segunda sesión) (permutación exacta; con Bonferroni sobre 2 comparaciones el umbral es p < 0.0250):

- SARSA vs Flink (balanceo por tareas), entrega (20 min medidos): +42.7%, p=0.095 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), entrega en carga máxima (descriptiva): +55.6%, p=0.111 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), latencia: -66.3%, p=0.032 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA vs Flink (balanceo por tareas), latencia p99: -64.7%, p=0.016 (n=5 vs 5) ✔
- SARSA vs Flink (balanceo por tareas), backpressure: -54.2%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (balanceo por tareas), entrega toda la corrida: +37.5%, p=0.135 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega (20 min medidos): +26.1%, p=0.167 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega en carga máxima (descriptiva): +31.6%, p=0.206 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), latencia: -55.3%, p=0.167 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), latencia p99: -42.6%, p=0.167 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), backpressure: -50.4%, p=0.056 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega toda la corrida: +25.0%, p=0.222 (n=5 vs 5)

## Bloque R — sinusoide, con reescalado coordinado
campaña: STOCK de `results/monitor-campaign/20261111-124706`, V4, BANDIT de `results/monitor-campaign/20261112-195614`

| Brazo | n | Entrega (20 min medidos) | Entrega en carga máxima | Entrega por subtarea | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Flink (por defecto) | 5 | 80.2% | 69.0% | 28.5% | 11.1 s | 15.7 s | 80.7% | 0.0 | 2.84 | 76.9% · 74.2% · 96.4% · 75.8% · 77.4% | hot-items-co fastx1+mediumx1+slowx1 |
| SARSA | 5 | 68.1% | 57.1% | 26.1% | 17.2 s | 22.9 s | 70.1% | 1.0 | 2.66 | 76.6% · 79.5% · 59.8% · 42.6% · 82.3% | hot-items-co fastx1+mediumx1+slowx1 |
| SARSA + bandit | 5 | 82.2% | 70.7% | 30.6% | 9.6 s | 15.6 s | 80.9% | 3.0 | 2.70 | 85.3% · 73.9% · 85.0% · 86.2% · 80.6% | hot-items-co fastx1+mediumx1 |

Control de salida — registros/s que reciben los sinks (20 min medidos): STOCK 1; V4 1; BANDIT 1. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 3 comparaciones el umbral es p < 0.0167):

- SARSA vs Flink (por defecto), entrega (20 min medidos): -15.0%, p=0.262 (n=5 vs 5)
- SARSA vs Flink (por defecto), entrega en carga máxima (descriptiva): -17.2%, p=0.278 (n=5 vs 5)
- SARSA vs Flink (por defecto), entrega por subtarea (descriptiva): -8.3%, p=0.571 (n=5 vs 5)
- SARSA vs Flink (por defecto), latencia: +53.9%, p=0.230 (n=5 vs 5)
- SARSA vs Flink (por defecto), latencia p99: +46.1%, p=0.167 (n=5 vs 5)
- SARSA vs Flink (por defecto), backpressure: +28.9%, p=0.452 (n=5 vs 5)
- SARSA vs Flink (por defecto), entrega toda la corrida: -13.1%, p=0.254 (n=5 vs 5)
- SARSA vs Flink (por defecto), paralelismo medio: -6.5%, p=0.500 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega (20 min medidos): +20.6%, p=0.087 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega en carga máxima (descriptiva): +23.8%, p=0.190 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega por subtarea (descriptiva): +17.0%, p=0.175 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia: -44.0%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs SARSA, latencia p99: -31.7%, p=0.016 (n=5 vs 5) ✔
- SARSA + bandit vs SARSA, backpressure: -50.2%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs SARSA, entrega toda la corrida: +15.4%, p=0.159 (n=5 vs 5)
- SARSA + bandit vs SARSA, paralelismo medio: +1.5%, p=0.937 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega (20 min medidos): +2.5%, p=0.698 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): +2.4%, p=0.817 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega por subtarea (descriptiva): +7.2%, p=0.468 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), latencia: -13.7%, p=0.437 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), latencia p99: -0.3%, p=0.968 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), backpressure: -35.8%, p=0.127 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega toda la corrida: +0.3%, p=0.984 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), paralelismo medio: -5.1%, p=0.270 (n=5 vs 5)

### Segunda sesión (R2): brazos agregados, sin repetir Flink por defecto
campaña: `results/monitor-campaign/20261107-172501`

| Brazo | n | Entrega (20 min medidos) | Entrega en carga máxima | Entrega por subtarea | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Flink (balanceo por tareas) | 5 | 76.2% | 63.3% | 28.7% | 14.2 s | 19.0 s | 75.0% | 0.0 | 2.71 | 68.9% · 75.4% · 82.1% · 78.0% · 76.4% | hot-items-co fastx1+mediumx1+slowx1 |
| Flink + bandit | 5 | 93.1% | 89.7% | 34.3% | 6.4 s | 12.2 s | 87.0% | 1.4 | 2.72 | 91.6% · 97.6% · 95.0% · 89.7% · 91.6% | hot-items-co fastx2+mediumx1 |

Control de salida — registros/s que reciben los sinks (20 min medidos): STOCK_TASKS 1; STOCK_BANDIT 1. Todas las corridas siguen emitiendo al final.

Comparaciones ENTRE SESIONES con Flink por defecto (sin referencia en la segunda sesión) (permutación exacta; con Bonferroni sobre 2 comparaciones el umbral es p < 0.0250):

- Flink (balanceo por tareas) vs Flink (por defecto), entrega (20 min medidos): -5.0%, p=0.524 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), entrega en carga máxima (descriptiva): -8.3%, p=0.556 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), entrega por subtarea (descriptiva): +0.8%, p=0.984 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), latencia: +27.3%, p=0.103 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), latencia p99: +21.2%, p=0.214 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), backpressure: +17.1%, p=0.603 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), entrega toda la corrida: -7.0%, p=0.373 (n=5 vs 5)
- Flink (balanceo por tareas) vs Flink (por defecto), paralelismo medio: -4.6%, p=0.595 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), entrega (20 min medidos): +16.1%, p=0.040 (n=5 vs 5) (p<0,05 sin corregir)
- Flink + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): +29.9%, p=0.032 (n=5 vs 5) (p<0,05 sin corregir)
- Flink + bandit vs Flink (por defecto), entrega por subtarea (descriptiva): +20.2%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- Flink + bandit vs Flink (por defecto), latencia: -42.2%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- Flink + bandit vs Flink (por defecto), latencia p99: -22.2%, p=0.159 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), backpressure: -69.7%, p=0.040 (n=5 vs 5) (p<0,05 sin corregir)
- Flink + bandit vs Flink (por defecto), entrega toda la corrida: +7.9%, p=0.246 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), paralelismo medio: -4.4%, p=0.270 (n=5 vs 5)

Comparaciones ENTRE SESIONES con la propuesta (sin referencia en la segunda sesión) (permutación exacta; con Bonferroni sobre 3 comparaciones el umbral es p < 0.0167):

- SARSA vs Flink (balanceo por tareas), entrega (20 min medidos): -10.5%, p=0.397 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), entrega en carga máxima (descriptiva): -9.8%, p=0.476 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), entrega por subtarea (descriptiva): -9.1%, p=0.579 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), latencia: +20.9%, p=0.651 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), latencia p99: +20.5%, p=0.508 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), backpressure: +10.1%, p=0.778 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), entrega toda la corrida: -6.5%, p=0.563 (n=5 vs 5)
- SARSA vs Flink (balanceo por tareas), paralelismo medio: -1.9%, p=0.738 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega (20 min medidos): +7.9%, p=0.095 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega en carga máxima (descriptiva): +11.7%, p=0.143 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), entrega por subtarea (descriptiva): +6.4%, p=0.532 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), latencia: -32.2%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink (balanceo por tareas), latencia p99: -17.8%, p=0.024 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink (balanceo por tareas), backpressure: -45.2%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink (balanceo por tareas), entrega toda la corrida: +7.9%, p=0.230 (n=5 vs 5)
- SARSA + bandit vs Flink (balanceo por tareas), paralelismo medio: -0.4%, p=0.976 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega (20 min medidos): -11.7%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink + bandit, entrega en carga máxima (descriptiva): -21.2%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink + bandit, entrega por subtarea (descriptiva): -10.8%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink + bandit, latencia: +49.3%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink + bandit, latencia p99: +28.1%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink + bandit, backpressure: +111.7%, p=0.024 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink + bandit, entrega toda la corrida: -7.0%, p=0.159 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, paralelismo medio: -0.7%, p=0.849 (n=5 vs 5)

### Variante explorada R5: SARSA + bandit, el bandit solo al reescalar
campaña: `results/monitor-campaign/20261113-163455` — definida tras observar R4; comparaciones descriptivas, fuera de las familias declaradas

| Brazo | n | Entrega (20 min medidos) | Entrega en carga máxima | Entrega por subtarea | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SARSA + bandit solo al reescalar (explorada) | 5 | 86.9% | 78.7% | 37.2% | 7.8 s | 13.3 s | 83.8% | 0.8 | 2.39 | 77.3% · 78.3% · 88.7% · 97.6% · 92.4% | hot-items-co fastx2+mediumx1 |

Control de salida — registros/s que reciben los sinks (20 min medidos): BANDIT_RESCALE 1. Todas las corridas siguen emitiendo al final.

Comparaciones descriptivas (sin corrección):

- SARSA + bandit solo al reescalar (explorada) vs Flink (por defecto), entrega (20 min medidos): +8.4%, p=0.278
- SARSA + bandit solo al reescalar (explorada) vs Flink (por defecto), latencia p50: -30.0%, p=0.151
- SARSA + bandit solo al reescalar (explorada) vs Flink (por defecto), backpressure: -42.5%, p=0.190
- SARSA + bandit solo al reescalar (explorada) vs SARSA, entrega (20 min medidos): +27.5%, p=0.063
- SARSA + bandit solo al reescalar (explorada) vs SARSA, latencia p50: -54.5%, p=0.008
- SARSA + bandit solo al reescalar (explorada) vs SARSA, backpressure: -55.4%, p=0.071
- SARSA + bandit solo al reescalar (explorada) vs SARSA + bandit, entrega (20 min medidos): +5.7%, p=0.333
- SARSA + bandit solo al reescalar (explorada) vs SARSA + bandit, latencia p50: -18.8%, p=0.206
- SARSA + bandit solo al reescalar (explorada) vs SARSA + bandit, backpressure: -10.5%, p=0.706

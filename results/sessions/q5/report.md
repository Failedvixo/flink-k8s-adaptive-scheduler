# Resultados de la sesión q5

v4 seleccionado en la fase G (todas las queries) para A, V y R: `results/characterizer/q3-v4-cpu2105-r40000-ucb.json` (V4_Q3, peor posición entre queries 2.33; scripts/select_v4.py).

## Bloque C — constante, sin reescalado (incluye generalización)
campaña: `results/monitor-campaign/20261027-083019`

| Brazo | n | Entrega (10 min medidos) | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|
| Flink (por defecto) | 5 | 34.3% | 34.9 s | 41.7 s | 34.2% | 0.0 | 2 | 23.7% · 48.3% · 23.8% · 52.5% · 23.2% | hot-items-co slowx2 |
| SARSA | 5 | 98.1% | 9.6 s | 11.7 s | 91.0% | 1.0 | 2 | 98.1% · 98.2% · 98.5% · 97.5% · 98.0% | hot-items-co fastx1+mediumx1 |
| Flink + bandit | 5 | 97.7% | 7.4 s | 9.6 s | 93.1% | 1.0 | 2 | 98.9% · 99.7% · 98.8% · 98.7% · 92.4% | hot-items-co fastx1+mediumx1 |
| SARSA + bandit | 5 | 95.8% | 10.0 s | 12.4 s | 88.7% | 3.2 | 2 | 95.0% · 92.6% · 105.3% · 88.5% · 97.4% | hot-items-co fastx1+mediumx1 |

Control de salida — registros/s que reciben los sinks (10 min medidos): STOCK 1; V4 1; STOCK_BANDIT 1; BANDIT 1. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 4 comparaciones el umbral es p < 0.0125):

- SARSA vs Flink (por defecto), entrega (10 min medidos): +186.0%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), entrega en carga máxima (descriptiva): +185.1%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), latencia: -72.5%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), latencia p99: -72.1%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), backpressure: -32.5%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), entrega toda la corrida: +166.2%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs SARSA, entrega (10 min medidos): -2.3%, p=0.444 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega en carga máxima (descriptiva): -2.1%, p=0.492 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia: +4.5%, p=0.810 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia p99: +6.7%, p=0.738 (n=5 vs 5)
- SARSA + bandit vs SARSA, backpressure: -23.7%, p=0.452 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega toda la corrida: -2.5%, p=0.246 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), entrega (10 min medidos): +184.9%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): +185.6%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), latencia: -78.8%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), latencia p99: -76.9%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), backpressure: -63.2%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), entrega toda la corrida: +172.2%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink + bandit, entrega (10 min medidos): -2.0%, p=0.603 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega en carga máxima (descriptiva): -2.2%, p=0.500 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia: +35.3%, p=0.206 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia p99: +28.9%, p=0.222 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, backpressure: +39.9%, p=0.421 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega toda la corrida: -4.7%, p=0.198 (n=5 vs 5)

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
| SARSA | 5 | 92.5% | 86.0% | 6.6 s | 8.3 s | 90.4% | 0.6 | 2 | 92.6% · 91.2% · 92.3% · 89.7% · 96.7% | hot-items-co fastx1+mediumx1 |
| Flink + bandit | 5 | 79.3% | 70.5% | 9.0 s | 14.3 s | 73.4% | 4.6 | 2 | 73.6% · 81.3% · 78.4% · 78.7% · 84.7% | hot-items-co fastx2 |
| SARSA + bandit | 5 | 79.0% | 67.1% | 8.7 s | 13.5 s | 79.9% | 4.0 | 2 | 82.0% · 78.7% · 78.4% · 79.0% · 76.8% | hot-items-co fastx1+mediumx1 |

Control de salida — registros/s que reciben los sinks (20 min medidos): STOCK 1; V4 1; STOCK_BANDIT 1; BANDIT 1. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 3 comparaciones el umbral es p < 0.0167):

- SARSA vs Flink (por defecto), entrega (20 min medidos): +78.3%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), entrega en carga máxima (descriptiva): +123.9%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), latencia: -72.4%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), latencia p99: -71.1%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), backpressure: -63.3%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), entrega toda la corrida: +77.1%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs SARSA, entrega (20 min medidos): -14.6%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs SARSA, entrega en carga máxima (descriptiva): -22.0%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs SARSA, latencia: +32.6%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs SARSA, latencia p99: +62.4%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs SARSA, backpressure: +8.5%, p=0.476 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega toda la corrida: -11.6%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink (por defecto), entrega (20 min medidos): +52.3%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): +74.6%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink (por defecto), latencia: -63.4%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink (por defecto), latencia p99: -53.0%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink (por defecto), backpressure: -60.2%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink (por defecto), entrega toda la corrida: +56.5%, p=0.008 (n=5 vs 5) ✔

Comparaciones AGREGADAS tras los resultados de Q8 (permutación exacta; con Bonferroni sobre 2 comparaciones el umbral es p < 0.0250):

- Flink + bandit vs Flink (por defecto), entrega (20 min medidos): +53.0%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): +83.4%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), latencia: -62.4%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), latencia p99: -50.0%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), backpressure: -65.9%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), entrega toda la corrida: +43.9%, p=0.016 (n=5 vs 5) ✔
- SARSA + bandit vs Flink + bandit, entrega (20 min medidos): -0.4%, p=0.921 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega en carga máxima (descriptiva): -4.8%, p=0.460 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia: -2.8%, p=0.770 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia p99: -6.1%, p=0.532 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, backpressure: +16.8%, p=0.437 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega toda la corrida: +8.8%, p=0.159 (n=5 vs 5)

## Bloque R — sinusoide, con reescalado coordinado
campaña: `results/monitor-campaign/20261028-013934`

| Brazo | n | Entrega (20 min medidos) | Entrega en carga máxima | Entrega por subtarea | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Flink (por defecto) | 5 | 53.7% | 42.8% | 11.2% | 26.4 s | 31.7 s | 54.4% | 0.0 | 3.00 | 26.7% · 52.9% · 92.2% · 40.7% · 56.1% |  |
| SARSA | 5 | 93.5% | 90.6% | 36.9% | 4.8 s | 8.0 s | 90.2% | 0.8 | 2.54 | 97.7% · 98.3% · 89.0% · 92.2% · 90.5% | hot-items-co fastx2+mediumx1 |
| SARSA + bandit | 5 | 90.3% | 84.7% | 35.0% | 5.3 s | 9.1 s | 87.6% | 1.4 | 2.58 | 90.6% · 93.7% · 96.9% · 80.1% · 90.4% | hot-items-co fastx1+mediumx1 |
| SARSA sin entrenar + bandit | 5 | 94.3% | 91.2% | 35.8% | 3.9 s | 7.0 s | 92.4% | 1.2 | 2.64 | 91.4% · 97.1% · 95.7% · 93.1% · 94.1% | hot-items-co fastx2+mediumx1 |

Control de salida — registros/s que reciben los sinks (20 min medidos): STOCK 1; V4 1; BANDIT 1; V4_PRIOR_BANDIT 1. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 4 comparaciones el umbral es p < 0.0125):

- SARSA vs Flink (por defecto), entrega (20 min medidos): +74.1%, p=0.032 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA vs Flink (por defecto), entrega en carga máxima (descriptiva): +111.5%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), entrega por subtarea (descriptiva): +229.0%, p=0.048 (n=5 vs 2) (p<0,05 sin corregir)
- SARSA vs Flink (por defecto), latencia: -81.9%, p=0.016 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA vs Flink (por defecto), latencia p99: -74.8%, p=0.024 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA vs Flink (por defecto), backpressure: -86.4%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), entrega toda la corrida: +65.8%, p=0.040 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA vs Flink (por defecto), paralelismo medio: -15.5%, p=0.048 (n=5 vs 2) (p<0,05 sin corregir)
- SARSA + bandit vs SARSA, entrega (20 min medidos): -3.4%, p=0.437 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega en carga máxima (descriptiva): -6.5%, p=0.294 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega por subtarea (descriptiva): -5.2%, p=0.214 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia: +10.9%, p=0.659 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia p99: +14.7%, p=0.643 (n=5 vs 5)
- SARSA + bandit vs SARSA, backpressure: +7.5%, p=0.929 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega toda la corrida: -2.9%, p=0.532 (n=5 vs 5)
- SARSA + bandit vs SARSA, paralelismo medio: +1.7%, p=0.532 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega (20 min medidos): +68.2%, p=0.032 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): +97.9%, p=0.024 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink (por defecto), entrega por subtarea (descriptiva): +212.1%, p=0.048 (n=5 vs 2) (p<0,05 sin corregir)
- SARSA + bandit vs Flink (por defecto), latencia: -79.9%, p=0.016 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink (por defecto), latencia p99: -71.1%, p=0.024 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink (por defecto), backpressure: -85.3%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink (por defecto), entrega toda la corrida: +61.0%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink (por defecto), paralelismo medio: -14.1%, p=0.048 (n=5 vs 2) (p<0,05 sin corregir)
- SARSA + bandit vs SARSA sin entrenar + bandit, entrega (20 min medidos): -4.2%, p=0.214 (n=5 vs 5)
- SARSA + bandit vs SARSA sin entrenar + bandit, entrega en carga máxima (descriptiva): -7.1%, p=0.190 (n=5 vs 5)
- SARSA + bandit vs SARSA sin entrenar + bandit, entrega por subtarea (descriptiva): -2.2%, p=0.548 (n=5 vs 5)
- SARSA + bandit vs SARSA sin entrenar + bandit, latencia: +37.5%, p=0.230 (n=5 vs 5)
- SARSA + bandit vs SARSA sin entrenar + bandit, latencia p99: +30.4%, p=0.302 (n=5 vs 5)
- SARSA + bandit vs SARSA sin entrenar + bandit, backpressure: +199.9%, p=0.310 (n=5 vs 5)
- SARSA + bandit vs SARSA sin entrenar + bandit, entrega toda la corrida: -5.2%, p=0.246 (n=5 vs 5)
- SARSA + bandit vs SARSA sin entrenar + bandit, paralelismo medio: -2.2%, p=0.349 (n=5 vs 5)

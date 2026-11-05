# Resultados de la sesión q3

v4 seleccionado en la fase G (todas las queries) para A, V y R: `results/characterizer/q3-v4-cpu2105-r40000-ucb.json` (V4_Q3, peor posición entre queries 2.33; scripts/select_v4.py).

## Bloque C — constante, sin reescalado (incluye generalización)
campaña: `results/monitor-campaign/20261028-120937`

| Brazo | n | Entrega (10 min medidos) | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|
| Flink (por defecto) | 5 | 63.8% | 7.6 s | 15.3 s | 64.3% | 0.0 | 2 | 69.2% · 72.8% · 48.2% · 83.0% · 45.9% | q3-state-joi mediumx1+slowx1 |
| SARSA | 5 | 93.1% | 1.7 s | 6.8 s | 92.0% | 0.4 | 2 | 91.5% · 91.4% · 93.3% · 95.6% · 93.9% | q3-state-joi mediumx1+slowx1 |
| Flink + bandit | 5 | 68.5% | 5.5 s | 14.3 s | 71.8% | 3.6 | 2 | 67.7% · 66.6% · 70.9% · 64.8% · 72.7% | q3-state-joi fastx1+mediumx1 |
| SARSA + bandit | 5 | 82.4% | 3.0 s | 9.1 s | 87.6% | 3.4 | 2 | 80.7% · 84.3% · 77.5% · 83.8% · 85.8% | q3-state-joi mediumx2 |

Control de salida — registros/s que reciben los sinks (10 min medidos): STOCK 1565; V4 2804; STOCK_BANDIT 1824; BANDIT 2330. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 4 comparaciones el umbral es p < 0.0125):

- SARSA vs Flink (por defecto), entrega (10 min medidos): +46.0%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), entrega en carga máxima (descriptiva): +45.8%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), latencia: -77.9%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), latencia p99: -55.6%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), backpressure: -50.9%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), entrega toda la corrida: +43.0%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs SARSA, entrega (10 min medidos): -11.5%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs SARSA, entrega en carga máxima (descriptiva): -12.2%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs SARSA, latencia: +77.4%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs SARSA, latencia p99: +34.3%, p=0.024 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs SARSA, backpressure: +17.4%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs SARSA, entrega toda la corrida: -4.7%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- Flink + bandit vs Flink (por defecto), entrega (10 min medidos): +7.4%, p=0.484 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): +7.4%, p=0.484 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), latencia: -27.3%, p=0.119 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), latencia p99: -6.5%, p=0.675 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), backpressure: -20.2%, p=0.024 (n=5 vs 5) (p<0,05 sin corregir)
- Flink + bandit vs Flink (por defecto), entrega toda la corrida: +11.6%, p=0.365 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega (10 min medidos): +20.2%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink + bandit, entrega en carga máxima (descriptiva): +19.2%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink + bandit, latencia: -46.1%, p=0.032 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink + bandit, latencia p99: -36.2%, p=0.016 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink + bandit, backpressure: -27.8%, p=0.024 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink + bandit, entrega toda la corrida: +22.1%, p=0.008 (n=5 vs 5) ✔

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
| SARSA | 5 | 91.1% | 84.1% | 1.8 s | 5.0 s | 90.6% | 0.6 | 2 | 90.5% · 89.4% · 92.6% · 90.7% · 92.4% | q3-state-joi mediumx2 |
| Flink + bandit | 5 | 70.9% | 54.0% | 4.7 s | 9.8 s | 73.0% | 4.8 | 2 | 72.1% · 70.1% · 72.4% · 63.0% · 77.1% | q3-state-joi fastx1+mediumx1 |
| SARSA + bandit | 5 | 75.2% | 60.9% | 2.8 s | 7.7 s | 79.0% | 4.0 | 2 | 71.6% · 71.9% · 84.4% · 71.0% · 77.3% | q3-state-joi mediumx1+slowx1 |

Control de salida — registros/s que reciben los sinks (20 min medidos): STOCK 1807; V4 2264; STOCK_BANDIT 1734; BANDIT 1892. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 3 comparaciones el umbral es p < 0.0167):

- SARSA vs Flink (por defecto), entrega (20 min medidos): +16.2%, p=0.063 (n=5 vs 5)
- SARSA vs Flink (por defecto), entrega en carga máxima (descriptiva): +29.9%, p=0.087 (n=5 vs 5)
- SARSA vs Flink (por defecto), latencia: -50.4%, p=0.127 (n=5 vs 5)
- SARSA vs Flink (por defecto), latencia p99: -42.5%, p=0.079 (n=5 vs 5)
- SARSA vs Flink (por defecto), backpressure: -31.4%, p=0.127 (n=5 vs 5)
- SARSA vs Flink (por defecto), entrega toda la corrida: +13.9%, p=0.095 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega (20 min medidos): -17.5%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs SARSA, entrega en carga máxima (descriptiva): -27.5%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs SARSA, latencia: +58.5%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs SARSA, latencia p99: +53.9%, p=0.063 (n=5 vs 5)
- SARSA + bandit vs SARSA, backpressure: +18.2%, p=0.119 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega toda la corrida: -12.9%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink (por defecto), entrega (20 min medidos): -4.1%, p=0.675 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): -5.9%, p=0.714 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), latencia: -21.4%, p=0.595 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), latencia p99: -11.6%, p=0.651 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), backpressure: -19.0%, p=0.429 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega toda la corrida: -0.8%, p=0.952 (n=5 vs 5)

Comparaciones AGREGADAS tras los resultados de Q8 (permutación exacta; con Bonferroni sobre 2 comparaciones el umbral es p < 0.0250):

- Flink + bandit vs Flink (por defecto), entrega (20 min medidos): -9.5%, p=0.302 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): -16.6%, p=0.302 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), latencia: +31.3%, p=0.413 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), latencia p99: +12.7%, p=0.635 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), backpressure: -5.7%, p=0.802 (n=5 vs 5)
- Flink + bandit vs Flink (por defecto), entrega toda la corrida: -8.3%, p=0.373 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega (20 min medidos): +6.0%, p=0.278 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega en carga máxima (descriptiva): +12.9%, p=0.310 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia: -40.1%, p=0.079 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia p99: -21.5%, p=0.278 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, backpressure: -14.1%, p=0.222 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega toda la corrida: +8.2%, p=0.040 (n=5 vs 5) (p<0,05 sin corregir)

## Bloque R — sinusoide, con reescalado coordinado
campaña: `results/monitor-campaign/20261029-052609`

| Brazo | n | Entrega (20 min medidos) | Entrega en carga máxima | Entrega por subtarea | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Flink (por defecto) | 5 | 78.1% | 66.3% | 27.2% | 3.6 s | 7.5 s | 78.7% | 0.0 | 2.73 | 76.1% · 76.8% · 87.3% · 80.9% · 69.5% | q3-state-joi mediumx1+slowx1 |
| SARSA | 5 | 80.8% | 70.3% | 35.3% | 1.3 s | 4.5 s | 83.9% | 0.2 | 2.31 | 80.0% · 88.6% · 75.4% · 76.6% · 83.3% | q3-state-joi mediumx3 |
| SARSA + bandit | 5 | 82.5% | 74.6% | 36.5% | 1.7 s | 4.5 s | 84.8% | 1.0 | 2.34 | 86.8% · 82.3% · 89.7% · 75.2% · 78.8% | q3-state-joi mediumx1+slowx1 |
| SARSA sin entrenar + bandit | 5 | 72.1% | 53.0% | 31.3% | 2.1 s | 6.8 s | 73.2% | 1.6 | 2.40 | 67.1% · 65.9% · 83.0% · 69.4% · 75.0% | q3-state-joi fastx1+mediumx2 |

Control de salida — registros/s que reciben los sinks (20 min medidos): STOCK 1811; V4 2062; BANDIT 2112; V4_PRIOR_BANDIT 1806. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 4 comparaciones el umbral es p < 0.0125):

- SARSA vs Flink (por defecto), entrega (20 min medidos): +3.4%, p=0.516 (n=5 vs 5)
- SARSA vs Flink (por defecto), entrega en carga máxima (descriptiva): +6.1%, p=0.500 (n=5 vs 5)
- SARSA vs Flink (por defecto), entrega por subtarea (descriptiva): +30.0%, p=0.018 (n=5 vs 3) (p<0,05 sin corregir)
- SARSA vs Flink (por defecto), latencia: -63.4%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), latencia p99: -39.9%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), backpressure: -44.9%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), entrega toda la corrida: +6.6%, p=0.294 (n=5 vs 5)
- SARSA vs Flink (por defecto), paralelismo medio: -15.4%, p=0.071 (n=5 vs 3)
- SARSA + bandit vs SARSA, entrega (20 min medidos): +2.2%, p=0.635 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega en carga máxima (descriptiva): +6.1%, p=0.405 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega por subtarea (descriptiva): +3.3%, p=0.786 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia: +28.3%, p=0.278 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia p99: +0.5%, p=0.944 (n=5 vs 5)
- SARSA + bandit vs SARSA, backpressure: +5.5%, p=0.778 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega toda la corrida: +1.1%, p=0.778 (n=5 vs 5)
- SARSA + bandit vs SARSA, paralelismo medio: +1.2%, p=0.913 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega (20 min medidos): +5.6%, p=0.294 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): +12.6%, p=0.151 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega por subtarea (descriptiva): +34.3%, p=0.107 (n=5 vs 3)
- SARSA + bandit vs Flink (por defecto), latencia: -53.1%, p=0.016 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink (por defecto), latencia p99: -39.6%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink (por defecto), backpressure: -41.9%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink (por defecto), entrega toda la corrida: +7.7%, p=0.214 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), paralelismo medio: -14.4%, p=0.196 (n=5 vs 3)
- SARSA + bandit vs SARSA sin entrenar + bandit, entrega (20 min medidos): +14.5%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs SARSA sin entrenar + bandit, entrega en carga máxima (descriptiva): +40.7%, p=0.016 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs SARSA sin entrenar + bandit, entrega por subtarea (descriptiva): +16.6%, p=0.325 (n=5 vs 5)
- SARSA + bandit vs SARSA sin entrenar + bandit, latencia: -19.9%, p=0.310 (n=5 vs 5)
- SARSA + bandit vs SARSA sin entrenar + bandit, latencia p99: -32.9%, p=0.040 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs SARSA sin entrenar + bandit, backpressure: -19.3%, p=0.151 (n=5 vs 5)
- SARSA + bandit vs SARSA sin entrenar + bandit, entrega toda la corrida: +15.9%, p=0.024 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs SARSA sin entrenar + bandit, paralelismo medio: -2.6%, p=0.786 (n=5 vs 5)

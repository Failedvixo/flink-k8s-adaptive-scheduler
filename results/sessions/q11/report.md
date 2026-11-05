# Resultados de la sesión q11

v4 seleccionado en la fase G (todas las queries) para A, V y R: `results/characterizer/q3-v4-cpu2105-r40000-ucb.json` (V4_Q3, peor posición entre queries 2.33; scripts/select_v4.py).

## Bloque C — constante, sin reescalado (incluye generalización)
campaña: `results/monitor-campaign/20261030-193059`

| Brazo | n | Entrega (10 min medidos) | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|
| Flink (por defecto) | 5 | 57.1% | 10.1 s | 13.0 s | 56.7% | 0.0 | 2 | 58.8% · 40.0% · 67.8% · 82.2% · 36.9% | q11-sessions slowx2 |
| SARSA | 5 | 100.0% | 2.3 s | 2.4 s | 95.1% | 1.0 | 2 | 99.3% · 99.6% · 100.0% · 100.4% · 100.7% | q11-sessions fastx1+mediumx1 |
| Flink + bandit | 5 | 100.4% | 2.3 s | 2.7 s | 90.0% | 1.2 | 2 | 101.0% · 100.3% · 99.9% · 100.7% · 100.0% | q11-sessions fastx1+mediumx1 |
| SARSA + bandit | 5 | 100.2% | 2.3 s | 2.4 s | 98.4% | 0.4 | 2 | 100.0% · 99.6% · 100.4% · 100.3% · 100.7% | q11-sessions fastx1+mediumx1 |

Control de salida — registros/s que reciben los sinks (10 min medidos): STOCK 1380; V4 1904; STOCK_BANDIT 1909; BANDIT 1906. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 4 comparaciones el umbral es p < 0.0125):

- SARSA vs Flink (por defecto), entrega (10 min medidos): +75.0%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), entrega en carga máxima (descriptiva): +74.8%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), latencia: -77.4%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), latencia p99: -81.4%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), backpressure: -99.5%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), entrega toda la corrida: +67.6%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs SARSA, entrega (10 min medidos): +0.2%, p=0.587 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega en carga máxima (descriptiva): -0.4%, p=0.389 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia: +0.2%, p=0.103 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia p99: +0.9%, p=0.238 (n=5 vs 5)
- SARSA + bandit vs SARSA, backpressure: +257.9%, p=0.254 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega toda la corrida: +3.5%, p=0.016 (n=5 vs 5) (p<0,05 sin corregir)
- Flink + bandit vs Flink (por defecto), entrega (10 min medidos): +75.7%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): +74.7%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), latencia: -77.1%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), latencia p99: -79.2%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), backpressure: -99.4%, p=0.008 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), entrega toda la corrida: +58.7%, p=0.016 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink + bandit, entrega (10 min medidos): -0.2%, p=0.556 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega en carga máxima (descriptiva): -0.3%, p=0.548 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia: -1.2%, p=0.873 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia p99: -10.0%, p=0.825 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, backpressure: +192.7%, p=0.365 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega toda la corrida: +9.3%, p=0.008 (n=5 vs 5) ✔

## Bloque G — constante, generalización
campaña: `results/monitor-campaign/20261025-065500`

| Brazo | n | Entrega (10 min medidos) | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|
| SARSA (Q3) | 3 | 100.4% | 2.3 s | 2.5 s | 97.1% | 0.7 | 2 | 99.7% · 100.3% · 101.0% | q11-sessions fastx1+mediumx1 |
| SARSA (Q5) | 3 | 71.8% | 8.7 s | 10.3 s | 74.1% | 1.0 | 2 | 77.2% · 62.7% · 75.6% | q11-sessions fastx1+slowx1 |
| SARSA (Q6) | 3 | 80.1% | 6.7 s | 7.8 s | 80.1% | 1.0 | 2 | 100.0% · 69.5% · 70.8% | q11-sessions mediumx2 |
| SARSA (Q8) | 3 | 82.5% | 6.5 s | 7.5 s | 82.0% | 0.0 | 2 | 70.3% · 100.6% · 76.5% | q11-sessions mediumx2 |
| SARSA (Q11) | 3 | 99.7% | 2.3 s | 2.5 s | 95.0% | 1.0 | 2 | 99.7% · 100.5% · 98.9% | q11-sessions fastx1+mediumx1 |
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
| SARSA | 5 | 99.8% | 98.9% | 2.6 s | 2.9 s | 98.8% | 0.4 | 2 | 100.3% · 100.3% · 98.6% · 102.3% · 97.4% | q11-sessions fastx1+mediumx1 |
| Flink + bandit | 5 | 98.4% | 97.3% | 2.5 s | 3.1 s | 93.9% | 1.2 | 2 | 100.1% · 99.0% · 100.6% · 96.8% · 95.7% | q11-sessions fastx2 |
| SARSA + bandit | 5 | 98.6% | 98.2% | 2.5 s | 3.1 s | 97.2% | 1.6 | 2 | 98.8% · 100.0% · 94.4% · 101.4% · 98.3% | q11-sessions fastx1+mediumx1 |

Control de salida — registros/s que reciben los sinks (20 min medidos): STOCK 1521; V4 1746; STOCK_BANDIT 1741; BANDIT 1744. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 3 comparaciones el umbral es p < 0.0167):

- SARSA vs Flink (por defecto), entrega (20 min medidos): +39.8%, p=0.040 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA vs Flink (por defecto), entrega en carga máxima (descriptiva): +65.8%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA vs Flink (por defecto), latencia: -64.7%, p=0.032 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA vs Flink (por defecto), latencia p99: -68.2%, p=0.032 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA vs Flink (por defecto), backpressure: -75.2%, p=0.032 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA vs Flink (por defecto), entrega toda la corrida: +38.0%, p=0.040 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs SARSA, entrega (20 min medidos): -1.2%, p=0.437 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega en carga máxima (descriptiva): -0.7%, p=0.611 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia: -3.4%, p=0.841 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia p99: +7.8%, p=0.929 (n=5 vs 5)
- SARSA + bandit vs SARSA, backpressure: -58.8%, p=0.183 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega toda la corrida: -1.6%, p=0.341 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega (20 min medidos): +38.1%, p=0.040 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): +64.7%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink (por defecto), latencia: -65.9%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink (por defecto), latencia p99: -65.7%, p=0.032 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink (por defecto), backpressure: -89.8%, p=0.024 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink (por defecto), entrega toda la corrida: +35.7%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)

Comparaciones AGREGADAS tras los resultados de Q8 (permutación exacta; con Bonferroni sobre 2 comparaciones el umbral es p < 0.0250):

- Flink + bandit vs Flink (por defecto), entrega (20 min medidos): +37.9%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- Flink + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): +63.1%, p=0.040 (n=5 vs 5) (p<0,05 sin corregir)
- Flink + bandit vs Flink (por defecto), latencia: -65.9%, p=0.040 (n=5 vs 5) (p<0,05 sin corregir)
- Flink + bandit vs Flink (por defecto), latencia p99: -65.2%, p=0.032 (n=5 vs 5) (p<0,05 sin corregir)
- Flink + bandit vs Flink (por defecto), backpressure: -93.1%, p=0.016 (n=5 vs 5) ✔
- Flink + bandit vs Flink (por defecto), entrega toda la corrida: +31.1%, p=0.071 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega (20 min medidos): +0.1%, p=0.952 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega en carga máxima (descriptiva): +0.9%, p=0.770 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia: -0.0%, p=0.992 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, latencia p99: -1.6%, p=0.794 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, backpressure: +49.2%, p=0.540 (n=5 vs 5)
- SARSA + bandit vs Flink + bandit, entrega toda la corrida: +3.5%, p=0.206 (n=5 vs 5)

## Bloque R — sinusoide, con reescalado coordinado
campaña: `results/monitor-campaign/20261031-122920`

| Brazo | n | Entrega (20 min medidos) | Entrega en carga máxima | Entrega por subtarea | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Flink (por defecto) | 5 | 74.9% | 63.8% | 29.6% | 7.6 s | 10.7 s | 76.4% | 0.0 | 2.61 | 76.1% · 72.6% · 90.6% · 55.5% · 79.7% | (sin pesados) |
| SARSA | 5 | 91.4% | 91.2% | 47.3% | 4.3 s | 7.0 s | 90.3% | 1.0 | 1.98 | 92.4% · 93.3% · 89.8% · 92.8% · 88.6% | q11-sessions fastx1+mediumx1 |
| SARSA + bandit | 5 | 88.7% | 86.4% | 46.0% | 4.6 s | 7.9 s | 89.2% | 1.0 | 1.95 | 91.0% · 91.5% · 86.3% · 87.7% · 87.2% | q11-sessions fastx1+mediumx1 |
| SARSA sin entrenar + bandit | 5 | 86.0% | 83.4% | 42.6% | 5.1 s | 9.4 s | 86.3% | 1.6 | 2.13 | 84.6% · 92.1% · 83.7% · 89.4% · 79.8% | q11-sessions fastx1+mediumx2 |

Control de salida — registros/s que reciben los sinks (20 min medidos): STOCK 1525; V4 1661; BANDIT 1615; V4_PRIOR_BANDIT 1605. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 4 comparaciones el umbral es p < 0.0125):

- SARSA vs Flink (por defecto), entrega (20 min medidos): +22.0%, p=0.024 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA vs Flink (por defecto), entrega en carga máxima (descriptiva): +42.9%, p=0.016 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA vs Flink (por defecto), entrega por subtarea (descriptiva): +59.7%, p=0.024 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA vs Flink (por defecto), latencia: -43.8%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), latencia p99: -34.6%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), backpressure: -79.0%, p=0.008 (n=5 vs 5) ✔
- SARSA vs Flink (por defecto), entrega toda la corrida: +18.3%, p=0.040 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA vs Flink (por defecto), paralelismo medio: -24.3%, p=0.040 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs SARSA, entrega (20 min medidos): -2.9%, p=0.103 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega en carga máxima (descriptiva): -5.3%, p=0.135 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega por subtarea (descriptiva): -2.7%, p=0.810 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia: +7.2%, p=0.421 (n=5 vs 5)
- SARSA + bandit vs SARSA, latencia p99: +13.0%, p=0.222 (n=5 vs 5)
- SARSA + bandit vs SARSA, backpressure: +37.8%, p=0.270 (n=5 vs 5)
- SARSA + bandit vs SARSA, entrega toda la corrida: -1.3%, p=0.381 (n=5 vs 5)
- SARSA + bandit vs SARSA, paralelismo medio: -1.3%, p=0.921 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), entrega (20 min medidos): +18.5%, p=0.032 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink (por defecto), entrega en carga máxima (descriptiva): +35.4%, p=0.016 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink (por defecto), entrega por subtarea (descriptiva): +55.4%, p=0.008 (n=5 vs 5) ✔
- SARSA + bandit vs Flink (por defecto), latencia: -39.7%, p=0.024 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink (por defecto), latencia p99: -26.2%, p=0.056 (n=5 vs 5)
- SARSA + bandit vs Flink (por defecto), backpressure: -71.1%, p=0.016 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink (por defecto), entrega toda la corrida: +16.8%, p=0.048 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs Flink (por defecto), paralelismo medio: -25.3%, p=0.032 (n=5 vs 5) (p<0,05 sin corregir)
- SARSA + bandit vs SARSA sin entrenar + bandit, entrega (20 min medidos): +3.2%, p=0.294 (n=5 vs 5)
- SARSA + bandit vs SARSA sin entrenar + bandit, entrega en carga máxima (descriptiva): +3.6%, p=0.492 (n=5 vs 5)
- SARSA + bandit vs SARSA sin entrenar + bandit, entrega por subtarea (descriptiva): +8.0%, p=0.587 (n=5 vs 5)
- SARSA + bandit vs SARSA sin entrenar + bandit, latencia: -11.0%, p=0.111 (n=5 vs 5)
- SARSA + bandit vs SARSA sin entrenar + bandit, latencia p99: -16.1%, p=0.063 (n=5 vs 5)
- SARSA + bandit vs SARSA sin entrenar + bandit, backpressure: -15.6%, p=0.659 (n=5 vs 5)
- SARSA + bandit vs SARSA sin entrenar + bandit, entrega toda la corrida: +3.3%, p=0.230 (n=5 vs 5)
- SARSA + bandit vs SARSA sin entrenar + bandit, paralelismo medio: -8.3%, p=0.484 (n=5 vs 5)

# Resultados de la sesión q11

## Bloque G — constante, generalización
campaña: `results/monitor-campaign/20261025-065500`

| Brazo | n | Entrega (10 min medidos) | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|
| V4_Q3 | 3 | 100.4% | 2.3 s | 2.5 s | 97.1% | 0.7 | 2 | 99.7% · 100.3% · 101.0% | q11-sessions fastx1+mediumx1 |
| V4_Q5 | 3 | 71.8% | 8.7 s | 10.3 s | 74.1% | 1.0 | 2 | 77.2% · 62.7% · 75.6% | q11-sessions fastx1+slowx1 |
| V4_Q6 | 3 | 80.1% | 6.7 s | 7.8 s | 80.1% | 1.0 | 2 | 100.0% · 69.5% · 70.8% | q11-sessions mediumx2 |
| V4_Q8 | 3 | 82.5% | 6.5 s | 7.5 s | 82.0% | 0.0 | 2 | 70.3% · 100.6% · 76.5% | q11-sessions mediumx2 |
| V4_Q11 | 3 | 99.7% | 2.3 s | 2.5 s | 95.0% | 1.0 | 2 | 99.7% · 100.5% · 98.9% | q11-sessions fastx1+mediumx1 |
| V4_PRIOR | 3 | 79.5% | 6.7 s | 7.7 s | 79.5% | 0.7 | 2 | 69.6% · 69.1% · 99.9% | q11-sessions mediumx2 |

Control de salida — registros/s que reciben los sinks (10 min medidos): V4_Q3 1998; V4_Q5 1759; V4_Q6 1924; V4_Q8 1893; V4_Q11 1992; V4_PRIOR 1920. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 5 comparaciones el umbral es p < 0.0100):

- V4_Q3 vs V4_PRIOR, entrega (10 min medidos): +26.2%, p=0.200 (n=3 vs 3)
- V4_Q3 vs V4_PRIOR, latencia: -65.8%, p=0.400 (n=3 vs 3)
- V4_Q3 vs V4_PRIOR, latencia p99: -67.9%, p=0.300 (n=3 vs 3)
- V4_Q3 vs V4_PRIOR, contrapresión: -92.6%, p=0.300 (n=3 vs 3)
- V4_Q3 vs V4_PRIOR, entrega toda la corrida: +22.0%, p=0.300 (n=3 vs 3)
- V4_Q5 vs V4_PRIOR, entrega (10 min medidos): -9.7%, p=0.700 (n=3 vs 3)
- V4_Q5 vs V4_PRIOR, latencia: +29.6%, p=0.700 (n=3 vs 3)
- V4_Q5 vs V4_PRIOR, latencia p99: +33.5%, p=0.600 (n=3 vs 3)
- V4_Q5 vs V4_PRIOR, contrapresión: +49.3%, p=0.500 (n=3 vs 3)
- V4_Q5 vs V4_PRIOR, entrega toda la corrida: -6.8%, p=0.800 (n=3 vs 3)
- V4_Q6 vs V4_PRIOR, entrega (10 min medidos): +0.7%, p=0.700 (n=3 vs 3)
- V4_Q6 vs V4_PRIOR, latencia: -0.2%, p=0.700 (n=3 vs 3)
- V4_Q6 vs V4_PRIOR, latencia p99: +1.4%, p=0.700 (n=3 vs 3)
- V4_Q6 vs V4_PRIOR, contrapresión: +0.4%, p=0.800 (n=3 vs 3)
- V4_Q6 vs V4_PRIOR, entrega toda la corrida: +0.7%, p=0.700 (n=3 vs 3)
- V4_Q8 vs V4_PRIOR, entrega (10 min medidos): +3.7%, p=0.500 (n=3 vs 3)
- V4_Q8 vs V4_PRIOR, latencia: -3.6%, p=0.700 (n=3 vs 3)
- V4_Q8 vs V4_PRIOR, latencia p99: -3.0%, p=0.900 (n=3 vs 3)
- V4_Q8 vs V4_PRIOR, contrapresión: +5.7%, p=0.900 (n=3 vs 3)
- V4_Q8 vs V4_PRIOR, entrega toda la corrida: +3.1%, p=0.600 (n=3 vs 3)
- V4_Q11 vs V4_PRIOR, entrega (10 min medidos): +25.3%, p=0.300 (n=3 vs 3)
- V4_Q11 vs V4_PRIOR, latencia: -65.8%, p=0.400 (n=3 vs 3)
- V4_Q11 vs V4_PRIOR, latencia p99: -67.2%, p=0.400 (n=3 vs 3)
- V4_Q11 vs V4_PRIOR, contrapresión: -89.4%, p=0.400 (n=3 vs 3)
- V4_Q11 vs V4_PRIOR, entrega toda la corrida: +19.4%, p=0.400 (n=3 vs 3)

Brecha de generalización (últimos 10 min, contra V4_Q11, la tabla entrenada en esta query):

- V4_Q3: 100.4% vs V4 propio 99.7% (+0.7%, p=0.500)
- V4_Q5: 71.8% vs V4 propio 99.7% (-28.0%, p=0.100)
- V4_Q6: 80.1% vs V4 propio 99.7% (-19.7%, p=0.300)
- V4_Q8: 82.5% vs V4 propio 99.7% (-17.3%, p=0.400)

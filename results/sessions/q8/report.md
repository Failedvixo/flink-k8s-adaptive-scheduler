# Resultados de la sesión q8

## Bloque G — constante, generalización
campaña: `results/monitor-campaign/20261024-011134`

| Brazo | n | Entrega (10 min medidos) | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|
| V4_Q5 | 3 | 54.1% | 21.0 s | 28.3 s | 62.7% | 1.0 | 2 | 57.2% · 54.1% · 51.0% | Map slowx2; new-users-jo fastx2 |
| V4_Q6 | 3 | 97.2% | 8.8 s | 13.8 s | 97.0% | 0.3 | 2 | 97.7% · 97.7% · 96.1% | new-users-jo mediumx2 |
| V4_Q8 | 3 | 97.1% | 9.2 s | 14.6 s | 94.1% | 1.0 | 2 | 98.0% · 97.9% · 95.4% | new-users-jo mediumx2 |
| V4_Q11 | 3 | 54.3% | 19.4 s | 27.1 s | 60.2% | 1.0 | 2 | 53.3% · 54.5% · 55.1% | Map slowx2; new-users-jo fastx2 |
| V4_PRIOR | 3 | 81.9% | 12.7 s | 19.2 s | 84.9% | 0.3 | 2 | 55.5% · 95.3% · 94.8% | new-users-jo mediumx2 |
| V4_Q3 | 3 | 98.7% | 8.9 s | 14.0 s | 91.7% | 1.0 | 2 | 99.1% · 98.1% · 99.0% | new-users-jo mediumx2 |

Control de salida — registros/s que reciben los sinks (10 min medidos): V4_Q5 7491; V4_Q6 15651; V4_Q8 15687; V4_Q11 7202; V4_PRIOR 12720; V4_Q3 14248. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 5 comparaciones el umbral es p < 0.0100):

- V4_Q5 vs V4_PRIOR, entrega (10 min medidos): -33.9%, p=0.200 (n=3 vs 3)
- V4_Q5 vs V4_PRIOR, latencia: +65.7%, p=0.200 (n=3 vs 3)
- V4_Q5 vs V4_PRIOR, latencia p99: +47.2%, p=0.300 (n=3 vs 3)
- V4_Q5 vs V4_PRIOR, contrapresión: +94.4%, p=0.300 (n=3 vs 3)
- V4_Q5 vs V4_PRIOR, entrega toda la corrida: -26.2%, p=0.300 (n=3 vs 3)
- V4_Q6 vs V4_PRIOR, entrega (10 min medidos): +18.7%, p=0.100 (n=3 vs 3)
- V4_Q6 vs V4_PRIOR, latencia: -30.7%, p=0.300 (n=3 vs 3)
- V4_Q6 vs V4_PRIOR, latencia p99: -28.2%, p=0.100 (n=3 vs 3)
- V4_Q6 vs V4_PRIOR, contrapresión: -54.8%, p=0.300 (n=3 vs 3)
- V4_Q6 vs V4_PRIOR, entrega toda la corrida: +14.3%, p=0.300 (n=3 vs 3)
- V4_Q8 vs V4_PRIOR, entrega (10 min medidos): +18.6%, p=0.100 (n=3 vs 3)
- V4_Q8 vs V4_PRIOR, latencia: -27.6%, p=0.500 (n=3 vs 3)
- V4_Q8 vs V4_PRIOR, latencia p99: -24.0%, p=0.900 (n=3 vs 3)
- V4_Q8 vs V4_PRIOR, contrapresión: -37.7%, p=0.800 (n=3 vs 3)
- V4_Q8 vs V4_PRIOR, entrega toda la corrida: +10.8%, p=0.800 (n=3 vs 3)
- V4_Q11 vs V4_PRIOR, entrega (10 min medidos): -33.7%, p=0.100 (n=3 vs 3)
- V4_Q11 vs V4_PRIOR, latencia: +53.1%, p=0.300 (n=3 vs 3)
- V4_Q11 vs V4_PRIOR, latencia p99: +41.0%, p=0.400 (n=3 vs 3)
- V4_Q11 vs V4_PRIOR, contrapresión: +100.7%, p=0.200 (n=3 vs 3)
- V4_Q11 vs V4_PRIOR, entrega toda la corrida: -29.1%, p=0.100 (n=3 vs 3)
- V4_Q3 vs V4_PRIOR, entrega (10 min medidos): +20.6%, p=0.100 (n=3 vs 3)
- V4_Q3 vs V4_PRIOR, latencia: -29.7%, p=0.400 (n=3 vs 3)
- V4_Q3 vs V4_PRIOR, latencia p99: -27.3%, p=0.200 (n=3 vs 3)
- V4_Q3 vs V4_PRIOR, contrapresión: -47.9%, p=0.700 (n=3 vs 3)
- V4_Q3 vs V4_PRIOR, entrega toda la corrida: +8.0%, p=1.000 (n=3 vs 3)

Brecha de generalización (últimos 10 min, contra V4_Q8, la tabla entrenada en esta query):

- V4_Q5: 54.1% vs V4 propio 97.1% (-44.3%, p=0.100)
- V4_Q6: 97.2% vs V4 propio 97.1% (+0.1%, p=1.000)
- V4_Q11: 54.3% vs V4 propio 97.1% (-44.1%, p=0.100)
- V4_Q3: 98.7% vs V4 propio 97.1% (+1.7%, p=0.100)

# Resultados de la sesión q6

## Bloque G — constante, generalización
campaña: `results/monitor-campaign/20261025-002510`

| Brazo | n | Entrega (10 min medidos) | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|
| V4_Q5 | 3 | 66.0% | 31.3 s | 38.2 s | 55.9% | 1.0 | 2 | 89.5% · 99.8% · 8.6% | q6-winning-b mediumx2 |
| V4_Q6 | 3 | 91.8% | 6.1 s | 7.8 s | 87.8% | 0.7 | 2 | 98.3% · 90.0% · 87.0% | q6-winning-b mediumx2 |
| V4_Q8 | 3 | 45.9% | 31.3 s | 41.1 s | 36.5% | 1.0 | 2 | 23.2% · 21.1% · 93.5% | q6-winning-b mediumx1+slowx1 |
| V4_Q11 | 3 | 91.7% | 12.3 s | 19.9 s | 65.2% | 1.0 | 2 | 100.1% · 90.2% · 84.7% | q6-winning-b fastx2 |
| V4_PRIOR | 3 | 100.2% | 2.5 s | 3.7 s | 80.1% | 1.0 | 2 | 101.4% · 99.5% · 99.7% | q6-winning-b fastx1+mediumx1 |
| V4_Q3 | 3 | 94.2% | 4.8 s | 9.7 s | 72.6% | 1.0 | 2 | 98.9% · 99.3% · 84.5% | q6-winning-b mediumx2 |

Control de salida — registros/s que reciben los sinks (10 min medidos): V4_Q5 1763; V4_Q6 2549; V4_Q8 1316; V4_Q11 2425; V4_PRIOR 2739; V4_Q3 2654. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 5 comparaciones el umbral es p < 0.0100):

- V4_Q5 vs V4_PRIOR, entrega (10 min medidos): -34.2%, p=0.300 (n=3 vs 3)
- V4_Q5 vs V4_PRIOR, latencia: +1167.5%, p=0.400 (n=3 vs 3)
- V4_Q5 vs V4_PRIOR, latencia p99: +927.4%, p=0.300 (n=3 vs 3)
- V4_Q5 vs V4_PRIOR, contrapresión: +452.5%, p=0.300 (n=3 vs 3)
- V4_Q5 vs V4_PRIOR, entrega toda la corrida: -30.2%, p=0.300 (n=3 vs 3)
- V4_Q6 vs V4_PRIOR, entrega (10 min medidos): -8.4%, p=0.100 (n=3 vs 3)
- V4_Q6 vs V4_PRIOR, latencia: +145.1%, p=0.100 (n=3 vs 3)
- V4_Q6 vs V4_PRIOR, latencia p99: +110.7%, p=0.200 (n=3 vs 3)
- V4_Q6 vs V4_PRIOR, contrapresión: +354.5%, p=0.100 (n=3 vs 3)
- V4_Q6 vs V4_PRIOR, entrega toda la corrida: +9.7%, p=0.500 (n=3 vs 3)
- V4_Q8 vs V4_PRIOR, entrega (10 min medidos): -54.2%, p=0.100 (n=3 vs 3)
- V4_Q8 vs V4_PRIOR, latencia: +1167.8%, p=0.100 (n=3 vs 3)
- V4_Q8 vs V4_PRIOR, latencia p99: +1006.8%, p=0.100 (n=3 vs 3)
- V4_Q8 vs V4_PRIOR, contrapresión: +673.2%, p=0.100 (n=3 vs 3)
- V4_Q8 vs V4_PRIOR, entrega toda la corrida: -54.5%, p=0.200 (n=3 vs 3)
- V4_Q11 vs V4_PRIOR, entrega (10 min medidos): -8.5%, p=0.300 (n=3 vs 3)
- V4_Q11 vs V4_PRIOR, latencia: +397.2%, p=0.400 (n=3 vs 3)
- V4_Q11 vs V4_PRIOR, latencia p99: +436.3%, p=0.300 (n=3 vs 3)
- V4_Q11 vs V4_PRIOR, contrapresión: +116.3%, p=0.200 (n=3 vs 3)
- V4_Q11 vs V4_PRIOR, entrega toda la corrida: -18.5%, p=0.200 (n=3 vs 3)
- V4_Q3 vs V4_PRIOR, entrega (10 min medidos): -6.0%, p=0.100 (n=3 vs 3)
- V4_Q3 vs V4_PRIOR, latencia: +92.5%, p=0.100 (n=3 vs 3)
- V4_Q3 vs V4_PRIOR, latencia p99: +161.7%, p=0.200 (n=3 vs 3)
- V4_Q3 vs V4_PRIOR, contrapresión: +266.6%, p=0.200 (n=3 vs 3)
- V4_Q3 vs V4_PRIOR, entrega toda la corrida: -9.3%, p=0.500 (n=3 vs 3)

Brecha de generalización (últimos 10 min, contra V4_Q6, la tabla entrenada en esta query):

- V4_Q5: 66.0% vs V4 propio 91.8% (-28.1%, p=0.800)
- V4_Q8: 45.9% vs V4 propio 91.8% (-50.0%, p=0.300)
- V4_Q11: 91.7% vs V4 propio 91.8% (-0.1%, p=1.000)
- V4_Q3: 94.2% vs V4 propio 91.8% (+2.7%, p=0.800)

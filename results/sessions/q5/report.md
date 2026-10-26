# Resultados de la sesión q5

## Bloque G — constante, generalización
campaña: `results/monitor-campaign/20261024-072228`

| Brazo | n | Entrega (10 min medidos) | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|
| V4_Q5 | 3 | 47.2% | 24.9 s | 30.2 s | 47.8% | 1.0 | 2 | 47.1% · 47.7% · 46.8% | hot-items-co fastx1+slowx1 |
| V4_Q6 | 3 | 53.6% | 20.4 s | 24.1 s | 54.8% | 0.0 | 2 | 53.8% · 52.9% · 54.2% | hot-items-co mediumx2 |
| V4_Q8 | 3 | 53.4% | 20.4 s | 24.1 s | 54.4% | 0.0 | 2 | 52.7% · 53.2% · 54.2% | hot-items-co mediumx2 |
| V4_Q11 | 3 | 98.9% | 5.4 s | 7.4 s | 92.7% | 1.0 | 2 | 97.6% · 99.2% · 100.0% | hot-items-co fastx1+mediumx1 |
| V4_PRIOR | 3 | 53.9% | 20.4 s | 23.9 s | 53.3% | 0.3 | 2 | 54.3% · 55.0% · 52.5% | hot-items-co mediumx2 |
| V4_Q3 | 3 | 81.8% | 11.3 s | 14.3 s | 77.8% | 1.0 | 2 | 99.3% · 98.0% · 48.1% | hot-items-co fastx1+mediumx1 |

Control de salida — registros/s que reciben los sinks (10 min medidos): V4_Q5 1; V4_Q6 1; V4_Q8 1; V4_Q11 1; V4_PRIOR 1; V4_Q3 1. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 5 comparaciones el umbral es p < 0.0100):

- V4_Q5 vs V4_PRIOR, entrega (10 min medidos): -12.5%, p=0.100 (n=3 vs 3)
- V4_Q5 vs V4_PRIOR, latencia: +22.1%, p=0.100 (n=3 vs 3)
- V4_Q5 vs V4_PRIOR, latencia p99: +26.1%, p=0.100 (n=3 vs 3)
- V4_Q5 vs V4_PRIOR, contrapresión: +0.5%, p=0.700 (n=3 vs 3)
- V4_Q5 vs V4_PRIOR, entrega toda la corrida: -10.2%, p=0.100 (n=3 vs 3)
- V4_Q6 vs V4_PRIOR, entrega (10 min medidos): -0.6%, p=0.700 (n=3 vs 3)
- V4_Q6 vs V4_PRIOR, latencia: +0.0%, p=1.000 (n=3 vs 3)
- V4_Q6 vs V4_PRIOR, latencia p99: +0.9%, p=0.800 (n=3 vs 3)
- V4_Q6 vs V4_PRIOR, contrapresión: -2.5%, p=0.600 (n=3 vs 3)
- V4_Q6 vs V4_PRIOR, entrega toda la corrida: +2.9%, p=0.300 (n=3 vs 3)
- V4_Q8 vs V4_PRIOR, entrega (10 min medidos): -1.1%, p=0.600 (n=3 vs 3)
- V4_Q8 vs V4_PRIOR, latencia: +0.3%, p=0.900 (n=3 vs 3)
- V4_Q8 vs V4_PRIOR, latencia p99: +0.7%, p=0.800 (n=3 vs 3)
- V4_Q8 vs V4_PRIOR, contrapresión: -0.0%, p=0.600 (n=3 vs 3)
- V4_Q8 vs V4_PRIOR, entrega toda la corrida: +2.0%, p=0.400 (n=3 vs 3)
- V4_Q11 vs V4_PRIOR, entrega (10 min medidos): +83.4%, p=0.100 (n=3 vs 3)
- V4_Q11 vs V4_PRIOR, latencia: -73.5%, p=0.100 (n=3 vs 3)
- V4_Q11 vs V4_PRIOR, latencia p99: -69.1%, p=0.100 (n=3 vs 3)
- V4_Q11 vs V4_PRIOR, contrapresión: -83.7%, p=0.100 (n=3 vs 3)
- V4_Q11 vs V4_PRIOR, entrega toda la corrida: +74.0%, p=0.100 (n=3 vs 3)
- V4_Q3 vs V4_PRIOR, entrega (10 min medidos): +51.7%, p=0.400 (n=3 vs 3)
- V4_Q3 vs V4_PRIOR, latencia: -44.5%, p=0.400 (n=3 vs 3)
- V4_Q3 vs V4_PRIOR, latencia p99: -40.3%, p=0.400 (n=3 vs 3)
- V4_Q3 vs V4_PRIOR, contrapresión: -59.8%, p=0.400 (n=3 vs 3)
- V4_Q3 vs V4_PRIOR, entrega toda la corrida: +45.9%, p=0.100 (n=3 vs 3)

Brecha de generalización (últimos 10 min, contra V4_Q5, la tabla entrenada en esta query):

- V4_Q6: 53.6% vs V4 propio 47.2% (+13.6%, p=0.100)
- V4_Q8: 53.4% vs V4 propio 47.2% (+13.0%, p=0.100)
- V4_Q11: 98.9% vs V4 propio 47.2% (+109.6%, p=0.100)
- V4_Q3: 81.8% vs V4 propio 47.2% (+73.3%, p=0.100)

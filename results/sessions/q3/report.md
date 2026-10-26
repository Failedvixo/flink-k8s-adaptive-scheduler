# Resultados de la sesión q3

## Bloque G — constante, generalización
campaña: `results/monitor-campaign/20261025-133008`

| Brazo | n | Entrega (10 min medidos) | Latencia p50 | Latencia p99 | Entrega toda la corrida | Cambios | Paralelismo medio | Por corrida | Pesado al final |
|---|---|---|---|---|---|---|---|---|---|
| V4_Q3 | 3 | 95.8% | 1.3 s | 5.4 s | 94.0% | 0.7 | 2 | 95.6% · 98.0% · 93.9% | q3-state-joi mediumx2 |
| V4_Q5 | 3 | 63.8% | 5.6 s | 16.6 s | 67.0% | 1.0 | 2 | 84.0% · 50.6% · 56.9% | q3-state-joi fastx2 |
| V4_Q6 | 3 | 97.1% | 1.5 s | 5.1 s | 95.8% | 1.0 | 2 | 95.8% · 98.9% · 96.5% | q3-state-joi mediumx2 |
| V4_Q8 | 3 | 93.1% | 1.8 s | 6.6 s | 94.0% | 0.0 | 2 | 87.5% · 98.5% · 93.3% | q3-state-joi mediumx1+slowx1 |
| V4_Q11 | 3 | 52.7% | 7.5 s | 21.0 s | 60.1% | 1.0 | 2 | 52.8% · 51.6% · 53.6% | q3-state-joi fastx2 |
| V4_PRIOR | 3 | 80.9% | 3.6 s | 10.2 s | 82.6% | 1.0 | 2 | 89.4% · 96.8% · 56.5% | q3-state-joi mediumx2 |

Control de salida — registros/s que reciben los sinks (10 min medidos): V4_Q3 2814; V4_Q5 1614; V4_Q6 2869; V4_Q8 2741; V4_Q11 1216; V4_PRIOR 2261. Todas las corridas siguen emitiendo al final.

Comparaciones declaradas (permutación exacta; con Bonferroni sobre 5 comparaciones el umbral es p < 0.0100):

- V4_Q3 vs V4_PRIOR, entrega (10 min medidos): +18.5%, p=0.300 (n=3 vs 3)
- V4_Q3 vs V4_PRIOR, latencia: -64.0%, p=0.400 (n=3 vs 3)
- V4_Q3 vs V4_PRIOR, latencia p99: -47.1%, p=0.400 (n=3 vs 3)
- V4_Q3 vs V4_PRIOR, contrapresión: -42.1%, p=0.300 (n=3 vs 3)
- V4_Q3 vs V4_PRIOR, entrega toda la corrida: +13.8%, p=0.300 (n=3 vs 3)
- V4_Q5 vs V4_PRIOR, entrega (10 min medidos): -21.1%, p=0.300 (n=3 vs 3)
- V4_Q5 vs V4_PRIOR, latencia: +54.2%, p=0.500 (n=3 vs 3)
- V4_Q5 vs V4_PRIOR, latencia p99: +62.8%, p=0.200 (n=3 vs 3)
- V4_Q5 vs V4_PRIOR, contrapresión: +35.0%, p=0.400 (n=3 vs 3)
- V4_Q5 vs V4_PRIOR, entrega toda la corrida: -18.9%, p=0.200 (n=3 vs 3)
- V4_Q6 vs V4_PRIOR, entrega (10 min medidos): +20.0%, p=0.300 (n=3 vs 3)
- V4_Q6 vs V4_PRIOR, latencia: -58.1%, p=0.400 (n=3 vs 3)
- V4_Q6 vs V4_PRIOR, latencia p99: -49.8%, p=0.300 (n=3 vs 3)
- V4_Q6 vs V4_PRIOR, contrapresión: -35.7%, p=0.400 (n=3 vs 3)
- V4_Q6 vs V4_PRIOR, entrega toda la corrida: +16.0%, p=0.200 (n=3 vs 3)
- V4_Q8 vs V4_PRIOR, entrega (10 min medidos): +15.1%, p=0.600 (n=3 vs 3)
- V4_Q8 vs V4_PRIOR, latencia: -50.1%, p=0.400 (n=3 vs 3)
- V4_Q8 vs V4_PRIOR, latencia p99: -34.9%, p=0.900 (n=3 vs 3)
- V4_Q8 vs V4_PRIOR, contrapresión: -27.7%, p=0.500 (n=3 vs 3)
- V4_Q8 vs V4_PRIOR, entrega toda la corrida: +13.8%, p=0.300 (n=3 vs 3)
- V4_Q11 vs V4_PRIOR, entrega (10 min medidos): -34.9%, p=0.100 (n=3 vs 3)
- V4_Q11 vs V4_PRIOR, latencia: +107.9%, p=0.100 (n=3 vs 3)
- V4_Q11 vs V4_PRIOR, latencia p99: +105.9%, p=0.100 (n=3 vs 3)
- V4_Q11 vs V4_PRIOR, contrapresión: +61.0%, p=0.100 (n=3 vs 3)
- V4_Q11 vs V4_PRIOR, entrega toda la corrida: -27.2%, p=0.200 (n=3 vs 3)

Brecha de generalización (últimos 10 min, contra V4_Q3, la tabla entrenada en esta query):

- V4_Q5: 63.8% vs V4 propio 95.8% (-33.4%, p=0.100)
- V4_Q6: 97.1% vs V4 propio 95.8% (+1.3%, p=0.400)
- V4_Q8: 93.1% vs V4 propio 95.8% (-2.8%, p=0.500)
- V4_Q11: 52.7% vs V4 propio 95.8% (-45.0%, p=0.100)

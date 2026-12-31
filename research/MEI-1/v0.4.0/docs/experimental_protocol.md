# Protocolo experimental MEI-1 v0.4

1. Fijar semillas, hiperparámetros y versión de dependencias.
2. Entrenar secuencialmente cuatro clases; no se proporciona task ID.
3. Evaluar todas las clases vistas tras cada etapa.
4. Aplicar una rotación ortogonal latente en fronteras de etapa, compensando la cabeza de salida.
5. Mantener un presupuesto nominal de payload de 8192 bytes para cada condición con memoria.
6. Registrar métricas por semilla y etapa.
7. Informar desviación estándar entre semillas; n=5 no permite conclusiones estadísticas fuertes.
8. Replicar con más semillas, distribuciones alternativas y benchmarks externos antes de generalizar.

## Controles
- La invariancia de logits durante la rotación se verifica por construcción algebraica.
- La rotación no representa por sí misma deriva semántica ni aprendizaje.
- El selector contextual es una heurística computacional.
- La reconsolidación no altera etiquetas duras; solo suaviza objetivos probabilísticos bajo una compuerta explícita.
- La contabilidad de bytes es aproximada y no representa RAM real.

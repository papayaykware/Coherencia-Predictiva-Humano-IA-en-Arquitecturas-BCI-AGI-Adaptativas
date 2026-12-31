# CPEA–TAE MEI-1 v0.4
## Memoria Adaptativa, Reconsolidación Contextual y Continuidad Funcional bajo Deriva Representacional

**Estado:** prototipo experimental reproducible; no validación de arquitectura cognitiva general.

### Pregunta
¿Puede un sistema aprender clases sucesivas sin recibir un identificador explícito de tarea y conservar capacidades previas mientras cambian sus coordenadas latentes?

### Cambios respecto a v0.3
- Régimen *class-incremental*: el modelo no recibe task ID.
- Selección de sondas mediante incertidumbre predictiva y diversidad latente.
- Reconsolidación EMA condicionada por acuerdo con la etiqueta original y confianza mínima.
- Cinco condiciones experimentales con presupuesto nominal explícito.
- Rotación ortogonal de coordenadas latentes con compensación de la cabeza de salida.

### Condiciones
1. `sequential`: aprendizaje sin memoria.
2. `replay`: recuperación de ejemplos etiquetados.
3. `functional_fixed`: destilación de distribuciones de salida inmutables.
4. `contextual_adaptive`: selección contextual de sondas y reconsolidación condicionada.
5. `hybrid`: replay y memoria funcional con presupuesto compartido.

### Resultados de referencia
Cinco semillas (17, 29, 43, 61, 79), cuatro clases y 12 épocas por etapa.

| Condición | Exactitud global final | Clases anteriores |
|---|---:|---:|
| Secuencial | 45,95 ± 4,25 % | 28,23 ± 5,81 % |
| Replay | **77,74 ± 1,42 %** | **74,87 ± 1,13 %** |
| Funcional fija | 60,07 ± 2,70 % | 47,59 ± 3,80 % |
| Contextual adaptativa | 60,01 ± 2,72 % | 47,51 ± 3,82 % |
| Híbrida | 75,62 ± 1,28 % | 71,75 ± 1,39 % |

En esta configuración, replay es la condición con mejor retención. La reconsolidación contextual no mejora la memoria funcional fija. No se afirma significación estadística ni generalización.

### Ejecución
Python 3.10+; dependencias en `requirements.txt`.

```bash
pip install -r requirements.txt
python src/mei1_v04.py --output results
```

Ejecución rápida:

```bash
python src/mei1_v04.py --seeds 17 29 43 --epochs 4 --train-n 160 --test-n 250 --output results_quick
```

### Estructura
- `src/mei1_v04.py`: implementación.
- `MEI1_v04_report.md`: informe y limitaciones.
- `results/`: resultados por semilla, resumen y protocolo.
- `docs/experimental_protocol.md`: protocolo.
- `tests/test_invariants.py`: pruebas unitarias.

### Límites
Benchmark sintético pequeño con cuatro clases gaussianas solapadas, una MLP y cinco semillas. La puntuación contextual es una heurística, no comprensión semántica. El presupuesto mide payload aproximado, no RAM residente. La rotación ortogonal cambia coordenadas sin representar deriva semántica ni aprendizaje. No es un modelo de memoria biológica, conciencia o mecanismos internos de LLM; no aporta evidencia sobre campos, piezoelectricidad ni espintrónica.

### Autoría y licencia
Marco conceptual: Francisco Javier Ciborro Granados. Desarrollo y documentación asistidos por ChatGPT (OpenAI). Esta carpeta se distribuye bajo CC BY-NC 4.0; la licencia general del repositorio no se modifica.

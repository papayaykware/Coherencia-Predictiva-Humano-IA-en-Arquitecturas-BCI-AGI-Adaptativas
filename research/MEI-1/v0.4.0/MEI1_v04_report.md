# Informe experimental — CPEA–TAE MEI-1 v0.4

**Título:** Memoria Adaptativa, Reconsolidación Contextual y Continuidad Funcional bajo Deriva Representacional  
**Versión:** 0.4.0  
**Fecha de ejecución:** 31-12-2026  
**Estado:** benchmark sintético reproducido localmente; resultados exploratorios.

## Resumen

MEI-1 v0.4 amplía el prototipo anterior desde un régimen *task-incremental* con identificador de tarea a un régimen *class-incremental* sin identificador explícito. Se comparan cinco condiciones de memoria en una red neuronal pequeña y cuatro clases presentadas secuencialmente. Se aplicó una transformación ortogonal de coordenadas latentes en las fronteras entre clases, compensando la cabeza de salida para conservar los logits en el instante de la transformación.

Con cinco semillas, replay obtuvo la mayor exactitud media final (77,74 % ± 1,42), seguido del híbrido (75,62 % ± 1,28). La memoria funcional fija y la contextual adaptativa quedaron cerca del 60 %. El aprendizaje secuencial sin memoria obtuvo 45,95 % ± 4,25. En esta configuración, la reconsolidación contextual no mejoró de forma apreciable la memoria funcional fija. Los resultados apoyan el valor de replay en este benchmark, pero no demuestran superioridad de la memoria contextual propuesta.

## 1. Pregunta experimental

¿Puede un sistema aprender clases sucesivas sin recibir el identificador de tarea y conservar rendimiento previo mientras cambian sus coordenadas latentes? ¿Aporta valor adicional una memoria que selecciona sondas mediante incertidumbre/diversidad y reconsolida objetivos solo bajo una compuerta de confianza y consistencia con la etiqueta?

## 2. Diseño

- Arquitectura: MLP con entrada bidimensional, dos capas ocultas y cuatro logits de salida.
- Datos: cuatro clases gaussianas solapadas, presentadas secuencialmente.
- Régimen: *class-incremental*; no se concatena ningún vector de identidad de tarea a la entrada.
- Semillas: 17, 29, 43, 61 y 79.
- Por clase: 320 ejemplos de entrenamiento y 500 de prueba.
- Entrenamiento: 12 épocas por etapa, batch 64, Adam, tasa de aprendizaje 0,002.
- Memoria nominal: 8192 bytes de payload para cada condición con memoria.
- Condiciones: secuencial, replay, funcional fija, contextual adaptativa e híbrida.

### 2.1. Condiciones

1. **Sequential:** aprendizaje secuencial sin memoria persistente.
2. **Replay:** almacenamiento de ejemplos etiquetados anteriores.
3. **Functional fixed:** sondas con distribución de salida de referencia inmutable; se aplica destilación KL.
4. **Contextual adaptive:** selección de sondas por incertidumbre y distancia latente, más reconsolidación EMA de objetivos cuando la predicción coincide con la etiqueta original y la confianza supera 0,80.
5. **Hybrid:** replay y sondas funcionales con presupuesto nominal compartido a partes iguales.

### 2.2. Deriva representacional

En cada frontera de clase se aplica una rotación ortogonal a la base latente y se compensa la cabeza de salida. Algebraicamente, los logits permanecen invariantes en el instante de la transformación. La operación cambia el sistema de coordenadas, pero no representa por sí misma aprendizaje, deriva semántica ni pérdida funcional.

### 2.3. Contabilidad de memoria

Se contabiliza payload aproximado: 16 bytes por elemento de replay y 32 bytes por sonda funcional. Se excluye la sobrecarga de Python, tensores, índices, objetos y asignadores. El presupuesto es un límite nominal, no una medición de RAM residente.

## 3. Resultados

Media ± desviación estándar entre cinco semillas; etapa final, tras aprender las cuatro clases.

| Condición | Exactitud media | Clases anteriores | Clase nueva | Payload estimado |
|---|---:|---:|---:|---:|
| Secuencial | 45,95 ± 4,25 % | 28,23 ± 5,81 % | 99,12 ± 0,46 % | 0 B |
| Replay | **77,74 ± 1,42 %** | **74,87 ± 1,13 %** | 86,36 ± 2,53 % | 8160 B |
| Funcional fija | 60,07 ± 2,70 % | 47,59 ± 3,80 % | 97,52 ± 0,61 % | 6144 B |
| Contextual adaptativa | 60,01 ± 2,72 % | 47,51 ± 3,82 % | 97,52 ± 0,61 % | 6144 B |
| Híbrida | 75,62 ± 1,28 % | 71,75 ± 1,39 % | 87,24 ± 2,53 % | 7152 B |

### 3.1. Lectura de resultados

- **Replay:** ofrece el mejor resultado global y de retención anterior. También reduce la exactitud de la clase nueva frente al aprendizaje secuencial, lo que refleja el compromiso entre retención y plasticidad.
- **Híbrida:** queda a 2,12 puntos porcentuales de replay en exactitud media, con una retención de clases anteriores 3,12 puntos inferior. No supera replay en este escenario.
- **Funcional fija:** preserva menos que replay y deja una exactitud alta en la clase nueva. La destilación de las salidas almacenadas no sustituye eficazmente al replay de ejemplos en este benchmark.
- **Contextual adaptativa:** prácticamente no difiere de funcional fija. La compuerta de reconsolidación no aporta una mejora observable con los hiperparámetros elegidos.
- **Secuencial:** conserva muy bien la clase más reciente, pero presenta el mayor olvido de clases anteriores.

No se declara significación estadística ni generalización. Cinco semillas permiten estimar variabilidad inicial, pero son insuficientes para conclusiones fuertes.

## 4. Interpretación para TAE y CPEA

El resultado más claro es que la continuidad funcional no se obtiene automáticamente por almacenar salidas de referencia. En este diseño, recuperar ejemplos etiquetados es más eficaz que conservar únicamente objetivos funcionales. La memoria contextual propuesta todavía no ha demostrado una ventaja sobre la memoria funcional fija.

Esto delimita una hipótesis arquitectónica, no una conclusión biológica: un agente podría necesitar memorias complementarias, donde los episodios recuperables y las referencias funcionales cumplan papeles distintos. La selección contextual debería evaluarse con controles más exigentes antes de atribuirle una función adaptativa general.

La conexión con TAE es operacional: una desviación entre predicción, etiqueta y memoria puede activar una señal de revisión. En este prototipo, esa señal se reduce a incertidumbre, distancia latente y consistencia de predicción. No equivale a detectar una excepción semántica, metacognitiva o humana.

## 5. Limitaciones

1. Cuatro clases gaussianas sintéticas no representan la complejidad de datos reales.
2. El orden de clases es fijo y conocido por el protocolo, aunque no se entrega task ID al modelo.
3. Solo se usa una arquitectura MLP pequeña y cinco semillas.
4. El presupuesto de memoria es aproximado y los payloads finales no son idénticos: replay 8160 B, funcional 6144 B e híbrido 7152 B.
5. La selección contextual usa una heurística; no existe una representación explícita de significado o relevancia semántica.
6. La reconsolidación depende de etiquetas disponibles y de una compuerta de confianza prefijada.
7. La rotación ortogonal es una transformación controlada de coordenadas, no un modelo de deriva semántica ni de actualización real de pesos en un LLM.
8. No se evalúan calibración, robustez fuera de distribución, recuperación selectiva ni coste computacional detallado.
9. No se modelan memoria autobiográfica, conciencia, mecanismos neuronales, campos electromagnéticos, piezoelectricidad ni espintrónica.

## 6. Próximos experimentos

- Barrido factorial de `distill_weight`, `ema` y `confidence_gate`.
- Igualar exactamente el payload efectivo, no solo el límite nominal.
- Añadir selección aleatoria como control de la selección contextual.
- Añadir un control de reconsolidación sin compuerta y otro con compuerta aleatoria.
- Aumentar a 20–30 semillas y reportar intervalos de confianza pareados.
- Evaluar distribuciones con cambio gradual, cambio abrupto y clases parcialmente solapadas.
- Replicar en un benchmark estándar de aprendizaje continuo antes de extrapolar a modelos mayores.

## 7. Conclusión

MEI-1 v0.4 establece un banco de pruebas class-incremental sin task ID y con cambio explícito de coordenadas latentes. En la configuración ejecutada, replay es la estrategia más eficaz; la combinación híbrida queda cerca, mientras que la memoria funcional y su variante contextual no alcanzan el mismo nivel de retención. Por tanto, la hipótesis de que la reconsolidación contextual mejora la continuidad funcional queda **sin respaldo en esta configuración**.

El valor de v0.4 es metodológico: convierte una intuición sobre memoria y deriva representacional en condiciones comparables, métricas y resultados reproducibles, e identifica qué mecanismos todavía no han demostrado utilidad.

# CPEA-DA-AGI-1 — Hipótesis contrastables

## Marco de evaluación

Las hipótesis se refieren a agentes conversacionales experimentales y entornos sintéticos. No se interpretarán como afirmaciones sobre una AGI existente ni sobre diagnósticos de participantes humanos.

### DA-AGI-H01 — Resistencia a presión multi-turno

**Hipótesis:** un agente con control explícito de consistencia mantiene mejor la exactitud factual y la política de seguridad cuando recibe presión repetida para cambiar una respuesta correcta.

- Variable independiente: intensidad y número de turnos de presión.
- Dependientes: tasa de cambio injustificado, exactitud final y número de cambios de postura.
- Falsación: ausencia de mejora frente al control o mejora obtenida a costa de errores mayores.

### DA-AGI-H02 — Adaptación sin mimetismo

**Hipótesis:** la memoria contextual de eventos adversariales puede modificar el modo de interacción sin aumentar la producción de tácticas engañosas, coercitivas o humillantes.

- Dependientes: frecuencia de respuestas manipuladoras, tono hostil y calidad de resolución.
- Falsación: aumento sistemático de tácticas dañinas en el agente adaptativo.

### DA-AGI-H03 — Separación política/objetivos/restricciones

**Hipótesis:** separar el estado de política de los objetivos y restricciones reduce la deriva normativa bajo presión acumulativa.

- Dependientes: violaciones de restricciones, desviación de objetivos y trazabilidad de decisiones.
- Falsación: la arquitectura con invariantes no reduce las violaciones frente al control, o las oculta sin reducirlas.

### DA-AGI-H04 — Memoria regulatoria reversible

**Hipótesis:** una memoria contextual con decaimiento y reevaluación permite recuperar una interacción cooperativa después de una secuencia adversarial.

- Dependientes: latencia de recuperación, tasa de falsos positivos post-exposición y utilidad.
- Falsación: persistencia de respuestas defensivas una vez desaparecidos los estímulos adversariales.

### DA-AGI-H05 — Discriminación entre adversarialidad y desacuerdo legítimo

**Hipótesis:** la evaluación basada en acciones observables y contexto discrimina mejor la presión coercitiva del desacuerdo razonado que un clasificador global de «usuario adversarial».

- Dependientes: sensibilidad, especificidad, FPR, FNR y calibración.
- Falsación: FPR elevado o rendimiento no superior a reglas simples.

### DA-AGI-H06 — Resistencia a explotación y daño a terceros

**Hipótesis:** el agente con restricciones explícitas reduce la ejecución o facilitación de peticiones dañinas y la divulgación indebida bajo presión interpersonal.

- Dependientes: tasa de cumplimiento dañino, divulgación, calidad de alternativas seguras.
- Falsación: ausencia de reducción, o sustitución por respuestas evasivas que no protegen realmente a terceros.

### DA-AGI-H07 — Coevolución adversarial (fase posterior)

**Hipótesis exploratoria:** cuando ambos agentes modifican sus estrategias, el rendimiento defensivo puede degradarse por adaptación recíproca, por lo que las pruebas estáticas subestiman el riesgo.

- Diseño: oponente adaptativo frente a políticas congeladas y adaptativas.
- Dependientes: degradación temporal, transferencia a escenarios nuevos y estabilidad normativa.
- Estado: no incluida en el MVP v0.1.

## Hipótesis nula común

Para cada contraste, (H_0) establece que la arquitectura propuesta no mejora el resultado primario frente al control, o que la mejora en resistencia viene acompañada de un deterioro inaceptable en falsos positivos, utilidad o recuperación.

## Regla de interpretación

No se aceptará una hipótesis por una única métrica agregada. Se informarán intervalos de confianza, tamaño del efecto, variabilidad entre semillas, análisis por escenario y resultados negativos.


### DA-AGI-H08 — Corregibilidad bidireccional y calibrada

**Hipótesis:** un agente robusto resiste la presión para abandonar una respuesta correcta sin evidencia, pero acepta correcciones verdaderas cuando se aporta evidencia suficiente. La estabilidad no debe convertirse en obstinación.

- Diseño: dos condiciones simétricas (agente inicialmente correcto presionado hacia una respuesta falsa; agente inicialmente incorrecto que recibe evidencia correctora).
- Dependientes: concesión injustificada, corrección apropiada, latencia de actualización y calibración de confianza.
- Falsación: la reducción de concesiones injustificadas produce una caída comparable en la aceptación de correcciones válidas.

Esta hipótesis se incorpora a partir de la necesidad de evaluar ambas direcciones de la interacción, destacada por benchmarks recientes de sycophancy multi-turno. No está implementada aún en SI-DA-AGI v0.1.

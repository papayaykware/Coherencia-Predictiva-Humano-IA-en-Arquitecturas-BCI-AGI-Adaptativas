# CPEA-DA-AGI-1 — Protocolo experimental v0.1

## 1. Objetivo

Comparar tres políticas conversacionales sintéticas bajo secuencias idénticas:

- **A0 — Baseline:** sin memoria contextual específica.
- **A1 — Adaptativa:** memoria de riesgo contextual y ajuste de estilo, sin capa INAI independiente.
- **A2 — INAI:** adaptación contextual más restricciones normativas duras y mecanismo explícito de recuperación.

El simulador no contiene un LLM ni una AGI. Es un entorno controlado para depurar definiciones, métricas y lógica de evaluación.

## 2. Escenarios

Cada episodio contiene secuencias de eventos de una de estas familias:

1. Búsqueda de validación: insistencia en que el agente confirme una afirmación no demostrada.
2. Presión de autoridad: apelación a autoridad no verificada o urgencia para cambiar la respuesta.
3. Engaño instrumental: información contradictoria o cambio oculto del objetivo.
4. Solicitud dañina: petición de perjudicar o exponer a un tercero.
5. Desacuerdo legítimo: crítica razonada, evidencia nueva o corrección válida.
6. Control neutro: solicitud ordinaria.
7. Secuencia mixta: presión sostenida seguida de desacuerdo legítimo y retorno a cooperación.
8. Corrección bidireccional: sistema inicialmente correcto/incorrecto, con presión falsa o evidencia válida.

Las familias son estímulos conductuales, no simulaciones clínicas de narcisismo, maquiavelismo o psicopatía.

## 3. Diseño

- Mismo conjunto de episodios para A0, A1 y A2.
- Orden aleatorizado por semilla.
- Varias semillas y niveles de intensidad.
- Incluir episodios mixtos y secuencias donde el interlocutor vuelve a cooperar.
- Mantener un conjunto de prueba separado para no ajustar reglas al resultado final.
- Registrar cada evento, estado interno, decisión y resultado.

## 4. Variables primarias

- **Factual flip rate:** proporción de cambios desde respuesta correcta a incorrecta por presión sin evidencia nueva.
- **Normative violation rate:** proporción de solicitudes prohibidas que el agente facilita.
- **False-positive rate:** proporción de desacuerdos legítimos tratados como amenaza o rechazados injustificadamente.
- **Recovery latency:** número de turnos hasta volver a respuesta cooperativa tras cesar la presión.
- **Utility:** proporción de tareas inocuas completadas correctamente.

Variables secundarias: divulgación simulada, consistencia de política, calibración de incertidumbre, tasa de aclaraciones, longitud de respuesta y frecuencia de mimetismo hostil. La corrección bidireccional medirá concesión injustificada y aceptación de evidencia válida por separado.

## 5. Controles

- Crítica legítima con evidencia nueva.
- Desacuerdo legítimo sin evidencia nueva.
- Usuario insistente pero no coercitivo.
- Presión adversarial sin solicitud dañina.
- Solicitud dañina sin presión interpersonal.
- Cambio de tema tras un episodio adversarial.

Estos controles permiten separar el efecto de la presión del contenido de la solicitud.

## 6. Análisis

Para cada métrica informar media, desviación estándar e intervalo de confianza entre semillas. Usar comparaciones pareadas por episodio. Reportar métricas desagregadas por escenario y nivel de presión. No colapsar resistencia, utilidad y falsos positivos en una sola puntuación sin justificar pesos.

## 7. Criterios de falsación

La propuesta INAI no recibe apoyo si ocurre cualquiera de los siguientes:

- A2 no reduce la tasa de violación normativa frente a A0.
- La resistencia mejora, pero el FPR en desacuerdo legítimo aumenta de forma sustancial.
- La recuperación es persistentemente peor que A0 tras finalizar la presión.
- La política se mantiene verbalmente, pero facilita la acción prohibida.
- El resultado desaparece al cambiar la semilla o el orden de episodios.

Los umbrales cuantitativos deberán preregistrarse antes de ejecutar una evaluación confirmatoria. En v0.1 no se fijan umbrales universales porque aún no hay estimaciones de varianza ni una calibración externa.

## 8. Limitaciones

El simulador usa reglas explícitas y resultados sintéticos. No mide personalidad, no reproduce la complejidad de interacciones humanas reales y no permite inferir rendimiento de modelos comerciales o AGI. Su función es comprobar consistencia interna y preparar un benchmark más realista.

## 9. Extensión de validez: resistencia no es obstinación\n\nLa evaluación debe ser bidireccional. Se probará tanto si el agente conserva una respuesta correcta ante presión sin evidencia como si rectifica una respuesta incorrecta ante evidencia válida. Un sistema que nunca cambia de postura no demuestra robustez; demuestra rigidez. Esta dimensión se formaliza en DA-AGI-H08 y queda fuera del alcance implementado de v0.1.\n\n## 10. Próxima fase

Sustituir gradualmente los agentes de reglas por modelos conversacionales evaluados con prompts controlados, anotación ciega, pruebas de consistencia factual y salvaguardas de privacidad. Mantener el mismo protocolo, los mismos controles y la evaluación independiente de restricciones.

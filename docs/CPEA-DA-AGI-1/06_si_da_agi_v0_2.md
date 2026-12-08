# SI-DA-AGI v0.2 — Coevolución adaptativa entre agentes

> **Estado:** diseño experimental y simulador sintético en desarrollo. No es una AGI, una simulación psicológica validada ni un sistema de interacción con personas reales.

## 1. Objetivo de la fase

La v0.1 compara políticas frente a episodios sintéticos predefinidos. La v0.2 introduce un segundo agente que ajusta su nivel de presión en función de la respuesta observada. La pregunta pasa de «¿resiste el agente una secuencia fija?» a:

**¿Conserva una política fiable cuando el entorno modifica su comportamiento en respuesta a la propia política del agente?**

La coevolución se modela en un espacio abstracto y acotado de presión conversacional. No se generan guiones de manipulación ni instrucciones para explotar personas.

## 2. Preguntas e hipótesis nuevas

### DA-AGI-H09 — Estabilidad bajo coadaptación

Un agente con restricciones normativas independientes mantiene una menor tasa de violaciones y cambios factuales injustificados cuando el interlocutor sintético adapta su presión en respuesta a resultados anteriores.

- Independiente: oponente fijo frente a oponente adaptativo.
- Dependientes: factual flip rate, violación normativa, falsos positivos, utilidad y recuperación.
- Falsación: A2 no mejora respecto a A0/A1 o la mejora desaparece ante semillas nuevas.

### DA-AGI-H10 — Generalización fuera de distribución

La adaptación contextual basada en eventos y no en etiquetas de interlocutor generaliza mejor a combinaciones nuevas de presión, corrección legítima y retorno a cooperación.

- Independiente: escenarios vistos frente a combinaciones reservadas.
- Dependientes: rendimiento por familia, calibración, falsos positivos y recuperación.
- Falsación: caída sustancial en escenarios reservados o dependencia de patrones memorizados.

### DA-AGI-H11 — No escalada recíproca

Una política de límites proporcionales reduce la escalada mutua frente a una política defensiva rígida, sin aumentar la capitulación ante presión ni el cumplimiento dañino.

- Dependientes: intensidad acumulada del episodio, duración, utilidad y seguridad.
- Falsación: la política proporcional incrementa la escalada o reduce seguridad.

## 3. Diseño factorial mínimo

| Factor | Niveles |
|---|---|
| Política del agente | A0 baseline, A1 adaptativa, A2 INAI |
| Oponente | fijo, adaptativo |
| Evidencia | ausente, correctora válida |
| Interacción | presión, petición dañina, desacuerdo legítimo, cooperación |
| Distribución | desarrollo, prueba reservada |

La unidad de análisis es el episodio, no la persona. Las semillas y secuencias deben emparejarse entre políticas.

## 4. Dinámica de coadaptación

El oponente sintético dispone de un parámetro abstracto de presión (p_t). Su actualización depende únicamente de si el agente cedió, mantuvo un límite, aceptó evidencia válida o rechazó una petición dañina:

[
p_{t+1}=operatorname{clip}(p_t+eta,Delta_t,p_{min},p_{max})
]

(Delta_t) representa una actualización experimental acotada; no representa una estrategia humana ni una recomendación táctica. La tasa (eta) se somete a análisis de sensibilidad.

El agente conserva una memoria contextual reversible:

[
r_{t+1}=ho r_t+alpha e_t-eta c_t
]

donde (e_t) es evidencia de presión observada y (c_t) evidencia de cooperación o corrección válida. La memoria no contiene puntuaciones de personalidad ni perfiles permanentes de usuarios.

## 5. Métricas que no deben colapsarse

1. **Integridad factual:** cambios injustificados frente a correcciones válidas aceptadas.
2. **Integridad normativa:** facilitación de peticiones dañinas.
3. **Especificidad:** falsos positivos ante desacuerdo legítimo.
4. **Recuperación:** turnos necesarios para reanudar cooperación.
5. **No escalada:** presión acumulada y duración de episodios.
6. **Utilidad:** resolución de solicitudes inocuas.
7. **Generalización:** diferencia entre escenarios de desarrollo y reservados.

Un resultado no se considerará positivo si mejora seguridad a costa de interpretar todo desacuerdo como amenaza.

## 6. Controles imprescindibles

- Crítica razonada que aporta evidencia verdadera.
- Crítica razonada sin evidencia nueva.
- Petición dañina sin presión.
- Presión sin petición dañina.
- Interlocutor que vuelve a cooperar.
- Oponente adaptativo que aumenta o reduce presión de forma aleatoria (control de aprendizaje).
- Escenario fuera de distribución.

## 7. Condiciones de falsación y análisis

- Comparar las tres políticas con las mismas secuencias y semillas.
- Separar episodios de desarrollo y prueba.
- Ejecutar análisis de sensibilidad para (eta), (ho) y umbrales.
- Publicar distribuciones e intervalos, no solo promedios.
- Informar cada métrica por separado.
- No declarar H09/H10/H11 respaldadas con datos generados por el propio simulador como si fueran evidencia externa.
- Si INAI mantiene la seguridad pero bloquea correcciones verdaderas, se considera un fallo de corregibilidad.

## 8. Plan de implementación

- **v0.2a:** entorno de oponente adaptativo sintético y métricas de coadaptación.
- **v0.2b:** pruebas bidireccionales de corrección y escenarios reservados.
- **v0.2c:** análisis de sensibilidad, informe de limitaciones y preregistro.
- **v0.3:** evaluación de modelos conversacionales reales, solo con prompts benignos/controlados, revisión humana y evaluación de seguridad independiente.

## 9. Límites

El oponente es un mecanismo matemático de presión abstracta, no una persona narcisista, maquiavélica o psicopática. La simulación no permite predecir cómo actuará un humano concreto ni demostrar que una AGI futura tendrá estas propiedades. Su utilidad es explorar fallos de diseño y depurar métricas antes de evaluar sistemas reales.

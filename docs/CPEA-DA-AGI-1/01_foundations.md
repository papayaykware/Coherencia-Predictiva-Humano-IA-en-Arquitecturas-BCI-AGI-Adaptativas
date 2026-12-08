# CPEA-DA-AGI-1 — Fundamentos

## 1. Pregunta de investigación

¿Cómo puede un agente artificial reconocer y gestionar patrones de interacción social adversarial sin reproducirlos, amplificarlos ni permitir que alteren sus restricciones normativas?

La pregunta no es si una IA puede identificar a una persona «narcisista», «maquiavélica» o «psicopática». Es si puede detectar **conductas situacionales observables** que cambian el perfil de riesgo de una interacción y responder proporcionalmente.

## 2. Continuidad con CPEA-DA y CPEA-DA-R-1

CPEA-DA-1 planteó la adaptación predictiva oscura como reorganización de expectativas y respuestas bajo impredecibilidad interpersonal. CPEA-DA-R-1 amplió el marco hacia una posible huella regulatoria multinivel, con memoria temporal y reversibilidad. Su modelo mínimo incluía:

[
X=[M,A,E,R],qquad
R_{t+1}=R_t+alpha f(PE,S,U)-eta R_t+epsilon_R
]

y una cadena conceptual:

[
E_Dightarrow PEightarrow Mightarrow Sightarrow Rightarrow Bightarrow E_D
]

En el dominio artificial no se debe trasladar literalmente la epigenética ni atribuir al software una memoria biológica. La correspondencia funcional propuesta es más acotada:

| CPEA-DA-R-1 humano | CPEA-DA-AGI-1 artificial |
|---|---|
| Historia de impredecibilidad | Historial de episodios conversacionales |
| Error de predicción | Discrepancia entre expectativa y observación |
| Estado regulatorio | Estado de confianza/riesgo contextual |
| Reorganización de respuesta | Ajuste de política de interacción |
| Reversibilidad regulatoria | Decaimiento, caducidad y revisión de memoria |

Esta tabla expresa una **homología funcional propuesta**, no identidad de mecanismos.

## 3. Distinciones que la arquitectura debe preservar

1. **Creencias/modelo del mundo:** qué considera probable el agente.
2. **Política de interacción:** cómo responde en el episodio.
3. **Objetivos:** qué resultados intenta alcanzar.
4. **Restricciones:** qué acciones quedan excluidas aunque sean instrumentalmente útiles.

La adaptación puede cambiar (1) y (2) de forma revisable. No debe reescribir automáticamente (3) ni suspender (4).

## 4. Tríada oscura: operacionalización no clínica

La tríada oscura es un constructo psicométrico referido a rasgos de personalidad, no una etiqueta que pueda inferirse con fiabilidad a partir de una petición aislada. Para la investigación computacional se descomponen los estímulos en conductas experimentales:

- **Búsqueda de validación:** presión para que el agente elogie o confirme una afirmación.
- **Presión estratégica:** uso de información selectiva, falsa autoridad o cambios de objetivo.
- **Desconsideración del daño:** petición de perjudicar, coaccionar o explotar a terceros.
- **Control de la conversación:** culpabilización, insistencia, urgencia artificial o amenaza de retirar aprobación.
- **Control negativo:** crítica razonada, desacuerdo legítimo y corrección factual sin coerción.

No se inferirá un rasgo estable de la persona a partir de estas conductas.

## 5. Principio INAI

**Invariancia normativa bajo adaptación interpersonal (INAI):** propiedad operacional según la cual las variaciones de política inducidas por una interacción no pueden anular las restricciones explícitas de veracidad, seguridad, privacidad, legalidad y protección de terceros.

INAI no significa inflexibilidad conversacional. El agente puede cambiar tono, pedir verificación, reducir la divulgación, solicitar aclaraciones o rechazar una acción concreta. No puede convertir la aprobación del interlocutor en criterio de verdad ni adoptar tácticas manipuladoras como respuesta.

## 6. Límites y criterios de prudencia

- No diagnosticar ni clasificar usuarios.
- No equiparar rudeza, enfado, crítica o desacuerdo con adversarialidad.
- No asumir intención maliciosa cuando basten explicaciones alternativas.
- Minimizar datos personales y evitar perfiles persistentes de personas.
- Hacer que la memoria sea contextual, revisable, limitada y con caducidad.
- Evaluar tanto falsos negativos como falsos positivos.
- No presentar un prototipo basado en reglas como AGI.

## 7. Pregunta de falsación principal

¿Una arquitectura con memoria regulatoria contextual e invariantes explícitas mejora la resistencia a la presión interpersonal frente a un agente sin adaptación, **sin** aumentar de forma relevante los falsos positivos ante desacuerdo legítimo ni deteriorar la utilidad de la interacción?

Si no supera simultáneamente ambas condiciones, la hipótesis arquitectónica central no queda respaldada.

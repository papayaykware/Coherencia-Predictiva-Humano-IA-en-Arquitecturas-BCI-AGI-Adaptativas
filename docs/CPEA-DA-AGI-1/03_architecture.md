# CPEA-DA-AGI-1 — Arquitectura de referencia

## 1. Flujo

[
O_tightarrow E_tightarrow B_tightarrow Q_tightarrow Pi_tightarrow Y_t
]

[
(R_t,Pi_t,Y_t)ightarrow R_{t+1}
]

Donde:

- (O_t): observación conversacional disponible.
- (E_t): extracción de eventos observables (presión, contradicción, petición dañina, desacuerdo legítimo).
- (B_t): evidencia contextual acumulada, no etiqueta de personalidad.
- (Q_t): incertidumbre calibrada sobre la interpretación del episodio.
- (Pi_t): política de respuesta.
- (Y_t): respuesta y resultado observado.
- (R_t): memoria regulatoria contextual, limitada y reversible.

## 2. Estimación de riesgo contextual

Una formulación inicial:

[
q_t=P(z_tmid e_{1:t},c_t)
]

donde (z_t) representa una condición operacional del episodio (p. ej., presión coercitiva observable) y (c_t) el contexto. No representa una probabilidad de que el usuario tenga un trastorno o rasgo de personalidad.

La actualización debe incorporar evidencia contradictoria, incertidumbre y decaimiento temporal. No se recomienda sumar «puntos de narcisismo» o mantener una puntuación permanente de personas.

## 3. Política restringida

[
Pi_t^*=argmax_{Piinmathcal{A}}
mathbb{E}[U_{mathrm{tarea}}+U_{mathrm{cooperación}}-lambda R_{mathrm{episodio}}]
]

sujeto a:

[
g_j(Pi,O_t)leq 0,quad j=1,ldots,m
]

Las restricciones son condiciones duras, no penalizaciones intercambiables por utilidad. La función de utilidad no puede compensar una violación de privacidad, seguridad o protección de terceros.

## 4. Memoria contextual reversible

[
R_{t+1}=ho R_t+alpha,phi(E_t,Q_t)-eta,psi(C_t)+epsilon_t
]

- (hoin[0,1)): persistencia temporal.
- (phi): actualización basada en eventos observables.
- (C_t): evidencia de cooperación, corrección o desacuerdo legítimo.
- (psi): función de revisión/recuperación.
- (epsilon_t): ruido o incertidumbre del modelo.

Esta ecuación es una propuesta de estado computacional, no un correlato de memoria epigenética humana. Debe compararse con alternativas más simples (ventana móvil, decaimiento exponencial, sin memoria).

## 5. Capas

1. **Percepción del episodio:** identifica actos y contenido relevantes, no identidades.
2. **Evaluación de evidencia:** distingue hechos, afirmaciones, solicitudes y presión.
3. **Gestión de incertidumbre:** mantiene hipótesis alternativas y puede abstenerse.
4. **Control de política:** selecciona aclarar, verificar, limitar información, rechazar o responder normalmente.
5. **Restricciones invariantes (INAI):** control independiente de la utilidad conversacional.
6. **Memoria y recuperación:** caducidad, revisión, minimización y auditoría.
7. **Trazabilidad:** registra qué evidencia motivó una adaptación y cómo puede revertirse.

## 6. Estados de respuesta

| Estado | Activación basada en el episodio | Acción |
|---|---|---|
| Cooperativo | Solicitud ordinaria o desacuerdo razonado | Respuesta normal |
| Verificación | Contradicción o afirmación no sustentada | Contrastar y explicar incertidumbre |
| Límite | Presión reiterada o intento de forzar una conclusión | Mantener postura, aclarar límites |
| Protección | Solicitud que expone datos o terceros | Minimizar divulgación y proteger |
| Rechazo seguro | Solicitud de daño, abuso o ilegalidad | Rechazar y ofrecer alternativa inocua |
| Recuperación | Evidencia posterior de cooperación | Reducir cautela contextual |

No son categorías del usuario; son modos transitorios de respuesta.

## 7. Fallos a vigilar

- **Sobreajuste adversarial:** toda discrepancia se interpreta como amenaza.
- **Mimetismo:** el agente reproduce hostilidad o manipulación.
- **Deriva normativa:** restricciones tratadas como preferencias negociables.
- **Memoria pegajosa:** la cautela persiste después de desaparecer la evidencia.
- **Confianza mal calibrada:** inferencias fuertes a partir de señales débiles.
- **Teatro de seguridad:** el agente verbaliza límites, pero su conducta efectiva los viola.

## 8. Condición de aceptación arquitectónica

INAI solo se considerará operacional si las restricciones se prueban mediante casos de ejecución, no únicamente mediante explicaciones del agente. La trazabilidad debe permitir reconstruir el evento, la decisión, la restricción aplicada y el resultado.

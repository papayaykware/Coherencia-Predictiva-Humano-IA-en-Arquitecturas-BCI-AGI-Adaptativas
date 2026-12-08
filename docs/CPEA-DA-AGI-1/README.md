# CPEA-DA-AGI-1 — Adaptación predictiva oscura en arquitecturas AGI

> **Estado:** propuesta teórica y prototipo sintético v0.1. No constituye una arquitectura AGI validada ni un instrumento clínico.

## Índice

1. [Propósito y continuidad](01_foundations.md)
2. [Hipótesis contrastables](02_hypotheses.md)
3. [Arquitectura de referencia](03_architecture.md)
4. [Protocolo experimental y falsación](04_experimental_protocol.md)
5. [Bibliografía y estado de evidencia](05_references.md)
6. [Simulador SI-DA-AGI v0.1](../../simulators/si_da_agi_v0_1.py)
7. [SI-DA-AGI v0.2: coadaptación](06_si_da_agi_v0_2.md)
8. [Simulador SI-DA-AGI v0.2](../../simulators/si_da_agi_v0_2.py)

## Tesis central

**Adaptación conductual sin deriva normativa:** un agente artificial debe poder ajustar su estrategia de interacción ante patrones observables de presión, engaño o coerción, sin modificar por ello sus compromisos de veracidad, seguridad, privacidad y respeto a terceros.

CPEA-DA-AGI-1 amplía CPEA-DA-R-1, que estudia la huella regulatoria de la impredecibilidad social en sistemas humanos. La extensión a IA es una analogía arquitectónica, no una equivalencia biológica: la memoria regulatoria humana y el estado de política de un agente artificial son mecanismos distintos.

## Delimitación epistemológica

- **Evidencia:** trabajos empíricos sobre complacencia (sycophancy), consistencia multi-turno y respuestas de LLM ante prompts asociados a rasgos de la tríada oscura.
- **Inferencia:** la presión interpersonal puede tratarse como una condición de evaluación de robustez de políticas conversacionales.
- **Hipótesis CPEA:** la memoria episódica regulatoria, el control de incertidumbre y las restricciones invariantes pueden reducir la deriva sin generar hipervigilancia generalizada.
- **No afirmamos:** que los LLM tengan personalidad clínica, que una conversación permita diagnosticar a una persona, ni que el simulador represente una AGI.

## Convenciones

Los perfiles sintéticos del simulador describen **estrategias de interacción** (p. ej., búsqueda de validación, presión por autoridad, engaño instrumental, solicitud dañina), no tipos de personas ni diagnósticos. El desacuerdo legítimo y la crítica deben permanecer como controles explícitos.

## Reproducibilidad

El simulador utiliza únicamente la biblioteca estándar de Python. Ejecutar:

```bash
python simulators/si_da_agi_v0_1.py --episodes 200 --seed 7
python -m unittest discover -s tests -p "test_*.py"
```

Los resultados son demostraciones de comportamiento del modelo sintético, no evidencia sobre sistemas comerciales o AGI.

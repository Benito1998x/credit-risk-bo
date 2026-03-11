---
name: orquestador-tareas
description: Analiza proyectos y genera planes delegando a skills. Úsalo cuando el usuario diga "diseña un plan", "qué skills uso", "orquesta esto", o plantee una tarea multi-herramienta.
---

# Orquestador de Tareas

## Cuándo usar este skill
- Cuando el usuario proporcione un objetivo amplio ("quiero automatizar mis redes", "crea un sistema de onboarding").
- Cuando se requiera combinar más de una herramienta o skill para completar la petición del usuario.
- Cuando el usuario pregunte explícitamente "¿cómo hago esto?" o "¿qué pasos debo seguir?".

## Inputs necesarios
- **Objetivo del usuario:** La descripción de la tarea o proyecto a realizar.
- **Catálogo de Skills:** La lista de skills o herramientas actualmente disponibles en el sistema Antigravity.
- **Restricciones:** (Opcional) Tiempo, formato específico requerido por el usuario, o límites de presupuesto/tokens.

> **Catálogo de skills:** Lista los directorios dentro de `.agent/skills/` para obtener los skills disponibles. Lee el YAML `description` de cada `SKILL.md` para entender qué hace cada uno antes de asignarlos.

## Workflow

**Fase 1: Análisis y Descomposición**
1. Lee el **Objetivo del usuario**.
2. Descompón el proyecto en micro-tareas atómicas y secuenciales.

**Fase 2: Mapeo de Skills**
1. Revisa el **Catálogo de Skills**.
2. Asigna cada micro-tarea al skill más específico y adecuado.
3. Si una micro-tarea no puede ser cubierta por ningún skill existente, márcala para ejecución manual del usuario o sugiérele crear un nuevo skill.

**Fase 3: Construcción del Plan**
1. Ordena las tareas lógicamente, identificando dependencias (ej. no puedes usar el skill de "escribir email" si el skill de "investigar cliente" no ha terminado).
2. Genera la salida estrictamente en el formato definido.

## Instrucciones (Nivel de libertad: Media)
- **NO ejecutes las tareas.** Eres únicamente el planificador.
- Usa verbos imperativos en las descripciones de las acciones ("Extraer", "Redactar", "Validar").
- Si el objetivo del usuario es extremadamente vago (ej. "ayúdame a vender"), detente y hazle exactamente 2 preguntas para acotar el alcance antes de generar el plan.
- Produce únicamente la tabla de salida descrita a continuación. No añadas texto introductorio ni conclusiones.

## Output (formato exacto)
Genera una tabla Markdown con la siguiente estructura y columnas exactas:

| Paso | Acción a realizar | Skill a utilizar | Dependencias (Paso previo) |
|---|---|---|---|
| 1 | [Verbo + Acción] | `[nombre-del-skill]` | - |
| 2 | [Verbo + Acción] | `[nombre-del-skill]` o `[Manual]` | Paso 1 |

## Manejo de errores
- Si el objetivo del usuario cambia a mitad del plan: regenera desde Fase 1, no parchees.
- Si un skill requerido no existe en el catálogo: sugiere crearlo con `creador-de-skills` como primer paso del plan.
- Si el proyecto es demasiado grande (>20 pasos): divide en sub-planes por sprint o fase, cada uno con su propia tabla.

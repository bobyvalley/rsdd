# 11 — Preguntas frecuentes

## ¿Qué significa R-SDD?

**Risk-Scaled Spec-Driven Development**, en español **Desarrollo Guiado por
Especificaciones Escalado al Riesgo**.

## ¿Es una metodología o un framework?

Es una **metodología** (un modelo operativo) con un kit de plantillas y
herramientas de apoyo. No es una librería ni un framework de código. La
especificación normativa está en `/spec`.

## ¿Es solo para desarrollo con agentes de IA?

No. Está optimizada para equipos humano-agente, pero funciona con equipos
exclusivamente humanos. La diferencia es que, con agentes, el protocolo de
arranque, los estados y las prohibiciones se vuelven más importantes.

## ¿En qué se diferencia de Spec-Driven Development (SDD)?

SDD pone la spec en el centro. R-SDD comparte esa premisa y añade:

- escalado por riesgo con cinco ejes;
- deltas sobre specs vivas;
- puertas deterministas;
- protocolo de gobierno para agentes;
- estado persistente entre sesiones.

## ¿En qué se diferencia de Spec Kit?

Spec Kit aporta constitución, plantillas y comandos. R-SDD toma la idea de
constitución y la integra en un ciclo con niveles, deltas y verificación. R-SDD
no depende de una CLI concreta.

## ¿En qué se diferencia de BMAD?

BMAD pone énfasis en PRD, arquitectura y roles de agente. R-SDD activa PRD y
arquitectura **solo en Nivel 3** y formaliza permisos, estados y puertas. Son
compatibles: puedes usar artefactos de BMAD dentro de un cambio R-SDD.

## ¿En qué se diferencia de OpenSpec?

OpenSpec popularizó los cambios aislados como deltas sobre specs vivas. R-SDD
usa ese modelo como base y añade la clasificación por riesgo, las puertas y el
protocolo de agentes.

## ¿Necesito una herramienta especial?

No. Un repositorio Git y Markdown bastan. Los scripts de inicialización y el
validador son opcionales, aunque recomendables para CI.

## ¿Dónde vive el estado del proyecto?

En `spec/STATE.md`, `spec/changes/<id>/tasks.md` y `spec/changes/<id>/log.md`,
versionados con el código. No en el chat ni en una herramienta externa.

## ¿Qué pasa si el agente no sabe algo?

Debe detenerse y preguntar (`NEEDS_CONTEXT`) o bloquearse (`BLOCKED`). Nunca debe
inventar requisitos ni completar huecos de producto.

## ¿Qué hago si el agente modifica un test para que pase?

Es una violación grave. Revierte el cambio, marca la tarea como `BLOCKED`,
registra el incidente en `log.md` y revisa el prompt o los permisos del agente.

## ¿Puedo usar R-SDD en un proyecto brownfield?

Sí, y es uno de sus mejores casos. No especifiques todo: especifica el dominio
que vas a tocar, añade tests de caracterización y aplica las reglas nuevas solo a
código nuevo o modificado.

## ¿Puedo usar R-SDD sin IA?

Sí. Los niveles, las specs, los deltas y las puertas funcionan igual. El
protocolo de agentes simplemente no se activa.

## ¿Funciona para trabajo no software?

Sí, si hay criterios verificables. Por ejemplo, una campaña de marketing con
criterios medibles o un proceso operativo con resultados observables.

## ¿Cómo se integra con Scrum o Kanban?

Cada cambio R-SDD puede ser un ítem de tu backlog. La propuesta y los criterios
alimentan la definición de ready; las puertas y el cierre alimentan la definición
de done.

## ¿Cuántos artefactos necesito para empezar?

Cinco: `CONSTITUTION.md`, `PROJECT.md`, `STATE.md`, `AGENTS.md` y una spec viva
del dominio que vayas a tocar. Nada más.

## ¿Cómo evito que las specs se desactualicen?

El Paso 9 es obligatorio: fusionar deltas, archivar el cambio y actualizar
`STATE.md`. Si no se hace, el cambio no está cerrado.

## ¿Qué nivel uso para un bug?

Depende:

- Bug con comportamiento esperado claro → Nivel 0 (test + fix).
- Bug que revela una spec errónea → Nivel 1 (delta + test).
- Incidente en producción → hotfix + reconciliación en 24–48 h.

## ¿Qué nivel uso para un cambio de contrato público?

Nivel 2 mínimo, por la regla de override (B=2 o E=2). Requiere aprobación de los
consumidores, versionado y periodo de convivencia.

## ¿Cómo se gestionan varios repositorios?

Cada servicio tiene su `/spec`. Los contratos públicos viven en un `/contracts`
compartido. Un cambio de contrato es Nivel 2 mínimo y requiere coordinación.

## ¿Por qué el español es el idioma canónico?

Por decisión de fundación (ADR-0002). Las traducciones son bienvenidas, pero no
sustituyen la versión canónica sin una ADR.

## ¿Cómo propongo una mejora?

Lee [`CONTRIBUTING.md`](../CONTRIBUTING.md). En resumen: abre una propuesta,
clasifica el riesgo, aclara las preguntas y actualiza spec, docs, plantillas y
checks de forma coherente.

## ¿Cómo se llama el método en una frase?

**Un formato, muchos niveles: la ceremonia crece con el riesgo.**

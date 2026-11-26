<!-- R-SDD Delivery · Plantilla: epic.md · Nivel: 3 -->

# ÉPICA — [EP-XX: Nombre de la Épica]

Outcome cubierto: `[OUT-XX]` | Fase del ROADMAP: [Fase X]

## 1. Objetivo de la épica

[Resultado concreto y verificable al completar todos sus cambios].

## 2. Descomposición en cambios R-SDD (Nivel 1–2)

| Orden | Cambio (`spec/changes/`) | Nivel | Dominios | Dependencias | Estado |
|---:|---|---:|---|---|---|
| 1 | `001-[slug]` | 2 | `[dominio-1]` | Ninguna | `PENDING` |
| 2 | `002-[slug]` | 1 | `[dominio-1]` | `001-[slug]` | `PENDING` |

## 3. Criterio de cierre de la épica

- [ ] Todos los cambios listados están en `MERGED` y archivados en `spec/archive/`.
- [ ] Las specs vivas afectadas reflejan el estado actual (`Última sincronización`).
- [ ] Evidencia de verificación (`evidence.md`) completa en cambios Nivel 2+.

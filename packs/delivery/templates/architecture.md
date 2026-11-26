<!-- R-SDD Delivery · Plantilla: vision.md · Nivel: 2–3 -->

# ARQUITECTURA — [Nombre del Sistema]

Fecha: [YYYY-MM-DD] | Constitución: `spec/CONSTITUTION.md`

## 1. Contexto del sistema

[Qué hace el sistema, actores externos que interactúan con él y sistemas con los
que se integra].

## 2. Dominios y fronteras (Bounded Contexts)

| Dominio | Responsabilidad única | Spec viva | Owner |
|---|---|---|---|
| `[dominio-1]` | [Qué resuelve y qué no] | `spec/specs/[dominio-1]/spec.md` | [Equipo/persona] |
| `[dominio-2]` | [Qué resuelve y qué no] | `spec/specs/[dominio-2]/spec.md` | [Equipo/persona] |

## 3. Puertos y contratos públicos

- Contratos compartidos en `/contracts`: [lista o "Ninguno todavía"].
- Regla de comunicación entre dominios: [puertos explícitos, eventos, APIs].

## 4. Decisiones clave (ADRs)

- `ADR-0001`: [Título y enlace a `spec/decisions/0001-...md`].

## 5. Riesgos técnicos y observabilidad

- Riesgo principal de arquitectura: [Detalle y mitigación].
- Estrategia de pruebas por capa: [dominio rápido, integración de adaptadores,
  flujos críticos de punta a punta].

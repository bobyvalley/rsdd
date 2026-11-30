<!-- R-SDD — Plantilla: evidence.md — Nivel: 2+ — Prueba del cierre -->

# EVIDENCE — [NNN-slug] [Título del cambio]

## 1. Identidad del cambio

- Cambio: `[NNN-slug]`.
- Nivel declarado: [0-3].
- Specs afectadas: [dominios].
- Referencia de spec: [deltas / commit / ruta / hash].
- Responsable: [persona o agente].
- Fecha de cierre: [YYYY-MM-DD].

## 2. Candidato congelado

- Base: [commit o referencia].
- Cabeza revisada: [commit o referencia].
- Hash del diff: [hash | referencia reproducible].
- Referencia de spec: [ruta + hash/referencia].
- Invariante: si el candidato cambia después de la revisión, esta evidencia deja
  de ser válida y se repite la Capa 3.

## 3. Puertas deterministas

| Puerta | Comando | Resultado |
|---|---|---|
| Compilación / tipado | `[comando]` | [OK (exit=0) / fallo (exit!=0)] |
| Tests | `[comando]` | [OK (exit=0) / fallo (exit!=0)] |
| Lint | `[comando]` | [OK (exit=0) / fallo (exit!=0)] |
| Arquitectura | `[comando]` | [OK (exit=0) / fallo (exit!=0)] |
| Secretos | `[comando]` | [OK (exit=0) / fallo (exit!=0)] |
| Vulnerabilidades | `[comando]` | [OK (exit=0) / fallo (exit!=0)] |

## 4. Matriz de aceptación

| Criterio | Verificación | Evidencia |
|---|---|---|
| [DOM-R01] | [test / comando / comprobación manual] | [resultado o referencia] |
| [RNF-01] | [medición / comprobación] | [resultado o referencia] |

## 5. Revisión independiente

- Revisor: [persona o agente sin contexto de implementación (identidad distinta de Responsable, INV-05)].
- Alcance: [spec, deltas, constitución, criterios, riesgos].
- Hallazgos:
  - [H01] [severidad] [criterio]: [hallazgo, evidencia y disposición].
- Resultado: [aprobado / rechazado / aprobado con riesgo aceptado].

## 6. Decisiones y supuestos

| ID | Supuesto o decisión | Riesgo | Evidencia | Disposición |
|---|---|---|---|---|
| [D01] | [detalle] | [bajo/medio/alto] | [referencia] | [aceptada/preguntada] |

## 7. Riesgo observado

| Eje | Declarado | Observado | Justificación |
|---|---|---:|---|
| A. Alcance | [0-2] | [0-2] | [motivo] |
| B. Reversibilidad | [0-2] | [0-2] | [motivo] |
| C. Incertidumbre | [0-2] | [0-2] | [motivo] |
| D. Personas | [0-2] | [0-2] | [motivo] |
| E. Exposición | [0-2] | [0-2] | [motivo] |

- Nivel observado: [N]. Nivel final: [N].
- Override aplicado: [Sí / No].
- Reescalado: [No / Sí, motivo y aprobación].

## 8. Unificación

- Deltas fusionados en: [rutas].
- `STATE.md` actualizado: [fecha / referencia].
- Cambio archivado en: [ruta].
- Versión / changelog: [referencia].

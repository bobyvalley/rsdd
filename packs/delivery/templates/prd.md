<!-- R-SDD Delivery · Plantilla: prd.md · Nivel: 3 -->

# PRD — [Nombre del Producto]

Basado en: `spec/product/brief.md` | Estado: [DRAFT | APPROVED]

## 1. Objetivos vinculados

- `[OUT-01]` [Resumen del outcome].
- `[OUT-02]` [Resumen del outcome].

## 2. Épicas priorizadas

| ID | Épica | Outcome | Prioridad | Dominios estimados |
|---|---|---|---|---|
| `EP-01` | [Esqueleto andante] | `OUT-01` | P0 | `[auth, core]` |
| `EP-02` | [Nombre de épica] | `OUT-02` | P1 | `[facturacion]` |

## 3. Requisitos funcionales clave (alto nivel)

- **[PRD-F01]** [Capacidad verificable vinculada a `EP-01`].
- **[PRD-F02]** [Capacidad verificable vinculada a `EP-02`].

## 4. Requisitos no funcionales (RNF) transversales

- Rendimiento: [ej. p95 < 300 ms en flujos críticos].
- Seguridad y privacidad: [ej. sin PII en logs, cifrado en tránsito y reposo].
- Disponibilidad y observabilidad: [métricas, trazas, `correlation_id`].

## 5. Fuera de alcance de esta versión

- [Capacidades diferidas a fases posteriores].

## 6. Criterio verificable de cierre de fase

- [ ] Todas las épicas `P0` troceadas y cerradas como cambios Nivel 1–2.
- [ ] Specs vivas sincronizadas y `evidence.md` archivado en cada cambio Nivel 2+.
- [ ] Métricas de `OUT-nn` medidas o listas para verificación en producción.

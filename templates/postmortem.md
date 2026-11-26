<!-- R-SDD · Plantilla: postmortem de hotfix · Plazo máximo 24–48 h -->

# HOTFIX & RECONCILIACIÓN — [YYYY-MM-DD] [Resumen del incidente]

Fecha incidente: [YYYY-MM-DD HH:MM] | Fecha reconciliación: [YYYY-MM-DD HH:MM]

Severidad: [Alta | Crítica] | Commit/PR del parche: [ref]

## 1. Qué ocurrió e impacto

[Síntoma observable, usuarios afectados y duración].

## 2. Causa raíz y solución aplicada

[Causa técnica real y resumen del parche aplicado en emergencia].

## 3. Reconciliación con el método (obligatorio < 48 h)

- [ ] Spec viva actualizada en `/spec/specs/[dominio]/spec.md` (si el
      comportamiento cambió o faltaba un escenario).
- [ ] Test de regresión automatizado añadido para impedir recurrencia.
- [ ] ADR creada si el parche introdujo un cambio técnico relevante (`ADR-NNNN` o
      N/A).
- [ ] `STATE.md` actualizado cerrando el aviso de hotfix pendiente.

## 4. Acciones preventivas

- [Acción concreta, responsable y fecha].

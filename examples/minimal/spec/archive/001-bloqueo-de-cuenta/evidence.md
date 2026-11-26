# EVIDENCE — [001-bloqueo-de-cuenta] Bloqueo de cuenta tras cinco intentos

## 1. Identidad del cambio

- Cambio: `001-bloqueo-de-cuenta`.
- Nivel declarado: 2.
- Specs afectadas: `auth`, `notificaciones`.
- Referencia de spec: `spec/specs/auth/spec.md` (AUTH-R03).
- Responsable: Ana (producto) + agente-backend.
- Fecha de cierre: 2026-11-26.

## 2. Candidato congelado

- Base: `main@2026-11-26`.
- Cabeza revisada: `001-bloqueo-de-cuenta@2026-11-26`.
- Hash del diff: `demo-001-bloqueo`.
- Referencia de spec: `spec/specs/auth/spec.md` sincronizada con 001.
- Invariante: si el candidato cambia, se repite la revisión.

## 3. Puertas deterministas

| Puerta | Comando | Resultado |
|---|---|---|
| Tipado | `npm run build` | OK |
| Tests dominio | `npm test -- auth/attempts` | 8 tests OK |
| Integración | `npm run test:int` | OK |
| Arquitectura | `npm run arch` | OK |
| Secretos | `gitleaks detect` | 0 hallazgos |

## 4. Matriz de aceptación

| Criterio | Verificación | Evidencia |
|---|---|---|
| AUTH-R03 | `npm test -- auth/attempts` | 8 tests OK, `reports/auth-attempts.txt` |
| AUTH-R03 | `npm run test:int` | outbox idempotente, `reports/auth-int.txt` |
| AUTH-NF02 | Medición p95 | 240 ms < 300 ms, `reports/p95.json` |
| AUTH-NF03 | Test de notificación | 3 reintentos sin duplicado |

## 5. Revisión independiente

- Revisor: equipo de seguridad (contexto limpio).
- Alcance: spec, delta, constitución, criterios y riesgos.
- Hallazgos:
  - H01 (MEDIUM, AUTH-R03): el contador no se reiniciaba al expirar el bloqueo.
    Disposición: `fixed`, test de regresión añadido.
- Resultado: aprobado.

## 6. Decisiones y supuestos

| ID | Supuesto o decisión | Riesgo | Evidencia | Disposición |
|---|---|---|---|---|
| D01 | Persistir el contador en PostgreSQL | Medio | Migración `auth_attempts` | Aceptada |
| D02 | Usar outbox para notificar | Bajo | Test de integración | Aceptada |

## 7. Riesgo observado

| Eje | Declarado | Observado | Justificación |
|---|---|---:|---|
| A. Alcance | 1 | 2 | Tocó auth y notificaciones |
| B. Reversibilidad | 1 | 1 | Sin migración destructiva |
| C. Incertidumbre | 0 | 0 | Sin dudas |
| D. Personas | 0 | 0 | Una persona |
| E. Exposición | 2 | 2 | Seguridad de cuentas |

- Nivel observado: 2. Nivel final: 2.
- Override aplicado: Sí (E=2).
- Reescalado: No adicional.

## 8. Unificación

- Deltas fusionados en: `spec/specs/auth/spec.md` y
  `spec/specs/notificaciones/spec.md`.
- `STATE.md` actualizado: 2026-11-26 (001-bloqueo-de-cuenta).
- Cambio archivado en: `spec/archive/001-bloqueo-de-cuenta/`.
- Versión / changelog: ejemplo mínimo, sin release.

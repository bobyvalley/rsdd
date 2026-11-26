# PROPOSAL — [001-bloqueo-de-cuenta] Bloqueo de cuenta tras cinco intentos fallidos

Autor: Ana (producto) | Fecha: 2026-11-26 | Estado: APPROVED

## 1. Por qué (problema u oportunidad)

Los intentos de acceso fallidos no tienen límite. Un atacante puede probar
contraseñas indefinidamente y un empleado puede sufrir acceso no autorizado. El
equipo de seguridad pide un bloqueo temporal tras varios fallos.

## 2. Qué cambia

- Se cuentan los intentos fallidos consecutivos por cuenta.
- Tras cinco fallos, la cuenta se bloquea 15 minutos.
- Se notifica a la persona y se registra el evento en auditoría.
- El contador se reinicia tras un acceso correcto o al expirar el bloqueo.

## 3. Clasificación de nivel (ejes A–E)

| Eje | Puntuación | Justificación |
|---|---:|---|
| A. Alcance | 1 | Un dominio: `auth` |
| B. Reversibilidad | 1 | Reversible con esfuerzo; no hay migración destructiva |
| C. Incertidumbre | 0 | Se sabe qué hacer |
| D. Personas | 0 | Una persona |
| E. Exposición | 2 | Seguridad de cuentas |
| **Total y nivel** | **4 → Nivel 2** | Override aplicado (E=2): Sí |

## 4. Impacto y riesgo

- Dominios afectados: `auth`, `notificaciones`.
- Contratos públicos afectados: `AuthPort` (nuevo comportamiento de error).
- Riesgo global: Medio.
- Reversibilidad: Parcial (se puede desactivar el bloqueo, pero el contador
  queda).

## 5. Criterios de aceptación (Given/When/Then) y RNF

- [AUTH-R03] Escenario: bloqueo por intentos
  - Given una cuenta con cuatro intentos fallidos consecutivos
  - When la persona introduce una contraseña incorrecta
  - Then la cuenta queda bloqueada 15 minutos
  - And se envía una notificación a la persona
  - And el evento queda en auditoría sin guardar la contraseña

- [AUTH-R03] Escenario: intento durante el bloqueo
  - Given una cuenta bloqueada
  - When la persona intenta autenticarse antes de que expire
  - Then el sistema rechaza el acceso e indica el tiempo restante

- [AUTH-R03] Escenario: fin del bloqueo
  - Given una cuenta cuyo bloqueo ha expirado
  - When la persona introduce credenciales correctas
  - Then el sistema permite el acceso y reinicia el contador

- RNF: p95 < 300 ms en validación de credenciales; notificación idempotente.

## 6. Fuera de alcance de este cambio

- Desbloqueo manual por un administrador.
- Bloqueo por IP o por dispositivo.
- Notificación por SMS; solo se usa el canal existente.

## 7. Preguntas abiertas

Ninguna. Resueltas con producto y seguridad el 2026-11-26.

## 8. Riesgo observado (al cerrar)

| Eje | Declarado | Observado | Justificación |
|---|---|---:|---|
| A. Alcance | 1 | 2 | El cambio tocó `auth` y `notificaciones` |
| B. Reversibilidad | 1 | 1 | Sin migración destructiva; contador persistido |
| C. Incertidumbre | 0 | 0 | Sin dudas abiertas |
| D. Personas | 0 | 0 | Una persona |
| E. Exposición | 2 | 2 | Seguridad de cuentas |

Nivel observado y final: 2. No hay reescalado adicional; el override por E=2 se
mantuvo.

## 9. Aprobación

Aprobado por: Ana (producto) | Fecha: 2026-11-26 | Nivel: 2

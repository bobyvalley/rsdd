# DELTA DE SPEC — Cambio 001-bloqueo-de-cuenta sobre dominio: auth

Spec viva base: `/spec/specs/auth/spec.md`

## ADDED (requisitos y RNF nuevos)

### [AUTH-R03] Bloqueo de cuenta tras cinco intentos fallidos

Descripción: tras cinco intentos fallidos consecutivos, la cuenta queda
bloqueada durante 15 minutos y se notifica a la persona.

- Escenario: bloqueo por intentos
  - Given una cuenta con cuatro intentos fallidos consecutivos
  - When la persona introduce una contraseña incorrecta
  - Then la cuenta queda bloqueada durante 15 minutos
  - And se envía una notificación a la persona
  - And el evento queda registrado en auditoría sin guardar la contraseña

- Escenario: intento durante el bloqueo
  - Given una cuenta bloqueada
  - When la persona intenta autenticarse antes de que termine el bloqueo
  - Then el sistema rechaza el acceso e indica el tiempo restante

- Escenario: fin del bloqueo
  - Given una cuenta cuyo bloqueo ha expirado
  - When la persona introduce credenciales correctas
  - Then el sistema permite el acceso y reinicia el contador de intentos

- RNF asociado: [AUTH-NF03] notificación idempotente; [AUTH-NF04] evento de
  auditoría por bloqueo y desbloqueo.

## MODIFIED

Ninguno.

## REMOVED

Ninguno.

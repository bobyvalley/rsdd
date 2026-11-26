# DESIGN — 001-bloqueo-de-cuenta Bloqueo tras cinco intentos fallidos

## 1. Enfoque técnico elegido

Añadir un caso de uso `RegisterFailedAttempt` en el dominio `auth` que:

1. incrementa el contador persistido por cuenta;
2. si llega a cinco, marca `locked_until = now + 15 min`;
3. emite un evento de dominio `AccountLocked`;
4. un adaptador de salida envía la notificación de forma idempotente.

La validación de credenciales consulta el bloqueo antes de comprobar la
contraseña.

## 2. Alternativas descartadas

- **Bloqueo en memoria**: no sobrevive reinicios ni se comparte entre réplicas.
- **Redis con TTL**: añade infraestructura nueva; se pospone.
- **Bloqueo por IP**: no resuelve el caso de cuentas concretas y complica la
  experiencia.

## 3. Puertos, adaptadores y contratos

- Puerto nuevo: `AuthAttemptRepository` con `increment`, `getActiveLock` y
  `reset`.
- Adaptador de salida: `PostgresAuthAttemptRepository`.
- Puerto existente: `NotificationPort` para el aviso de bloqueo.
- Contrato: `AuthPort.authenticate` devuelve un error `ACCOUNT_LOCKED` con
  `retry_after_seconds`.

## 4. Modelo de datos, migraciones e idempotencia

- Tabla `auth_attempts`: `account_id`, `failed_count`, `locked_until`,
  `updated_at`; clave única por `account_id`.
- Migración retrocompatible: crear tabla; no se modifica ninguna existente.
- Idempotencia de notificación: clave `account_id + locked_until` en la tabla
  outbox.

## 5. Seguridad, privacidad y observabilidad

- No se registra la contraseña ni el hash en logs.
- Evento de auditoría `auth.account_locked` con `account_id` y `correlation_id`.
- Métrica `auth_lockouts_total`.
- Mensaje de error genérico para credenciales; mensaje específico con tiempo
  restante solo si la cuenta está bloqueada.

## 6. Riesgos técnicos y plan de vuelta atrás (rollback)

- **Riesgo**: bloqueo excesivo por intentos legítimos.
  - Mitigación: umbral 5 y duración 15 min; configurables por entorno.
- **Riesgo**: notificación duplicada.
  - Mitigación: outbox con clave de idempotencia.
- **Rollback**: desactivar la comprobación de bloqueo con feature flag y revertir
  la migración (tabla nueva, sin datos críticos).
- ADR: `spec/decisions/0001-contador-de-intentos-en-base-de-datos.md`.

## 7. Impacto en la constitución

Ninguno. Se usan stack y patrones ya permitidos.

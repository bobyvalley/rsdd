# Contrato de Evento: `AccountLocked.v1`

Versión: `1.0.0` | Estado: `ACCEPTED` | Productor: `auth` | Consumidores: `notificaciones`, `auditoria`

## 1. Propósito

Notifica a otros servicios que una cuenta ha quedado bloqueada temporalmente por
superar el límite de intentos fallidos (`AUTH-R03`).

## 2. Esquema del evento

```json
{
  "event_type": "auth.account_locked.v1",
  "event_id": "uuid-v4",
  "occurred_at": "2026-11-27T06:00:00Z",
  "correlation_id": "uuid-v4",
  "account_id": "acc_01J...",
  "locked_until": "2026-11-27T06:15:00Z",
  "attempt_count": 5
}
```

## 3. Reglas e invariantes del contrato

- **Sin secretos ni PII sensible**: prohibido incluir contraseñas, tokens o
  datos personales innecesarios en el payload.
- **Idempotencia**: los consumidores deben deduplicar por `event_id` en caso de
  reintento de entrega.
- **Compatibilidad**: añadir campos opcionales es retrocompatible (`MINOR`);
  renombrar o eliminar campos exige `AccountLocked.v2` y periodo de convivencia.

# SPEC VIVA — Dominio: Autenticación

Owner del dominio: Ana (producto) + equipo backend
Última sincronización: 2026-11-26 (cambio 001-bloqueo-de-cuenta)

## 1. Propósito y fronteras

- **Qué resuelve**: identifica a empleados y responsables, gestiona la sesión y
  protege las cuentas frente a intentos de acceso fallidos.
- **Qué NO pertenece**: autorización por rol (dominio `permisos`), notificaciones
  (dominio `notificaciones`), gestión de turnos (dominio `turnos`).

## 2. Requisitos funcionales y escenarios

### [AUTH-R01] Inicio de sesión con credenciales válidas

Descripción: el sistema autentica a una cuenta con correo y contraseña y emite
una sesión válida.

- Escenario: credenciales correctas
  - Given una cuenta activa con correo y contraseña válidos
  - When la persona envía el formulario de acceso
  - Then el sistema crea una sesión y redirige al panel

- Escenario: credenciales incorrectas
  - Given una cuenta activa
  - When la persona introduce una contraseña incorrecta
  - Then el sistema rechaza el acceso con un mensaje genérico
  - And registra un intento fallido

### [AUTH-R02] Caducidad de sesión

Descripción: la sesión caduca tras un periodo de inactividad y requiere volver a
autenticarse.

- Escenario: sesión inactiva
  - Given una sesión iniciada
  - When pasan 30 minutos sin actividad
  - Then la siguiente petición requiere autenticación de nuevo

- Escenario: cierre de sesión manual
  - Given una sesión iniciada
  - When la persona pulsa "cerrar sesión"
  - Then el token se invalida y se redirige al acceso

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

## 3. Reglas de negocio e invariantes

- [INV-01] Una cuenta no puede tener más de un bloqueo activo.
- [INV-02] El contador de intentos se reinicia tras un acceso correcto.
- [INV-03] La contraseña nunca se almacena en logs ni en eventos de auditoría.
- [INV-04] La notificación de bloqueo es idempotente por cuenta y ventana de
  bloqueo.

## 4. Requisitos no funcionales (RNF) del dominio

- [AUTH-NF01] Rendimiento: p95 < 300 ms en validación de credenciales.
- [AUTH-NF02] Seguridad: mensajes de error genéricos que no revelan si el correo
  existe.
- [AUTH-NF03] Idempotencia: reintentos de notificación no duplican avisos.
- [AUTH-NF04] Observabilidad: evento de auditoría por bloqueo y desbloqueo.

## 5. Dependencias y contratos

- Consume: `NotificationPort` de `notificaciones` para avisar del bloqueo.
- Expone: `AuthPort` con `authenticate`, `logout` y `checkSession` en
  `/contracts/auth.md`.

## 6. Historial de cambios

| Cambio | Fecha | Resumen |
|---|---|---|
| 001-bloqueo-de-cuenta | 2026-11-26 | Añadido `AUTH-R03` (bloqueo tras cinco intentos) |

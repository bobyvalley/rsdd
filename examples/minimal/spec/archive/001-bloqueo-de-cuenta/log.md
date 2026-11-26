# LOG — 001-bloqueo-de-cuenta

Estado final del cambio: MERGED

## Decisiones menores y supuestos durante la ejecución

- 2026-11-26: el umbral de bloqueo se fija en 5 intentos y 15 minutos, con
  configuración por entorno.
- 2026-11-26: la notificación se envía mediante la tabla outbox existente para
  garantizar idempotencia sin añadir infraestructura.
- 2026-11-26: el mensaje durante el bloqueo incluye el tiempo restante, pero no
  revela si el correo existe cuando la cuenta no está bloqueada.

## Desviaciones respecto al plan original

- 2026-11-26: se añadieron T05 (auditoría/métrica) y T06 (contrato) no previstas
  en el borrador inicial. Motivo: la revisión de seguridad las consideró
  necesarias para cumplir `AUTH-NF04` y no romper consumidores de `AuthPort`.

## Avisos y deuda técnica (DONE_WITH_CONCERNS)

- 2026-11-26: falta una métrica de reintentos de la outbox; se añadirá en un
  cambio posterior de observabilidad.
- 2026-11-26: el desbloqueo manual queda fuera de alcance; si soporte lo
  necesita, será un cambio Nivel 2 nuevo.

## Bloqueos / motivo de abandono (si aplica)

- Ninguno.

## Evidencia de cierre

- Puertas Capa 1: `npm run lint`, `npm test`, `npm run test:int`, `npm run arch`
  y `gitleaks detect` en verde.
- Capa 2: escenarios de bloqueo, intento durante bloqueo y fin de bloqueo
  cubiertos por tests de dominio e integración.
- Capa 3: revisión independiente de seguridad y backend; sin cambios
  solicitados.
- Fusión y archivo: 2026-11-26, delta `ADDED AUTH-R03` fusionado en
  `spec/specs/auth/spec.md`; carpeta movida a
  `spec/archive/001-bloqueo-de-cuenta/`.

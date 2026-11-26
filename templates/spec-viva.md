<!-- R-SDD · Plantilla: spec.md · Nivel: todos · Verdad actual del dominio -->

# SPEC VIVA — Dominio: [Nombre del Dominio]

Owner del dominio: [Persona o equipo]
Última sincronización: [YYYY-MM-DD] (cambio [NNN-slug])

## 1. Propósito y fronteras

- Qué resuelve este dominio: [Responsabilidad única y clara].
- Qué NO pertenece a este dominio: [Fronteras explícitas].

## 2. Requisitos funcionales y escenarios

### [DOM-R01] [Título corto del requisito en presente]

Descripción: [Comportamiento exacto del sistema tal como ES hoy].

- Escenario: [nombre descriptivo del escenario principal]
  - Given [estado inicial verificable]
  - When [acción o evento disparador]
  - Then [resultado observable y verificable]
  - And [efecto secundario verificable, si aplica]

- Escenario: [caso límite o de error]
  - Given [...]
  - When [...]
  - Then [...]

### [DOM-R02] [Título corto del requisito]

Descripción: [Comportamiento exacto].

- Escenario: [nombre]
  - Given [...]
  - When [...]
  - Then [...]

## 3. Reglas de negocio e invariantes

- [INV-01] [Regla que nunca puede romperse, ej. un saldo no puede quedar
  negativo].
- [INV-02] [Regla de estado o transición].

## 4. Requisitos no funcionales (RNF) del dominio

- Rendimiento: [ej. p95 < 300 ms en validación de credenciales].
- Seguridad y privacidad: [ej. el evento de bloqueo queda en auditoría sin
  guardar la contraseña].
- Idempotencia y concurrencia: [ej. reintentos con misma clave no duplican
  notificaciones].
- Observabilidad: [métricas o eventos de auditoría obligatorios].

## 5. Dependencias y contratos

- Consume: `[contrato / puerto]` de `[dominio o servicio externo]`.
- Expone: `[contrato / API / evento]` en `/contracts/[archivo]`.

## 6. Historial de cambios

| Cambio | Fecha | Resumen |
|---|---|---|
| [NNN-slug] | [YYYY-MM-DD] | [Qué se añadió, modificó o eliminó] |

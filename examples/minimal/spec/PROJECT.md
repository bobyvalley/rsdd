# PROJECT — Turnos

Tipo de proyecto: App pequeña
Responsable de producto: Ana (producto)

## 1. Problema y usuarios

- Problema: los equipos de atención en tienda gestionan turnos por WhatsApp y
  pierden cambios con frecuencia.
- Usuarios:
  - **Responsable de tienda**: necesita cubrir turnos sin llamadas cruzadas.
  - **Empleado**: necesita ver y cambiar sus turnos desde el móvil.

## 2. Objetivos medibles

- [OUT-01] Reducir a menos de 5 minutos la publicación de un turno semanal.
- [OUT-02] Que el 90% de los cambios de turno se resuelvan sin intervención del
  responsable.
- [OUT-03] Que ningún turno quede sin cubrir sin aviso.

## 3. Fuera de alcance

- Nóminas y facturación.
- Integración con calendarios externos en la primera versión.
- Aplicación nativa; solo web responsive.

## 4. Restricciones

- Plazo: 6 semanas para la primera versión.
- Normativa: RGPD para datos de empleados.
- Presupuesto: un entorno pequeño en la nube.

## 5. Mapa de dominios

- `spec/specs/auth/spec.md`: identificación, sesión y bloqueo de cuentas.
- `spec/specs/turnos/spec.md`: creación, publicación y cambio de turnos.
- `spec/specs/notificaciones/spec.md`: avisos a empleados y responsables.

## 6. Riesgos iniciales

| Riesgo | Impacto | Mitigación |
|---|---|---|
| Notificaciones duplicadas | Molestia y pérdida de confianza | Idempotencia por clave |
| Bloqueos de cuenta mal configurados | Usuarios legítimos fuera | Umbral y duración revisados |
| Datos de empleados | Cumplimiento RGPD | Minimización y auditoría |

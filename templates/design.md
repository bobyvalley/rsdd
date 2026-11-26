<!-- R-SDD · Plantilla: design.md · Nivel: 2+ · Obligatoria antes de codificar -->

# DESIGN — [NNN-slug] [Título del cambio]

## 1. Enfoque técnico elegido

[Descripción concisa de la solución dentro de la arquitectura de
CONSTITUTION.md].

## 2. Alternativas descartadas

- [Alternativa A]: descartada por [motivo técnico o de coste].
- [Alternativa B]: descartada por [motivo].

## 3. Puertos, adaptadores y contratos

- Puertos nuevos/modificados: [Interfaz, firma y responsabilidad].
- Adaptadores afectados: [Entrada / Salida].
- Cambios en `/contracts`: [Ninguno | Versión y estrategia de compatibilidad].

## 4. Modelo de datos, migraciones e idempotencia

- Cambios de esquema: [Tablas, índices, restricciones].
- Estrategia de migración: [Expand-and-contract / retrocompatible / script].
- Idempotencia y concurrencia: [Claves de idempotencia, bloqueos, reintentos].

## 5. Seguridad, privacidad y observabilidad

- Validaciones, permisos y tratamiento de PII: [Detalle].
- Logs, métricas o alertas nuevas: [Detalle].

## 6. Riesgos técnicos y plan de vuelta atrás (rollback)

- Riesgo principal y mitigación: [Detalle].
- Plan de rollback paso a paso: [Cómo revertir código y datos sin pérdida].
- ADRs asociadas: [Ninguna | `/spec/decisions/NNNN-titulo.md`].

## 7. Impacto en la constitución

- [Ninguno | Regla afectada y ADR necesaria].

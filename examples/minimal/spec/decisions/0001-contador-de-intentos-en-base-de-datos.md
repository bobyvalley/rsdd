# ADR-0001: Contador de intentos en base de datos

Fecha: 2026-11-26

Estado: ACCEPTED

Decisores: Ana (producto), equipo backend

## 1. Contexto

El bloqueo de cuenta tras cinco intentos fallidos debe ser fiable entre reinicios
y entre instancias del servicio. Guardar el contador en memoria se pierde al
reiniciar y no se comparte entre réplicas.

## 2. Decisión

Persistir el contador de intentos fallidos y la marca de bloqueo en la tabla
`auth_attempts` de PostgreSQL, con una clave única por cuenta y ventana.

## 3. Alternativas consideradas

- **Memoria del proceso**: simple, pero se pierde al reiniciar y no funciona con
  varias réplicas. Descartada.
- **Redis con TTL**: rápida y compartida, pero añade una dependencia de
  infraestructura nueva. Descartada para la primera versión.
- **PostgreSQL**: ya está en el stack, es durable y suficiente para el volumen
  esperado. Elegida.

## 4. Consecuencias

- Positivas: durabilidad, comportamiento consistente entre réplicas, sin
  dependencias nuevas.
- Negativas: una escritura adicional por intento fallido.
- Impacto en CONSTITUTION.md: ninguno; PostgreSQL ya está permitido.

# CONSTITUTION — Turnos

Última actualización: 2026-11-26 | ADR vigente: ADR-0001

## 1. Arquitectura

### OBLIGATORIO (bloquea merge)

- Arquitectura hexagonal: dominio, puertos y adaptadores.
- El dominio no importa Express, PostgreSQL, clientes HTTP ni SDKs externos.
- La comunicación entre dominios ocurre solo por puertos o contratos.
- Las operaciones con efecto secundario crítico son idempotentes.

### RECOMENDADO

- Funciones puras para cálculos de negocio.
- Archivos por debajo de 300 líneas.

## 2. Stack

- TypeScript 5.x, Node.js 22, PostgreSQL 16, Vitest.
- Prohibido añadir dependencias sin aprobación humana y justificación en
  `design.md` o ADR.

## 3. Calidad y puertas deterministas (Capa 1)

### OBLIGATORIO

- Compilación y tipado estricto sin errores.
- Comandos en verde antes de revisión:
  - `npm run lint`
  - `npm test`
  - `npm run test:int`
  - `npm run arch`
  - `gitleaks detect`
- Cobertura mínima del dominio: 85%.

## 4. Seguridad, datos y observabilidad

### OBLIGATORIO

- Sin secretos, tokens ni contraseñas en código, specs o tests.
- Sin PII, contraseñas ni tokens en logs.
- Validación de entrada en el adaptador de entrada.
- Errores con `correlation_id`, sin trazas internas al usuario.

## 5. Autonomía de agentes

- Puede decidir: implementación interna, nombres privados, tests unitarios extra.
- Debe preguntar: producto no especificado, contradicciones, contratos/datos,
  dependencias nuevas, acciones irreversibles.
- Tiene prohibido: modificar specs o tests de aceptación, desplegar sin
  aprobación, introducir secretos.

## 6. Definición de Done

- [ ] Escenarios verificados.
- [ ] Capa 1 en verde.
- [ ] Revisión independiente.
- [ ] Spec actualizada y cambio archivado.
- [ ] `STATE.md` actualizado.

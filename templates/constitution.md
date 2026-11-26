<!-- R-SDD · Plantilla: CONSTITUTION.md · Nivel: todos · Máximo 1–2 páginas -->

# CONSTITUTION — [Nombre del Proyecto]

Última actualización: [YYYY-MM-DD] | ADR vigente: [ADR-0001]

## 1. Arquitectura

### OBLIGATORIO (bloquea merge)

- Estilo arquitectónico: [p. ej. Hexagonal / Onion / Modular Monolith].
- El núcleo de dominio NO puede importar frameworks web, ORMs, clientes HTTP ni
  SDKs externos.
- Toda comunicación entre dominios ocurre únicamente a través de puertos o
  contratos definidos en `/contracts`.
- Toda operación con efecto secundario crítico (pagos, envíos, cambios de estado)
  debe ser idempotente.

### RECOMENDADO (guía de preferencia)

- Preferir composición frente a herencia y funciones puras en cálculos de negocio.
- Mantener archivos por debajo de [300] líneas y funciones con una única
  responsabilidad.

## 2. Stack tecnológico

- Permitido: [Lenguaje + versión], [Framework], [Base de datos], [Testing].
- Prohibido: [Librerías o patrones vetados].
- Regla de dependencias nuevas: cualquier librería externa nueva requiere
  aprobación humana y justificación en `design.md` o ADR.

## 3. Calidad y puertas deterministas (Capa 1)

### OBLIGATORIO

- Compilación y tipado estricto sin errores ni advertencias silenciadas.
- Comandos obligatorios en verde antes de cualquier revisión:
  - Lint y formato: `[comando, ej. npm run lint]`
  - Tests de dominio y unidad: `[comando, ej. npm test]`
  - Tests de integración: `[comando, ej. npm run test:int]`
  - Reglas de arquitectura: `[comando, ej. dep-cruiser / archunit]`
  - Escaneo de secretos: `[comando, ej. gitleaks]`
- Cobertura mínima obligatoria en capa de dominio: [85%].

## 4. Seguridad, datos y observabilidad

### OBLIGATORIO

- Prohibido almacenar secretos, tokens o contraseñas en código, specs o tests.
- Prohibido registrar datos personales (PII), contraseñas o tokens en logs.
- Toda entrada externa se valida en el borde (adaptador de entrada) antes de
  llegar al dominio.
- Los errores relevantes se registran con `correlation_id` y sin filtrar trazas
  internas al usuario final.

## 5. Estado actual vs. objetivo (solo brownfield)

- Cómo es hoy: [Descripción breve del stack/patrón heredado].
- Regla de transición: las reglas OBLIGATORIAS aplican a todo archivo nuevo o
  modificado.

## 6. Autonomía de agentes

- Puede decidir solo: implementación interna dentro de la arquitectura, nombres
  privados y tests unitarios extra.
- Debe preguntar: huecos de producto, contradicciones, cambios en contratos o
  datos, dependencias nuevas, acciones irreversibles.
- Tiene prohibido: modificar specs o tests de aceptación para pasar una prueba,
  desplegar sin aprobación, introducir secretos.

## 7. Definición de Done global

- [ ] Criterios Given/When/Then verificados.
- [ ] Puertas de Capa 1 en verde.
- [ ] Revisión independiente completada.
- [ ] `evidence.md` completo en Nivel 2+ (candidato, matriz, hallazgos y riesgo observado).
- [ ] Spec viva actualizada y cambio archivado.
- [ ] `STATE.md` actualizado con la sincronización de specs.

# DESIGN — [001-evidencia-ejecutable] Evidencia ejecutable y riesgo observado

## 1. Enfoque técnico elegido

Añadir un contrato documental de evidencia, no una herramienta. El cambio define
qué debe demostrar un cierre y cómo se declara, pero deja libre el mecanismo
(tests, scripts, CI, revisión humana). La evidencia se escribe en Markdown y usa
referencias inmutables cuando existan (commit, hash, informe, captura, salida de
comando).

## 2. Alternativas descartadas

- **Ampliar solo `log.md`:** mezcla narrativa con prueba y hace difícil validar
  estructura. Descartada.
- **Exigir hashes criptográficos siempre:** demasiado coste para proyectos
  pequeños y para comprobaciones manuales. Se aceptan referencias inmutables o
  reproducibles.
- **Un formato JSON propietario:** rompe la promesa de Markdown puro. Descartada.
- **Validar semántica de evidencia en `rsdd_check.py`:** el validador solo
  comprueba estructura; la semántica la revisa el humano o el revisor.

## 3. Puertos, adaptadores y contratos

- No hay puertos de software; el “contrato” es el formato de `evidence.md`.
- Secciones obligatorias:
  1. Identidad del cambio.
  2. Candidato congelado.
  3. Puertas deterministas.
  4. Matriz de aceptación.
  5. Revisión independiente.
  6. Decisiones y supuestos.
  7. Riesgo observado.
  8. Unificación.
- `evidence.md` se guarda dentro del cambio y se archiva con él.

## 4. Modelo de datos, migraciones e idempotencia

- No hay datos persistidos; los “datos” son los artefactos del cambio.
- Migración: los cambios Nivel 2 abiertos deben crear `evidence.md` antes de
  cerrar. Los cambios archivados de v0.1 no se reescriben.
- Idempotencia: regenerar la evidencia no cambia el candidato; si cambia el
  commit o el diff, se invalida la revisión anterior.

## 5. Seguridad, privacidad y observabilidad

- La evidencia no contiene secretos, credenciales ni PII.
- Las salidas de seguridad se referencian, no se copian completas.
- La evidencia debe permitir reconstruir qué se revisó y con qué resultado.

## 6. Riesgos técnicos y plan de vuelta atrás (rollback)

- Riesgo: ceremonia excesiva en Nivel 2. Mitigación: plantilla de una página y
  secciones vacías permitidas hasta el cierre.
- Riesgo: doble fuente de verdad con `log.md`. Mitigación: `log.md` narra;
  `evidence.md` demuestra; las referencias cruzadas son obligatorias.
- Rollback: revertir `0.2.0`, restaurar plantillas v0.1 y archivar el cambio con
  motivo. No hay migración de datos.

## 7. Impacto en la constitución

- Se añade a la Definición de Done que Nivel 2+ requiere evidencia y que las
  specs vivas y `STATE.md` deben declarar sincronización.
- No contradice la constitución v0.1; la extiende.

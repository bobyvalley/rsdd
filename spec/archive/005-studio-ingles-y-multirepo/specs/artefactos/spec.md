# DELTA DE SPEC — Cambio 005-studio-ingles-y-multirepo sobre Dominio: Artefactos

Spec viva base: `/spec/specs/artefactos/spec.md`

## MODIFIED (versión completa del requisito modificado)

### [ART-R06] Archivo y abandono

Motivo del cambio: explicitar que herramientas locales o interfaces visuales
también deben preservar `spec/archive/` en solo lectura.

Descripción: los cambios cerrados (`MERGED`) o cancelados (`ABANDONED`) se
mueven a `spec/archive/`. Nunca se dejan cambios zombis en `changes/`.

- Escenario: cierre exitoso
  - Given un cambio con deltas fusionados y verificación completa
  - When se cierra
  - Then la carpeta se mueve a `spec/archive/<id>/` y queda en solo lectura

- Escenario: abandono
  - Given un cambio cancelado
  - When se archiva
  - Then `log.md` registra el motivo y el estado es `ABANDONED`

- Escenario: intento de edición en archivo desde herramienta o UI
  - Given una herramienta local o interfaz visual operando sobre `/spec`
  - When intenta escribir o sobrescribir un archivo dentro de `spec/archive/`
  - Then la operación se rechaza y `spec/archive/` permanece en solo lectura

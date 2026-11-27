# Pack R-SDD Studio (opcional)

Interfaz visual local (*local-first*) sobre `/spec` con **cero dependencias
externas**: servidor en biblioteca estándar de Python 3 + HTML/CSS/JS vanilla.

- **Dependencia**: `R-SDD Core` (`>= 0.5.0`) y los módulos Python de
  `scripts/rsdd_check.py` y `packs/toolkit/cli/rsdd.py`.
- **Sin base de datos propia**: lee y escribe directamente los `.md` de `/spec`.
- **Degradación limpia**: si retiras `packs/studio/`, tu repositorio sigue
  siendo 100% usable con Markdown, Git o CLI.

## Arranque

```bash
python packs/studio/server.py --spec-dir spec
```

Abre en tu navegador: `http://127.0.0.1:8765`.

## Funcionalidades

1. **Panel**: estado de `STATE.md`, contadores y ejecución de `rsdd_check.py`.
2. **Asistente de cambio**: clasificación interactiva A–E (con alerta de
   override `B=2`/`E=2`), escenarios `Given/When/Then`, creación de
   `spec/changes/NNN-slug/` y prompt copiable para agentes.
3. **Explorador y Editor**: árbol de `/spec` con edición Markdown y bloqueo de
   solo lectura en `spec/archive/`.
4. **Cierre (`close-check`)**: comprobación previa al Paso 9.

## Seguridad

- Escucha por defecto únicamente en `127.0.0.1`.
- Bloquea con HTTP `403` cualquier ruta fuera de `spec_dir` (*path traversal*).
- Bloquea con HTTP `403` cualquier escritura sobre `spec/archive/` (`ART-R06`).

## Tests

```bash
python -m unittest discover -s packs/studio -p "test_*.py" -v
```

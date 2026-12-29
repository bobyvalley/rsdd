<!-- R-SDD · design.md · Nivel: 2 · 025-listas-multilinea-proposal -->

# DESIGN — 025-listas-multilinea-proposal (v1.14.1)

## 1. Diagnóstico en `packs/toolkit/cli/rsdd_engine.py`

Actualmente `_extract_path_list(text: str, label_prefix: str) -> list[str]` (líneas
193–243 de `packs/toolkit/cli/rsdd_engine.py`) solo lee:

1. El resto de la misma línea de la etiqueta (`m.group("rest")`).
2. Sub-viñetas sangradas que comiencen por `- ` (`sub_m`).

Cualquier línea posterior sangrada sin guion (como ``  `src/b/**`,``) supera la
comprobación `if indent <= base_indent: break` y **se ignora silenciosamente**
hasta terminar el bucle. Eso hace perder rutas en `Rutas permitidas`, deja
contratos sin proteger en `Contratos de solo lectura` y trunca
`Comandos permitidos`.

## 2. Diseño exacto de `_extract_path_list` y helpers

Se parte íntegramente de la solución de referencia validada, con **una sola
corrección puntual explicada**:

- **Corrección de ancho de sangría con tabuladores (`_indent_width`)**: la
  solución de referencia compara sangrías con `len(...)`. Eso funciona cuando la
  etiqueta está en columna 0 (`len("\t") == 1 > 0`), pero falla si una
  sub-viñeta lleva 2 espacios (`len("  ") == 2`) y su continuación lleva un
  tabulador (`len("\t") == 1 <= 2`), o al revés (etiqueta con `\t` y
  continuación con 2 espacios). Usar `len(prefix.expandtabs(4))` mediante
  `_indent_width(prefix)` mantiene resultados idénticos para espacios puros y
  corrige la equivalencia de tabuladores sin alterar el algoritmo.

### Código objetivo en `packs/toolkit/cli/rsdd_engine.py`

Sustituir `_extract_path_list` (líneas 193–243) y añadir justo debajo los tres
helpers privados (`_indent_width`, `_is_unrestricted`,
`_is_continuation_path_line`):

```python
def _extract_path_list(text: str, label_prefix: str) -> list[str]:
    m = re.search(
        rf"^(?P<indent>[ \t]*)-\s*{re.escape(label_prefix)}[^:]*:(?P<rest>.*)$",
        text,
        re.IGNORECASE | re.MULTILINE,
    )
    if not m:
        return []

    def _parse_tokens(raw: str) -> list[str]:
        s = raw.strip()
        if not s or _is_unrestricted(s):
            return []
        backticked = [item.strip() for item in BACKTICK_CMD_RE.findall(s) if item.strip()]
        items = backticked if backticked else [p.strip(" []().;") for p in s.split(",")]
        out: list[str] = []
        for item in items:
            norm = item.strip()
            if not norm or norm.lower() in ("ninguno", "ninguna", "n/a") or "|" in norm:
                continue
            out.append(norm)
        return out

    raw_rest = m.group("rest")
    unrestricted = _is_unrestricted(raw_rest)
    cleaned: list[str] = _parse_tokens(raw_rest)
    base_indent = _indent_width(m.group("indent"))
    continuation_indent = base_indent
    continuation_allowed = True
    after_lines = text[m.end() :].splitlines()
    if after_lines and after_lines[0] == "":
        after_lines = after_lines[1:]

    for line in after_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            break
        sub_m = re.match(r"^(?P<subindent>[ \t]*)-\s+(?P<val>.+)$", line)
        if sub_m:
            sub_indent = _indent_width(sub_m.group("subindent"))
            if sub_indent <= base_indent:
                break
            continuation_indent = sub_indent
            continuation_allowed = True
            cleaned.extend(_parse_tokens(sub_m.group("val")))
            continue
        leading_ws = line[: len(line) - len(line.lstrip(" \t"))]
        indent = _indent_width(leading_ws)
        if indent <= base_indent:
            break
        if (
            continuation_allowed
            and not unrestricted
            and _is_continuation_path_line(stripped)
            and indent > continuation_indent
        ):
            cleaned.extend(_parse_tokens(stripped))
            continue
        continuation_allowed = False

    deduped: list[str] = []
    for item in cleaned:
        if item not in deduped:
            deduped.append(item)
    return deduped


def _indent_width(prefix: str) -> int:
    return len(prefix.expandtabs(4))


def _is_unrestricted(raw: str) -> bool:
    lowered = raw.strip().lower()
    return any(
        tok in lowered
        for tok in ("ninguna restricción", "lista de rutas", "sin restricción", "lista de comandos")
    ) or lowered in ("ninguno", "ninguna", "ninguno.", "ninguna.", "n/a", "-")


def _is_continuation_path_line(line: str) -> bool:
    if not line or line[0] in "-*+":
        return False
    if not BACKTICK_CMD_RE.search(line):
        return False
    remainder = BACKTICK_CMD_RE.sub("", line)
    remainder = re.sub(r"\b(?:y|and)\b", "", remainder, flags=re.IGNORECASE)
    remainder = remainder.replace(",", " ").replace(".", " ").strip()
    return not remainder
```

### Invariantes de comportamiento verificados

- `_parse_tokens()` reutiliza `_is_unrestricted(s)` sin cambiar su semántica.
- Continuaciones sin comillas invertidas (`BACKTICK_CMD_RE.search(line)` falso)
  no se leen y desactivan `continuation_allowed` (comportamiento intencionado).
- Una línea de prosa intermedia desactiva `continuation_allowed` para
  continuaciones posteriores, pero una sub-viñeta (`- \`...\``) más sangrada que
  `base_indent` reactiva `continuation_allowed = True` y actualiza
  `continuation_indent`.
- Ningún cambio en `schema_version` (`1.2`) ni en las firmas públicas de
  `export_change_manifest()` o `check_diff_scope()`.

## 3. Plan de pruebas TDD (`packs/toolkit/cli/test_rsdd_engine.py`)

Escribir **todos** los tests nuevos en `packs/toolkit/cli/test_rsdd_engine.py`
**antes** de modificar `packs/toolkit/cli/rsdd_engine.py`, ejecutar
`python -m unittest discover -s packs/toolkit/cli -p "test_*.py"` y confirmar y
registrar el fallo inicial (TDD). No modificar ni debilitar ningún test
existente.

### A. 13 tests unitarios de `_extract_path_list` (un método de test por caso)

Usar `"- Rutas permitidas (opcional):"` como etiqueta salvo el caso 13:

| # | Caso y entrada resumida | Resultado esperado | Antes del fix |
|---:|---|---|---|
| 1 | `` `a/**`, `` / ``   `b/**`, `` / ``   `c/**`. `` | `["a/**", "b/**", "c/**"]` | **FALLA** |
| 2 | `` `a/**` `` / ``   y `b/**`. `` (y variante `and`) | `["a/**", "b/**"]` | **FALLA** |
| 3 | Etiqueta vacía / ``   `a/**`, `` / ``   `b/**`. `` | `["a/**", "b/**"]` | **FALLA** |
| 4 | Etiqueta vacía / ``   - `a/**`, `` / ``     `b/**` `` / ``   - `c/**` `` | `["a/**", "b/**", "c/**"]` | **FALLA** |
| 5 | `` `a/**`, `` / ``   usar `x.py` como referencia `` / ``   `b/**` `` | `["a/**"]` | Pasa (guarda) |
| 6 | `` `a/**`, `` / ``   nota sobre esto `` / ``   - `b/**` `` | `["a/**", "b/**"]` | Pasa (guarda) |
| 7 | `Ninguna restricción` / ``   `b/**` `` | `[]` | Pasa (guarda) |
| 8 | `` `a/**`, `` / `` `b/**` `` (sin sangría) | `["a/**"]` | Pasa (guarda) |
| 9 | `` `a/**`, `` / línea vacía / ``   `b/**` `` | `["a/**"]` | Pasa (guarda) |
| 10 | Etiqueta vacía / ``   - `a/**` `` / ``   `b/**` `` (igual sangría que sub-bullet) | `["a/**"]` | Pasa (guarda) |
| 11 | Ruta repetida entre línea principal y continuación (ej. `` `a/**`, `` / ``   `a/**`, `b/**` ``) | `["a/**", "b/**"]` (sin duplicados) | **FALLA** (pierde `b/**`; también probar duplicado con sub-bullet) |
| 12 | Sangría con tabulador (`\t`) en etiqueta en col 0 y también en continuación `\t` bajo sub-bullet con 2 espacios | Igual que espacios (`["a/**", "b/**"]`) | **FALLA** |
| 13 | Caso 1 con `"Contratos de solo lectura"` y con `"Comandos permitidos"` | Todos los valores en ambos campos | **FALLA** |

> Nota sobre el caso 11: probar deduplicación tanto con continuación multilínea
> (`` `a/**`,\n  `a/**`, `b/**` `` → `["a/**", "b/**"]`) como con sub-viñetas
> repetidas para garantizar que no haya duplicados en ningún formato.

### B. Tests extremo a extremo (E2E)

1. **`test_export_change_manifest_reads_multiline_scope_and_commands`**:
   - Construir un cambio temporal con `proposal.md` usando el formato del caso 1
     para los 3 campos:
     - `Rutas permitidas (opcional):` `` `src/a/**`, `` / ``   `src/b/**`, `` / ``   `tests/**`. ``
     - `Contratos de solo lectura (opcional):` `` `contracts/a.md`, `` / ``   `contracts/b.md`. ``
     - `Comandos permitidos (opcional):` `` `python`, `` / ``   `git`. ``
   - Verificar que `export_change_manifest()` devuelve exactamente las 3 rutas
     en `scope.allowed_paths`, los 2 contratos en `scope.read_only_contracts` y
     los 2 comandos en `permissions.allowed_commands`.
   - **Debe fallar antes del fix**.

2. **`test_check_diff_scope_enforces_multiline_allowed_paths_and_readonly_contracts`**:
   - Sobre el mismo `proposal.md` multilínea:
     - `files=["src/b/mod.py"]` → `compliant == True`.
     - `files=["src/c/mod.py"]` → `compliant == False` con código `OUT-OF-SCOPE`.
     - `files=["contracts/b.md"]` → `compliant == False` con código `CONTRACT-READONLY` (cierra explícitamente el riesgo de que un contrato en la 2.ª línea quede sin proteger).
   - **Debe fallar antes del fix** (fallan tanto `src/b/mod.py` como `contracts/b.md`).

## 4. Documentación y decisión sobre plantillas

- **`contracts/change-manifest.v1.md`**: ampliar la nota `> Retrocompatibilidad:`
  bajo Esquema A para documentar los 3 formatos admitidos en `Rutas permitidas`,
  `Contratos de solo lectura` y `Comandos permitidos`:
  1. Lista en una línea.
  2. Sub-viñetas multilínea (`  - \`ruta\``).
  3. Líneas de continuación sangradas (espacios o tabuladores) compuestas
     exclusivamente por tokens entre comillas invertidas y separadores `,`, `.`,
     `y` o `and`.
  - Documentar explícitamente que las continuaciones **sin comillas invertidas**
    no se leen de forma intencionada (para no interpretar notas en prosa como
    rutas o comandos).
  - Mantener `schema_version: "1.2"` y `Versión: 1.4.0` (no cambia el esquema).
- **`docs/05-verificacion.md`** (junto a `rsdd review check-scope`) y
  **`docs/06-agentes.md`** (en `## 5. Mínimo privilegio y sandbox`): añadir una
  nota breve sobre el soporte multilínea con comillas invertidas y su limitación
  intencionada.
- **`templates/proposal.md`**: se mantiene **sin cambios** (`D02`), evitando
  ruido en la plantilla canónica e impactos innecesarios en inicializadores y
  tests de plantilla.

## 5. Release `v1.14.1` y cierre

- Actualizar `VERSION` → `1.14.1`.
- Actualizar `pyproject.toml` → `version = "1.14.1"`.
- Actualizar `CHANGELOG.md` → añadir sección `## [1.14.1] — YYYY-MM-DD` bajo
  `## [Unreleased]` documentando `[VER-R15]` en `### Corregido`.
- Confirmar con `git grep "1\.14\.0"` que no quedan referencias vigentes a
  `1.14.0` fuera de `CHANGELOG.md` y `spec/archive/`.
- **Capa 3 (revisión independiente, `INV-05`)**: tras congelar el candidato y
  generar `rsdd review pack 025-listas-multilinea-proposal`, delegar la revisión
  en un **subagente independiente de solo lectura con contexto limpio** (o
  detenerse y solicitar revisión humana si no se dispone de subagentes). Quien
  implementa **nunca** firma la revisión.
- **Paso 9**: rellenar `evidence.md` (con identidades distintas en `Responsable`
  y `Revisor`), actualizar `log.md`, ejecutar `rsdd change close-check` y
  archivar con `rsdd change archive 025-listas-multilinea-proposal` (sin tocar
  ningún otro cambio existente en `spec/archive/`).
- **Nota sobre `review check-scope` sin commit previo**: como el cambio se
  ejecuta sin hacer commits intermedios, los archivos de planificación recién
  creados (`proposal.md`, `design.md`, `specs/verificacion/spec.md`) aparecen
  como *untracked* en `git status`. En `T05`, validar el alcance de
  implementación invocando `rsdd review check-scope 025-listas-multilinea-proposal`
  con `--files` listando los ficheros de implementación/docs/versión modificados
  (o tras commitear la planificación si el humano así lo indica).
- **No hacer `commit`, `push`, `tag` ni publicar en PyPI**.

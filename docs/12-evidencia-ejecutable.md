# 12 — Evidencia ejecutable

## 1. Qué problema resuelve

Una spec puede estar bien escrita y aun así cerrarse con:

- tests que pasaron sobre un candidato distinto del revisado;
- criterios que nadie comprobó;
- un revisor que aprobó “porque parece bien”;
- un riesgo que apareció durante el diff y nadie reescaló;
- una spec viva que ya no coincide con el código.

R-SDD v0.2 añade un **expediente de evidencia** para que el cierre demuestre qué
se revisó, contra qué y con qué resultado. No sustituye los tests ni la revisión:
los hace verificables.

## 2. Cuándo se exige

| Nivel | Evidencia |
|---|---|
| 0 | No se exige. Commit claro y spec actualizada si cambia comportamiento. |
| 1 | Recomendada. Puede bastar `log.md` con la matriz mínima. |
| 2+ | Obligatoria: `spec/changes/<id>/evidence.md`. |
| Hotfix | Se completa durante la reconciliación de 24–48 h. |

## 3. Estructura obligatoria

`evidence.md` contiene ocho secciones:

1. **Identidad del cambio:** ID, nivel, specs afectadas, referencia de spec.
2. **Candidato congelado:** base, cabeza, hash o referencia del diff.
3. **Puertas deterministas:** comandos y resultado.
4. **Matriz de aceptación:** criterio → verificación → evidencia.
5. **Revisión independiente:** revisor, alcance, hallazgos y resultado.
6. **Decisiones y supuestos:** supuestos del agente con riesgo y evidencia.
7. **Riesgo observado:** A–E declarado vs. observado y reescalado.
8. **Unificación:** deltas fusionados, archivo, `STATE.md` y versión.

## 4. Candidato congelado

La revisión se hace sobre un candidato inmutable o reproducible. Si el commit o el
diff cambia después de la revisión, la evidencia deja de ser válida y se repite la
Capa 3. No hace falta firmar criptográficamente todos los proyectos: un commit,
un hash o una referencia reproducible son suficientes.

En Git, para evitar modificar el propio hash del commit al escribir `evidence.md`:

1. Congela el commit candidato con código, deltas y tests.
2. Ejecuta la revisión independiente sobre ese SHA.
3. Registra ese SHA en `evidence.md` dentro del commit final de cierre y archivo
   (que solo actualiza `evidence.md`, `STATE.md` y mueve el cambio a `archive/`).

## 5. Matriz de aceptación

Cada criterio o escenario tiene al menos una fila:

```markdown
| Criterio | Verificación | Evidencia |
|---|---|---|
| AUTH-R03 | `npm test -- auth` | 12 tests OK, informe `reports/auth.txt` |
| AUTH-NF02 | Medición p95 | 240 ms < 300 ms, `reports/p95.json` |
```

Reglas:

- **Regla de falsabilidad**: un criterio de aceptación que no puede fallar no se
  admite; todo criterio debe describir una condición observable bajo la cual
  fallaría.
- Ningún criterio sin verificación y evidencia.
- Si no es automatizable, se documenta el procedimiento y la evidencia.
- Un RNF crítico necesita medición o comprobación explícita.
- En `## 3. Puertas deterministas`, cada fila debe declarar comando ejecutable
  y resultado real sin fallo (código de salida `0`).

## 6. Hallazgos de revisión

Cada hallazgo tiene ID, severidad, criterio, evidencia y disposición:

- `fixed`: corregido y verificado.
- `accepted`: riesgo aceptado con aprobación humana.
- `rejected`: sin evidencia suficiente para bloquear.

Un hallazgo sin evidencia no bloquea. Dos hallazgos duplicados se agrupan. El
revisor no implementa ni aprueba su propio trabajo: `Responsable` y `Revisor`
deben ser identidades distintas (`INV-05`, comprobado por `rsdd_check.py`,
`evidence build` y `rsdd conformance`).

## 7. Riesgo observado

El riesgo se clasifica antes de ejecutar y se vuelve a evaluar con el diff final.
Si aparece B=2, E=2 o un nivel superior al declarado, se detiene el cierre, se
actualiza la clasificación y se pide aprobación humana. El nivel nunca baja.

## 8. Frescura de specs

Cada spec viva declara:

```text
Última sincronización: YYYY-MM-DD (cambio NNN-slug)
```

`STATE.md` declara la última sincronización global. El Paso 9 no termina hasta
fusionar deltas, archivar el cambio y actualizar ambas referencias. El validador
comprueba la estructura; la revisión comprueba que el contenido coincide.

## 9. Ejemplo de cierre

1. Ejecutar Capa 1 y anotar comandos y resultados.
2. Completar la matriz de aceptación.
3. Congelar el candidato y pedir revisión independiente.
4. Registrar hallazgos y disposiciones.
5. Revisar el riesgo observado; reescalar si procede.
6. Fusionar deltas, archivar y actualizar `STATE.md`.

## 10. Antipatrones

- Copiar “tests OK” sin comando, informe o referencia.
- Rellenar la matriz después de la revisión, no durante.
- Aceptar un riesgo sin aprobación humana.
- Revisar un worktree que sigue cambiando.
- Cerrar la evidencia sin fusionar los deltas.
- Convertir la evidencia en una novela: una página típica basta.

## 11. Regla de oro

**Si no puedes señalar la prueba, no está verificado; si no puedes congelar el
candidato, no está revisado.**

> Automatización opcional (`v0.6.0`): `packs/toolkit/cli/rsdd.py` permite
> generar `evidence.md` desde resultados JSON reales (`evidence build`),
> fusionar/archivar el Paso 9 (`change archive`) y certificar conformidad
> (`conformance`).

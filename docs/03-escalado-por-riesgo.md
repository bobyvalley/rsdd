# 03 — Escalado por riesgo

## 1. La pregunta correcta

Antes de escribir código o documentación, no preguntes "¿qué ceremonia
tocamos?". Pregunta:

> **¿Qué puede salir mal si esto está mal, y cuánto cuesta revertirlo?**

La respuesta se traduce en cinco ejes, una puntuación y un nivel.

## 2. Los cinco ejes (A–E)

Puntúa cada eje con **0, 1 o 2**.

| Eje | 0 puntos | 1 punto | 2 puntos |
|---|---|---|---|
| **A. Alcance** | Un archivo | Un dominio | Varios dominios |
| **B. Reversibilidad** | Trivial | Con esfuerzo | Irreversible: datos, contratos públicos, dinero |
| **C. Incertidumbre** | Se sabe qué hacer | Dudas de cómo | Dudas de qué o para quién |
| **D. Personas** | Una persona o agente | Un equipo | Varios equipos o externos |
| **E. Exposición** | Interno | Usuarios finales | Seguridad, normativa, pagos, datos personales |

### Cómo puntuar sin autoengañarte

- **A**: cuenta archivos y dominios afectados, no líneas de código. Un cambio en
  un archivo de configuración compartido puede ser A=2.
- **B**: pregúntate si puedes volver atrás sin pérdida. Si hay migración de
  datos, contrato público o dinero, B=2.
- **C**: distingue "sé cómo hacerlo" (0) de "sé qué hacer pero no cómo" (1) de
  "no sé exactamente qué ni para quién" (2).
- **D**: cuenta personas y equipos que deben coordinarse, no asistentes a una
  reunión.
- **E**: si toca seguridad, normativa, pagos o datos personales, E=2.

## 3. De puntos a nivel

| Nivel | Puntos | Nombre | Qué activa |
|---|---:|---|---|
| **Nivel 0** | 0–2 | Directo | Nada nuevo. Commit claro. Si altera comportamiento, actualiza la spec viva en el mismo PR. |
| **Nivel 1** | 3–4 | Cambio ligero | `proposal.md` corto + `tasks.md` + criterios Given/When/Then + `log.md` si hay incidencias. |
| **Nivel 2** | 5–7 | Cambio completo | Lo anterior + deltas en `/spec/specs` + `design.md` + ADR si hay decisión relevante. |
| **Nivel 3** | 8–10 | Producto / proyecto | Lo anterior + brief/PRD + arquitectura + `ROADMAP.md`. Cada fase se trocea en cambios Nivel 1–2. |

## 4. Regla de override

> Si **B = 2** o **E = 2**, el cambio es como mínimo **Nivel 2**, sume lo que
> sume el resto de ejes.

Motivo: los riesgos irreversibles y los de seguridad/exposición no se compensan
con que el alcance sea pequeño.

Ejemplos:

- Cambiar una línea en una migración de base de datos: A=0, B=2, C=0, D=0, E=0.
  Suma 2, pero **override → Nivel 2**.
- Añadir un campo a una API pública: A=1, B=2, C=0, D=1, E=1. Suma 5 → Nivel 2.
- Corregir un typo en un log interno: A=0, B=0, C=0, D=0, E=0. Nivel 0.

## 5. Regla de reescalado en caliente

Si un cambio arranca en Nivel 0 o 1 y, al aclarar o implementar, aparece un
riesgo no previsto:

1. **Detén la implementación.**
2. Actualiza la clasificación en `proposal.md` y explica el motivo en `log.md`.
3. Si pasa a Nivel 2+, redacta `design.md` y los deltas, y solicita aprobación
   humana antes de continuar.
4. Si hay código ya escrito, no lo descartes automáticamente: evalúalo como
   parte del nuevo diseño.

Riesgos que obligan a reescalar:

- Contrato público afectado.
- Migración de datos.
- Seguridad, pagos, datos personales o normativa.
- Afectación a varios dominios o equipos.
- Dependencia externa nueva.
- Descubrimiento de que el producto no está claro.

## 5.1. Riesgo observado al cerrar

La clasificación inicial no es una promesa. Antes de cerrar, compara el riesgo
declarado con el diff final (ejes A–E o al menos B y E). Si aparece un riesgo
mayor, o B=2/E=2, se detiene el cierre, se actualiza la clasificación y se pide
aprobación. El nivel nunca baja. La comparación se registra en `evidence.md`
(Nivel 2+) o en `log.md` (Nivel 1).

## 6. Ejemplos resueltos

### Ejemplo 1: typo en un mensaje de error

| Eje | Puntos | Justificación |
|---|---:|---|
| A | 0 | Un archivo |
| B | 0 | Trivial |
| C | 0 | Se sabe qué hacer |
| D | 0 | Una persona |
| E | 0 | Interno |
| **Total** | **0** | **Nivel 0** |

Acción: commit directo. Si el mensaje está documentado en la spec, actualizarla
en el mismo PR.

### Ejemplo 2: nuevo endpoint de consulta de perfil

| Eje | Puntos | Justificación |
|---|---:|---|
| A | 1 | Un dominio (`perfil`) |
| B | 1 | Reversible con esfuerzo (contrato interno) |
| C | 0 | Se sabe qué hacer |
| D | 0 | Una persona |
| E | 1 | Usuarios finales |
| **Total** | **3** | **Nivel 1** |

Acción: propuesta corta, criterios, tareas trazadas. Sin `design.md` salvo que
aparezca una decisión técnica relevante.

### Ejemplo 3: bloqueo de cuenta tras intentos fallidos

| Eje | Puntos | Justificación |
|---|---:|---|
| A | 1 | Un dominio (`auth`) |
| B | 1 | Reversible con esfuerzo |
| C | 0 | Se sabe qué hacer |
| D | 0 | Una persona |
| E | 2 | Seguridad |
| **Total** | **4** | **Nivel 2 por override (E=2)** |

Acción: propuesta + diseño + deltas + tareas + aprobación humana. Aunque la suma
sea 4, la exposición a seguridad obliga a Nivel 2.

### Ejemplo 4: migrar la tabla de usuarios a un nuevo esquema

| Eje | Puntos | Justificación |
|---|---:|---|
| A | 2 | Varios dominios |
| B | 2 | Irreversible: datos |
| C | 1 | Dudas de cómo migrar sin downtime |
| D | 1 | Un equipo |
| E | 2 | Datos personales |
| **Total** | **8** | **Nivel 3** |

Acción: Nivel 3. Brief/PRD no siempre aplica, pero sí arquitectura, ADR, plan de
migración, rollback y fases troceadas en cambios Nivel 2.

### Ejemplo 5: prototipo de una landing para validar una hipótesis

| Eje | Puntos | Justificación |
|---|---:|---|
| A | 1 | Un dominio |
| B | 0 | Desechable |
| C | 2 | No se sabe qué funciona |
| D | 0 | Una persona |
| E | 0 | Interno |
| **Total** | **3** | **Nivel 1** |

Acción: `PROJECT.md` de media página, constitución mínima, criterios solo para el
flujo principal y `STATE.md`. No PRD.

## 7. Artefactos y puertas por nivel

| Nivel | Aclarar (Paso 3) | Aprobar diseño (Paso 6) | Revisar / Cerrar (Pasos 8–9) |
|---|---|---|---|
| **0** | Si hay duda | No | Revisión estándar de PR |
| **1** | Obligatorio | No, salvo bloqueo | Revisión contra spec y fusión |
| **2** | Obligatorio | Obligatorio en PR antes de codificar | Obligatorio + ADR + fusión y archivo |
| **3** | Obligatorio | Obligatorio por fase | Cierre de fase, revisión de PRD y arquitectura |

## 8. Errores frecuentes al clasificar

| Error | Consecuencia | Corrección |
|---|---|---|
| Puntuar por líneas de código | Infravalora migraciones pequeñas | Puntúa por impacto y reversibilidad |
| "Es solo un campo" | Ignora contratos y datos | Revisa B y E primero |
| Puntuar después de codificar | La clasificación se adapta al deseo | Clasifica antes de diseñar |
| Redondear a la baja | Ceremonia insuficiente | Ante la duda, sube un nivel |
| Copiar el nivel de otro cambio | Ignora diferencias de riesgo | Clasifica cada cambio |
| No reescalar | Se descubre tarde | Reescala en cuanto aparezca el riesgo |

## 9. Plantilla de puntuación

```text
A. Alcance:        [0/1/2] — [justificación]
B. Reversibilidad: [0/1/2] — [justificación]
C. Incertidumbre:  [0/1/2] — [justificación]
D. Personas:       [0/1/2] — [justificación]
E. Exposición:     [0/1/2] — [justificación]
Total: [0–10] → Nivel [0–3]
Override B=2 o E=2: [Sí/No]
```

La clasificación se guarda en `proposal.md` y se revisa en el Paso 6.

## 10. Regla de oro

**Ante la duda, sube un nivel.** El coste de una propuesta de más es pequeño; el
coste de una migración sin diseño es enorme.
